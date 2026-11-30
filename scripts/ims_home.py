#!/usr/bin/env python3
"""IMS home page: the quantum-home-* modules and the page template that uses them.

    ims_home.py fields                      write fields.json + meta.json for every quantum-home-* module (from SPEC below)
    ims_home.py template --content C --assets A --form GUID [--out FILE]
    ims_home.py push --portal 51853976 --token "$IMS_HUBSPOT_TOKEN" --theme "IMS Technology Services - Showcase" \
        --content C --assets A --form GUID [--only css|modules|template] [--page-id 229032948542]

module.html / module.js for each module and css/quantum-home.css are hand-written files in themes/source/Quantum Showcase.
Every section of the page stays one drag-and-drop module with editable fields. Writes only to the portal named, after verify_portal.
"""
import argparse, json, os, re, subprocess, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "themes", "source", "Quantum Showcase")
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)

# ---------------------------------------------------------------- field specs
def T(n, label, default=""): return {"id": n, "name": n, "label": label, "type": "text", "default": default, "required": False, "locked": False}
def IMG(n, label): return {"id": n, "name": n, "label": label, "type": "image", "default": {"src": "", "alt": "", "loading": "lazy"}, "required": False, "locked": False, "responsive": True, "resizable": True, "show_loading": False}
def G(n, label, mx, *children): return {"id": n, "name": n, "label": label, "type": "group", "required": False, "locked": False, "default": [], "occurrence": {"min": 0, "max": mx}, "children": list(children)}
def CH(n, label, choices, default): return {"id": n, "name": n, "label": label, "type": "choice", "display": "select", "choices": choices, "multiple": False, "default": default, "required": False, "locked": False}
def FORM(n, label): return {"id": n, "name": n, "label": label, "type": "form", "required": False, "locked": False, "default": {"response_type": "inline", "message": "Thank you. A person at IMS will call you back."}}
ROUTES = [["build", "A room or building (Systems Integration)"], ["run", "Keeping AV running (Managed Services)"], ["event", "An event (Event Staging)"], ["unsure", "Not sure yet"]]

SPEC = {
 "hero": ("Home: hero", [T("hh_eyebrow", "Eyebrow"), T("hh_line1", "Headline, line 1"), T("hh_line2", "Headline, line 2"), T("hh_line3", "Headline, line 3 (in IMS blue)"),
          T("hh_subhead", "Paragraph"), T("hh_p_label", "Button label"), T("hh_p_link", "Button link"), T("hh_s_label", "Second link label"), T("hh_s_link", "Second link"),
          IMG("hh_image", "Main photograph"), T("hh_caption", "Photograph caption"), IMG("hh_inset", "Small second photograph (optional)"),
          G("hh_stats", "Proof numbers", 4, T("hh_num", "Number"), T("hh_stat", "What it is"))]),
 "partners": ("Home: manufacturer names", [T("pt_caption", "Caption"), G("pt_items", "Names", 16, T("pt_name", "Name"))]),
 "work": ("Home: the work", [T("wk_eyebrow", "Eyebrow"), T("wk_heading", "Heading"), T("wk_intro", "Intro"),
          G("wk_items", "Projects (the first is shown largest)", 12, T("wk_title", "Title"), T("wk_chip", "Award or tag"), IMG("wk_image", "Photograph"), T("wk_link", "Link"), T("wk_line", "One line"))]),
 "managed": ("Home: Managed Services", [T("ms_eyebrow", "Eyebrow"), T("ms_head", "Heading"), T("ms_head_accent", "Heading, last part (in light blue)"), T("ms_lead", "Paragraph"),
          G("ms_points", "Short proof lines", 4, T("ms_point", "Line")), T("ms_p_label", "Button label"), T("ms_p_link", "Button link"), T("ms_s_label", "Second link label"), T("ms_s_link", "Second link"),
          IMG("ms_image", "Photograph"), T("ms_caption", "Photograph caption"), T("ms_big", "Big figure"), T("ms_big_label", "Line under the big figure"),
          T("ms_loop_title", "Loop title"), T("ms_loop_text", "Loop sentence"), G("ms_loop", "Loop steps", 6, T("ms_step", "Step")),
          T("ms_items_title", "What you get: title"), G("ms_items", "What you get", 4, T("ms_item_title", "Title"), T("ms_item_text", "Text"))]),
 "services": ("Home: business units and services", [T("sv_eyebrow", "Eyebrow"), T("sv_heading", "Heading"), T("sv_intro", "Intro"),
          G("sv_units", "Business units", 3, T("sv_u_name", "Name"), T("sv_u_text", "Text"), T("sv_u_link", "Link"), IMG("sv_u_image", "Photograph")),
          T("sv_cta", "Link label on each unit"), T("sv_more_title", "Title above the other services"), G("sv_more", "Other services", 8, T("sv_m_name", "Name"), T("sv_m_text", "Text"), T("sv_m_link", "Link"))]),
 "flow": ("Home: room, run, event", [T("fl_eyebrow", "Eyebrow"), T("fl_heading", "Heading"), T("fl_intro", "Intro"), T("fl_receive_label", "Label above what the customer receives"),
          G("fl_steps", "Stages", 4, T("fl_label", "Stage"), T("fl_unit", "Business unit"), T("fl_title", "Title"), T("fl_text", "Text"), T("fl_receive_1", "Receive, line 1"), T("fl_receive_2", "Receive, line 2"))]),
 "compare": ("Home: three vendors or one IMS", [T("cp_eyebrow", "Eyebrow"), T("cp_heading", "Heading"), T("cp_l_tag", "Left: tag"), T("cp_l_title", "Left: title"), T("cp_l_text", "Left: text"),
          T("cp_r_tag", "Right: tag"), T("cp_r_title", "Right: title"), T("cp_r_text", "Right: text"), G("cp_rows", "Rows (each pairs a problem with the IMS answer)", 6, T("cp_before", "Without IMS"), T("cp_after", "With IMS"))]),
 "planner": ("Home: three-question planner", [T("pl_eyebrow", "Eyebrow"), T("pl_heading", "Heading"), T("pl_intro", "Intro"),
          T("pl_q1", "Question 1"), G("pl_opts", "Question 1 answers", 4, T("pl_o_title", "Answer"), T("pl_o_sub", "Detail"), CH("pl_o_route", "Leads to", ROUTES, "build"), T("pl_o_link", "Link used when scripts are off")),
          T("pl_q2", "Question 2"), G("pl_sizes", "Question 2 answers", 3, T("pl_s_title", "Answer"), CH("pl_s_key", "Size", [["s", "Small"], ["m", "Medium"], ["l", "Large"]], "s")),
          T("pl_q3", "Question 3"), G("pl_times", "Question 3 answers", 3, T("pl_t_title", "Answer"), T("pl_t_note", "Note shown with the result (optional)")),
          T("pl_result_label", "Label above the result"), T("pl_said_label", "Label above the visitor's answers"),
          G("pl_results", "Results", 4, CH("pl_r_route", "Shown for", ROUTES, "build"), T("pl_r_title", "Team"), T("pl_r_text", "Text"), T("pl_r_link", "Service page link"), T("pl_r_link_label", "Service page link label"),
            T("pl_r_large", "Extra line for a large project (optional)"), T("pl_r_case", "Case study label (optional)"), T("pl_r_case_link", "Case study link"),
            T("pl_r_case_l", "Case study label, large project (optional)"), T("pl_r_case_l_link", "Case study link, large project")),
          T("pl_cta_label", "Result button label"), T("pl_cta_link", "Result button link")]),
 "awards": ("Home: awards", [T("aw_eyebrow", "Eyebrow"), T("aw_heading", "Heading"), T("aw_intro", "Intro"), IMG("aw_photo", "Team photograph"), T("aw_caption", "Photograph caption"),
          G("aw_items", "Awards", 12, IMG("aw_image", "Award mark"), T("aw_title", "Award"), T("aw_by", "Given by, and for what"))]),
 "history": ("Home: history", [T("hi_eyebrow", "Eyebrow"), T("hi_heading", "Heading"), T("hi_intro", "Intro"), IMG("hi_photo", "Photograph"), T("hi_caption", "Photograph caption"),
          G("hi_items", "Milestones", 8, T("hi_year", "Year"), T("hi_title", "Title"), T("hi_text", "Text"))]),
 "voices": ("Home: customer quotes", [T("vo_eyebrow", "Eyebrow"), T("vo_heading", "Heading"), G("vo_items", "Quotes (the first is shown largest)", 7, T("vo_quote", "Quote"), T("vo_who", "Organization"), T("vo_role", "Kind of customer"))]),
 "offices": ("Home: offices", [T("of_heading", "Heading"), T("of_intro", "Intro"), T("of_phone", "Phone number"), T("of_phone_link", "Phone link"), T("of_phone_label", "Line above the phone number"),
          T("of_cta", "Link label on each office"), G("of_items", "Offices", 8, T("of_name", "Office"), T("of_tag", "Tag (optional)"), T("of_addr", "Address"), T("of_link", "Link"))]),
 "faq": ("Home: questions", [T("fq_eyebrow", "Eyebrow"), T("fq_heading", "Heading"), T("fq_text", "Line under the heading"), T("fq_link_label", "Link label"), T("fq_link", "Link"), G("fq_items", "Questions", 12, T("fq_q", "Question"), T("fq_a", "Answer"))]),
 "contact": ("Home: contact form", [T("ct_eyebrow", "Eyebrow"), T("ct_heading", "Heading"), T("ct_text", "Paragraph"), T("ct_phone", "Phone number"), T("ct_phone_link", "Phone link"), T("ct_phone_label", "Line above the phone number"),
          T("ct_note", "Line under the form"), T("ct_form_title", "Title above the form"), FORM("ct_form", "Form")]),
}
ORDER = ["hero", "partners", "work", "managed", "services", "flow", "compare", "planner", "awards", "voices", "history", "offices", "faq", "contact"]

def write_fields():
    for key, (label, fields) in SPEC.items():
        d = os.path.join(SRC, "modules", f"quantum-home-{key}.module"); os.makedirs(d, exist_ok=True)
        names = []
        def walk(fs):
            for f in fs:
                names.append(f["name"]); walk(f.get("children", []))
        walk(fields); assert len(names) == len(set(names)), key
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
def M(key, **params):
    return f'{{% dnd_module path="../../modules/quantum-home-{key}", width=12,\n      ' + ",\n      ".join(f"{k}={hl(v)}" for k, v in params.items()) + " %}{% end_dnd_module %}"

def build_template(content, assets, form):
    home = content["pages"][0]; S = {s.get("id"): s for s in home["sections"]}
    ms_page = next(p for p in content["pages"] if p["file"] == "services/managed-services.html")
    ms_hero = ms_page["sections"][0]; ms_cards = ms_page["sections"][1]; ms_ba = ms_page["sections"][2]
    def img(p, alt=""):
        return {"src": assets.get(p, p), "alt": alt, "loading": "lazy"}
    plain = lambda s: re.sub(r"<[^>]+>", "", s)
    hero, work, wheel, plan, ba, flow, aw, story, mp, vo, faq, ct, seal = (S[k] for k in ("hero", "work", "wheel", "planner", "ba-one", "flow", "awards", "story", "map", "voices", "faq", "contact", "seal"))
    hparts = [x.strip() for x in re.split(r"(?<=\.)\s+", plain(hero["heading"])) if x.strip()]
    mods = []
    mods.append(M("hero", hh_eyebrow=hero["eyebrow"], hh_line1=hparts[0], hh_line2=hparts[1], hh_line3=hparts[2], hh_subhead=hero["subhead"],
        hh_p_label=hero["primary"]["label"], hh_p_link=route(hero["primary"]["href"]), hh_s_label=hero["secondary"]["label"], hh_s_link=route(hero["secondary"]["href"]),
        hh_image=img(hero["slides"][0], S["hero-light"]["image_alt"]), hh_caption=hero["captions"][0], hh_inset=img("assets/event-show-control.jpg", "An operator at show control during an arena event"),
        hh_stats=[{"hh_num": a, "hh_stat": b} for a, b in hero["stats"]]))
    mods.append(M("partners", pt_caption=S["partners"]["caption"], pt_items=[{"pt_name": x} for x in S["partners"]["items"]]))
    mods.append(M("work", wk_eyebrow=work["eyebrow"], wk_heading=work["heading"], wk_intro=work["intro"].replace("Five Commercial Integrator Integration Awards since 2021", "A Commercial Integrator Integration Award every year since 2021"),
        wk_items=[{"wk_title": i["title"], "wk_chip": i.get("chip", ""), "wk_image": img(i["image"], i.get("alt") or i["title"]), "wk_link": route(i["href"]), "wk_line": i.get("line", "")} for i in work["items"]]))
    mh = plain(ms_hero["heading"]); cut = mh.rfind(". ") + 1
    loop_sentence = ms_ba["after"]["body"]                                  # "A closed loop: monitor, detect, ..."
    loop_title, loop_list = loop_sentence.split(":", 1)
    steps = [w.strip().rstrip(".").capitalize() for w in re.split(r",| and ", loop_list) if w.strip()]
    mods.append(M("managed", ms_eyebrow=ms_hero["eyebrow"], ms_head=mh[:cut].strip(), ms_head_accent=mh[cut:].strip(), ms_lead=ms_hero["subhead"].split(" IMS monitors")[0],
        ms_points=[{"ms_point": x} for x in (ms_ba["after"]["items"][0], ms_ba["after"]["items"][1], ba["after"]["items"][2], ba["after"]["items"][0])],
        ms_p_label="See Managed Services", ms_p_link=route("services/managed-services.html"), ms_s_label=hero["primary"]["label"], ms_s_link="#contact",
        ms_image=img("assets/room-conference.jpg", "A conference room with its display on and the touch panel ready, monitored by IMS"), ms_caption="",
        ms_big="24/7/365", ms_big_label=seal["items"][5][1],
        ms_loop_title=loop_title.strip(), ms_loop_text=flow["steps"][2]["body"], ms_loop=[{"ms_step": s} for s in steps],
        ms_items_title=ms_cards["heading"], ms_items=[{"ms_item_title": a, "ms_item_text": b} for a, b in ms_cards["items"]]))
    unit_img = {"Systems Integration": "assets/svc-systems-integration.jpg", "Managed Services": "assets/svc-managed-services.jpg", "Event Staging": "assets/svc-event-staging.jpg"}
    mods.append(M("services", sv_eyebrow=wheel["eyebrow"], sv_heading=wheel["heading"], sv_intro=S["services"]["intro"],
        sv_units=[{"sv_u_name": i[0], "sv_u_text": i[1], "sv_u_link": route(i[2]), "sv_u_image": img(unit_img[i[0]], i[0] + " by IMS")} for i in wheel["items"][:3]],
        sv_cta=wheel["link_label"], sv_more_title="And the services that connect them",
        sv_more=[{"sv_m_name": i[0], "sv_m_text": i[1], "sv_m_link": route(i[2])} for i in wheel["items"][3:]]))
    mods.append(M("flow", fl_eyebrow=flow["eyebrow"], fl_heading=flow["heading"], fl_intro=flow["intro"].replace("Click a stage. ", ""), fl_receive_label=flow["receive_label"],
        fl_steps=[{"fl_label": s["label"], "fl_unit": s["when"], "fl_title": s["title"], "fl_text": s["body"], "fl_receive_1": s["receive"][0], "fl_receive_2": s["receive"][1]} for s in flow["steps"]]))
    b, a = ba["before"], ba["after"]
    mods.append(M("compare", cp_eyebrow="One IMS", cp_heading=ba["heading"], cp_l_tag=b["eyebrow"], cp_l_title=b["title"], cp_l_text=b["body"], cp_r_tag=a["eyebrow"], cp_r_title=a["title"], cp_r_text=a["body"],
        cp_rows=[{"cp_before": x, "cp_after": y} for x, y in zip(b["items"], a["items"])]))
    st = plan["steps"]; out = plan["outcomes"]
    results = []
    for k in ("build", "run", "event"):
        o = out[k]; cs = o.get("cases", {})
        results.append({"pl_r_route": k, "pl_r_title": o["title"], "pl_r_text": o["body"], "pl_r_link": route(o["href"]), "pl_r_link_label": o["link_label"], "pl_r_large": o.get("sizes", {}).get("l", ""),
            "pl_r_case": (cs.get("s") or ["", ""])[0], "pl_r_case_link": route((cs.get("s") or ["", ""])[1]), "pl_r_case_l": (cs.get("l") or ["", ""])[0], "pl_r_case_l_link": route((cs.get("l") or ["", ""])[1])})
    results.append({"pl_r_route": "unsure", "pl_r_title": plan["fallback"]["title"], "pl_r_text": ct["body"], "pl_r_link": route("services.html"), "pl_r_link_label": "See all services",
        "pl_r_large": "", "pl_r_case": "", "pl_r_case_link": "", "pl_r_case_l": "", "pl_r_case_l_link": ""})
    olink = {"build": out["build"]["href"], "run": out["run"]["href"], "event": out["event"]["href"], "unsure": "contact.html"}
    mods.append(M("planner", pl_eyebrow=plan["eyebrow"], pl_heading=plan["heading"], pl_intro=plan["intro"],
        pl_q1=st[0]["q"], pl_opts=[{"pl_o_title": o[0], "pl_o_sub": o[2], "pl_o_route": o[1], "pl_o_link": route(olink[o[1]])} for o in st[0]["options"]],
        pl_q2=st[1]["q"], pl_sizes=[{"pl_s_title": o[0], "pl_s_key": o[1]} for o in st[1]["options"]],
        pl_q3=st[2]["q"], pl_times=[{"pl_t_title": o[0], "pl_t_note": plan["when"].get(o[1], "")} for o in st[2]["options"]],
        pl_result_label="Your IMS team", pl_said_label="You told us", pl_results=results, pl_cta_label=plan["cta_label"], pl_cta_link="#contact"))
    mods.append(M("awards", aw_eyebrow=aw["eyebrow"], aw_heading=aw["heading"], aw_intro=aw["intro"], aw_photo=img("assets/team-integrator-of-year.jpg", "The IMS team with the 2025 Integrator of the Year award"),
        aw_caption="The IMS team with the 2025 Integrator of the Year award", aw_items=[{"aw_image": img(i[0], i[1]), "aw_title": i[1], "aw_by": i[2]} for i in aw["items"]]))
    q = vo["items"]; q = [q[1]] + [x for n, x in enumerate(q) if n != 1]      # the shortest, sharpest quote leads
    mods.append(M("voices", vo_eyebrow=vo["eyebrow"], vo_heading=vo["heading"], vo_items=[{"vo_quote": i[0], "vo_who": i[1], "vo_role": i[2] if len(i) > 2 else ""} for i in q]))
    mods.append(M("history", hi_eyebrow=story["eyebrow"], hi_heading=story["heading"], hi_intro=story["intro"], hi_photo=img("assets/team-kickoff-2024.jpg", "The IMS team at the 2024 company kickoff"),
        hi_caption="The IMS team at the 2024 company kickoff", hi_items=[{"hi_year": i[0], "hi_title": i[1], "hi_text": i[2]} for i in story["items"]]))
    mods.append(M("offices", of_heading=mp["heading"], of_intro=mp["intro"].split(" One number")[0], of_phone="610-361-1870", of_phone_link="tel:+16103611870", of_phone_label="One number reaches IMS",
        of_cta="Office page", of_items=[{"of_name": i["name"], "of_tag": "Headquarters" if i.get("hq") else "", "of_addr": i.get("sub", ""), "of_link": route(i["href"])} for i in mp["items"]]))
    mods.append(M("faq", fq_eyebrow="Questions", fq_heading=faq["heading"], fq_text="", fq_link_label="All questions", fq_link=route("faq.html"), fq_items=[{"fq_q": i[0], "fq_a": i[1]} for i in faq["items"]]))
    mods.append(M("contact", ct_eyebrow=hero["primary"]["label"], ct_heading=ct["heading"], ct_text=ct["body"], ct_phone="610-361-1870", ct_phone_link="tel:+16103611870", ct_phone_label="Or call",
        ct_note=ct["note"], ct_form_title="", ct_form={"form_id": form, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."}))
    out = ["<!--\n  templateType: page\n  label: IMS index\n  isAvailableForNewContent: false\n-->", '{% extends "../layouts/base.html" %}', "{% block body %}", '<main id="main">',
           '  {% dnd_area "dnd_area" label="Main content" %}']
    for m in mods: out.append(f"    {{% dnd_section %}}\n      {m}\n    {{% end_dnd_section %}}")
    out += ["  {% end_dnd_area %}", "</main>", "{% endblock %}"]
    return "\n".join(out) + "\n"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["fields", "template", "push"])
    ap.add_argument("--portal"); ap.add_argument("--token"); ap.add_argument("--theme"); ap.add_argument("--content"); ap.add_argument("--assets"); ap.add_argument("--form")
    ap.add_argument("--out"); ap.add_argument("--only", nargs="*", default=["css", "modules", "template"]); ap.add_argument("--mods", nargs="*"); ap.add_argument("--page-id")
    a = ap.parse_args()
    if a.cmd == "fields": return write_fields()
    tpl = build_template(json.load(open(a.content)), json.load(open(a.assets)), a.form) if a.content else None
    if a.cmd == "template":
        if a.out: open(a.out, "w").write(tpl)
        else: sys.stdout.write(tpl)
        return
    rs.verify_portal(a.token, a.portal)
    if "css" in a.only:
        css = open(os.path.join(SRC, "css", "quantum-home.css")).read()
        for env in ("draft", "published"): rs.put_file(f"{a.theme}/css/quantum-home.css", a.token, css, env=env)
        print("css pushed", len(css))
    if "modules" in a.only:
        for key in (a.mods or ORDER):
            d = os.path.join(SRC, "modules", f"quantum-home-{key}.module")
            for f in ("meta.json", "fields.json", "module.html", "module.css", "module.js"):
                p = os.path.join(d, f)
                if os.path.exists(p): rs.put_file(f"{a.theme}/modules/quantum-home-{key}.module/{f}", a.token, open(p).read(), env="published")
            print("module pushed", key)
    if "template" in a.only and tpl:
        rs.put_file(f"{a.theme}/templates/ims/index.html", a.token, tpl, env="published"); print("template pushed", len(tpl))
        if a.page_id:
            r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", "-H", "Authorization: Bearer " + a.token,
                                f"https://api.hubapi.com/cms/v3/pages/site-pages/{a.page_id}/draft/push-live"], capture_output=True, text=True)
            print("push-live:", r.stdout)
main()
