#!/usr/bin/env python3
"""A second pair of eyes: the language model looks at each direction's home page and says what is weak.

    python3 scripts/astra_review.py <slug>        writes brands/<slug>.astra.json and prints a short summary

Reads the full-page pictures the gate already made (../out-<slug>/qa/<direction>-home-1280.jpg), cuts each into
four slices, and asks Client Command's site-art function (the language model, with vision) to score the page
against process/visual-rubric.md and to name the weakest sections with one concrete fix each. The /review command
reads the result and edits the content file. Costs one text answer per direction; the cap is 12 per build. Any
failure writes nothing and the review carries on without it.
"""
import base64, io, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import genart  # noqa: E402  (reuses the OIDC call to site-art)

ROOT = genart.ROOT
DIRS = ["showcase", "clean", "press"]


def slices(path: str, n: int = 4, width: int = 900) -> list:
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    im = Image.open(path).convert("RGB")
    im = im.resize((width, round(im.height * width / im.width)))
    h = -(-im.height // n)
    out = []
    for i in range(n):
        part = im.crop((0, i * h, width, min(im.height, (i + 1) * h)))
        buf = io.BytesIO()
        part.save(buf, "JPEG", quality=68)
        out.append("data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode())
    return out


def extras(slug: str, d: str) -> list:
    """One contact sheet for what the desktop slices cannot show: this page on a 390px phone (first screens) on the left and
    the first screen of each other direction beside it, so rubric lines 2 (the three differ) and 9 (phone) can be judged.
    The art function accepts at most four pictures, so this is one image, not several."""
    from PIL import Image, ImageDraw
    Image.MAX_IMAGE_PIXELS = None
    base = os.path.join(ROOT, "..", f"out-{slug}", "qa")
    def crop(path, h, w):
        im = Image.open(path).convert("RGB")
        im = im.crop((0, 0, im.width, min(im.height, h)))
        return im.resize((w, round(im.height * w / im.width)))
    tiles = []
    ph = os.path.join(base, f"{d}-home-390.jpg")
    if os.path.exists(ph):
        tiles.append(("THIS PAGE ON A 390px PHONE (first screens)", crop(ph, 2800, 330)))
    for o in DIRS:
        op = os.path.join(base, f"{o}-home-1280.jpg")
        if o != d and os.path.exists(op):
            tiles.append((f"{o.upper()} direction, first screen (for comparison)", crop(op, 1600, 520)))
    if not tiles:
        return []
    W = sum(t[1].width for t in tiles) + 20 * (len(tiles) + 1)
    H = max(t[1].height for t in tiles) + 50
    sheet = Image.new("RGB", (W, H), (235, 235, 235))
    dr = ImageDraw.Draw(sheet)
    x = 20
    for label, im in tiles:
        dr.text((x, 16), label, fill=(20, 20, 20))
        sheet.paste(im, (x, 40))
        x += im.width + 20
    if sheet.width > 1400:
        sheet = sheet.resize((1400, round(sheet.height * 1400 / sheet.width)))
    buf = io.BytesIO()
    sheet.save(buf, "JPEG", quality=70)
    return ["data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()]


def main() -> None:
    slug = sys.argv[1]
    build_id = os.environ.get("CC_BUILD_ID", "")
    rubric = open(os.path.join(ROOT, "process", "visual-rubric.md"), encoding="utf-8").read()[:2600]
    res = {}
    for d in DIRS:
        p = os.path.join(ROOT, "..", f"out-{slug}", "qa", f"{d}-home-1280.jpg")
        if not os.path.exists(p):
            continue
        q = (f"You are a strict art director reviewing the {d} home page of a company website, shown top to bottom as "
             f"three slices (images 1 to 3). Image 4 is a contact sheet: this page on a 390px phone (its first screens) beside the first screen of each of the other two "
             f"directions. Use the contact sheet to score line 9 and the other directions to score line 2; do not default either to 1 for lack of evidence. Score it against this rubric (each line 0 to 2):\n{rubric}\n\n"
             'Reply with JSON only: {"score": <0-20>, "lines": {"1": 0-2, "2": 0-2, "3": 0-2, "4": 0-2, "5": 0-2, "6": 0-2, "7": 0-2, "8": 0-2, "9": 0-2, "10": 0-2}, "weakest": [{"slice": 1-3, "what": "the specific problem you can see", '
             '"fix": "one concrete change to the content or section order"}], "wow": ["what is genuinely strong"]}. '
             "This is a mock-up: client photography is not available yet, so a tile or card labelled Photo placeholder is an intentional, designed slot. "
             "Do not mark it down for being a placeholder and do not ask for real photography; judge its layout, balance and label only. "
             "Name at most four weak spots, worst first. Be specific to what is on screen; no generic advice.")
        try:
            out = genart.ask("text", build_id, q, f"review {d}", images=slices(p, 3) + extras(slug, d))["text"]
            res[d] = json.loads(re.search(r"\{.*\}", out, re.S).group(0))
        except Exception as e:  # noqa: BLE001
            print(f"{d}: no read ({e})")
    if res:
        json.dump(res, open(os.path.join(ROOT, "brands", f"{slug}.astra.json"), "w"), indent=1)
        for d, r in res.items():
            print(d, r.get("score"), "lines", "".join(str(v) for k, v in sorted((r.get("lines") or {}).items(), key=lambda x: int(x[0]))), "|", "; ".join(w.get("what", "")[:70] for w in r.get("weakest", [])[:2]))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # noqa: BLE001
        print(f"astra_review stopped: {e}")
