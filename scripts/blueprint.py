#!/usr/bin/env python3
"""Blueprint: the home page of each direction, composed from the best parts of the builds we have shipped.

    python3 scripts/blueprint.py <slug>            print the plan and write brands/<slug>.blueprint.json
    python3 scripts/blueprint.py <slug> --check    compare the built home pages to it (the gate calls check())

The plan is scripts/blueprints.json (ordered slots per direction) resolved against what this client actually has:
partner logos, photographs, service lines, offices (from the assets manifest and the brief). A slot whose data does not
exist is left out, never invented. The author then writes one section per slot, gives it an id, and lists the ids in the
page's `compose` for that direction.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BP = json.load(open(os.path.join(ROOT, "scripts", "blueprints.json"), encoding="utf-8"))
ALIAS = {"flagship": "showcase", "void": "signal", "converter": "showcase"}


VERTICAL = None


def set_vertical(name):
    """Layer two: the sections this kind of client needs on top of the house order (blueprints.json verticals)."""
    global VERTICAL
    VERTICAL = name if name in BP.get("verticals", {}) else None


def detect_vertical(brief=None, content=None):
    """The brief's vertical if it names one we know; else the best keyword match over the brief and the client's own text."""
    brief = brief or {}
    v = str(brief.get("vertical") or "").lower().replace(" ", "-")
    if v in BP.get("verticals", {}):
        return v
    text = json.dumps([brief, (content or {}).get("pitch"), (content or {}).get("client")], ensure_ascii=False).lower()
    best, n = None, 0
    for name, spec in BP.get("verticals", {}).items():
        k = sum(text.count(w) for w in spec["match"])
        if k > n:
            best, n = name, k
    return best if n >= 2 else None


def archetype(dslug: str) -> dict:
    base = BP["directions"].get(dslug) or BP["directions"].get(ALIAS.get(dslug, "clean"))
    spec = BP.get("verticals", {}).get(VERTICAL) if VERTICAL else None
    if not spec:
        return base
    slots = list(base["slots"])
    have = {s["slot"] for s in slots}
    extra = [s for s in spec["slots"] if s["slot"] not in have]
    at = next((i for i, s in enumerate(slots) if s["slot"] == "faq"), len(slots))
    return {**base, "slots": slots[:at] + extra + slots[at:]}


def _load(path):
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}


def facts(slug: str) -> dict:
    brief = _load(os.path.join(ROOT, "brands", f"{slug}.brief.json"))
    man = _load(os.path.join(ROOT, "brands", f"{slug}.assets.json"))
    files = (man.get("assets") or man.get("files")) if isinstance(man, dict) else man
    files = files or []
    role = lambda r: [f for f in files if isinstance(f, dict) and f.get("role") == r]  # noqa: E731
    return {
        "partners": len(role("partner")) >= 4,
        "photos": len(role("photo")) + len(role("hero")) >= 3,
        "service_lines": len(brief.get("service_lines") or []) >= 3 or not brief,
        "offices": len(brief.get("cities") or []) >= 2 or not brief,
        # quotes and cases are only known once the site is read; the author decides from what the client publishes
        "published_quotes": None,
        "published_cases": None,
    }


def resolve(dslug: str, f: dict) -> list:
    plan = []
    for s in archetype(dslug)["slots"]:
        need = s.get("needs")
        ok = True if not need else f.get(need)
        plan.append({
            "slot": s["slot"], "required": bool(s.get("required")), "types": s["types"], "from": s.get("from", ""),
            "status": "use" if ok else ("ask" if ok is None else "skip"),
            "needs": need or "",
        })
    return plan


HEROES = ("hero", "hero-layered", "hero-press", "hero-video", "rxhero", "hero-grid")
TAIL = ("faq", "contact", "leadform")


def auto_order(secs: list, dslug: str) -> list:
    """No compose list for this direction: order the home page's sections by the blueprint. A section the blueprint has no
    slot for keeps a place just before the FAQ and contact, so no authored section is lost; a spare hero (the other
    directions' heroes on one flat list) is left out. The hero preference per direction (layered on Showcase, light on Clean,
    press on Press) is what makes three directions differ when the author wrote one flat list."""
    pool = list(secs)
    matched = []
    for slot in archetype(dslug)["slots"]:
        for t in slot["types"]:
            hit = next((x for x in pool if x.get("type") == t), None)
            if hit is not None:
                matched.append(hit)
                pool.remove(hit)
                break
    tail = [x for x in matched if x.get("type") in TAIL]
    head = [x for x in matched if x not in tail]
    spare = [x for x in pool if x.get("type") not in HEROES and x.get("type") not in TAIL]
    tail_extra = [x for x in pool if x.get("type") in TAIL]
    return head + spare + tail + tail_extra


def home_types(content: dict, dslug: str) -> list:
    home = next((p for p in content.get("pages", []) if p.get("file") == "index.html"), None)
    if not home:
        return []
    secs = home.get("sections") or []
    comp = (home.get("compose") or {}).get(dslug)
    by_id = {x.get("id"): x for x in secs if x.get("id")}
    if comp:
        secs = [by_id[i] for i in comp if i in by_id]
    return [s.get("type") for s in secs]



PROOF = ("proofband", "proof", "stats", "stats3d")


def home_sections(content: dict, dslug: str) -> list:
    home = next((p for p in content.get("pages", []) if p.get("file") == "index.html"), None)
    if not home:
        return []
    secs = home.get("sections") or []
    comp = (home.get("compose") or {}).get(dslug)
    by_id = {x.get("id"): x for x in secs if x.get("id")}
    return [by_id[i] for i in comp if i in by_id] if comp else secs


def _recipe_checks(content: dict, d: str) -> list:
    """The house recipe, as the visual rubric scores it: one button on the first screen, one proof per page, photographs
    leading on Clean, no pitch told three times on Showcase."""
    R = BP.get("recipe", {})
    secs = home_sections(content, d)
    if not secs:
        return []
    out = []
    types = [s.get("type") for s in secs]
    hero = next((s for s in secs if s.get("type") in HEROES), None)
    if hero and R.get("hero_buttons") == 1 and hero.get("secondary"):
        out.append(("WARN", d, f"{d} hero has two buttons; the first screen has one (drop the secondary link)"))
    if hero and (hero.get("card_a") or hero.get("card_b")):
        out.append(("WARN", d, f"{d} hero carries floating cards that repeat the buttons and services; let the photograph stand alone"))
    nproof = sum(1 for t in types if t in PROOF)
    if nproof > R.get("max_proof_modules", 1):
        out.append(("WARN", d, f"{d} home has {nproof} proof sections; one proof per page, placed early"))
    if d == "clean":
        feats = [s for s in secs if s.get("type") == "detail" and s.get("image")]
        if len(feats) < R.get("clean_min_photo_features", 2):
            out.append(("WARN", d, "clean home has fewer than two photo-led features; the middle reads as a catalogue"))
        bad = [t for t in types if t in R.get("avoid_on_clean", [])]
        if bad:
            out.append(("WARN", d, f"clean home uses {', '.join(sorted(set(bad)))}; use photo-led features instead"))
    npitch = sum(1 for t in types if t in R.get("pitch_modules", []) and t not in ("timeline",))
    if d in ("clean", "press") and npitch > R.get("max_pitch_modules", 1):
        out.append(("WARN", d, f"{d} home explains the offer {npitch} times (process, flow, wheel); keep one, and only if it follows a real named project"))
    if d == "showcase":
        n = sum(1 for t in types if t in R.get("pitch_modules", []))
        if n > R.get("showcase_max_pitch_modules", 1):
            out.append(("WARN", d, f"showcase home tells the pitch {n} times (wheel, before and after, process, timeline); keep one"))
        gen = [s for s in secs if s.get("type") in ("showcase3d", "story3d", "model3d")
               and "generated" in json.dumps(s.get("intro", "")).lower()]
        svc = next((i for i, t in enumerate(types) if t in ("wheel", "services", "tiles")), None)
        if gen and svc is not None and secs.index(gen[0]) < svc:
            out.append(("WARN", d, "showcase shows generated product art before the services; put it after them or use photographs of the real work"))
    return out

def check(content: dict, dslugs: list) -> list:
    """Return [(level, direction, message)] for the gate."""
    out = []
    sig = set(BP["signature_modules"])
    for d in dslugs:
        types = home_types(content, d)
        if not types:
            continue
        miss = []
        for s in archetype(d)["slots"]:
            if s.get("required") and not (set(s["types"]) & set(types)):
                miss.append(f"{s['slot']} ({' or '.join(s['types'][:3])})")
        if miss:
            out.append(("WARN", d, f"{d} home has no {', '.join(miss)}; the blueprint's required slots come from the best builds"))
        out += _recipe_checks(content, d)
        n = len(set(types) & sig)
        if n < BP["min_signature_modules"]:
            out.append(("WARN", d, f"{d} home uses only {n} signature modules (the blueprint expects {BP['min_signature_modules']} or more)"))
    return out


def main(argv=None):
    a = list(argv or sys.argv[1:])
    if not a:
        raise SystemExit(__doc__)
    slug = a[0]
    cfgp = os.path.join(ROOT, "brands", f"{slug}.build.json")
    themes = _load(cfgp).get("themes") or ["Quantum Showcase", "Quantum Clean", "Quantum Press"]
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    dirs = [t.lower().replace("quantum", "").strip().replace(" ", "-") for t in themes]
    if "--check" in a:
        content = _load(os.path.join(ROOT, "brands", f"{slug}.content.json"))
        set_vertical(detect_vertical(_load(os.path.join(ROOT, "brands", f"{slug}.brief.json")), content))
        for lvl, d, m in check(content, dirs) or [("PASS", "", "every required slot is present")]:
            print(f"{lvl:5} {m}")
        return
    f = facts(slug)
    set_vertical(detect_vertical(_load(os.path.join(ROOT, "brands", f"{slug}.brief.json")), _load(os.path.join(ROOT, "brands", f"{slug}.content.json"))))
    print(f"vertical layer: {VERTICAL or 'none (house order only)'}")
    plan = {d: resolve(d, f) for d in dirs}
    json.dump({"facts": f, "directions": plan, "add_when": BP["add_when"]}, open(os.path.join(ROOT, "brands", f"{slug}.blueprint.json"), "w"), indent=1)
    print(f"blueprint for {slug}  (facts: " + ", ".join(f"{k}={v}" for k, v in f.items()) + ")\n")
    for d in dirs:
        print(f"== {d}: {archetype(d)['feel']}")
        for i, s in enumerate(plan[d], 1):
            print(f"  {i:2}. {s['slot']:12} {'/'.join(s['types'][:4]):46} {s['status']:5} {'REQUIRED' if s['required'] else ''}")
    print("\nAdd when the client has it:")
    for w in BP["add_when"]:
        print(f"  - {w['when']}: {', '.join(w['types'])}  ({w['from']})")


if __name__ == "__main__":
    main()
