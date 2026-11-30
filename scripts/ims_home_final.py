#!/usr/bin/env python3
"""IMS /home, final composition: the best sections of the clean home and the cinematic home, in one page.

Order: video hero, partners, Managed Services (flagship + animated flow), the work, three business units,
three-question planner, proof (2025 over the team photo, numbers, awards), customer voice, FAQ, contact + offices.
No horizontal scrolling anywhere: the pinned sideways award reel is not used. Portal 51853976 only.
Takes the section blocks from the two live templates (so it needs both pages to exist) and writes templates/ims/index.html.
"""
import importlib.util, os, re, subprocess, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)
tok = os.environ["IMS_HUBSPOT_TOKEN"]
T = "IMS Technology Services - Showcase"
rs.verify_portal(tok, "51853976")

def get(p):
    r = rs._req("GET", "/cms/v3/source-code/published/content/" + urllib.parse.quote(f"{T}/{p}"), tok)
    return r if isinstance(r, str) else r.decode()

SEC = re.compile(r"\{% dnd_section[^%]*%\}\s*\{% dnd_module path=\"\.\./\.\./modules/(quantum-[a-z-]+)\".*?\{% end_dnd_section %\}", re.S)

def blocks(tpl):
    out = {}
    for m in SEC.finditer(tpl):
        out.setdefault(m.group(1), m.group(0))
    return out

backup = os.environ.get("HOME_BACKUP")
home_now = get("templates/ims/index.html")
cine = get("templates/ims/home-cinematic.html")
if backup:
    open(backup, "w").write(home_now)
H, C = blocks(home_now), blocks(cine)

ORDER = [
    ("cine", "quantum-cine-hero"),        # video hero
    ("home", "quantum-home-partners"),    # manufacturer names, centred
    ("home", "quantum-home-managed"),     # Managed Services flagship + animated flow
    ("home", "quantum-home-work"),        # the award projects, stacked grid
    ("home", "quantum-home-services"),    # three business units + the rest
    ("home", "quantum-home-planner"),     # working three-question router
    ("cine", "quantum-cine-proof"),       # 2025 over the team photo, numbers, awards
    ("cine", "quantum-cine-voices"),      # customer voice
    ("home", "quantum-home-faq"),         # FAQ (schema)
    ("cine", "quantum-cine-contact"),     # form + offices
]
missing = [n for src, n in ORDER if n not in (C if src == "cine" else H)]
if missing:
    sys.exit("missing section blocks: " + ", ".join(missing))
secs = [(C if src == "cine" else H)[n] for src, n in ORDER]
# the hero's primary button goes to the contact form on this page
secs[0] = secs[0].replace('ch_p_link="#contact"', 'ch_p_link="#contact"')

head = re.match(r"(.*?\{% dnd_area \"dnd_area\"[^%]*%\})", home_now, re.S).group(1)
tail = "\n  {% end_dnd_area %}\n</main>\n{% endblock %}\n"
final = head + "\n    " + "\n    ".join(secs) + tail
rs.put_file(f"{T}/templates/ims/index.html", tok, final, env="published")
print("final home template:", len(final), "chars,", len(secs), "sections")
r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", "-H", "Authorization: Bearer " + tok,
                    "https://api.hubapi.com/cms/v3/pages/site-pages/229032948542/draft/push-live"], capture_output=True, text=True)
print("republished /home:", r.stdout)
