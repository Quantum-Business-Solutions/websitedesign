#!/usr/bin/env python3
"""IMS case-study pages: the five award projects, hand-composed.

Pushes the quantum-case-* modules with css/quantum-casep.css, writes a template for each of /work/longwood-reimagined,
/work/us-squash, /work/five-below-medallion-hall, /work/west-chester-learning-stair and /work/whitney-athletic-center in
the client theme, and republishes those five pages. Every section is a drag-and-drop module with editable fields.
Every figure, name and quote comes from the content JSON; the captions and drawing labels restate facts from it.
Portal 51853976 only. Nothing else is touched.

  python3 scripts/ims_casep.py                 push everything and republish the five pages
  python3 scripts/ims_casep.py css             push only the stylesheet
  python3 scripts/ims_casep.py us-squash ...   push modules and stylesheet, then only the named pages
"""
import importlib.util, json, math, os, re, subprocess, sys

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
MODULES = ("hero", "numbers", "gallery", "quote", "scope", "next", "contact", "wall", "acres", "signal", "room", "strip")
ORDER = ["longwood-reimagined", "five-below-medallion-hall", "west-chester-learning-stair", "whitney-athletic-center", "us-squash"]   # newest award first

def secs(slug):
    out = {}
    for s in PAGES[f"work/{slug}.html"]["sections"]:
        out.setdefault(s["type"], []).append(s)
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
    return ('{% dnd_module path="../../modules/quantum-case-' + path + '", width=12,\n      '
            + ",\n      ".join(f"{k}={hl(v)}" for k, v in p.items()) + " %}{% end_dnd_module %}")

def section(call):
    return "    {% dnd_section %}\n      " + call + "\n    {% end_dnd_section %}"

def split_heading(h):
    m = re.match(r"(.*?)<em>(.*?)</em>(.*)$", h)
    return (m.group(1).strip().rstrip(","), (m.group(2) + m.group(3)).strip()) if m else (h, "")

def cap(s):
    return s[:1].upper() + s[1:]

def split_value(v):
    """'100,000+ ft' -> ('100,000+', 'ft'); '23 x 24 ft' -> ('23 × 24', 'ft'). Anything else is kept whole."""
    v = v.replace(" x ", " × ")
    m = re.match(r"^([\d,.+$× ]*\d\+?)\s+(sq ft|ft|ports)$", v)
    return (m.group(1), m.group(2)) if m else (v, "")

def numbers(s):
    """The four figures, from the 'casestudy' metrics or the first 'cards' block (the one headed By the numbers)."""
    if "casestudy" in s:
        return [(k, v, cap(n)) for k, v, n in s["casestudy"][0]["metrics"]]
    out = []
    for v, line in s["cards"][0]["items"]:
        k, _, n = line.partition(": ")
        out.append((k, v, cap(n)))
    return out

def project(s):
    """The brief and the team, from the 'cards' block headed The project."""
    block = next(c for c in s["cards"] if c.get("eyebrow") == "The project")
    return {t: x for t, x in block["items"]}

# what only a designer decides: which photograph, where it is cropped, what the caption says (each restates the content file)
SHOTS = {
    "longwood-reimagined": dict(
        hero=("work-longwood.jpg", "50% 60%", "paper", "left"), badge="ci-2025.png", heading="Longwood Gardens, Kennett Square",
        gallery=[("work-longwood.jpg", "", "The West Conservatory: 32,000 square feet of glass.", "12", "21/9", True, False, 50, 50, 100),
                 ("work-longwood.jpg", "Detail", "Paging and audio are tied to the fountains, with speakers in an operable ceiling.", "5", "4/5", False, False, 37, 50, 100),
                 ("work-longwood.jpg", "Detail", "Built for demanding environmental conditions, without spoiling a single sightline.", "7", "4/3", False, True, 84, 50, 100)]),
    "us-squash": dict(
        hero=("hero-us-squash.jpg", "50% 35%", "navy", "left"), badge="ci-2021.png", heading="The 33rd Street Armory, Philadelphia",
        gallery=[("work-us-squash.jpg", "", "Inside the 1916 armory: 65,000 square feet and 20 courts, every one captured and streamed.", "12", "21/9", True, False, 50, 50, 100),
                 ("room-us-squash.jpg", "", "A meeting room at the national center, looking out over the courts.", "7", "4/3", False, False, 50, 50, 100),
                 ("hero-us-squash.jpg", "", "Lit for the U.S. Open Squash Championships, produced by IMS Event Staging since 2011.", "5", "4/5", False, True, 79, 40, 100)]),
    "five-below-medallion-hall": dict(
        hero=("work-five-below.jpg", "50% 30%", "blue", "left"), badge="ci-2024.png", heading="The Lits Brothers Building, Philadelphia",
        gallery=[("work-five-below.jpg", "", "Medallion Hall, a conference theater in the historic Lits Brothers Building.", "12", "21/9", True, False, 50, 50, 100),
                 ("work-five-below.jpg", "Detail", "Nine pendant speakers and four ceiling microphone arrays cover the tiered seats.", "7", "4/3", False, False, 20, 60, 100),
                 ("work-five-below.jpg", "Detail", "Three 4K laser projectors, against 125-year-old exposed brick.", "5", "4/5", False, True, 90, 40, 100)]),
    "west-chester-learning-stair": dict(
        hero=("work-wcu-video-wall.jpg", "60% 45%", "paper", "left"), badge="ci-2023.png", heading="Science and Engineering Commons Center",
        gallery=[("work-wcu-video-wall.jpg", "Detail", "264 direct-view LED panels, 23 by 24 feet, flanked by wall-mounted column line arrays.", "5", "3/4", False, False, 63, 45, 100),
                 ("hero-video-wall.jpg", "", "Direct-view LED, set flush into the wall.", "7", "4/3", False, True, 70, 50, 100),
                 ("work-wcu-video-wall.jpg", "", "The Learning Stair wall, two stories of LED for teaching, admissions tours, events, live streaming and recording.", "12", "21/9", True, False, 50, 50, 100)]),
    "whitney-athletic-center": dict(
        hero=("work-whitney.jpg", "50% 40%", "navy", "right"), badge="ci-2022.png", heading="University of Delaware, Newark",
        gallery=[("work-whitney.jpg", "", "The West Stadium stands at the Whitney Athletic Center, with the new press box above.", "12", "21/9", True, False, 50, 50, 100),
                 ("work-whitney.jpg", "Detail", "The press box, cabled to broadcast standards.", "6", "3/2", False, False, 42, 22, 175),
                 ("work-whitney.jpg", "Detail", "Every camera position is cabled to the press box and the broadcast truck.", "6", "3/2", False, True, 88, 85, 150)]),
}

def drawing(slug, s):
    hero = s["hero-video"][0]; proj = project(s)
    if slug == "longwood-reimagined":
        # one acre is 43,560 square feet, so 32,000 square feet of glass is a square 86% of an acre's side
        side = round(math.sqrt(32000 / 43560) * 100)
        return M("acres", ac_eyebrow="At garden scale", ac_heading="17 acres, reimagined",
                 ac_text="AV for about 30 rooms and spaces, built to disappear into one of the world's great gardens, which welcomes more than a million guests a year.",
                 ac_tb_a="17 acres and the West Conservatory", ac_tb_b="To scale: one square is one acre",
                 ac_count=17, ac_mark_at=9, ac_mark_side=side, ac_key_a="One acre",
                 ac_key_b="The West Conservatory: 32,000 square feet of glass",
                 ac_desc="Seventeen squares, one for each acre of Longwood Reimagined. One square is filled to show the 32,000 square feet of glass in the West Conservatory, to scale.",
                 ac_rooms_k="Rooms and spaces", ac_rooms=30, ac_rooms_big="About 30",
                 ac_rooms_text="A glass conservatory, classrooms, studios, executive offices, meeting rooms, workshops, dining rooms and a beer garden.",
                 ac_bars_k="Commissioning, compressed", ac_bars_big="10 weeks to 4", ac_bar_a_label="10 weeks", ac_bar_a=10, ac_bar_b_label="4 weeks", ac_bar_b=4,
                 ac_bars_text="Commissioned in time for A Longwood Christmas, 2024.")
    if slug == "us-squash":
        return M("signal", sg_eyebrow="What was installed", sg_heading="Every court, captured and streamed",
                 sg_text="The plans had no AV control room and no central server room. IMS designed a new third-level section to hold both.",
                 sg_tb_a="Signal path, as installed", sg_tb_b="Schematic, not to scale",
                 sg_in_label="Captured", sg_courts=20, sg_courts_title="20 courts", sg_courts_text="Captured and streamed more than 12 hours a day.",
                 sg_in2_title="68 input channels", sg_in2_text="Dante audio.",
                 sg_core_label="Level 3", sg_core_title="Head end and control room", sg_core_text="A new third-level section, designed by IMS.",
                 sg_core_1="SDVoE network", sg_core_2="64 by 64 SDI matrix", sg_core_3="Live scoring overlaid on the video", sg_core_4="Q-SYS processing",
                 sg_out_label="Delivered",
                 sg_desc="A signal path. Twenty courts and 68 Dante audio channels feed the head end and control room on level 3, which delivers to YouTube, a Haivision capture system, more than 40 monitors and up to 110 speakers in 8 spectator zones.",
                 sg_outs=[{"sg_out_title": "YouTube", "sg_out_text": "Live video, with the scoring overlaid.", "sg_out_marks": 0},
                          {"sg_out_title": "Haivision", "sg_out_text": "Capture system.", "sg_out_marks": 0},
                          {"sg_out_title": "40+ monitors", "sg_out_text": "From 43 to 100 inches.", "sg_out_marks": 0},
                          {"sg_out_title": "Up to 110 speakers", "sg_out_text": "In 8 spectator zones.", "sg_out_marks": 8},
                          {"sg_out_title": "Touch panels and iPads", "sg_out_text": "Q-SYS control, so staff run the building from anywhere in it.", "sg_out_marks": 0}])
    if slug == "five-below-medallion-hall":
        items = [(3, "screen", "4K laser projectors", "7,000 lumens."), (3, "monitor", "Confidence monitors", "65-inch."), (1, "monitor", "Latecomer display", ""),
                 (5, "camera", "PTZ cameras", "Auto-tracking, for town hall broadcasts."), (2, "column", "Column arrays", ""), (9, "pendant", "Pendant speakers", ""),
                 (4, "mic", "Ceiling microphone arrays", ""), (13, "tick", "Video inputs", ""), (8, "tick", "Outbound routes", ""),
                 (48, "port", "Network ports", "AV over IP, with Dante.")]
        return M("room", rm_eyebrow="What is in the room", rm_heading="The theater, counted",
                 rm_text="The building's 125-year-old exposed brick and low timber ceilings left almost nowhere to mount anything. This is what IMS fitted in.",
                 rm_tb_a="Equipment schedule, Medallion Hall", rm_tb_b="One mark for each item installed",
                 rm_desc="An equipment schedule for Medallion Hall, with one mark drawn for each item installed.",
                 rm_items=[{"rm_count": c, "rm_glyph": g, "rm_title": t, "rm_note": n} for c, g, t, n in items])
    if slug == "west-chester-learning-stair":
        return M("wall", wl_eyebrow="Drawn to scale", wl_heading="264 panels, 23 by 24 feet",
                 wl_text="Two stories of direct-view LED, at the heart of a new 175,000 square foot science and engineering building that opened in August 2021.",
                 wl_tb_a="Elevation, the Learning Stair wall", wl_tb_b="To scale",
                 wl_width_ft=23, wl_height_ft=24, wl_cols=12, wl_rows=22, wl_w_label="23 ft", wl_h_label="24 ft", wl_count_label="264 direct-view LED panels",
                 wl_figure=True, wl_figure_label="6 ft",
                 wl_desc="An elevation of the Learning Stair video wall drawn to scale: 264 LED panels, 23 feet wide and 24 feet high, beside a six foot figure.",
                 wl_notes=[{"wl_note": "NovaStar controllers and an Analog Way processor"}, {"wl_note": "Four wall-mounted column line arrays, and ceiling speakers on Biamp processing"},
                           {"wl_note": "PTZ cameras and streaming encoders, so lectures and events reach beyond the stair"},
                           {"wl_note": "Wireless presentation, ADA assisted listening and three Crestron touch panels"}])
    if slug == "whitney-athletic-center":
        spaces = ["Lobby", "Offices", "Medical and treatment rooms", "Concourses", "Lounges", "Conference rooms", "Club and bar", "President's suite", "Press and media suites", "Radio rooms"]
        return M("strip", sp_eyebrow="Space by space", sp_heading="90,000 square feet, fitted by one team",
                 sp_text="Athletic, academic and game-day space, with broadcast infrastructure built to meet or exceed the standards of national media outlets, including ESPN.",
                 sp_tb_a="Spaces with AV by IMS", sp_tb_b="In sequence, not to scale",
                 sp_total="90,000 sq ft of new space",
                 sp_desc="Ten kinds of space fitted with AV by IMS, shown as a strip, and the broadcast cabling from every camera position to the press box and the broadcast truck.",
                 sp_run_k="Broadcast-ready cabling", sp_run_a="Every camera position", sp_run_b="Press box", sp_run_and="and", sp_run_c="Broadcast truck",
                 sp_cables="Single-mode fiber, CAT6, Video, Audio",
                 sp_items=[{"sp_name": x} for x in spaces])

def build(slug):
    s = secs(slug); h = s["hero-video"][0]; shot = SHOTS[slug]; proj = project(s); d = s["detail"][0]; w = s["work"][0]; lf = s["leadform"][0]
    a, b = split_heading(h["heading"])
    m = re.match(r"Commercial Integrator, (.*), (\d{4})$", h["eyebrow"]); award, year = m.group(1), m.group(2)
    photo, focus, tone, side = shot["hero"]
    alts = {"work-longwood.jpg": "The new glass conservatory at Longwood Gardens", "work-us-squash.jpg": "Glass squash courts inside the 33rd Street Armory",
            "room-us-squash.jpg": "A meeting room at the U.S. Squash national center, integrated by IMS",
            "hero-us-squash.jpg": "The U.S. Squash national center lit for the U.S. Open Squash Championships",
            "work-five-below.jpg": "Tiered colored seating facing three displays in Medallion Hall",
            "work-wcu-video-wall.jpg": "A two-story LED wall above the dining hall at West Chester University",
            "hero-video-wall.jpg": "A direct-view LED wall set into a timber-lined wall", "work-whitney.jpg": "The West Stadium stands at the Whitney Athletic Center"}
    parts = [section(M("hero", hr_index=f"Winner, {award}, {year}", hr_place=h["note"], hr_heading=a, hr_accent=b, hr_sub=h["subhead"],
                       hr_p_label=h["primary"]["label"], hr_p_link="#contact", hr_s_label=h["secondary"]["label"], hr_s_link=route(h["secondary"]["href"]),
                       hr_photo=img(photo, alts[photo]), hr_focus=focus,
                       hr_badge=img("awards/" + shot["badge"], f"Commercial Integrator Integration Awards {year}, winner"), hr_badge_dark=shot["badge"] == "ci-2021.png",
                       hr_award_k="Winner", hr_award_title=award, hr_award_by=f"Commercial Integrator Integration Awards, {year}", hr_tone=tone, hr_side=side))]
    nums = numbers(s); head = (s.get("casestudy") or s["cards"])[0]
    parts.append(section(M("numbers", nm_eyebrow=head["eyebrow"], nm_heading=head["heading"], nm_brief_label="The brief", nm_brief=proj["The brief"], nm_theme="paper",
                           nm_items=[{"nm_key": k, "nm_value": split_value(v)[0], "nm_unit": split_value(v)[1], "nm_note": n} for k, v, n in nums])))
    parts.append(section(M("gallery", gl_eyebrow="On site", gl_heading=shot["heading"], gl_intro="", gl_theme="ground",
                           gl_items=[{"gl_image": img(k, alts[k] + (", detail" if tag else "")), "gl_tag": tag, "gl_caption": c, "gl_cols": cols, "gl_ratio": ratio,
                                      "gl_bleed": bleed, "gl_drop": drop, "gl_x": x, "gl_y": y, "gl_zoom": z}
                                     for k, tag, c, cols, ratio, bleed, drop, x, y, z in shot["gallery"]])))
    parts.append(section(drawing(slug, s)))
    if "casestudy" in s and s["casestudy"][0].get("quote"):
        who, _, role = s["casestudy"][0]["attribution"].partition(", ")
        parts.append(section(M("quote", qt_eyebrow="The client", qt_quote=s["casestudy"][0]["quote"], qt_who=who, qt_role=role, qt_theme="paper")))
    tech = ", ".join(s["partners"][0]["items"]) if "partners" in s else ""
    parts.append(section(M("scope", sc_eyebrow=d["eyebrow"], sc_heading=d["heading"], sc_text=d["body"],
                           sc_team_label="The team", sc_team=proj.get("The team", ""),
                           sc_tech_label=s["partners"][0]["caption"] if tech else "", sc_tech=tech,
                           sc_serv_label="The three IMS teams behind a project like this",
                           sc_s1_name="Systems Integration", sc_s1_text="Designs and builds it.", sc_s1_link="/services/systems-integration",
                           sc_s2_name="Managed Services", sc_s2_text="Keeps it running.", sc_s2_link="/services/managed-services",
                           sc_s3_name="Event Staging", sc_s3_text="Can run the events in it.", sc_s3_link="/services/event-staging",
                           sc_theme="ground" if "casestudy" in s else "paper",
                           sc_items=[{"sc_item": x} for x in d["bullets"]])))
    nxt = ORDER[(ORDER.index(slug) + 1) % len(ORDER)]
    n = next(i for i in w["items"] if i["href"] == f"work/{nxt}.html")
    parts.append(section(M("next", nx_eyebrow="Next project", nx_title=n["title"], nx_chip=n["chip"], nx_line=n["line"], nx_link=route(n["href"]), nx_cta="See the project",
                           nx_photo={"src": assets[n["image"]], "alt": n["alt"], "loading": "lazy"}, nx_focus=SHOTS[nxt]["hero"][1],
                           nx_all_text=w["intro"], nx_all_label=h["secondary"]["label"], nx_all_link=route(h["secondary"]["href"]))))
    parts.append(section(M("contact", ct_eyebrow="Start a project", ct_heading=lf["heading"], ct_text=lf["body"],
                           ct_phone_label="Or call", ct_phone="610-361-1870", ct_phone_link="tel:+16103611870",
                           ct_form_title=lf["submit"], ct_note=lf["note"],
                           ct_form={"form_id": FORM, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."})))
    return parts

def api(method, p, body=None):
    cmd = ["curl", "-sS", "-X", method, "-H", "Authorization: Bearer " + tok, "-H", "Content-Type: application/json", "https://api.hubapi.com" + p]
    if body is not None:
        cmd += ["-d", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return json.loads(r.stdout) if r.stdout.strip() else {}

def push_assets():
    text = open(os.path.join(SRC, "css", "quantum-casep.css")).read()
    for env in ("published", "draft"):
        rs.put_file(f"{THEME}/css/quantum-casep.css", tok, text, env=env)
    print("pushed css/quantum-casep.css", len(text))

def push_modules():
    for k in MODULES:
        d = os.path.join(SRC, "modules", f"quantum-case-{k}.module")
        for fn in ("meta.json", "fields.json", "module.html", "module.css", "module.js"):
            rs.put_file(f"{THEME}/modules/quantum-case-{k}.module/{fn}", tok, open(os.path.join(d, fn)).read(), env="published")
        print("module pushed:", k)

def main(argv):
    push_assets()
    if argv == ["css"]:
        return
    push_modules()
    for slug in (argv or ORDER):
        name = "work-" + slug
        html = ("<!--\n  templateType: page\n  label: IMS " + name + "\n  isAvailableForNewContent: false\n-->\n"
                '{% extends "../layouts/base.html" %}\n{% block body %}\n<main id="main">\n  {% dnd_area "dnd_area" label="Main content" %}\n'
                + "\n".join(build(slug)) + "\n  {% end_dnd_area %}\n</main>\n{% endblock %}\n")
        rs.put_file(f"{THEME}/templates/ims/{name}.html", tok, html, env="published")
        pid = next(p["id"] for p in api("GET", f"/cms/v3/pages/site-pages?limit=100&slug=work/{slug}")["results"] if p["slug"] == f"work/{slug}")
        api("POST", f"/cms/v3/pages/site-pages/{pid}/draft/push-live")
        print("template written and page republished:", name, len(html), "chars, page", pid)

if __name__ == "__main__":
    main(sys.argv[1:])
