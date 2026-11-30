#!/usr/bin/env python3
"""IMS graphics pass: custom vector graphics, charts and hero plates on five pages.

Pushes the quantum-gfx-* modules with css/quantum-gfx.css and js/quantum-gfx.js, writes a hand-composed template for
/services/systems-integration, /services/event-staging, /why-ims, /about and /locations in the client theme, and
republishes those five pages. Every graphic is a drag-and-drop module with editable fields, and every figure on a
chart comes from the content JSON. Portal 51853976 only. Nothing else is touched.

  python3 scripts/ims_gfx.py            push everything and republish the five pages
  python3 scripts/ims_gfx.py css        push only the stylesheet and script
  python3 scripts/ims_gfx.py about ...  push modules, then only the named pages (slug with / as -)
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)

PORTAL, THEME = "51853976", "IMS Technology Services - Showcase"
SCR = "/tmp/claude-0/-home-user/f660d863-dae3-5b14-91db-e613c44bbfde/scratchpad"
SRC = os.path.join(os.path.dirname(HERE), "themes", "source", "Quantum Showcase")
tok = os.environ["IMS_HUBSPOT_TOKEN"]
rs.verify_portal(tok, PORTAL)

content = json.load(open(f"{SCR}/ims-technology-services.content.json"))
assets = json.load(open(f"{SCR}/asset_urls.json"))
FORM = open(f"{SCR}/form_id.txt").read().strip()
PAGES = {p["file"]: p for p in content["pages"]}

def secs(file):
    out = {}
    for s in PAGES[file]["sections"]:
        out.setdefault(s["type"], s)
    return out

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

def split_heading(h):
    """'Rooms that look <em>the way</em>.' -> ('Rooms that look', 'the way.')"""
    m = re.match(r"(.*?)<em>(.*?)</em>(.*)$", h)
    return (m.group(1).strip(), (m.group(2) + m.group(3)).strip()) if m else (h, "")

def hero(prefix, h, photo, alt, caption, facts, **extra):
    a, b = split_heading(h["heading"])
    p = {f"{prefix}_eyebrow": h.get("eyebrow", ""), f"{prefix}_heading": a, f"{prefix}_accent": b, f"{prefix}_sub": h.get("subhead", ""),
         f"{prefix}_p_label": h["primary"]["label"], f"{prefix}_p_link": route(h["primary"]["href"]),
         f"{prefix}_s_label": h["secondary"]["label"], f"{prefix}_s_link": route(h["secondary"]["href"]),
         f"{prefix}_photo": img(photo, alt), f"{prefix}_caption": caption,
         f"{prefix}_facts": [{f"{prefix}_fact_title": t, f"{prefix}_fact_text": x} for t, x in facts]}
    p.update(extra)
    return M("gfx-hero-split" if prefix == "hs" else "gfx-hero-bleed", **p)

UNIT_LINK = {"Systems Integration": "/services/systems-integration", "Managed Services": "/services/managed-services", "Event Staging": "/services/event-staging"}

def flow(f, units, theme="paper", active=0, tag="", hand="", desc="", intro=None):
    """units: the business unit for each stage, in order. Stages that share a unit are bracketed together."""
    steps = [{"fx_label": s["label"], "fx_unit": u, "fx_unit_link": UNIT_LINK.get(u, ""), "fx_title": s["title"], "fx_text": s["body"],
              "fx_receive_1": s["receive"][0], "fx_receive_2": s["receive"][1] if len(s["receive"]) > 1 else ""} for s, u in zip(f["steps"], units)]
    return M("gfx-flow", fx_eyebrow=f.get("eyebrow", ""), fx_heading=f["heading"],
             fx_intro=re.sub(r"^Click a stage\.\s*", "", f.get("intro", "")) if intro is None else intro,
             fx_receive_label=f.get("receive_label", "What you receive"), fx_hand_label=hand, fx_active=active, fx_active_tag=tag, fx_desc=desc,
             fx_steps=steps, fx_theme=theme)

ONE = secs("index.html")["flow"]          # Design -> Build -> Run -> Stage, the one-company flow
ONE_UNITS = [s["when"] for s in ONE["steps"]]
ONE_DESC = "A signal path of four stages. Design and Build are Systems Integration, Run is Managed Services and Stage is Event Staging. Each stage hands over to the same company."

AWARD_LINK = {"U.S. Squash": "/work/us-squash", "Whitney Athletic Center": "/work/whitney-athletic-center", "West Chester University": "/work/west-chester-learning-stair",
              "Five Below": "/work/five-below-medallion-hall", "Longwood Reimagined": "/work/longwood-reimagined"}

def awards(a, timeline, theme="paper"):
    """Every mark is parsed out of the awards list in the content JSON; nothing is typed in here."""
    ci, scn, ioty = [], [], []
    for _logo, title, by in a["items"]:
        m = re.match(r"Commercial Integrator, (\d{4})(?:: (.*))?$", by)
        if m:
            proj = m.group(2) or ""
            ci.append({"aw_year": int(m.group(1)), "aw_what": title, "aw_for": proj, "aw_link": AWARD_LINK.get(proj, "")})
        elif title.startswith("SCN Top 50"):
            scn = [{"aw_year": int(y), "aw_what": "SCN Top 50", "aw_for": "", "aw_link": ""} for y in re.findall(r"\d{4}", by)]
            scn_title = title.replace("SCN ", "")
        elif title.startswith("Integrator of the Year"):
            y = int(re.search(r"\d{4}", title).group(0))
            ioty = [{"aw_year": y, "aw_what": "Integrator of the Year", "aw_for": "", "aw_link": ""}]
            ioty_by = by
    ci.sort(key=lambda x: x["aw_year"])
    inc = next(i for i in timeline["items"] if "Inc. 5000" in i[1])      # "...: 2012 to 2017, 2019 and 2024."
    years = []
    for lo, hi, single in re.findall(r"(\d{4}) to (\d{4})|(\d{4})", inc[2]):
        years += list(range(int(lo), int(hi) + 1)) if lo else [int(single)]
    years = sorted(set(years))
    rows = [{"aw_series": "Integrator of the Year", "aw_by": ioty_by, "aw_major": True, "aw_marks": ioty},
            {"aw_series": scn_title, "aw_by": "SCN", "aw_major": False, "aw_marks": scn},
            {"aw_series": "Integration Awards", "aw_by": "Commercial Integrator", "aw_major": False, "aw_marks": ci}]
    allyears = [m["aw_year"] for r in rows for m in r["aw_marks"]]
    desc = ("Awards by year. " + "; ".join(f'{r["aw_series"]} ({r["aw_by"]}): ' + ", ".join(str(m["aw_year"]) for m in r["aw_marks"]) for r in rows) + ".")
    return M("gfx-awards", aw_eyebrow=a.get("eyebrow", ""), aw_heading=a["heading"], aw_intro=a.get("intro", ""),
             aw_from=min(allyears), aw_to=max(allyears), aw_axis_label="Year awarded", aw_desc=desc,
             aw_strip_title="Inc. 5000", aw_strip_text=inc[2], aw_strip_from=years[0], aw_strip_to=years[-1],
             aw_strip_years=", ".join(str(y) for y in years), aw_theme=theme,
             aw_rows=rows)      # the nested group goes last: HubSpot drops every parameter that follows one

OFFICE_TAG = {i[4]: i[0] for i in secs("locations.html")["resources"]["items"]}       # href -> Headquarters / Event Staging / Southeast ...
SIDE = {"Garnet Valley": "top", "Linwood": "bottom", "Orlando": "left", "Plano": "right", "Westlake Village": "right"}

def offices(m, theme="paper", level="h2", eyebrow="", heading=None, accent="", intro=None, s_label="", s_link=""):
    items = [{"mp_name": o["name"], "mp_tag": OFFICE_TAG.get(o["href"], ""), "mp_addr": o["sub"], "mp_link": route(o["href"]),
              "mp_lon": o["lon"], "mp_lat": o["lat"], "mp_hq": bool(o.get("hq")), "mp_side": SIDE.get(o["name"], "right"),
              "mp_detail": o["name"] in ("Garnet Valley", "Linwood")} for o in m["items"]]
    return M("gfx-map", mp_eyebrow=eyebrow, mp_heading=heading or m["heading"], mp_accent=accent, mp_level=level,
             mp_intro=m["intro"] if intro is None else intro, mp_phone_label="One number reaches IMS", mp_phone="610-361-1870", mp_phone_link="tel:+16103611870",
             mp_s_label=s_label, mp_s_link=s_link, mp_desc=m["alt"] + ": " + ", ".join(o["name"] for o in m["items"]) + ".",
             mp_go="Office page", mp_detail_key="A", mp_detail_title="Philadelphia area", mp_rail=True, mp_items=items, mp_theme=theme)

# ---- existing modules, used as they are
def cards(c, alt=False):
    return section(M("card-grid", eyebrow=c.get("eyebrow", ""), heading=c["heading"], intro=c.get("intro", ""),
                     items=[{"cg_title": i[0], "cg_text": i[1]} for i in c["items"]]), alt)

def detail(d, key, alt_text, alt=False):
    return section(M("detail-split", eyebrow=d.get("eyebrow", ""), heading=d["heading"], detail_text=d.get("body", ""),
                     image=img(key, alt_text), bullets=[{"bp_text": x} for x in d["bullets"]], flip=bool(d.get("flip"))), alt)

def work(w, alt=False):
    return section(M("work-grid", eyebrow=w.get("eyebrow", ""), heading=w["heading"], intro=w.get("intro", ""),
                     items=[{"w_title": i["title"], "w_chip": i.get("chip", ""),
                             "w_image": {"src": assets.get(i["image"], ""), "alt": i.get("alt", i["title"]), "loading": "lazy"},
                             "w_link": route(i["href"]), "w_line": i.get("line", "")} for i in w["items"]]), alt)

def voices(t, alt=False):
    return section(M("testimonial-slider", items=[{"quote": i[0], "who": i[1], "role": i[2] if len(i) > 2 else ""} for i in t["items"]]), alt)

def faq(f, alt=False):
    return section(M("faq", heading=f'<h2>{f["heading"]}</h2>', items=[{"q": i[0], "a": i[1]} for i in f["items"]]), alt)

def lead(lf, alt=False):
    return section(M("contact", heading=f'<h2>{lf["heading"]}</h2>', body_text=f'<p>{lf["body"]}</p>', meeting_url="", email="",
                     form={"form_id": FORM, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."}), alt)

# ---------------------------------------------------------------- pages
def page_systems_integration():
    s = secs("services/systems-integration.html"); f = s["flow"]
    return [
        section(hero("hs", s["hero"], "ind-professional-financial.jpg", "A boardroom with a wall display and table microphones, integrated by IMS",
                     "Conference rooms and boardrooms, integrated by IMS.",
                     [("One contract", "Design and implementation under one contract, with a single point of accountability."),
                      ("Any platform", "Teams, Zoom, Webex or all three."),
                      ("Certified field team", "Technicians certified in Crestron, Extron, Biamp, Polycom, Cisco, Haivision, Planar and more."),
                      ("24/7/365", "IMS Managed Services monitors and supports what we build.")], hs_fit="cover", hs_theme="ground")),
        cards(s["cards"]),
        section(flow(f, ["Systems Integration"] * 4 + ["Managed Services"], theme="ground", hand="Handover, same company",
                     desc="A signal path of five stages: Design, Engineer, Install and Train are Systems Integration, then Run is Managed Services, the same company.")),
        detail(s["detail"], "room-us-squash.jpg", "A meeting room at the U.S. Squash national center, integrated by IMS"),
        work(s["work"], True), voices(s["testimonials"]), faq(s["faq"], True), lead(s["leadform"]),
    ]

def page_event_staging():
    s = secs("services/event-staging.html"); f = s["flow"]
    return [
        section(hero("hb", s["hero"], "hero-general-session.jpg", "A corporate general session staged by IMS, with IMS on the LED walls",
                     "Corporate general session, staged by IMS.",
                     [("One production manager", "A dedicated production manager and account representative for every customer."),
                      ("Live, virtual and hybrid", "From a training seminar to a national congress."),
                      ("One team", "Audio, video, lighting and scenic design in one team."),
                      ("Certified technicians", "Certified technicians install, rehearse and run the show.")], hb_theme="dark")),
        cards(s["cards"]),
        section(flow(f, ["Event Staging"] * 4, theme="ground",
                     desc="A signal path of four stages run by Event Staging: Plan, Design, Show and After.")),
        detail(s["detail"], "event-awards-gala.jpg", "An awards gala in a historic hall, staged by IMS"),
        section(flow(ONE, ONE_UNITS, theme="dark", active=4, tag="This page", hand="Handover, same company", desc=ONE_DESC)),
        work(s["work"], True), voices(s["testimonials"]), faq(s["faq"], True), lead(s["leadform"]),
    ]

def page_why_ims():
    s = secs("why-ims.html"); seal = s["seal"]; ba = s["beforeafter"]; b, a = ba["before"], ba["after"]
    aw = dict(s["awards"], heading=s["awards"]["intro"].rstrip("."), intro="")     # the hero already carries the awards heading, word for word
    return [
        section(hero("hb", s["hero"], "team-integrator-of-year.jpg", s["hero"]["image_alt"], s["hero"]["image_alt"] + ".",
                     [("2025", "Integrator of the Year, named by NSCA, Commercial Integrator and Security Sales & Integration."),
                      ("Top 50", "SCN Top 50 Systems Integrators in 2023, 2024 and 2025."),
                      ("ISO/IEC 27001:2022", "Information security management that meets the international standard."),
                      ("AVIXA APEx", "AVIXA AV Provider of Excellence, and InfoComm Diamond level certification.")], hb_theme="dark")),
        section(awards(aw, secs("about.html")["timeline"], theme="paper")),
        section(M("card-grid", eyebrow=seal.get("eyebrow", ""), heading=seal["heading"], intro=seal.get("intro", ""),
                  items=[{"cg_num": i[0], "cg_title": i[1], "cg_text": i[2]} for i in seal["items"]]), True),
        section(M("vs-compare", eyebrow=ba.get("eyebrow", ""), heading=ba["heading"],
                  l_eyebrow="" if b.get("eyebrow", "") == b["title"] else b.get("eyebrow", ""), l_title=b["title"], l_body=b["body"], l_items=[{"l_point": x} for x in b["items"]],
                  r_eyebrow="" if a.get("eyebrow", "") == a["title"] else a.get("eyebrow", ""), r_title=a["title"], r_body=a["body"], r_items=[{"r_point": x} for x in a["items"]])),
        section(flow(ONE, ONE_UNITS, theme="dark", hand="Handover, same company", desc=ONE_DESC)),
        work(s["work"]), voices(s["testimonials"], True), faq(s["faq"]), lead(s["leadform"], True),
    ]

def page_about():
    s = secs("about.html"); st = s["stats"]["items"]; tl = s["timeline"]; ld = s["leadership"]; cta = s["cta"]
    inc = next(i for i in tl["items"] if "Inc. 5000" in i[1]); founded = tl["items"][0]
    note = {"1994": "By Jill and John Renninger, in the Philadelphia area.", "8x": inc[2],
            "5": "Garnet Valley, Linwood, Orlando, Plano and Westlake Village.", "2025": "Named by NSCA, Commercial Integrator and Security Sales & Integration."}
    nums = []
    for v, label in st:
        m = re.match(r"(\d+)(.*)$", v)
        nums.append({"nm_key": "", "nm_value": m.group(1), "nm_suffix": "×" if m.group(2) == "x" else m.group(2), "nm_label": label, "nm_note": note.get(v, "")})
    return [
        section(hero("hs", s["hero"], "team-kickoff-2024.jpg", s["hero"]["image_alt"], s["hero"]["image_alt"] + ".", [], hs_fit="natural", hs_theme="ground")),
        section(M("gfx-numbers", nm_eyebrow="", nm_heading="", nm_intro="", nm_items=nums, nm_theme="ground")),
        section(M("timeline", eyebrow=tl.get("eyebrow", ""), heading=f'<h2>{tl["heading"]}</h2>',
                  steps=[{"num": i[0], "title": i[1], "step_body": i[2]} for i in tl["items"]])),
        section(awards(s["awards"], tl, theme="ground")),
        section(M("card-grid", eyebrow="", heading=ld["heading"], intro=ld.get("intro", ""), items=[{"cg_title": i[0], "cg_text": i[1]} for i in ld["people"]])),
        section(offices(s["map"], theme="dark", eyebrow="Where we are")),
        voices(s["testimonials"]), lead(s["leadform"], True), faq(s["faq"]),
        section(M("cta-band", heading=f'<h2>{cta["heading"]}</h2>', subhead=f'<p>{cta["subhead"]}</p>', cta_label=cta["primary"]["label"],
                  url={"type": "EXTERNAL", "href": route(cta["primary"]["href"])})),
    ]

def page_locations():
    s = secs("locations.html"); h = s["hero"]; a, b = split_heading(h["heading"])
    return [
        section(offices(s["map"], theme="dark", level="h1", eyebrow=h["eyebrow"], heading=a, accent=b, intro=h["subhead"],
                        s_label=h["secondary"]["label"], s_link=route(h["secondary"]["href"]))),
        faq(s["faq"]), lead(s["leadform"], True),
    ]

BUILD = {"services-systems-integration": ("services/systems-integration", page_systems_integration),
         "services-event-staging": ("services/event-staging", page_event_staging),
         "why-ims": ("why-ims", page_why_ims), "about": ("about", page_about), "locations": ("locations", page_locations)}

def api(method, p, body=None):
    cmd = ["curl", "-sS", "-X", method, "-H", "Authorization: Bearer " + tok, "-H", "Content-Type: application/json", "https://api.hubapi.com" + p]
    if body is not None:
        cmd += ["-d", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return json.loads(r.stdout) if r.stdout.strip() else {}

def push_assets():
    for rel in ("css/quantum-gfx.css", "js/quantum-gfx.js"):
        text = open(os.path.join(SRC, rel)).read()
        for env in ("published", "draft"):
            rs.put_file(f"{THEME}/{rel}", tok, text, env=env)
        print("pushed", rel, len(text))

def push_modules():
    for k in ("hero-split", "hero-bleed", "numbers", "flow", "awards", "map"):
        d = os.path.join(SRC, "modules", f"quantum-gfx-{k}.module")
        for fn in ("meta.json", "fields.json", "module.html"):
            rs.put_file(f"{THEME}/modules/quantum-gfx-{k}.module/{fn}", tok, open(os.path.join(d, fn)).read(), env="published")
        print("module pushed:", k)

def main(argv):
    push_assets()
    if argv == ["css"]:
        return
    push_modules()
    for name in (argv or list(BUILD)):
        slug, fn = BUILD[name]
        html = ("<!--\n  templateType: page\n  label: IMS " + name + "\n  isAvailableForNewContent: false\n-->\n"
                '{% extends "../layouts/base.html" %}\n{% block body %}\n<main id="main">\n  {% dnd_area "dnd_area" label="Main content" %}\n'
                + "\n".join(fn()) + "\n  {% end_dnd_area %}\n</main>\n{% endblock %}\n")
        rs.put_file(f"{THEME}/templates/ims/{name}.html", tok, html, env="published")
        pid = next(p["id"] for p in api("GET", f"/cms/v3/pages/site-pages?limit=100&slug={slug}")["results"] if p["slug"] == slug)
        api("POST", f"/cms/v3/pages/site-pages/{pid}/draft/push-live")
        print("template written and page republished:", name, len(html), "chars, page", pid)

if __name__ == "__main__":
    main(sys.argv[1:])
