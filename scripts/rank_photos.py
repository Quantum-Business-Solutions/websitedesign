#!/usr/bin/env python3
"""Rank the client's fetched photographs so each one goes where it holds up.

Reads brands/<slug>.assets.json (written by fetch_assets), scores every photo and writes brands/<slug>.photos.json:
  hero      best landscape photo wide enough for a full-width hero (1400px or more), or null
  split     best photos for a half-width frame (800px or more, any aspect)
  small     photos under 800px wide: cards and avatars only, never a hero or a half-width frame
  first     one opening photograph per direction (showcase, clean, press), never the same file twice; null when the
            client has too few, and that direction then opens on a labelled photo placeholder
  usable    every photograph that could open a page, best first (no logos, drawn graphics, share images or stock faces)
  generated stand-ins are never ranked here.
The renderer makes the same pick on its own (scripts/preview_recipe.py), so two directions never open on one photograph.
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


def _graphic(path):
    """True for a drawn graphic (a flat ground under a logo or a title card) rather than a photograph."""
    try:
        from PIL import Image
        im = Image.open(path).convert("RGB").resize((48, 48))
        cols = im.point(lambda v: v >> 4 << 4).getcolors(48 * 48) or []
        return max(n for n, _ in cols) / (48 * 48) > 0.22
    except Exception:  # noqa: BLE001
        return False


def _cover(path):
    """How much of the frame holds detail, 0 to 1. A wide room in focus scores near 1; a close-up with a blurred
    background scores low, and that kind of picture falls apart when a wide frame crops it."""
    try:
        from PIL import Image, ImageFilter
        im = Image.open(path).convert("L")
        im = im.resize((160, max(60, round(160 * im.height / im.width)))).filter(ImageFilter.FIND_EDGES)
        W, H = im.size
        px = im.load()
        hit = 0
        for gy in range(4):
            for gx in range(6):
                tot = n = 0
                for y in range(gy * H // 4 + 1, (gy + 1) * H // 4 - 1):
                    for x in range(gx * W // 6 + 1, (gx + 1) * W // 6 - 1):
                        tot += px[x, y]
                        n += 1
                hit += (tot / max(n, 1)) > 18
        return hit / 24
    except Exception:  # noqa: BLE001
        return 0.5


def pool(slug, assets_dir=None):
    """Every photograph that could open a page, best first: the fetched manifest plus any file the author added to the
    assets folder. Logos, partner marks, share images, generated art, screenshots, drawn graphics and stock faces are left out."""
    man = {}
    try:
        for a in json.load(open(os.path.join(ROOT, "brands", f"{slug}.assets.json"), encoding="utf-8")).get("assets") or []:
            if isinstance(a, dict) and a.get("file"):
                man[os.path.basename(str(a["file"]))] = a
    except (OSError, ValueError, AttributeError):
        pass
    folder = assets_dir if assets_dir and os.path.isdir(assets_dir) else os.path.join(ROOT, "brands", f"{slug}.assets")
    try:
        import preview_vis
        stock = preview_vis.stock_people
    except Exception:  # noqa: BLE001
        stock = lambda *a: False   # noqa: E731
    out = []
    try:
        names = sorted(os.listdir(folder))
    except OSError:
        names = []
    for name in names:
        if not name.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) or name.lower().startswith(("logo", "partner", "badge", "og-", "hero-og", "gen-", "favicon", "icon")):
            continue
        if "-nocap." in name or name.rsplit(".", 1)[0].endswith(("-640", "-960", "-1280", "-1600")):
            continue
        full = os.path.join(folder, name)
        a = man.get(name, {})
        if a.get("role") in ("logo", "partner", "og", "screenshot", "badge", "icon"):
            continue
        try:
            from PIL import Image
            w, h = Image.open(full).size
        except Exception:  # noqa: BLE001
            continue
        alt = a.get("alt") or ""
        src = str(a.get("source") or "").rsplit("/", 1)[-1]
        if w < 880 or h < 420 or not 1.15 <= w / h <= 2.7 or "logo" in alt.lower() or stock("assets/" + name, alt, f"{alt} {src}") or _graphic(full):
            continue
        cover = _cover(full)
        out.append({"file": "assets/" + name, "w": w, "h": h, "alt": alt, "cover": round(cover, 2),
                    "score": round(cover * 45 + min(w, 1400) / 28 + (6 if 1.3 <= w / h <= 2.4 else 0), 1)})
    out.sort(key=lambda x: (-x["score"], x["file"]))
    return out


def first_screens(photos, current=None, used=None):
    """One opening photograph per direction, never the same file twice: {direction: "assets/x" or None}.
    `current` is what each direction opens on now; a direction keeps its photograph unless an earlier one already took it.
    A direction that has to change takes the best photograph no first screen uses, preferring one its own page does not show
    further down (`used`). None means no photograph is left: the page shows a labelled placeholder there."""
    current, used = dict(current or {}), used or {}
    taken, out = set(), {}
    for d in ("showcase", "clean", "press"):
        cur = current.get(d) or ""
        if cur and cur not in taken:
            out[d] = cur
            taken.add(cur)
            continue
        if not cur and d in current:
            out[d] = cur or None   # a direction that opens on type or generated art keeps doing so
            continue
        reserved = {v for k, v in current.items() if v and k != d}
        cands = [p for p in photos if p["file"] not in taken and p["file"] not in reserved and (d != "press" or p["w"] / p["h"] >= 1.3)]
        cands.sort(key=lambda p: (p["file"] in (used.get(d) or ()), -p["score"], p["file"]))
        out[d] = cands[0]["file"] if cands else None
        if out[d]:
            taken.add(out[d])
    return out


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
    usable = pool(slug)
    out = {"hero": hero, "split": split[:6], "small": small, "count": len(ranked),
           "first": first_screens(usable), "usable": [{k: p[k] for k in ("file", "w", "h", "score", "alt")} for p in usable],
           "advice": ("open on a layered or full-width photo hero" if hero else "open on a split hero with the best half-width photo" if split else "no photograph is wide enough; use a product frame, a drawing or a generated stand-in, labelled")}
    json.dump(out, open(os.path.join(ROOT, "brands", f"{slug}.photos.json"), "w", encoding="utf-8"), indent=1)
    print(f"{slug}: {len(ranked)} photos; hero {'yes' if hero else 'no'}; {len(split)} usable half-width; {len(small)} small. {out['advice']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) > 1 else print(__doc__) or 1)
