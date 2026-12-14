#!/usr/bin/env python3
"""Source the claims the client's own pages already make.

    python3 scripts/claim_sources.py <slug>

The gate fails a sentence that promises something ("24/7", "same day", "guarantee") unless the client's own page says it.
Most of the time the client does say it, and the author simply forgot the link. This finds each flagged sentence, looks for
the same claim on the pages `newclient.py` fetched (/tmp/<slug>-html), and when a client sentence carries the same phrase
and shares most of its content words, records it with that page's address in brands/<slug>.claims.json, which the gate
reads next to content["claims_ok"]. A claim the client does not make stays flagged: it is not softened or invented.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import directions_qa as Q  # noqa: E402
from seo_audit import hkey  # noqa: E402

STOP = set("the a an and or of to in on for with at by from is are was were be been it its this that your our their you we they as can will not no".split())


def toks(s):
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}


def client_sentences(slug):
    urls_f = os.path.join(ROOT, "brands", f"{slug}.urls.txt")
    html_dir = f"/tmp/{slug}-html"
    out = []
    if not (os.path.exists(urls_f) and os.path.isdir(html_dir)):
        return out
    for u in [x.strip() for x in open(urls_f, encoding="utf-8") if x.strip()]:
        f = os.path.join(html_dir, hkey(u) + ".html")
        if not os.path.exists(f) or not os.path.getsize(f):
            continue
        h = open(f, encoding="utf-8", errors="ignore").read()
        h = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", h)
        t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))
        for s in re.split(r"(?<=[.?!])\s+|\s{2,}", t):
            if 20 < len(s) < 400:
                out.append((u, s.strip()))
    return out


def main(slug):
    cj = os.path.join(ROOT, "brands", f"{slug}.content.json")
    content = json.load(open(cj, encoding="utf-8"))
    have = {c["text"].lower() for c in content.get("claims_ok", []) if c.get("text")}
    cs = client_sentences(slug)
    found, open_ = [], []
    seen = set()
    for pg in content.get("pages", []):
        for t in Q.page_strings(pg):
            for rx in (Q.ABSOLUTES, Q.COMMITMENTS, Q.SAVINGS):
                for m in rx.finditer(t):
                    sent = next((x for x in re.split(r"(?<=[.?!])\s+", t) if m.group(0) in x), t).strip()
                    if sent.lower() in have or sent in seen:
                        continue
                    seen.add(sent)
                    mine, tok = toks(sent), m.group(0).lower()
                    best = (0.0, None)
                    for u, s in cs:
                        if tok not in s.lower():
                            continue
                        o = len(mine & toks(s)) / max(1, min(len(mine), len(toks(s))))
                        if o > best[0]:
                            best = (o, u)
                    if best[1] and best[0] >= 0.5:
                        found.append({"text": sent, "source": best[1]})
                    else:
                        open_.append(sent)
    path = os.path.join(ROOT, "brands", f"{slug}.claims.json")
    json.dump({"claims_ok": found}, open(path, "w", encoding="utf-8"), indent=1)
    print(f"{len(found)} claims sourced from the client's own pages, {len(open_)} the client does not make (they stay flagged).")
    for s in open_[:8]:
        print("  unsourced:", s[:120])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
