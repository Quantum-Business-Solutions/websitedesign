#!/usr/bin/env python3
"""Make the generated art for a client: one wide hero, three product cutouts, optional scenes.

    python3 scripts/genart.py <slug> [--dry]

Runs in the Website directions workflow after the scaffold and before the content is written. It asks the
language model (through Client Command's site-art function) for a short art plan from the brief, then makes the
images with the image model, saves them to brands/<slug>.assets/gen-*.webp and writes brands/<slug>.art.json so
the content writer knows what exists. Every image is labelled generated in its alt text. A budget of 10 images
and 12 text answers per build is enforced by Client Command. Any failure leaves no art.json and the build
carries on with photographs: art is an upgrade, never a dependency.
"""
import base64, io, json, os, re, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(__file__))
import cc  # noqa: E402

ROOT = cc.ROOT
ART_URL = cc.ENDPOINT.rsplit("/", 1)[0] + "/site-art"

HERO_STYLE = ("Wide cinematic web hero background, 3:2. Left third kept dark and quiet, empty of detail, so a headline "
              "can sit on it. Scene on the right two thirds. No text, no logos, no people's faces, no signs.")
CUT_STYLE = ("Single product on a fully transparent background, three-quarter view, soft studio light, clean edges, "
             "no text, no logos, no brand marks, no shadow on the ground.")


def ask(kind: str, build_id: str, prompt: str, purpose: str, **extra) -> dict:
    body = json.dumps({"build_id": build_id, "kind": kind, "prompt": prompt, "purpose": purpose, **extra}).encode()
    req = urllib.request.Request(ART_URL, data=body, method="POST",
                                 headers={"Authorization": f"Bearer {cc.oidc()}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=240) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code}: {e.read().decode('utf-8', 'ignore')[:300]}")


def save_webp(b64: str, path: str, max_w: int) -> None:
    from PIL import Image
    im = Image.open(io.BytesIO(base64.b64decode(b64)))
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)))
    im.save(path, "WEBP", quality=82, method=6)


def plan(build_id: str, brief: dict, brand: dict) -> dict:
    q = (f"You are the art director for a company website. Reply with JSON only, no prose.\n"
         f"Company: {brief.get('client')}. Cities: {', '.join(brief.get('cities') or [])}. "
         f"Vertical: {brief.get('vertical')}. Service lines: {', '.join(brief.get('service_lines') or [])}. "
         f"Brand accent: {brand.get('accent')}, ground colour: {brand.get('navy')}.\n"
         'Return {"hero":"one sentence describing a wide dusk scene of the company\'s home city skyline or '
         'landmark with one ribbon of light in the brand accent joining the buildings","cutouts":[three objects '
         'the company puts in a customer\'s office, each {"name":"short label","object":"what to draw"}]}. '
         "Objects must be generic hardware with no brand marks.")
    try:
        out = ask("text", build_id, q, "art plan")["text"]
        return json.loads(re.search(r"\{.*\}", out, re.S).group(0))
    except Exception as e:  # noqa: BLE001
        print(f"art plan fell back to defaults: {e}")
        return {}


def main() -> None:
    slug = sys.argv[1]
    dry = "--dry" in sys.argv
    def real_hero():
        """A ranked real photograph that is wide and crisp enough for the hero beats a generated skyline."""
        try:
            import subprocess
            subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "rank_photos.py"), slug], capture_output=True, timeout=60)
            h = json.load(open(os.path.join(ROOT, "brands", f"{slug}.photos.json"), encoding="utf-8")).get("hero")
            return bool(h and (h.get("score") or 0) >= 60)
        except Exception:  # noqa: BLE001
            return False
    if os.path.exists(os.path.join(ROOT, "brands", f"{slug}.assets", "gen-hero.webp")) and "--force" not in sys.argv:
        print("art already exists for this client; keeping it (use --force to remake)"); return
    brief = json.load(open(cc.brief_path(slug), encoding="utf-8"))
    build_id = os.environ.get("CC_BUILD_ID") or brief.get("build_id") or ""
    brand_path = os.path.join(ROOT, "brands", f"{slug}.brand.json")
    brand = json.load(open(brand_path)) if os.path.exists(brand_path) else {}
    brand.setdefault("accent", brief.get("accent") or "a confident blue")
    city = (brief.get("cities") or ["the city"])[0]
    p = plan(build_id, brief, brand)
    hero = p.get("hero") or f"{city} skyline at dusk with a ribbon of light in {brand['accent']} joining the office towers"
    cuts = [] if not os.environ.get("GENART_CUTOUTS") else (p.get("cutouts") or [])[:3] or [
        {"name": "Copiers and printers", "object": "a floor-standing office multifunction copier with a touch screen"},
        {"name": "Managed IT", "object": "a laptop showing an abstract dashboard beside a small network switch"},
        {"name": "Servers, networks and backup", "object": "a small black server rack with blue indicator lights"}]
    if dry:
        print(json.dumps({"hero": hero, "cutouts": cuts}, indent=1)); return
    out_dir = os.path.join(ROOT, "brands", f"{slug}.assets")
    os.makedirs(out_dir, exist_ok=True)
    made = {"hero": None, "cutouts": []}
    if real_hero():
        print("the client has a strong photograph for the hero; no generated hero (real photography leads)")
    else:
        r = ask("image", build_id, f"{HERO_STYLE} {hero}. Colour palette: deep navy, {brand['accent']} highlights.", "hero art", size="1536x1024")
        save_webp(r["b64"], os.path.join(out_dir, "gen-hero.webp"), 1536)
        made["hero"] = {"file": "assets/gen-hero.webp", "w": 1536, "h": 1024, "alt": f"Generated illustration: {hero}"}
    for i, c in enumerate(cuts):
        try:
            r = ask("image", build_id, f"{CUT_STYLE} {c['object']}.", f"cutout {c['name']}", size="1024x1024", transparent=True)
            f = f"gen-cutout-{i + 1}.webp"
            save_webp(r["b64"], os.path.join(out_dir, f), 900)
            made["cutouts"].append({"file": f"assets/{f}", "title": c["name"], "alt": f"Generated illustration: {c['object']}"})
        except Exception as e:  # noqa: BLE001
            print(f"cutout {i + 1} skipped: {e}")
    json.dump(made, open(os.path.join(ROOT, "brands", f"{slug}.art.json"), "w"), indent=1)
    print(f"art: hero + {len(made['cutouts'])} cutouts for {slug}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # noqa: BLE001
        print(f"genart stopped, the build continues on photographs: {e}")
