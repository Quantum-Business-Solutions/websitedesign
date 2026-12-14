#!/usr/bin/env python3
"""Build verticals/copy-bank.json: the headings, eyebrows and button labels that shipped and were accepted, by section type.

    python3 scripts/mine_copy.py            rebuild the bank from the shipped builds

The author reads the bank for the shape of good copy (a short claim, a verb on the button, one accent phrase), never for
facts: the client's name is replaced by {SHORT}, and a line that carries a figure, a year or a place is left out.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILDS = ["kelly-office-solutions", "nexus-network-technologies", "image-2000", "ims-technology-services", "ramtech-building-systems",
          "deskalerts-round2", "digital-monitoring-products"]
FACT = re.compile(r"\d|\b(19|20)\d\d\b|\$")
KEEP = {"hero", "hero-layered", "hero-press", "wheel", "flow", "process", "beforeafter", "proof", "seal", "awards", "casestudy", "work", "map",
        "timeline", "checklist", "faq", "contact", "leadform", "partners", "services", "testimonials", "cta", "tabs", "tracks", "explorer", "stats"}


def clean(s, short):
    s = re.sub(r"<[^>]+>", "", s or "").strip()
    if short:
        s = re.sub(re.escape(short), "{SHORT}", s, flags=re.I)
    return s


def main():
    bank = {}
    for slug in BUILDS:
        p = os.path.join(ROOT, "brands", f"{slug}.content.json")
        if not os.path.exists(p):
            continue
        c = json.load(open(p, encoding="utf-8"))
        short = (c.get("schema") or {}).get("short_name") or ""
        for pg in c.get("pages", []):
            for sec in pg.get("sections", []):
                t = sec.get("type")
                if t not in KEEP:
                    continue
                h = clean(sec.get("heading"), short)
                if not h or FACT.search(h) or len(h) > 110 or len(h) < 8:
                    continue
                e = bank.setdefault(t, [])
                if not any(x["heading"] == h for x in e) and len(e) < 14:
                    e.append({"heading": h, "eyebrow": clean(sec.get("eyebrow"), short), "from": slug})
    out = os.path.join(ROOT, "verticals", "copy-bank.json")
    json.dump({"about": "Shape, not facts. {SHORT} is the client's short name. See scripts/mine_copy.py.", "by_type": bank}, open(out, "w"), indent=1, ensure_ascii=False)
    print(f"{sum(len(v) for v in bank.values())} headings over {len(bank)} section types -> verticals/copy-bank.json")


if __name__ == "__main__":
    main()
