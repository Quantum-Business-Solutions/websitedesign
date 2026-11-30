#!/usr/bin/env python3
"""IMS cinematic home page: the quantum-cine-* modules and the page template that uses them.

A second home page to compare with the editorial one (ims_home.py). It never touches the quantum-home-* modules,
css/quantum-home.css or templates/ims/index.html.

    ims_cine.py fields                      write fields.json + meta.json for every quantum-cine-* module (from SPEC below)
    ims_cine.py template --content C --assets A --form GUID [--out FILE]
    ims_cine.py push --portal 51853976 --token "$IMS_HUBSPOT_TOKEN" --theme "IMS Technology Services - Showcase" \
        --content C --assets A --form GUID [--only css js modules template] [--mods hero reel] [--page-id ID]

module.html for each module, css/quantum-cine.css and js/quantum-cine.js are hand-written files in themes/source/Quantum Showcase.
Every section of the page is one drag-and-drop module with editable fields. Writes only to the portal named, after verify_portal.
"""
import argparse, json, os, re, subprocess, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "themes", "source", "Quantum Showcase")
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)
TEMPLATE = "templates/ims/home-cinematic.html"

# ---------------------------------------------------------------- field specs
def T(n, label, default=""): return {"id": n, "name": n, "label": label, "type": "text", "default": default, "required": False, "locked": False}
def IMG(n, label): return {"id": n, "name": n, "label": label, "type": "image", "default": {"src": "", "alt": "", "loading": "lazy"}, "required": False, "locked": False, "responsive": True, "resizable": True, "show_loading": False}
def G(n, label, mx, *children): return {"id": n, "name": n, "label": label, "type": "group", "required": False, "locked": False, "default": [], "occurrence": {"min": 0, "max": mx}, "children": list(children)}
def CH(n, label, choices, default): return {"id": n, "name": n, "label": label, "type": "choice", "display": "select", "choices": choices, "multiple": False, "default": default, "required": False, "locked": False}
def FORM(n, label): return {"id": n, "name": n, "label": label, "type": "form", "required": False, "locked": False, "default": {"response_type": "inline", "message": "Thank you. A person at IMS will call you back."}}

SPEC = {
 "hero": ("Cinematic: hero", [T("ch_eyebrow", "Eyebrow"), T("ch_line1", "Headline, line 1"), T("ch_line2", "Headline, line 2"), T("ch_line3", "Headline, line 3 (in light blue)"),
          T("ch_subhead", "Paragraph"), T("ch_p_label", "Button label"), T("ch_p_link", "Button link"), T("ch_s_label", "Second link label"), T("ch_s_link", "Second link"),
          T("ch_note", "Short line at the bottom right"),
          G("ch_slides", "Photographs (they dissolve from one to the next)", 8, IMG("ch_image", "Photograph"), T("ch_caption", "Caption"),
            CH("ch_focus", "Part of the photograph to keep in view", [["left", "Left"], ["center", "Centre"], ["right", "Right"]], "center"))]),
 "statement": ("Cinematic: statement", [T("cs_eyebrow", "Eyebrow"), T("cs_text", "Statement"), T("cs_accent", "Statement, last words (in IMS blue)"), T("cs_aside", "Paragraph"),
          T("cs_caption", "Line beside the manufacturer names"), G("cs_names", "Manufacturer names", 16, T("cs_n", "Name"))]),
 "reel": ("Cinematic: project reel", [T("cr_eyebrow", "Eyebrow"), T("cr_heading", "Heading"), T("cr_intro", "Intro"), T("cr_cta", "Link label on each project"),
          G("cr_items", "Projects", 10, T("cr_title", "Title"), T("cr_chip", "Award or tag"), IMG("cr_image", "Photograph"), T("cr_link", "Link"), T("cr_line", "One line"))]),
 "units": ("Cinematic: the room, the run, the show", [T("cu_eyebrow", "Eyebrow"), T("cu_heading", "Heading"), T("cu_intro", "Intro"),
          G("cu_units", "Business units", 4, T("cu_word", "Big word"), T("cu_unit", "Business unit"), T("cu_text", "Text"), T("cu_get1", "What you receive, line 1"), T("cu_get2", "What you receive, line 2"),
            T("cu_link", "Link"), T("cu_link_label", "Link label"), IMG("cu_image", "Photograph")),
          T("cu_more_title", "Title above the other services"), G("cu_more", "Other services", 8, T("cu_m_title", "Service"), T("cu_m_text", "Text"), T("cu_m_link", "Link"))]),
 "managed": ("Cinematic: Managed Services", [T("cm_eyebrow", "Eyebrow"), T("cm_line1", "Headline"), T("cm_line2", "Headline, last part (in light blue)"), T("cm_lead", "Paragraph"),
          T("cm_p_label", "Button label"), T("cm_p_link", "Button link"), T("cm_s_label", "Second link label"), T("cm_s_link", "Second link"),
          IMG("cm_image", "Photograph"), T("cm_caption", "Photograph caption"),
          T("cm_big", "Big figure"), T("cm_big_label", "Line above the big figure"), T("cm_big_note", "Sentence beside the big figure"),
          T("cm_loop_title", "Loop title"), T("cm_loop_text", "Loop sentence"), G("cm_loop", "Loop steps", 6, T("cm_step", "Step")),
          T("cm_items_title", "What you get: title"), G("cm_items", "What you get", 4, T("cm_i_title", "Title"), T("cm_i_text", "Text"))]),
 "proof": ("Cinematic: proof and awards", [T("cp_eyebrow", "Eyebrow"), T("cp_heading", "Heading"), T("cp_year", "Big year"), T("cp_award", "Award"), T("cp_by", "Who gave it"),
          IMG("cp_photo", "Team photograph"), T("cp_caption", "Photograph caption"),
          G("cp_stats", "Big numbers", 3, T("cp_num", "Number"), T("cp_stat", "What it is"), T("cp_note", "Sentence under it")),
          T("cp_marks_title", "Title beside the award marks"), G("cp_marks", "Awards", 12, IMG("cp_m_image", "Award mark"), T("cp_m_title", "Award"), T("cp_m_by", "Given by, and for what"))]),
 "voices": ("Cinematic: customer quotes", [T("cv_eyebrow", "Eyebrow"), T("cv_heading", "Heading"), IMG("cv_image", "Photograph"), T("cv_caption", "Photograph caption"),
          G("cv_items", "Quotes (the first is shown largest)", 7, T("cv_quote", "Quote"), T("cv_who", "Organization"), T("cv_role", "Kind of customer"))]),
 "contact": ("Cinematic: contact form and offices", [T("cc_eyebrow", "Eyebrow"), T("cc_heading", "Heading"), T("cc_text", "Paragraph"), T("cc_phone", "Phone number"), T("cc_phone_link", "Phone link"),
          T("cc_phone_label", "Line above the phone number"), T("cc_note", "Line under the form"), FORM("cc_form", "Form"),
          T("cc_offices_title", "Offices: title"), G("cc_offices", "Offices", 8, T("cc_o_title", "Office"), T("cc_o_tag", "Tag (optional)"), T("cc_o_addr", "Address"), T("cc_o_link", "Link"))]),
}
ORDER = ["hero", "statement", "reel", "units", "managed", "proof", "voices", "contact"]

def write_fields():
    for key, (label, fields) in SPEC.items():
        d = os.path.join(SRC, "modules", f"quantum-cine-{key}.module"); os.makedirs(d, exist_ok=True)
        names = []
        def walk(fs):
            for f in fs:
                names.append(f["name"]); walk(f.get("children", []))
        walk(fields); assert len(names) == len(set(names)), key
        assert not set(names) & {"label", "body", "url", "name"}, key
        json.dump(fields, open(os.path.join(d, "fields.json"), "w"), indent=2, ensure_ascii=False)
        json.dump({"global": False, "content_types": ["LANDING_PAGE", "SITE_PAGE"], "host_template_types": ["PAGE"], "label": label, "is_available_for_new_content": True},
                  open(os.path.join(d, "meta.json"), "w"), indent=2)
        for f in ("module.html", "module.css"):
            p = os.path.join(d, f)
            if not os.path.exists(p): open(p, "w").write("")
    print("fields written for", len(SPEC), "modules")

# ---------------------------------------------------------------- template
def route(h):
    if not h or h.startswith(("#", "http", "tel:", "mailto:")): return h or ""
    anchor = ""
    if "#" in h: h, anchor = h.split("#", 1); anchor = "#" + anchor
    h = re.sub(r"(^|/)index\.html$", r"\1", h).replace(".html", "")
    return "/" + h.lstrip("/") + anchor if h else "/" + anchor
def hl(v): return json.dumps(v, ensure_ascii=False).replace("{%", "{ %").replace("{{", "{ {")
def M(key, **params): return (key, params)
def tag(key, params):
    return f'{{% dnd_module path="../../modules/quantum-cine-{key}", width=12,\n      ' + ",\n      ".join(f"{k}={hl(v)}" for k, v in params.items()) + " %}{% end_dnd_module %}"

def build_modules(content, assets, form):
    """[(module key, field values)] in page order. Every word comes from the content file: the home page sections, and the Managed Services page for that section."""
    home = content["pages"][0]; S = {s.get("id"): s for s in home["sections"]}
    ms_page = next(p for p in content["pages"] if p["file"] == "services/managed-services.html")
    ms_hero, ms_cards, ms_ba = ms_page["sections"][0], ms_page["sections"][1], ms_page["sections"][2]
    def img(p, alt=""): return {"src": assets.get(p, p), "alt": alt, "loading": "lazy"}
    plain = lambda s: re.sub(r"<[^>]+>", "", s)
    hero, light, work, wheel, ba, flow, aw, story, mp, vo, ct, seal = (S[k] for k in ("hero", "hero-light", "work", "wheel", "ba-one", "flow", "awards", "story", "map", "voices", "contact", "seal"))
    mods = []

    # 1. hero: the five panoramas, dissolving
    hparts = [x.strip() for x in re.split(r"(?<=\.)\s+", plain(hero["heading"])) if x.strip()]
    alts = ["A corporate general session staged by IMS, with IMS on the LED walls", "The U.S. Squash national center inside the 33rd Street Armory, Philadelphia",
            "A direct-view LED video wall along a corridor, integrated by IMS", "A national association congress hall under IMS LED screens", "A university commencement stage in an arena, staged by IMS"]
    focus = ["left", "right", "right", "center", "center"]          # the headline sits bottom left: keep each photograph's subject clear of it
    mods.append(M("hero", ch_video="https://51853976.fs1.hubspotusercontent-na1.net/hubfs/51853976/ims-site/video/ims-hero-1080.mp4", ch_video_small="https://51853976.fs1.hubspotusercontent-na1.net/hubfs/51853976/ims-site/video/ims-hero-720.mp4", ch_poster="https://51853976.fs1.hubspotusercontent-na1.net/hubfs/51853976/ims-site/video/ims-hero-motion-poster.jpeg", ch_eyebrow=hero["eyebrow"], ch_line1=hparts[0], ch_line2=hparts[1], ch_line3=hparts[2], ch_subhead=hero["subhead"].split(". ", 1)[1],
        ch_p_label=hero["primary"]["label"], ch_p_link="#contact", ch_s_label=hero["secondary"]["label"], ch_s_link="#work", ch_note=light["ribbon"][0],
        ch_slides=[{"ch_image": img(s, a), "ch_caption": c, "ch_focus": f} for s, c, a, f in zip(hero["slides"], hero["captions"], alts, focus)]))

    # 2. the statement IMS is known by, and the manufacturers
    st = plain(light["heading"]); em = re.search(r"<em>(.*?)</em>", light["heading"]).group(1)
    mods.append(M("statement", cs_eyebrow=story["eyebrow"], cs_text=st[:st.index(em)].strip(), cs_accent=st[st.index(em):].strip(), cs_aside=light["subhead"],
        cs_caption=S["partners"]["caption"], cs_names=[{"cs_n": x} for x in S["partners"]["items"]]))

    # 3. the award projects, as a reel
    awarded = [i for i in work["items"] if re.search(r"\d{4}", i.get("chip", ""))]
    mods.append(M("reel", cr_eyebrow=work["eyebrow"], cr_heading=work["heading"],
        cr_intro=work["intro"].replace("Five Commercial Integrator Integration Awards since 2021", "A Commercial Integrator Integration Award every year since 2021"), cr_cta="See the project",
        cr_items=[{"cr_title": i["title"], "cr_chip": i["chip"], "cr_image": img(i["image"], i.get("alt") or i["title"]), "cr_link": route(i["href"]), "cr_line": i["line"]} for i in awarded]))

    # 4. the room, the run, the show: three business units
    words = [w.rstrip(".") for w in hparts]
    unit_img = [("assets/ind-professional-financial.jpg", "A boardroom with IMS on the display and microphones along the table, integrated by IMS"),
                ("assets/svc-avaas.jpg", "A lounge with a wall display in a workplace supported by IMS"),
                ("assets/event-general-session.jpg", "A general session stage with IMS on the LED wall, staged by IMS")]
    receive = {"Systems Integration": flow["steps"][1]["receive"], "Managed Services": flow["steps"][2]["receive"], "Event Staging": flow["steps"][3]["receive"]}
    mods.append(M("units", cu_eyebrow=flow["eyebrow"], cu_heading=flow["heading"], cu_intro=flow["intro"].replace("Click a stage. ", ""),
        cu_units=[{"cu_word": words[n], "cu_unit": i[0], "cu_text": i[1], "cu_get1": receive[i[0]][0], "cu_get2": receive[i[0]][1], "cu_link": route(i[2]), "cu_link_label": "See " + i[0],
                   "cu_image": img(*unit_img[n])} for n, i in enumerate(wheel["items"][:3])],
        cu_more_title="And the services that connect them", cu_more=[{"cu_m_title": i[0], "cu_m_text": i[1], "cu_m_link": route(i[2])} for i in wheel["items"][3:]]))

    # 5. Managed Services
    mh = plain(ms_hero["heading"]); cut = mh.rfind(". ") + 1
    loop_title, loop_list = ms_ba["after"]["body"].split(":", 1)                 # "A closed loop: monitor, detect, ..."
    steps = [w.strip().rstrip(".").capitalize() for w in re.split(r",| and ", loop_list) if w.strip()]
    mods.append(M("managed", cm_eyebrow=ms_hero["eyebrow"], cm_line1=mh[:cut].strip(), cm_line2=mh[cut:].strip(), cm_lead=ms_hero["subhead"].split(" IMS monitors")[0],
        cm_p_label="See Managed Services", cm_p_link=route("services/managed-services.html"), cm_s_label=hero["primary"]["label"], cm_s_link="#contact",
        cm_image=img("assets/room-conference.jpg", "An empty conference room with its display on and the table ready, monitored by IMS"), cm_caption=ms_ba["after"]["items"][0] + ".",
        cm_big="24/7/365", cm_big_label=seal["items"][5][1], cm_big_note=seal["items"][5][2],
        cm_loop_title=loop_title.strip(), cm_loop_text=flow["steps"][2]["body"], cm_loop=[{"cm_step": s} for s in steps],
        cm_items_title=ms_cards["heading"], cm_items=[{"cm_i_title": a, "cm_i_text": b} for a, b in ms_cards["items"]]))

    # 6. proof: Integrator of the Year, the numbers, the award marks
    ioy = aw["items"][0]; yr = re.search(r"\d{4}", ioy[1]).group(0)
    offices = [o["name"] for o in mp["items"]]
    stat = {a: b for a, b in hero["stats"]}
    mods.append(M("proof", cp_eyebrow=aw["eyebrow"], cp_heading=aw["heading"], cp_year=yr, cp_award=ioy[1].replace(", " + yr, ""), cp_by="Named by " + ioy[2] + ".",
        cp_photo=img("assets/team-integrator-of-year.jpg", "The IMS team with the 2025 Integrator of the Year award"), cp_caption="The IMS team with the 2025 Integrator of the Year award",
        cp_stats=[{"cp_num": "1994", "cp_stat": stat["1994"], "cp_note": story["intro"]},
                  {"cp_num": "8x", "cp_stat": stat["8x"], "cp_note": story["items"][1][2]},
                  {"cp_num": "5", "cp_stat": stat["5"], "cp_note": ", ".join(offices[:-1]) + " and " + offices[-1] + "."}],
        cp_marks_title=aw["intro"], cp_marks=[{"cp_m_image": img(i[0], i[1]), "cp_m_title": i[1], "cp_m_by": i[2]} for i in aw["items"]]))

    # 7. customers
    q = vo["items"]; q = [q[1]] + [x for n, x in enumerate(q) if n != 1]            # the shortest, sharpest quote leads
    mods.append(M("voices", cv_eyebrow=vo["eyebrow"], cv_heading=vo["heading"], cv_image=img("assets/event-show-control.jpg", "An IMS operator at show control during a university commencement in a full arena"),
        cv_caption=hero["captions"][4], cv_items=[{"cv_quote": i[0], "cv_who": i[1], "cv_role": i[2] if len(i) > 2 else ""} for i in q]))

    # 8. contact and the five offices
    mods.append(M("contact", cc_eyebrow=hero["primary"]["label"], cc_heading=ct["heading"], cc_text=ct["body"], cc_phone="610-361-1870", cc_phone_link="tel:+16103611870", cc_phone_label="One number reaches IMS",
        cc_note=ct["note"], cc_form={"form_id": form, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."},
        cc_offices_title=mp["heading"], cc_offices=[{"cc_o_title": i["name"], "cc_o_tag": "Headquarters" if i.get("hq") else "", "cc_o_addr": i.get("sub", ""), "cc_o_link": route(i["href"])} for i in mp["items"]]))

    return mods

def build_template(content, assets, form):
    mods = build_modules(content, assets, form)
    out = ["<!--\n  templateType: page\n  label: IMS home (cinematic)\n  isAvailableForNewContent: false\n-->", '{% extends "../layouts/base.html" %}', "{% block body %}", '<main id="main">',
           '  {% dnd_area "dnd_area" label="Main content" %}']
    for key, params in mods: out.append(f"    {{% dnd_section %}}\n      {tag(key, params)}\n    {{% end_dnd_section %}}")
    out += ["  {% end_dnd_area %}", "</main>", "{% endblock %}"]
    return "\n".join(out) + "\n"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["fields", "template", "push"])
    ap.add_argument("--portal"); ap.add_argument("--token"); ap.add_argument("--theme"); ap.add_argument("--content"); ap.add_argument("--assets"); ap.add_argument("--form")
    ap.add_argument("--out"); ap.add_argument("--only", nargs="*", default=["css", "js", "modules", "template"]); ap.add_argument("--mods", nargs="*"); ap.add_argument("--page-id")
    a = ap.parse_args()
    if a.cmd == "fields": return write_fields()
    tpl = build_template(json.load(open(a.content)), json.load(open(a.assets)), a.form) if a.content else None
    if a.cmd == "template":
        if a.out: open(a.out, "w").write(tpl)
        else: sys.stdout.write(tpl)
        return
    rs.verify_portal(a.token, a.portal)
    for kind, rel in (("css", "css/quantum-cine.css"), ("js", "js/quantum-cine.js")):
        if kind in a.only:
            text = open(os.path.join(SRC, rel)).read()
            for env in ("draft", "published"): rs.put_file(f"{a.theme}/{rel}", a.token, text, env=env)
            print(kind, "pushed", len(text))
    if "modules" in a.only:
        for key in (a.mods or ORDER):
            d = os.path.join(SRC, "modules", f"quantum-cine-{key}.module")
            for f in ("meta.json", "fields.json", "module.html", "module.css", "module.js"):
                p = os.path.join(d, f)
                if os.path.exists(p): rs.put_file(f"{a.theme}/modules/quantum-cine-{key}.module/{f}", a.token, open(p).read(), env="published")
            print("module pushed", key)
    if "template" in a.only and tpl:
        rs.put_file(f"{a.theme}/{TEMPLATE}", a.token, tpl, env="published"); print("template pushed", len(tpl))
    if a.page_id:                                                   # republish, so the live page picks up new files
        r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", "-H", "Authorization: Bearer " + a.token,
                            f"https://api.hubapi.com/cms/v3/pages/site-pages/{a.page_id}/draft/push-live"], capture_output=True, text=True)
        print("push-live:", r.stdout)
if __name__ == "__main__": main()
