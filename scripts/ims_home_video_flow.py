#!/usr/bin/env python3
"""IMS /home: put the video hero on the clean home page and give the Managed Services loop a real flow.

Idempotent. Run AFTER scripts/ims_home.py has pushed the home template (that builder regenerates the plain hero and
the plain loop, and this patch re-applies the video hero and the animated flow on top).
Portal 51853976 only.
"""
import importlib.util, json, os, re, subprocess, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)
tok = os.environ["IMS_HUBSPOT_TOKEN"]
T = "IMS Technology Services - Showcase"
ROOT = os.path.join(HERE, "..", "themes", "source", "Quantum Showcase")
rs.verify_portal(tok, "51853976")

STEPS = [
    ("Monitor", "Rooms are watched around the clock, 24/7/365."),
    ("Detect", "Problems are found proactively, not when someone reports them."),
    ("Resolve", "IMS fixes them, with one accountable owner."),
    ("Report", "4Sight turns AV into usage data, health analytics and trend reports."),
    ("Recommend", "What the data shows becomes advice leadership can act on."),
    ("Refresh", "Equipment is renewed on a plan, so rooms stay current."),
]

def get(p):
    r = rs._req("GET", "/cms/v3/source-code/published/content/" + urllib.parse.quote(f"{T}/{p}"), tok)
    return r if isinstance(r, str) else r.decode()

def put(p, body, envs=("published",)):
    for e in envs:
        rs.put_file(f"{T}/{p}", tok, body, env=e)

# 1) module: description per step + the flow markup
mdir = os.path.join(ROOT, "modules", "quantum-home-managed.module")
fields = json.load(open(os.path.join(mdir, "fields.json")))
for f in fields:
    if f["name"] == "ms_loop" and not any(c["name"] == "ms_step_text" for c in f["children"]):
        f["children"].append({"id": "ms_step_text", "name": "ms_step_text", "label": "One line under the step", "type": "text",
                              "default": "", "required": False, "locked": False})
json.dump(fields, open(os.path.join(mdir, "fields.json"), "w"), indent=2)
html = open(os.path.join(mdir, "module.html")).read()
old = '<ol>{% for s in module.ms_loop %}<li><i>0{{ loop.index }}</i><span>{{ s.ms_step }}</span></li>{% endfor %}</ol>'
new = ('<div class="hm-flow" role="list" style="--n:{{ module.ms_loop|length }}">{% for s in module.ms_loop %}'
       '<div class="hm-flow-node" role="listitem" style="--i:{{ loop.index0 }}"><span class="hm-flow-dot"><b>0{{ loop.index }}</b></span>'
       '<strong>{{ s.ms_step }}</strong>{% if s.ms_step_text %}<em>{{ s.ms_step_text }}</em>{% endif %}</div>{% endfor %}'
       '<span class="hm-flow-pulse" aria-hidden="true"></span></div>')
if old in html:
    html = html.replace(old, new, 1)
    open(os.path.join(mdir, "module.html"), "w").write(html)
for fn in ("fields.json", "module.html"):
    put(f"modules/quantum-home-managed.module/{fn}", open(os.path.join(mdir, fn)).read())

# 2) stylesheet
css_path = os.path.join(ROOT, "css", "quantum-home.css")
css = open(css_path).read()
if "hm-flow" not in css:
    css += """
/* ---- Managed Services flow: numbered nodes on a track, a pulse that travels the six stages, a return line that closes the loop */
.hm-ms-loop .hm-flow{grid-column:5/span 8;position:relative;display:grid;grid-template-columns:repeat(var(--n,6),minmax(0,1fr));padding-bottom:46px}
.hm-flow::before{content:"";position:absolute;left:calc(50% / var(--n,6));right:calc(50% / var(--n,6));top:17px;height:2px;background:rgba(170,206,255,.28)}
.hm-flow::after{content:"";position:absolute;left:calc(50% / var(--n,6));right:calc(50% / var(--n,6));bottom:8px;height:18px;border:2px solid rgba(170,206,255,.28);border-top:0}
.hm-flow-node{position:relative;text-align:center;padding:0 8px}
.hm-flow-dot{position:relative;z-index:1;display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;background:var(--hm-navy);border:2px solid var(--hm-sky);color:var(--hm-sky);font:700 12px/1 var(--hm-text);letter-spacing:.06em;animation:hm-node 9s linear infinite;animation-delay:calc(var(--i,0) * 1.5s)}
.hm .hm-flow-node strong{display:block;margin:16px 0 6px;font-family:var(--hm-display);font-weight:500;font-size:19px;line-height:1.1;text-transform:uppercase;color:#fff}
.hm-flow-node em{display:block;font-style:normal;font-size:13px;line-height:1.5;color:rgba(255,255,255,.74)}
.hm-flow-pulse{position:absolute;z-index:2;top:11px;left:calc(50% / var(--n,6));width:14px;height:14px;margin-left:-7px;border-radius:50%;background:var(--hm-sky);box-shadow:0 0 0 7px rgba(170,206,255,.18);animation:hm-pulse 9s linear infinite}
@keyframes hm-pulse{0%{left:calc(50% / var(--n,6));opacity:1}83.3%{left:calc(100% - 50% / var(--n,6));opacity:1}92%{left:calc(100% - 50% / var(--n,6));opacity:0}100%{left:calc(50% / var(--n,6));opacity:0}}
@keyframes hm-node{0%,12%{background:var(--hm-sky);color:var(--hm-navy);box-shadow:0 0 0 7px rgba(170,206,255,.18)}16.6%,100%{background:var(--hm-navy);color:var(--hm-sky);box-shadow:none}}
@media(max-width:900px){
  .hm-ms-loop .hm-flow{grid-column:auto;grid-template-columns:1fr;gap:26px;padding-bottom:0;margin-top:32px}
  .hm-flow::before{left:17px;right:auto;top:18px;bottom:18px;width:2px;height:auto}
  .hm-flow::after,.hm-flow-pulse{display:none}
  .hm-flow-node{text-align:left;padding:0 0 0 58px;min-height:38px}
  .hm-flow-dot{position:absolute;left:0;top:0}
  .hm .hm-flow-node strong{margin:0 0 4px}
}
@media(prefers-reduced-motion:reduce){.hm-flow-dot{animation:none}.hm-flow-pulse{display:none}}
"""
    open(css_path, "w").write(css)
for env in ("draft", "published"):
    rs.put_file(f"{T}/css/quantum-home.css", tok, css, env=env)

# 3) template: swap the hero for the cinematic video hero, and give the loop its descriptions
tpl = get("templates/ims/index.html")
cine = get("templates/ims/home-cinematic.html")
m = re.search(r"\{% dnd_section %\}\s*\{% dnd_module path=\"\.\./\.\./modules/quantum-cine-hero\".*?\{% end_dnd_section %\}", cine, re.S)
if not m:
    raise SystemExit("cinematic hero block not found")
hero = m.group(0).replace('ch_p_link="#contact"', 'ch_p_link="/contact"')
if "quantum-cine-hero" not in tpl:
    tpl, n = re.subn(r"\{% dnd_section %\}\s*\{% dnd_module path=\"\.\./\.\./modules/quantum-home-hero\".*?\{% end_dnd_section %\}", lambda _m: hero, tpl, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("home hero block not found")
loop_param = "ms_loop=" + json.dumps([{"ms_step": a, "ms_step_text": b} for a, b in STEPS], ensure_ascii=False)
tpl = re.sub(r"ms_loop=\[\{.*?\}\](?=,\n)", lambda _m: loop_param, tpl, count=1, flags=re.S)
put("templates/ims/index.html", tpl)
print("home template patched: video hero =", "quantum-cine-hero" in tpl, "| loop steps with text =", tpl.count("ms_step_text"))

r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", "-H", "Authorization: Bearer " + tok,
                    "https://api.hubapi.com/cms/v3/pages/site-pages/229032948542/draft/push-live"], capture_output=True, text=True)
print("republished /home:", r.stdout)
