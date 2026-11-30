#!/usr/bin/env python3
"""IMS Managed Services page: a hand-composed template (not the generic generator output).

Pushes the three modules this page needs, writes templates/ims/services-managed-services.html in the client theme, and
republishes the page. Every section stays a drag-and-drop module with editable fields. Portal 51853976 only.
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)

PORTAL, THEME = "51853976", "IMS Technology Services - Showcase"
SCR = "/tmp/claude-0/-home-user/f660d863-dae3-5b14-91db-e613c44bbfde/scratchpad"
tok = os.environ["IMS_HUBSPOT_TOKEN"]
rs.verify_portal(tok, PORTAL)

content = json.load(open(f"{SCR}/ims-technology-services.content.json"))
assets = json.load(open(f"{SCR}/asset_urls.json"))
FORM = open(f"{SCR}/form_id.txt").read().strip()
page = next(p for p in content["pages"] if p["file"] == "services/managed-services.html")
sec = {}
for s in page["sections"]:
    sec.setdefault(s["type"], s)

def route(h):
    if not h or h.startswith(("#", "http", "tel:", "mailto:")):
        return h or ""
    h = re.sub(r"(^|/)index\.html$", r"\1", h).replace(".html", "")
    return "/" + h.lstrip("/")

def hl(v):
    return json.dumps(v, ensure_ascii=False).replace("{%", "{ %").replace("{{", "{ {")

def img(key, alt=""):
    return {"src": assets["assets/" + key], "alt": alt, "loading": "lazy"}

def M(path, **p):
    return ('{% dnd_module path="../../modules/quantum-' + path + '", width=12,\n      '
            + ",\n      ".join(f"{k}={hl(v)}" for k, v in p.items()) + " %}{% end_dnd_module %}")

def section(call, alt=False):
    return "    {% dnd_section" + (' background="alt"' if alt else "") + " %}\n      " + call + "\n    {% end_dnd_section %}"

hero = sec["hero"]
parts = [
    section(M("split-hero", eyebrow="Managed Services", heading="We do not install AV and leave. <em>We run it.</em>",
              subhead=hero["subhead"], p_label="Talk to IMS", p_link="/contact", s_label="All services", s_link="/services",
              photo=img("room-conference.jpg", "A conference room with its display on and the touch panel ready, monitored by IMS"),
              facts=[{"sf_title": "24/7/365", "sf_text": "Monitoring, with tiers matched to what is mission-critical"},
                     {"sf_title": "4Sight", "sf_text": "Usage data, health analytics and trend reports leaders can act on"},
                     {"sf_title": "One owner", "sf_text": "One accountable IMS team, from install to refresh"}])),
    section(M("ms-loop", eyebrow="How it works", heading="Monitor. Detect. Resolve. Report. Recommend. Refresh.",
              intro="IMS runs the room after it is installed, so it is ready before anyone walks in.",
              steps=[{"lp_title": "Monitor", "lp_text": "Rooms are watched around the clock, 24/7/365."},
                     {"lp_title": "Detect", "lp_text": "Problems are found proactively, not when someone reports them."},
                     {"lp_title": "Resolve", "lp_text": "IMS fixes them, with one accountable owner."},
                     {"lp_title": "Report", "lp_text": "4Sight turns AV into usage data, health analytics and trend reports."},
                     {"lp_title": "Recommend", "lp_text": "What the data shows becomes advice leadership can act on."},
                     {"lp_title": "Refresh", "lp_text": "Equipment is renewed on a plan, so rooms stay current."}])),
    section(M("ms-offer", eyebrow="What you get", heading=sec["cards"]["heading"], intro="",
              items=[{"of_title": i[0], "of_text": i[1]} for i in sec["cards"]["items"]])),
]
b, a = sec["beforeafter"]["before"], sec["beforeafter"]["after"]
parts.append(section(M("vs-compare", eyebrow=sec["beforeafter"].get("eyebrow", ""), heading=sec["beforeafter"]["heading"],
                       l_eyebrow="" if b.get("eyebrow","")==b["title"] else b.get("eyebrow", ""), l_title=b["title"], l_body=b["body"], l_items=[{"l_point": x} for x in b["items"]],
                       r_eyebrow="" if a.get("eyebrow","")==a["title"] else a.get("eyebrow", ""), r_title=a["title"], r_body=a["body"], r_items=[{"r_point": x} for x in a["items"]])))
d = sec["detail"]
parts.append(section(M("detail-split", eyebrow=d.get("eyebrow", ""), heading=d["heading"], detail_text=d.get("body", ""),
                       image=img("svc-ms-lobby.jpg", "A lobby with IMS-managed digital signage"), bullets=[{"bp_text": x} for x in d["bullets"]], flip=True), True))
parts.append(section(M("detail-split", eyebrow="One IMS", heading="The team that built the room runs it.",
                       detail_text="One company designs, installs, monitors and stages, so nothing is lost in a handoff.",
                       image=img("svc-systems-integration.jpg", "An IMS systems integration project"),
                       bullets=[{"bp_text": "Designed and installed by IMS Systems Integration"}, {"bp_text": "Monitored and supported by IMS Managed Services"},
                                {"bp_text": "Used for events staged by IMS Event Staging"}, {"bp_text": "One account team, one contract, one number to call"}], flip=False)))
w = sec["work"]
parts.append(section(M("work-grid", eyebrow=w.get("eyebrow", ""), heading=w["heading"], intro=w.get("intro", ""),
                       items=[{"w_title": i["title"], "w_chip": i.get("chip", ""),
                               "w_image": {"src": assets.get(i["image"], ""), "alt": i["title"], "loading": "lazy"},
                               "w_link": route(i["href"]), "w_line": i.get("line", "")} for i in w["items"]]), True))
t = sec["testimonials"]
parts.append(section(M("testimonial-slider", items=[{"quote": i[0], "who": i[1], "role": i[2] if len(i) > 2 else ""} for i in t["items"]])))
f = sec["faq"]
parts.append(section(M("faq", heading=f'<h2>{f["heading"]}</h2>', items=[{"q": i[0], "a": i[1]} for i in f["items"]]), True))
lf = sec["leadform"]
parts.append(section(M("contact", heading=f'<h2>{lf["heading"]}</h2>', body_text=f'<p>{lf["body"]}</p>', meeting_url="", email="",
                       form={"form_id": FORM, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."}), False))

html = ("<!--\n  templateType: page\n  label: IMS services-managed-services\n  isAvailableForNewContent: false\n-->\n"
        '{% extends "../layouts/base.html" %}\n{% block body %}\n<main id="main">\n  {% dnd_area "dnd_area" label="Main content" %}\n'
        + "\n".join(parts) + "\n  {% end_dnd_area %}\n</main>\n{% endblock %}\n")

R = "/home/user/websitedesign/themes/source/Quantum Showcase/modules"
for k in ("split-hero", "ms-loop", "ms-offer"):
    for fn in ("meta.json", "fields.json", "module.html", "module.css"):
        rs.put_file(f"{THEME}/modules/quantum-{k}.module/{fn}", tok, open(f"{R}/quantum-{k}.module/{fn}").read(), env="published")
    print("module pushed:", k)

path = f"{THEME}/templates/ims/services-managed-services.html"
rs.put_file(path, tok, html, env="published")
print("template written:", len(html), "chars")

def api(method, p, body=None):
    cmd = ["curl", "-sS", "-X", method, "-H", "Authorization: Bearer " + tok, "-H", "Content-Type: application/json", "https://api.hubapi.com" + p]
    if body is not None:
        cmd += ["-d", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return json.loads(r.stdout) if r.stdout.strip() else {}

pid = next(p["id"] for p in api("GET", "/cms/v3/pages/site-pages?limit=100&slug=services/managed-services")["results"] if p["slug"] == "services/managed-services")
api("POST", f"/cms/v3/pages/site-pages/{pid}/draft/push-live")
print("republished page", pid)
