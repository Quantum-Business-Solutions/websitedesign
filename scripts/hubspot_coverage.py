#!/usr/bin/env python3
"""How much of a build can move into HubSpot as drag-and-drop modules without new module work.

    python3 scripts/hubspot_coverage.py <slug>        coverage for one build
    python3 scripts/hubspot_coverage.py --all         every shipped build

The preview renders ~105 section types. The nine themes ship ~60 HubSpot modules (themes/source/*/modules). This maps each section type
to the module that carries it, or marks it MISSING: a section that needs a new module before the page can be dragged, dropped and edited
inline in HubSpot. It is the first slice of the choice-to-HubSpot project (process/hubspot-export-plan.md): it tells the team, before a client
picks, how many hours of module work each direction would cost.
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# preview section type -> HubSpot module (without the quantum- prefix and .module suffix); several allowed, first present wins
MAP = {
    "hero": ["hero"], "hero-layered": ["hero"], "hero-press": ["hero"], "hero-video": ["hero", "video"], "hero-grid": ["hero"], "rxhero": ["hero"],
    "partners": ["logo-strip"], "p2-partners": ["logo-strip"], "stats": ["stats-band", "metric-cards"], "stats3d": ["stats-band"],
    "services": ["services-list"], "wheel": ["services-wheel"], "flow": ["framework-rail", "roadmap"], "process": ["framework-rail", "roadmap"],
    "beforeafter": ["before-after"], "proof": ["metric-cards", "stats-band"], "proofband": ["stats-band"], "seal": ["metric-cards"],
    "casestudy": ["case-study", "casestudy-grid"], "work": ["casestudy-grid"], "testimonials": ["reviews", "testimonial-slider"],
    "faq": ["faq"], "contact": ["contact"], "leadform": ["leadgen", "multistep-form"], "cta": ["cta-band"], "closer": ["cta-band"],
    "checklist": ["is-this-you"], "timeline": ["timeline"], "tabs": ["feature-split", "tabs"], "detail": ["feature-split"], "cards": ["columns"],
    "comparison": ["comparison"], "compare": ["comparison"], "calculator": ["roi-calculator", "roi-estimator"], "capex-calc": ["roi-calculator"],
    "video": ["video"], "team": ["team"], "leadership": ["team"], "listing": ["blog-listing"], "article": ["rich-text"], "resources": ["resource-card"],
    "related": ["related-posts"], "band": ["cta-band"], "tiles": ["columns"], "values": ["columns"], "badges": ["logo-strip"], "awards": ["logo-strip", "metric-cards"],
    "newsfeat": ["blog-listing"], "doclist": ["resource-card"], "specs": ["feature-matrix"], "p3assess": ["multistep-form"], "p3gate": ["gated-download"],
    "map": [], "locations": ["columns"], "hqmap": [], "hotspots": [], "fleet": ["rotator"], "model3d": [], "story3d": [], "showcase3d": [], "dwbuilding": [],
    "explorer": [], "tracks": [], "routes": [], "plan": ["roadmap"], "portal": [], "doors": ["columns"], "journey": ["roadmap"], "finder": [],
}


def modules():
    have = set()
    for d in glob.glob(os.path.join(ROOT, "themes", "source", "*", "modules")):
        for m in os.listdir(d):
            have.add(m.replace("quantum-", "").replace(".module", ""))
    return have


def report(slug, have):
    p = os.path.join(ROOT, "brands", f"{slug}.content.json")
    if not os.path.exists(p):
        return None
    c = json.load(open(p, encoding="utf-8"))
    home = next((x for x in c.get("pages", []) if x.get("file") == "index.html"), None)
    types = [s.get("type") for s in (home or {}).get("sections", [])]
    ok, missing, unknown = [], [], []
    for t in dict.fromkeys(types):
        if t not in MAP:
            unknown.append(t)
        elif any(m in have for m in MAP[t]):
            ok.append(t)
        else:
            missing.append(t)
    return {"slug": slug, "types": len(set(types)), "ready": ok, "needs_new_module": missing, "unmapped": unknown}


def main():
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    have = modules()
    slugs = [os.path.basename(f).split(".content.")[0] for f in sorted(glob.glob(os.path.join(ROOT, "brands", "*.content.json")))] if a[0] == "--all" else [a[0]]
    for s in slugs:
        r = report(s, have)
        if not r:
            continue
        pct = round(100 * len(r["ready"]) / max(1, r["types"]))
        print(f"{s:34} {len(r['ready'])}/{r['types']} home section types map to an existing module ({pct}%)" +
              (f"; need new modules: {', '.join(r['needs_new_module'])}" if r["needs_new_module"] else "") + (f"; unmapped: {', '.join(r['unmapped'])}" if r["unmapped"] else ""))


if __name__ == "__main__":
    main()
