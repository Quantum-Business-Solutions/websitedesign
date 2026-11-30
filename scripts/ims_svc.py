#!/usr/bin/env python3
"""IMS service pages: /services and the five connecting services, hand-composed.

Pushes the quantum-svc-* modules with css/quantum-svc.css and js/quantum-svc.js, writes a template for /services,
/services/avaas, /services/digital-signage-video-walls, /services/virtual-events, /services/streaming-services and
/services/production-content-creation in the client theme, and republishes those six pages. Every section is a
drag-and-drop module with editable fields. Every word and figure comes from the content JSON (the copy is tightened,
never extended). Portal 51853976 only. Nothing else is touched.

  python3 scripts/ims_svc.py                 push everything and republish the six pages
  python3 scripts/ims_svc.py css             push only the stylesheet and script
  python3 scripts/ims_svc.py services ...    push modules, then only the named pages (slug with / as -)
  python3 scripts/ims_svc.py pages ...       skip the module push, only the named pages (all six when none are named)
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
extra = json.load(open(f"{SCR}/newassets_urls.json"))
FORM = open(f"{SCR}/form_id.txt").read().strip()
PAGES = {p["file"]: p for p in content["pages"]}
PHONE, PHONE_LINK = "610-361-1870", "tel:+16103611870"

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
    src = extra[key] if key in extra else assets[key if key.startswith("assets/") else "assets/" + key]
    return {"src": src, "alt": alt, "loading": "lazy"}

def M(path, **p):
    return ('{% dnd_module path="../../modules/quantum-' + path + '", width=12,\n      '
            + ",\n      ".join(f"{k}={hl(v)}" for k, v in p.items()) + " %}{% end_dnd_module %}")

def section(call):
    return "    {% dnd_section %}\n      " + call + "\n    {% end_dnd_section %}"

def split_heading(h):
    m = re.match(r"(.*?)<em>(.*?)</em>(.*)$", h)
    return (m.group(1).strip(), (m.group(2) + m.group(3)).strip()) if m else (h, "")

# ---------------------------------------------------------------- shared sections
def hero(h, photo, alt, caption, facts, focus="50% 50%", sub=None):
    a, b = split_heading(h["heading"])
    return section(M("svc-hero", sh_eyebrow=h.get("eyebrow", ""), sh_heading=a, sh_accent=b, sh_sub=h["subhead"] if sub is None else sub,
                     sh_p_label=h["primary"]["label"], sh_p_link=route(h["primary"]["href"]), sh_s_label=h["secondary"]["label"], sh_s_link=route(h["secondary"]["href"]),
                     sh_photo=img(photo, alt), sh_focus=focus, sh_caption=caption,
                     sh_facts=[{"sh_fact_title": t, "sh_fact_text": x} for t, x in facts]))

def gets(c, photo, alt, caption, theme="ground", wide=False, intro=""):
    return section(M("svc-gets", sg_eyebrow=c.get("eyebrow", ""), sg_heading=c["heading"], sg_intro=intro, sg_photo=img(photo, alt), sg_caption=caption,
                     sg_wide=wide, sg_theme=theme, sg_items=[{"sg_title": i[0], "sg_text": i[1]} for i in c["items"]]))

def scope(d, name, theme="dark"):
    return section(M("svc-scope", sc_eyebrow=d.get("eyebrow", ""), sc_heading=d["heading"], sc_text=d["body"].split(". ", 1)[1],
                     sc_sheet_title=name, sc_sheet_tag="Included", sc_foot=d["body"].split(". ", 1)[0] + ".", sc_theme=theme,
                     sc_items=[{"sc_line": x} for x in d["bullets"]]))

def proof(w, quote=None, lead=0, take=5, cta="See the project", theme="paper"):
    items = list(w["items"][:take])
    items.insert(0, items.pop(lead))
    q = quote or ("", "", "")
    return section(M("svc-proof", sp_eyebrow=w.get("eyebrow", ""), sp_heading=w["heading"], sp_intro=w.get("intro", ""), sp_lead_cta=cta,
                     sp_quote=q[0], sp_who=q[1], sp_role=q[2] if len(q) > 2 else "", sp_theme=theme,
                     sp_items=[{"sp_title": i["title"], "sp_chip": i.get("chip", ""), "sp_image": {"src": assets[i["image"]], "alt": i.get("alt", i["title"]), "loading": "lazy"},
                                "sp_link": route(i["href"]), "sp_line": i.get("line", "")} for i in items]))

def quote_from(t, who):
    return next(i for i in t["items"] if i[1] == who)

# ---- existing modules, used as they are
def faq(f):
    return section(M("home-faq", fq_eyebrow="Questions", fq_heading=f["heading"], fq_text="", fq_link_label="All questions", fq_link="/faq",
                     fq_items=[{"fq_q": i[0], "fq_a": i[1]} for i in f["items"]]))

def lead(lf):
    return section(M("home-contact", ct_eyebrow="Talk to IMS", ct_heading=lf["heading"], ct_text=lf["body"], ct_phone=PHONE, ct_phone_link=PHONE_LINK, ct_phone_label="Or call",
                     ct_note=lf["note"], ct_form_title="", ct_form={"form_id": FORM, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."}))

# ---------------------------------------------------------------- pages
SVC_PHOTO = {"services/systems-integration.html": "svc-systems-integration.jpg", "services/managed-services.html": "room-conference.jpg",
             "services/event-staging.html": "hero-general-session.jpg", "services/avaas.html": "svc-avaas.jpg",
             "services/digital-signage-video-walls.html": "svc-digital-signage.jpg", "services/virtual-events.html": "svc-virtual-events.jpg",
             "services/streaming-services.html": "event-show-control.jpg", "services/production-content-creation.html": "photo-event-video-wall.jpg"}

def page_services():
    s = secs("services.html"); wheel = s["wheel"]; ba = s["beforeafter"]; b, a = ba["before"], ba["after"]
    one = secs("index.html")["flow"]
    units = {"Systems Integration": "/services/systems-integration", "Managed Services": "/services/managed-services", "Event Staging": "/services/event-staging"}
    steps = [{"fx_label": x["label"], "fx_unit": x["when"], "fx_unit_link": units.get(x["when"], ""), "fx_title": x["title"], "fx_text": x["body"],
              "fx_receive_1": x["receive"][0], "fx_receive_2": x["receive"][1] if len(x["receive"]) > 1 else ""} for x in one["steps"]]
    return [
        hero(s["hero"], "event-general-session.jpg", "A general session staged by IMS, with IMS Technology Services on the LED wall", "General session, staged by IMS",
             [("One contract", "And a single point of accountability."), ("One account team", "One account manager who knows the whole picture."),
              ("One number", "One number reaches IMS: " + PHONE + ".")], focus="50% 60%"),
        section(M("svc-index", si_eyebrow=wheel["eyebrow"], si_heading=wheel["heading"], si_intro=s["resources"]["intro"],
                  si_group_a="Three business units", si_group_b="The services that connect them", si_theme="paper",
                  si_items=[{"si_name": i[0], "si_text": i[1], "si_link": route(i[2]), "si_photo": img(SVC_PHOTO[i[2]]), "si_major": n < 3} for n, i in enumerate(wheel["items"])])),
        section(M("vs-compare", eyebrow=ba.get("eyebrow", ""), heading=ba["heading"],
                  l_eyebrow="" if b.get("eyebrow", "") == b["title"] else b.get("eyebrow", ""), l_title=b["title"], l_body=b["body"], l_items=[{"l_point": x} for x in b["items"]],
                  r_eyebrow="" if a.get("eyebrow", "") == a["title"] else a.get("eyebrow", ""), r_title=a["title"], r_body=a["body"], r_items=[{"r_point": x} for x in a["items"]])),
        section(M("gfx-flow", fx_eyebrow=one.get("eyebrow", ""), fx_heading=one["heading"], fx_intro=re.sub(r"^Click a stage\.\s*", "", one.get("intro", "")),
                  fx_receive_label=one.get("receive_label", "What you receive"), fx_hand_label="Handover, same company", fx_active=0, fx_active_tag="",
                  fx_desc="A signal path of four stages. Design and Build are Systems Integration, Run is Managed Services and Stage is Event Staging. Each stage hands over to the same company.",
                  fx_steps=steps, fx_theme="dark")),
        proof(s["work"], take=5, theme="ground"),
        faq(s["faq"]), lead(s["leadform"]),
    ]

def page_avaas():
    s = secs("services/avaas.html"); ba = s["beforeafter"]; b, a = ba["before"], ba["after"]; cx = s["capex-calc"]
    return [
        hero(s["hero"], "svc-systems-integration.jpg", "A training room with IMS Technology Services on every display", "Rooms that stay current for the whole term",
             [("One monthly cost", "All AV and IT technology, support and planned upgrades."),
              ("24/7 monitoring", "Monitoring and management that catches most issues before they become downtime."),
              ("Solution Replacement Guarantee", "Keeps your solution current through the term."),
              ("No obsolete technology", "Planned upgrades, so you never own it.")], focus="50% 40%"),
        section(M("svc-budget", sb_eyebrow=cx["eyebrow"], sb_heading=cx["heading"], sb_intro="AVaaS ends the break-fix-replace cycle. Equipment, support and planned upgrades move from the capital budget to one predictable monthly cost.",
                  sb_y="Spend", sb_desc="Two drawings of spend over time. Buying: a large purchase, then irregular break and fix costs, then a large replacement. Subscribing: one level monthly cost for the whole term, with planned upgrades inside it.",
                  sb_a_label="Buy it", sb_a_title="A capital event, then break, fix, replace", sb_a_x1="Purchase", sb_a_x2="Break. Fix. Break. Fix.", sb_a_x3="Replace",
                  sb_b_label="Subscribe to it", sb_b_title="One predictable monthly cost", sb_b_x1="One monthly cost", sb_b_x2="Planned upgrades, inside the term",
                  sb_note="An illustration of the two models. Not to scale, and not a quote.", sb_cta_label=cx["cta_label"], sb_cta_link=route(cx["cta_href"]), sb_theme="paper",
                  sb_a_items=[{"sb_a_point": x} for x in b["items"]], sb_b_items=[{"sb_b_point": x} for x in a["items"]])),
        gets(s["cards"], "svc-avaas.jpg", "A lobby display beside a seating area, supplied and supported by IMS", "The same experience, room to room.", theme="ground"),
        scope(s["detail"], "IMS AV as a Service"),
        proof(s["work"], quote=quote_from(s["testimonials"], "Saint Joseph's University")),
        faq(s["faq"]), lead(s["leadform"]),
    ]

def page_signage():
    s = secs("services/digital-signage-video-walls.html"); w = s["work"]
    wcu = next(i for i in w["items"] if "West Chester" in i["title"])
    rest = dict(w, items=[i for i in w["items"] if i is not wcu])
    return [
        hero(s["hero"], "hero-video-wall.jpg", "A direct-view LED wall running the length of a corridor, showing an aerial view of surf", "Direct-view LED, installed by IMS",
             [("A needs analysis first", "What the displays have to do, before any hardware is chosen."),
              ("Hardware and software", "Designed together, with the networks that run them."),
              ("Indoor and outdoor", "Video walls, single screens and interactive panels."),
              ("Content that stays fresh", "A content plan with monthly and quarterly updates.")]),
        section(M("svc-wall", sw_eyebrow="How big can you build?", sw_heading="From a 3x3 lobby wall to two stories of LED",
                  sw_intro="The direct-view LED wall at West Chester University's Learning Stair, drawn panel by panel.",
                  sw_cols=12, sw_rows=22, sw_w=23.94, sw_h=24.69, sw_w_label="23.94 ft", sw_h_label="24.69 ft", sw_count="264", sw_count_label="direct-view LED panels",
                  sw_small_label="3x3 lobby wall", sw_small_note="Not to the same scale.",
                  sw_desc="An elevation drawing of the Learning Stair video wall: 264 direct-view LED panels, 23.94 feet wide and 24.69 feet high, beside a 3 by 3 lobby wall.",
                  sw_photo=img(wcu["image"], wcu["alt"]), sw_chip="Best Higher Education Project, 2023", sw_title=wcu["title"],
                  sw_line="A two-story direct-view LED wall, and Commercial Integrator's Best Higher Education Project in 2023.",
                  sw_link_label="See the project", sw_link=route(wcu["href"]), sw_theme="dark")),
        gets(s["cards"], "detail-signage.jpg", "A video wall above a wooden learning stair", "A video wall above a learning stair, integrated by IMS.", theme="ground"),
        scope(s["detail"], "IMS digital signage", theme="paper"),
        proof(rest, quote=quote_from(s["testimonials"], "ETS"), theme="ground"),
        faq(s["faq"]), lead(s["leadform"]),
    ]

def page_virtual():
    s = secs("services/virtual-events.html"); c = {i[0]: i[1] for i in s["cards"]["items"]}
    phases = [
        {"cu_k": "Before", "cu_name": "Build", "cu_sub": "One link, a login and an environment that looks like you.",
         "cu_cues": [{"cu_cue": "One link, no downloads", "cu_note": c["One link, no downloads"]},
                     {"cu_cue": "Open or secured", "cu_note": "Flexible login. Registration data creates the logins."},
                     {"cu_cue": "A branded environment", "cu_note": "Our in-house video and design teams brand the whole environment."},
                     {"cu_cue": "The IMS Content Concierge", "cu_note": "Manages the event content."}]},
        {"cu_k": "Live", "cu_name": "Broadcast", "cu_sub": "Produced by the team that stages your live events.",
         "cu_cues": [{"cu_cue": "Technical direction and speaker support", "cu_note": "On secure, reliable streaming platforms."},
                     {"cu_cue": "Audience engagement", "cu_note": c["Audience engagement"]},
                     {"cu_cue": "Hybrid", "cu_note": "A virtual extension to an in-person conference, or a town hall streamed to other sites and to employees' devices."},
                     {"cu_cue": "A broadcast studio", "cu_note": "For recording or streaming a message."}]},
        {"cu_k": "After", "cu_name": "Wrap", "cu_sub": "The content stays. The attendee data does not.",
         "cu_cues": [{"cu_cue": "Post-event editing", "cu_note": "For on-demand or packaged content."},
                     {"cu_cue": "Accounts deleted", "cu_note": "Accounts and registration data are deleted after the event."},
                     {"cu_cue": "Never shared or sold", "cu_note": "Attendee data is never shared or sold."}]},
    ]
    return [
        hero(s["hero"], "detail-virtual.jpg", "A stage with IMS Technology Services on the LED wall, set for a broadcast", "Staged and broadcast by IMS",
             [("One link", "A single URL. No apps or plugins."), ("Open or secured", "Flexible login, and registration data deleted after the event."),
              ("Broadcast studio", "For recording or streaming a message."), ("The same team", "The team that stages your live events.")], focus="50% 45%",
             sub="Fully produced virtual and hybrid events with secure streaming, technical direction and speaker support, from the same team that stages your live events."),
        section(M("svc-cues", cu_eyebrow="How a virtual event runs", cu_heading="Before, live and after", cu_intro="One produced event in three parts, with the privacy terms written into the last one.",
                  cu_photo={"src": "", "alt": "", "loading": "lazy"}, cu_caption="", cu_theme="paper", cu_phases=phases)),
        scope(s["detail"], "IMS virtual events"),
        proof(s["work"], quote=quote_from(s["testimonials"], "Clinical Immunology Society"), cta="See Event Staging"),
        faq(s["faq"]), lead(s["leadform"]),
    ]

def page_streaming():
    s = secs("services/streaming-services.html"); c = s["cards"]["items"]
    when = ["When a session room reaches capacity.", "To show video to remote attendees.", "For two-way HD video between locations."]
    return [
        hero(s["hero"], "event-show-control.jpg", "An IMS operator at the video console in an arena, with the audience beyond", "Show control at a university commencement",
             [("Overflow sessions", "No attendee is left out when the room is full."), ("Webcasting", "HD video from one source to many viewers."),
              ("Video conferencing", "Two-way HD video between locations.")], focus="40% 50%"),
        section(M("svc-signal", sn_eyebrow="Which option fits my event?", sn_heading="One program, three ways out of the room", sn_intro="Choose a path to follow it.",
                  sn_src_k="Source", sn_src_title="Your session", sn_src_text="The program on stage, planned around your goals, your audience and your vision.",
                  sn_core_k="IMS", sn_core_title="The crew", sn_core_text="An experienced crew on state-of-the-art equipment.",
                  sn_when_k="Use it", sn_desc="A signal path. Your session goes to the IMS crew, and from there one of three ways: overflow sessions, webcasting or video conferencing.",
                  sn_theme="ground",
                  sn_outs=[{"sn_out_k": "Path %d" % (n + 1), "sn_out_title": i[0], "sn_out_text": i[1], "sn_out_when": when[n]} for n, i in enumerate(c)])),
        gets({"eyebrow": s["detail"]["eyebrow"], "heading": "Planned around your goals and your audience",
              "items": [("Planning", "Around your goals, your audience and your vision."), ("Registration", "A custom registration workflow and page branding."),
                        ("Delivery", "We can host the event, stream to your platform or deliver to your social channels."),
                        ("Integration", "With your existing video conference infrastructure.")]},
             "svc-streaming.jpg", "An IMS camera operator filming two men in conversation", "An IMS camera crew on an interview shoot.", theme="paper"),
        proof(s["work"], quote=quote_from(s["testimonials"], "Clinical Immunology Society"), lead=1, cta="See higher education", theme="ground"),
        faq(s["faq"]), lead(s["leadform"]),
    ]

def page_content():
    s = secs("services/production-content-creation.html"); c = {i[0]: i[1] for i in s["cards"]["items"]}
    phases = [
        {"cu_k": "Ahead", "cu_name": "Produce", "cu_sub": "Developed, designed and delivered before the doors open.",
         "cu_cues": [{"cu_cue": "Event promotional videos", "cu_note": "For galas, national sales meetings and town halls."},
                     {"cu_cue": "Scripted documentaries", "cu_note": "With professional voiceover talent."},
                     {"cu_cue": "Logo animations", "cu_note": "Video shoots, editing and animation."}]},
        {"cu_k": "Doors", "cu_name": "Open", "cu_sub": "The room, before anyone speaks.",
         "cu_cues": [{"cu_cue": "Show opener", "cu_note": ""}, {"cu_cue": "Digital scenic", "cu_note": ""},
                     {"cu_cue": "Projection mapping", "cu_note": "Using the architecture and custom scenic elements, indoors and outdoors."}]},
        {"cu_k": "On stage", "cu_name": "Show", "cu_sub": "Each speaker, each segment.",
         "cu_cues": [{"cu_cue": "Walk-up stingers", "cu_note": ""}, {"cu_cue": "Lower thirds", "cu_note": "Branded virtual meeting elements."},
                     {"cu_cue": "Multi-angle recording", "cu_note": "With Event Staging, the team records the proceedings from multiple angles."}]},
        {"cu_k": "After", "cu_name": "Wrap", "cu_sub": "What the audience keeps.",
         "cu_cues": [{"cu_cue": "Wrap-up and highlight videos", "cu_note": ""},
                     {"cu_cue": "Event post-production", "cu_note": "Raw footage or trimmed, segmented files for playback and distribution."}]},
    ]
    return [
        hero(s["hero"], "photo-event-video-wall.jpg", "An event stage with IMS Technology Services across a wall of coloured LED panels", "Screen content and staging by IMS",
             [("Event content", "Show openers, walk-up stingers and promotional videos."), ("Projection mapping", "Indoor and outdoor venues."),
              ("360 degree photospheres", "Interactive tours."), ("Post-production", "Multi-angle recording, trimmed and segmented.")], focus="30% 50%"),
        section(M("svc-cues", cu_eyebrow="A run of show", cu_heading="Where the content plays, cue by cue", cu_intro="From the first promotional video to the wrap-up, by the team that puts it on the screen.",
                  cu_photo={"src": "", "alt": "", "loading": "lazy"}, cu_caption="", cu_theme="dark", cu_phases=phases)),
        gets(s["cards"], "detail-content.jpg", "A stage lit in magenta and blue with IMS on three LED walls", "Screen content on an IMS stage.", theme="ground", wide=True),
        scope(s["detail"], "IMS content creation", theme="paper"),
        proof(s["work"], quote=quote_from(s["testimonials"], "ETS"), lead=2, cta="See Event Staging", theme="ground"),
        faq(s["faq"]), lead(s["leadform"]),
    ]

BUILD = {"services": ("services", page_services), "services-avaas": ("services/avaas", page_avaas),
         "services-digital-signage-video-walls": ("services/digital-signage-video-walls", page_signage),
         "services-virtual-events": ("services/virtual-events", page_virtual), "services-streaming-services": ("services/streaming-services", page_streaming),
         "services-production-content-creation": ("services/production-content-creation", page_content)}
MODULES = ("hero", "gets", "scope", "proof", "index", "budget", "wall", "signal", "cues")

def api(method, p, body=None):
    cmd = ["curl", "-sS", "-X", method, "-H", "Authorization: Bearer " + tok, "-H", "Content-Type: application/json", "https://api.hubapi.com" + p]
    if body is not None:
        cmd += ["-d", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return json.loads(r.stdout) if r.stdout.strip() else {}

def push_assets():
    for rel in ("css/quantum-svc.css", "js/quantum-svc.js"):
        text = open(os.path.join(SRC, rel)).read()
        for env in ("published", "draft"):
            rs.put_file(f"{THEME}/{rel}", tok, text, env=env)
        print("pushed", rel, len(text))

def push_modules():
    for k in MODULES:
        d = os.path.join(SRC, "modules", f"quantum-svc-{k}.module")
        for fn in ("meta.json", "fields.json", "module.html", "module.css", "module.js"):
            rs.put_file(f"{THEME}/modules/quantum-svc-{k}.module/{fn}", tok, open(os.path.join(d, fn)).read(), env="published")
        print("module pushed:", k)

def main(argv):
    push_assets()
    if argv == ["css"]:
        return
    if argv[:1] == ["pages"]:
        argv = argv[1:]
    else:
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
