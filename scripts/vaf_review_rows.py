#!/usr/bin/env python3
"""Turn one of Brian Courtney's page review sheets into sign-off rows for ClientCommand (add_signoff_rows).

    python3 scripts/vaf_review_rows.py <file.xlsx | file.tsv> <page-slug> [--live-url URL] > rows.json

Reads the first sheet (columns ID, Page, Where, Change, Priority, Status), or the tab-separated text the mail tool returns. Writes the JSON list to
pass as `rows` to add_signoff_rows (group c, tied to the page row {group: p, id: <page-slug>}). KEEP AS IS rows carry no work. Nothing is sent
anywhere by this script."""
import csv, io, json, sys


def read_rows(path):
    if path.endswith(".xlsx"):
        import openpyxl
        ws = openpyxl.load_workbook(path, read_only=True).worksheets[0]
        return [[("" if c is None else str(c)) for c in r] for r in ws.iter_rows(values_only=True)]
    text = open(path, encoding="utf-8").read()
    if "=== Sheet:" in text:                      # the mail tool's text export: keep the first sheet only
        text = text.split("=== Sheet:")[1].split("\n", 1)[1].split("=== Sheet:")[0]
    return list(csv.reader(io.StringIO(text.strip()), delimiter="\t"))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path, slug = args[0], args[1]
    live = sys.argv[sys.argv.index("--live-url") + 1] if "--live-url" in sys.argv else ""
    rows = read_rows(path)
    head = [h.strip().lower() for h in rows[0]]
    ix = {k: head.index(k) for k in ("id", "where", "change", "priority") if k in head}
    out = []
    for r in rows[1:]:
        if not r or not r[ix["id"]].strip():
            continue
        rid, where, change, prio = (r[ix[k]].strip() for k in ("id", "where", "change", "priority"))
        row = {"group": "c", "id": rid, "name": f"{rid} {where}"[:90], "type": prio, "detail": f"{where}. {change}",
               "page": {"group": "p", "id": slug}}
        if live:
            row["live_url"] = live
        out.append(row)
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    sys.stderr.write(f"{len(out)} rows, {sum(1 for o in out if o['type'].upper() != 'KEEP AS IS')} with work\n")


if __name__ == "__main__":
    main()
