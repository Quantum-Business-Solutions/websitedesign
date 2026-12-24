#!/usr/bin/env python3
"""Regression: rebuild the clients we already shipped and compare the generator-dependent gate checks to a baseline.

    python3 scripts/regress.py                 rebuild every fixture, report what got worse
    python3 scripts/regress.py kelly-office-solutions deskalerts-round2
    python3 scripts/regress.py --update        accept the current results as the new baseline
    python3 scripts/regress.py --gate-only     rerun the gate on the folders already built, no rebuild

Run it after any change to scripts/preview*.py. A check that was PASS and is now FAIL stops the change. Only checks the
generator controls are compared (layout, type, overlap, overflow, emphasis, distinctness, blueprint, signature,
contrast); a missing logo file or an unsourced claim belongs to the client's content, not the generator.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = ["deskalerts-round2", "kelly-office-solutions", "ims-technology-services", "nexus-network-technologies",
            "image-2000", "ramtech-building-systems"]
BASE = os.path.join(ROOT, "qa", "regression-baseline.json")
GENERATOR = re.compile(r"^(balance|overlap|overflow|emphasis|font|distinct|home-richness|blueprint|signature|stat-colour|contrast|axe|hero)")
LINE = re.compile(r"^\s+(PASS|WARN|FAIL)\s+(\S+)\s*(.*)$")


def run(slug: str) -> dict:
    r = subprocess.run([sys.executable, "scripts/build.py", slug, "--no-content"], cwd=ROOT, capture_output=True, text=True) if "--gate-only" not in sys.argv else subprocess.CompletedProcess([], 0)
    if r.returncode:
        print("   build failed:\n" + "\n".join(((r.stderr or "") + (r.stdout or "")).strip().splitlines()[-8:]), flush=True)
        return {"_build": "FAIL"}
    g = subprocess.run([sys.executable, "scripts/directions_qa.py", slug], cwd=ROOT, capture_output=True, text=True)
    res = {}
    for ln in (g.stdout or "").splitlines():
        m = LINE.match(ln)
        if m and GENERATOR.match(m.group(2)):
            res[m.group(2)] = m.group(1)
    return res


def main():
    a = sys.argv[1:]
    update = "--update" in a
    slugs = [x for x in a if not x.startswith("--")] or [s for s in FIXTURES if os.path.exists(os.path.join(ROOT, "brands", f"{s}.content.json"))]
    base = json.load(open(BASE)) if os.path.exists(BASE) else {}
    now, worse = {}, []
    for s in slugs:
        print(f"== {s}", flush=True)
        now[s] = run(s)
        was = base.get(s, {})
        for k, v in now[s].items():
            if v == "FAIL" and was.get(k) != "FAIL":
                worse.append(f"{s}: {k} is now FAIL (was {was.get(k, 'not run')})")
            elif v == "WARN" and was.get(k) == "PASS":
                worse.append(f"{s}: {k} is now WARN (was PASS)")
        print("   " + ", ".join(f"{k}={v}" for k, v in now[s].items() if v != "PASS") or "   all generator checks pass")
    if update:
        os.makedirs(os.path.dirname(BASE), exist_ok=True)
        base.update(now)
        json.dump(base, open(BASE, "w"), indent=1, sort_keys=True)
        print(f"\nbaseline written for {len(now)} builds")
        return 0
    if worse:
        print("\nREGRESSIONS:\n  " + "\n  ".join(worse))
        return 1
    print("\nno regressions against the baseline" if base else "\nno baseline yet; run with --update")
    return 0


if __name__ == "__main__":
    sys.exit(main())
