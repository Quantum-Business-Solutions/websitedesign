#!/usr/bin/env python3
"""IMS office, careers, FAQ and contact pages: eight hand-composed templates on the quantum-loc-* modules.

Pushes css/quantum-loc.css, js/quantum-loc.js and the six quantum-loc-* modules, writes a template for the five office
pages, /careers, /faq and /contact in the client theme, and republishes those eight pages. Every section is a
drag-and-drop module with editable fields, and every word, address and coordinate comes from the content JSON.
Portal 51853976 only. Nothing else is touched.

  python3 scripts/ims_loc.py              push everything and republish the eight pages
  python3 scripts/ims_loc.py css          push only the stylesheet and script
  python3 scripts/ims_loc.py modules      push the stylesheet, script and modules, no pages
  python3 scripts/ims_loc.py contact ...  push everything, then only the named pages (slug with / as -)
"""
import importlib.util, json, os, re, subprocess, sys, urllib.parse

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
PHONE, TEL = content["brand"]["phone"], content["brand"]["phone_href"]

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
    return {"src": extra[key] if key in extra else assets["assets/" + key], "alt": alt, "loading": "lazy"}

def M(path, **p):
    return ('{% dnd_module path="../../modules/quantum-loc-' + path + '", width=12,\n      '
            + ",\n      ".join(f"{k}={hl(v)}" for k, v in p.items()) + " %}{% end_dnd_module %}")

def section(call):
    return "    {% dnd_section %}\n      " + call + "\n    {% end_dnd_section %}"

def split_heading(h):
    """'Tell us about the room, <em>the event</em>.' -> ('Tell us about the room,', 'the event.')"""
    m = re.match(r"(.*?)<em>(.*?)</em>(.*)$", h)
    return (m.group(1).strip(), (m.group(2) + m.group(3)).strip()) if m else (h, "")

FORM_FIELD = {"form_id": FORM, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."}

# ---- the five offices, read once from the locations page and each office page
MAP = secs("locations.html")["map"]
TAG = {i[4]: i[0] for i in secs("locations.html")["resources"]["items"]}       # href -> Headquarters / Event Staging / Southeast ...
SIDE = {"Garnet Valley": "above", "Linwood": "right", "Orlando": "left", "Plano": "right", "Westlake Village": "right"}
OFFICES = []
for o in MAP["items"]:
    row = secs(o["href"])["locations"]["items"][0]          # [label, street, "City, ST 12345", phone, tel]
    m = re.match(r"(.+), ([A-Z]{2}) (\d{5})$", row[2])
    OFFICES.append({"name": o["name"], "tag": TAG.get(o["href"], ""), "street": row[1], "city": m.group(1), "region": m.group(2), "zip": m.group(3),
                    "line2": row[2], "link": route(o["href"]), "file": o["href"], "lon": o["lon"], "lat": o["lat"]})

def office_map(current=None, heading="", eyebrow="Offices", intro="", theme="ground"):
    items = [{"lm_name": o["name"], "lm_tag": o["tag"], "lm_street": o["street"], "lm_city": o["city"], "lm_region": o["region"], "lm_zip": o["zip"],
              "lm_link": o["link"], "lm_lon": o["lon"], "lm_lat": o["lat"], "lm_side": "below" if o["name"] == current == "Linwood" else SIDE.get(o["name"], "right"), "lm_current": o["name"] == current}
             for o in OFFICES]
    return M("map", lm_theme=theme, lm_eyebrow=eyebrow, lm_heading=heading, lm_intro=intro,
             lm_phone_label="One number reaches IMS", lm_phone=PHONE, lm_phone_link=TEL,
             lm_all_label="All locations" if current else "", lm_all_link="/locations",
             lm_here_label="This office", lm_go_label="Office page",
             lm_desc=MAP["alt"] + ": " + ", ".join(o["name"] for o in OFFICES) + "." + (f" {current} is marked." if current else ""),
             lm_schema=bool(current), lm_site="https://www.imsts.com",
             lm_items=items)        # the nested group goes last: HubSpot drops every parameter that follows one

def faq(f, layout="open", theme="paper", eyebrow="Questions", items=None, **extra_fields):
    rows = items if items is not None else [{"lf_group": "", "lf_q": q, "lf_a": a} for q, a in f["items"]]
    p = dict(lf_theme=theme, lf_layout=layout, lf_anchor=f.get("id", "faq"), lf_eyebrow=eyebrow, lf_heading=f["heading"], lf_intro="",
             lf_search_label="Search the questions", lf_search_hint="Type a word, like awards or event",
             lf_none="Nothing matches that. Call and ask a person:", lf_phone="", lf_phone_link="", lf_phone_label="", lf_schema=True)
    p.update(extra_fields)
    return M("faq", **p, lf_items=rows)

def contact(lf, level="h2", anchor="start", eyebrow="Talk to IMS", heading=None, accent="", text=None, phone=True, form_title="Start here", theme="dark"):
    return M("contact", lc_level=level, lc_theme=theme, lc_anchor=anchor, lc_eyebrow=eyebrow, lc_heading=heading or lf["heading"], lc_accent=accent,
             lc_text=lf["body"] if text is None else text, lc_phone_label="One number reaches every office" if phone else "",
             lc_phone=PHONE if phone else "", lc_phone_link=TEL if phone else "", lc_form_title=form_title, lc_note=lf.get("note", ""),
             lc_form=FORM_FIELD, lc_points=[])

# ---- office pages
UNIT = {"Systems Integration": ("/services/systems-integration", "svc-systems-integration.jpg", "A meeting room with wall displays, installed by IMS"),
        "Managed Services": ("/services/managed-services", "svc-managed-services.jpg", "Two wall displays in a meeting room showing the IMS Technology Services logo"),
        "Event Staging": ("/services/event-staging", "svc-event-staging.jpg", "A general session stage with a wide LED wall showing the IMS logo")}
# the photograph each office page leads with, and where the crop should hold when the column is tall
PHOTO = {"Garnet Valley": ("team-integrator-of-year.jpg", "The IMS team gathered behind an Integrator of the Year sign", "36% 50%"),
         "Linwood": ("event-general-session.jpg", "A general session stage with a wide LED wall showing the IMS Technology Services logo", "62% 50%"),
         "Orlando": ("event-awards-gala.jpg", "A ballroom stage lit in purple, with the IMS Technology Services logo on the centre screen", "50% 50%"),
         "Plano": ("room-conference.jpg", "A conference room with a wall display and a long table", "40% 50%"),
         "Westlake Village": ("photo-event-video-wall.jpg", "An event stage with a wide video wall showing the IMS Technology Services logo", "30% 50%")}

def office_page(o):
    s = secs(o["file"])
    h = s["hero"]
    lead, big = split_heading(h["heading"])
    photo, alt, focus = PHOTO[o["name"]]
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote_plus(f'IMS Technology Services, {o["street"]}, {o["line2"]}')
    c = s["cards"]
    # the first office question is answered in the services intro, so the list carries the visit and coverage questions instead
    cover = secs("locations.html")["faq"]["items"]
    qa = [s["faq"]["items"][1], cover[1], cover[0], s["faq"]["items"][2]]
    # the number is on the button and the address plate beside it, so the paragraph does not repeat it
    sub = re.sub(r"\s*One number reaches every office: [\d-]+\.$", "", h["subhead"])
    sub = re.sub(r", reached on one number: [\d-]+\.$", ".", sub)
    return [
        section(M("hero", lh_layout="split", lh_eyebrow=h["eyebrow"], lh_lead=lead, lh_heading=big[0].upper() + big[1:], lh_accent="", lh_sub=sub,
                  lh_p_label=h["primary"]["label"], lh_p_link=route(h["primary"]["href"]), lh_s_label=h["secondary"]["label"], lh_s_link=route(h["secondary"]["href"]),
                  lh_photo=img(photo, alt), lh_focus=focus, lh_caption="",
                  lh_plate_kicker=o["tag"], lh_plate_title="IMS " + o["name"], lh_plate_line1=o["street"], lh_plate_line2=o["line2"],
                  lh_plate_phone=PHONE, lh_plate_phone_link=TEL, lh_plate_go_label="Open in Maps", lh_plate_go_link=maps)),
        section(M("cols", lcl_theme="paper", lcl_anchor="services", lcl_eyebrow=c.get("eyebrow", ""), lcl_heading=c["heading"],
                  lcl_intro=s["faq"]["items"][0][1], lcl_numbered=False,
                  lcl_items=[{"lcl_title": t, "lcl_text": x, "lcl_image": img(UNIT[t][1], UNIT[t][2]), "lcl_more_label": "See " + t, "lcl_more_link": UNIT[t][0]} for t, x in c["items"]])),
        section(office_map(current=o["name"], heading=s["locations"]["heading"],
                           intro="Headquartered in Garnet Valley, Pennsylvania, with Event Staging in Linwood and offices in Orlando, Plano and Westlake Village.")),
        section(faq(s["faq"], eyebrow="Questions", items=[{"lf_group": "", "lf_q": q, "lf_a": x} for q, x in qa])),
        section(contact(s["leadform"])),
    ]

def page_contact():
    s = secs("contact.html")
    h = s["hero"]
    a, b = split_heading(h["heading"])
    steps = content["routing"]["default"]["steps"]
    return [
        section(contact({"heading": a, "body": "One form and one number reach Systems Integration, Managed Services and Event Staging. Call, or write, and a person calls you back.",
                         "note": s["contact"]["note"]}, level="h1", anchor="form", eyebrow=h["eyebrow"], accent=b, form_title=s["contact"]["heading"])),
        section(M("split", ls_theme="paper", ls_flip=False, ls_eyebrow="What happens next", ls_heading="A person calls you back", ls_text="",
                  ls_photo=img("team-kickoff-2024.jpg", "The IMS team in matching IMS jerseys at a ballpark"), ls_focus="50% 60%", ls_caption="The IMS team.",
                  ls_cta_label="", ls_cta_link="", ls_numbered=True, ls_items=[{"ls_title": "", "ls_item_text": x} for x in steps])),
        section(office_map(heading="Five offices, one number", eyebrow=s["locations"]["heading"],
                           intro="Headquartered in Garnet Valley, Pennsylvania, with Event Staging in Linwood and offices in Orlando, Plano and Westlake Village.")),
        section(faq(s["faq"], eyebrow="Questions")),
    ]

# The FAQ page gathers the company questions with the coverage and contact questions asked on other pages, by topic.
TOPICS = [("The company", ["What does IMS do?", "What is One IMS?", "Can one company really build the room and run the event?"]),
          ("Where IMS works", ["Where is IMS based?", "Do you work outside the Philadelphia area?", "Do you cover my city?", "Can I visit?"]),
          ("Awards and certifications", ["What awards has IMS won?", "Which certifications does IMS hold?"]),
          ("Working with IMS", ["How do I plan an event with IMS?", "What is AV as a Service?", "Which business unit should I ask for?",
                                "I am already a customer. Who do I call?", "Who replies?"])]

def page_faq():
    s = secs("faq.html")
    h = s["hero"]
    a, b = split_heading(h["heading"])
    pool = {q: ans for f in ("faq.html", "locations.html", "contact.html") for q, ans in secs(f)["faq"]["items"]}
    rows = [{"lf_group": g, "lf_q": q, "lf_a": pool[q]} for g, qs in TOPICS for q in qs]
    assert len(rows) == len(pool), "a question in the content is not in a topic"
    return [
        section(M("hero", lh_layout="split", lh_eyebrow=h["eyebrow"], lh_lead="", lh_heading=a, lh_accent=b, lh_sub=h["subhead"],
                  lh_p_label=h["primary"]["label"], lh_p_link=route(h["primary"]["href"]), lh_s_label="Call " + PHONE, lh_s_link=TEL,
                  lh_photo=img("event-show-control.jpg", "An IMS operator at the show control desk, facing a full arena"), lh_focus="24% 50%", lh_caption="",
                  lh_plate_kicker="", lh_plate_title="", lh_plate_line1="", lh_plate_line2="", lh_plate_phone="", lh_plate_phone_link="", lh_plate_go_label="", lh_plate_go_link="")),
        section(faq(s["faq"], layout="accordion", eyebrow="Answers", items=rows, lf_phone=PHONE, lf_phone_link=TEL, lf_phone_label="Not here? Ask a person")),
        section(contact(s["leadform"])),
    ]

def page_careers():
    s = secs("careers.html")
    h = s["hero"]
    a, b = split_heading(h["heading"])
    v, c, lf = s["values"], s["cards"], s["leadform"]
    return [
        section(M("hero", lh_layout="wide", lh_eyebrow=h["eyebrow"], lh_lead="", lh_heading=a, lh_accent=b, lh_sub=h["subhead"],
                  lh_p_label=h["primary"]["label"], lh_p_link=route(h["primary"]["href"]), lh_s_label=h["secondary"]["label"], lh_s_link=route(h["secondary"]["href"]),
                  lh_photo=img("team-integrator-of-year.jpg", "The IMS team gathered behind an Integrator of the Year sign"), lh_focus="50% 50%", lh_caption="The IMS team.",
                  lh_plate_kicker="", lh_plate_title="", lh_plate_line1="", lh_plate_line2="", lh_plate_phone="", lh_plate_phone_link="", lh_plate_go_label="", lh_plate_go_link="")),
        section(M("split", ls_theme="paper", ls_flip=True, ls_eyebrow=v.get("eyebrow", ""), ls_heading=v["heading"], ls_text="",
                  ls_photo=img("team-kickoff-2024.jpg", "The IMS team in matching IMS jerseys at a ballpark"), ls_focus="50% 60%", ls_caption="",
                  ls_cta_label="", ls_cta_link="", ls_numbered=False, ls_items=[{"ls_title": t, "ls_item_text": x} for t, x in v["items"]])),
        section(M("cols", lcl_theme="ground", lcl_anchor="roles", lcl_eyebrow=c.get("eyebrow", ""), lcl_heading=c["heading"], lcl_intro=lf.get("note", ""), lcl_numbered=True,
                  lcl_items=[{"lcl_title": t, "lcl_text": x, "lcl_image": {"src": "", "alt": "", "loading": "lazy"}, "lcl_more_label": "", "lcl_more_link": ""} for t, x in c["items"]])),
        section(faq(s["faq"], eyebrow="Questions")),
        section(contact(lf, anchor=lf.get("id", "apply"), eyebrow="Apply", phone=False, form_title="Send a note")),
    ]

BUILD = {"contact": ("contact", page_contact), "faq": ("faq", page_faq), "careers": ("careers", page_careers)}
for _o in OFFICES:
    BUILD[_o["link"].strip("/").replace("/", "-")] = (_o["link"].strip("/"), (lambda o=_o: office_page(o)))

def api(method, p, body=None):
    cmd = ["curl", "-sS", "-X", method, "-H", "Authorization: Bearer " + tok, "-H", "Content-Type: application/json", "https://api.hubapi.com" + p]
    if body is not None:
        cmd += ["-d", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return json.loads(r.stdout) if r.stdout.strip() else {}

def push_css():
    for rel in ("css/quantum-loc.css", "js/quantum-loc.js"):
        text = open(os.path.join(SRC, rel)).read()
        for env in ("published", "draft"):
            rs.put_file(f"{THEME}/{rel}", tok, text, env=env)
        print("pushed", rel, len(text))

def push_modules():
    for k in ("hero", "cols", "split", "map", "faq", "contact"):
        d = os.path.join(SRC, "modules", f"quantum-loc-{k}.module")
        for fn in ("meta.json", "fields.json", "module.html", "module.css", "module.js"):
            rs.put_file(f"{THEME}/modules/quantum-loc-{k}.module/{fn}", tok, open(os.path.join(d, fn)).read(), env="published")
        print("module pushed:", k)

def main(argv):
    push_css()
    if argv == ["css"]:
        return
    push_modules()
    if argv == ["modules"]:
        return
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
