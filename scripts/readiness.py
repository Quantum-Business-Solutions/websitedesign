#!/usr/bin/env python3
"""Is this build ready to put in front of a prospect?  python3 scripts/readiness.py <slug>

Reads what the build already produced: the gate (qa.json), the clipped-text check (qa-clip.json), the browser check
(qa-browser.json) and the art director's marks (brands/<slug>.astra.json). Writes brands/<slug>.readiness.json:
{"ready": bool, "min_score": n, "scores": {...}, "blockers": [...]}. A build can still be uploaded for internal review when it is
not ready; "ready" is the separate, stricter bar for anything that goes to a prospect. Exit code is 0 either way; the workflow
reads the file. READY_MIN is the lowest rubric mark (out of 20) any direction may have; calibrate it against human reviews.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
READY_MIN = 18


def load(path):
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def main(slug: str) -> int:
    out = os.path.join(os.path.dirname(ROOT), f"out-{slug}")
    blockers = []
    qa = load(os.path.join(out, "qa.json"))
    if qa is None:
        blockers.append("the quality gate did not produce a result")
    else:
        for r in qa.get("rows", []):
            if r.get("level") == "FAIL":
                blockers.append(f"gate FAIL {r.get('check')}: {str(r.get('message'))[:140]}")
    clip = load(os.path.join(out, "qa-clip.json"))
    if clip is None:
        blockers.append("the clipped-text check did not run")
    else:
        for f in clip.get("failing", []):
            blockers.append(f"clipped text on {f['direction']} at {f['width']}px: {', '.join(f.get('clipped', [])[:2])}")
    br = load(os.path.join(out, "qa-browser.json"))
    if br is None:
        blockers.append("the browser check did not run")
    else:
        for r in br.get("rows", []):
            for p in r.get("problems", []):
                blockers.append(f"browser {r['direction']} {r['view']}: {p}")
    ar = load(os.path.join(ROOT, "brands", f"{slug}.astra.json"))
    scores = {}
    if ar is None:
        blockers.append("the art director has not scored this build")
    else:
        for k, v in ar.items():
            if isinstance(v, dict) and v.get("score") is not None:
                scores[k] = v["score"]
                if v["score"] < READY_MIN:
                    blockers.append(f"{k} scores {v['score']}, under the {READY_MIN} needed for a prospect")
    result = {"ready": not blockers, "min_score": READY_MIN, "scores": scores, "blockers": blockers}
    with open(os.path.join(ROOT, "brands", f"{slug}.readiness.json"), "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1)
    print(("READY for a prospect" if result["ready"] else f"NOT ready: {len(blockers)} blocker(s)"))
    for b in blockers[:12]:
        print("  -", b)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
