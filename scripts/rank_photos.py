#!/usr/bin/env python3
"""Rank the client's fetched photographs so each one goes where it holds up.

Reads brands/<slug>.assets.json (written by fetch_assets), scores every photo and writes brands/<slug>.photos.json:
  hero      best landscape photo wide enough for a full-width hero (1400px or more), or null
  split     best photos for a half-width frame (800px or more, any aspect)
  small     photos under 800px wide: cards and avatars only, never a hero or a half-width frame
  generated stand-ins are never ranked here.
The author reads this before choosing a hero: a type-only hero is only right when `hero` and `split` are both empty.

    python3 scripts/rank_photos.py <slug>
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def score(a):
    w, h, b = a.get("width") or 0, a.get("height") or 0, a.get("bytes") or 0
    if not w or not h:
        return 0
    ar = w / h
    s = min(w, 2400) / 24                       # width, up to 100
    s += 15 if 1.2 <= ar <= 2.0 else (5 if 0.7 <= ar < 1.2 else -10)
    s += min(b / (w * h) * 40, 15)               # bytes per pixel: a crisp photo compresses less than a flat graphic
    if "logo" in (a.get("alt") or "").lower():
        s -= 40
    return round(s, 1)


def main(slug):
    p = os.path.join(ROOT, "brands", f"{slug}.assets.json")
    if not os.path.exists(p):
        print(f"{slug}: no assets manifest, nothing to rank")
        return 0
    man = json.load(open(p, encoding="utf-8"))
    items = [a for a in (man.get("assets") or man.get("files") or []) if isinstance(a, dict) and a.get("role") in ("photo", "hero") and a.get("file")]
    ranked = sorted(({"file": a["file"], "w": a.get("width"), "h": a.get("height"), "score": score(a), "alt": a.get("alt", "")} for a in items), key=lambda x: -x["score"])
    hero = next((r for r in ranked if (r["w"] or 0) >= 1400 and r["h"] and r["w"] / r["h"] >= 1.3), None)
    split = [r for r in ranked if (r["w"] or 0) >= 800]
    small = [r for r in ranked if (r["w"] or 0) < 800]
    out = {"hero": hero, "split": split[:6], "small": small, "count": len(ranked),
           "advice": ("open on a layered or full-width photo hero" if hero else "open on a split hero with the best half-width photo" if split else "no photograph is wide enough; use a product frame, a drawing or a generated stand-in, labelled")}
    json.dump(out, open(os.path.join(ROOT, "brands", f"{slug}.photos.json"), "w", encoding="utf-8"), indent=1)
    print(f"{slug}: {len(ranked)} photos; hero {'yes' if hero else 'no'}; {len(split)} usable half-width; {len(small)} small. {out['advice']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) > 1 else print(__doc__) or 1)
