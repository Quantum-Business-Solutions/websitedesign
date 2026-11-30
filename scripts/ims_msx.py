#!/usr/bin/env python3
"""IMS Managed Services flagship page (/services/managed-services), rebuilt for enterprise buyers.

Writes the quantum-msx-* modules and css/quantum-msx.css into the theme source, pushes them to the client theme,
writes templates/ims/services-managed-services.html and republishes page 229039310350. Portal 51853976 only.

Every section is a drag-and-drop module with prefixed, editable fields. The hero is the existing quantum-cine-hero
(its video fields are left empty here; set ch_video, ch_video_small and ch_poster with --video/--video-small/--poster
or in the page editor). The FAQ and contact sections reuse quantum-home-faq and quantum-home-contact unchanged.

Every statement on the page traces to the content file or to imsts.com. Nothing here invents an SLA, a response
time, an uptime figure, a tier name, a price or a customer. The two schematics carry labels only, no values.

  python3 scripts/ims_msx.py                 # build, push, republish
  python3 scripts/ims_msx.py --dry           # write the theme source and print the template, push nothing
"""
import argparse, importlib.util, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)

ap = argparse.ArgumentParser()
ap.add_argument("--dry", action="store_true")
ap.add_argument("--video", default="")
ap.add_argument("--video-small", default="")
ap.add_argument("--poster", default="")
args = ap.parse_args()

PORTAL, THEME, PAGE_ID = "51853976", "IMS Technology Services - Showcase", "229039310350"
SCR = "/tmp/claude-0/-home-user/f660d863-dae3-5b14-91db-e613c44bbfde/scratchpad"
SRC = os.path.join(os.path.dirname(HERE), "themes", "source", "Quantum Showcase")
HUB = "https://51853976.fs1.hubspotusercontent-na1.net/hubfs/51853976/ims-site"

content = json.load(open(f"{SCR}/ims-technology-services.content.json"))
assets = json.load(open(f"{SCR}/asset_urls.json"))
FORM = open(f"{SCR}/form_id.txt").read().strip()
PAGES = {p["file"]: p for p in content["pages"]}
page = PAGES["services/managed-services.html"]
sec = {}
for s in page["sections"]:
    sec.setdefault(s["type"], s)


def img(key, alt):
    return {"src": assets["assets/" + key], "alt": alt, "loading": "lazy"}


# ------------------------------------------------------------------ module definitions
def T(n, label):
    return {"id": n, "name": n, "label": label, "type": "text", "default": "", "required": False, "locked": False}


def I(n, label):
    return {"id": n, "name": n, "label": label, "type": "image", "default": {"src": "", "alt": "", "loading": "lazy"},
            "required": False, "locked": False, "responsive": True, "resizable": True, "show_loading": False}


def G(n, label, mx, children):
    return {"id": n, "name": n, "label": label, "type": "group", "required": False, "locked": False, "default": [],
            "occurrence": {"min": 0, "max": mx}, "children": children}


CSS = "{{ require_css(get_asset_url('../../css/quantum-msx.css')) }}\n"

MODULES = {
    "trust": ("Managed Services: trust strip", [
        T("tr_aria", "Screen-reader name for the strip"),
        G("tr_items", "Facts", 6, [T("tr_kicker", "Small label"), T("tr_value", "Headline"), T("tr_note", "Line under it"),
                                   I("tr_badge", "Badge (optional)")]),
    ], CSS + """<section class="mx mx-tr"{% if module.tr_aria %} aria-label="{{ module.tr_aria }}"{% endif %}><div class="mx-in">
  <ul class="mx-tr-row">{% for it in module.tr_items %}<li{% if it.tr_badge.src %} class="has-badge"{% endif %}>{% if it.tr_kicker %}<span class="mx-tr-k">{{ it.tr_kicker }}</span>{% endif %}<b>{{ it.tr_value }}</b>{% if it.tr_note %}<em>{{ it.tr_note }}</em>{% endif %}{% if it.tr_badge.src %}<img class="mx-tr-badge" src="{{ it.tr_badge.src }}" alt="{{ it.tr_badge.alt }}" loading="lazy" width="52" height="44">{% endif %}</li>{% endfor %}</ul>
</div></section>
"""),

    "loop": ("Managed Services: the closed loop (animated)", [
        T("lp_eyebrow", "Eyebrow"), T("lp_head", "Heading"), T("lp_head_accent", "Heading, accent part"), T("lp_intro", "Intro"),
        T("lp_core", "Line in the middle of the loop"), T("lp_core_note", "Small line under it"),
        T("lp_foot", "Closing sentence"), T("lp_link_label", "Link label"), T("lp_link", "Link"),
        G("lp_steps", "Steps (six, in order)", 6, [T("lp_step", "Step"), T("lp_step_text", "What happens")]),
    ], CSS + """<section class="mx mx-dark mx-lp" id="closed-loop"><div class="mx-in">
  <div class="mx-head">
    <div class="mx-head-main">{% if module.lp_eyebrow %}<p class="mx-eyebrow">{{ module.lp_eyebrow }}</p>{% endif %}<h2 class="mx-h2">{{ module.lp_head }}{% if module.lp_head_accent %} <span>{{ module.lp_head_accent }}</span>{% endif %}</h2></div>
    {% if module.lp_intro %}<p class="mx-head-side">{{ module.lp_intro }}</p>{% endif %}
  </div>
  <div class="mx-lp-loop">
    <span class="mx-lp-track" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><span class="mx-lp-pulse"></span></span>
    <ol class="mx-lp-steps">{% for s in module.lp_steps %}<li class="mx-lp-step"><span class="mx-lp-dot" aria-hidden="true">0{{ loop.index }}</span><div class="mx-lp-copy"><h3>{{ s.lp_step }}</h3>{% if s.lp_step_text %}<p>{{ s.lp_step_text }}</p>{% endif %}</div></li>{% endfor %}</ol>
    {% if module.lp_core %}<div class="mx-lp-core"><div><b>{{ module.lp_core }}</b>{% if module.lp_core_note %}<span>{{ module.lp_core_note }}</span>{% endif %}</div></div>{% endif %}
  </div>
  {% if module.lp_foot or module.lp_link_label %}<div class="mx-lp-foot">{% if module.lp_foot %}<p>{{ module.lp_foot }}</p>{% endif %}{% if module.lp_link_label %}<a class="mx-link" href="{{ module.lp_link }}">{{ module.lp_link_label }}</a>{% endif %}</div>{% endif %}
</div></section>
"""),

    "signal": ("Managed Services: what leadership sees (schematic)", [
        T("sg_eyebrow", "Eyebrow"), T("sg_head", "Heading"), T("sg_head_accent", "Heading, accent part"), T("sg_intro", "Intro"),
        T("sg_tag1", "Stage 1 label"), T("sg_src_title", "Stage 1 title"), T("sg_src_text", "Stage 1 text"),
        T("sg_tag2", "Stage 2 label"), T("sg_core_title", "Stage 2 title"), T("sg_core_text", "Stage 2 text"),
        T("sg_tag3", "Stage 3 label"), T("sg_tag4", "Stage 4 label"),
        T("sg_note", "Honesty note under the schematic"), T("sg_link_label", "Link label"), T("sg_link", "Link"),
        G("sg_parts", "Stage 2: what the platform pairs", 4, [T("sg_part", "Part")]),
        G("sg_outs", "Stage 3: what you receive", 4, [T("sg_out", "Output"), T("sg_out_text", "Line (optional)")]),
        G("sg_acts", "Stage 4: what leadership does with it", 4, [T("sg_act", "Decision"), T("sg_act_text", "Line")]),
    ], CSS + """<section class="mx mx-sg" id="reporting"><div class="mx-in">
  <div class="mx-head">
    <div class="mx-head-main">{% if module.sg_eyebrow %}<p class="mx-eyebrow">{{ module.sg_eyebrow }}</p>{% endif %}<h2 class="mx-h2">{{ module.sg_head }}{% if module.sg_head_accent %} <span>{{ module.sg_head_accent }}</span>{% endif %}</h2></div>
    {% if module.sg_intro %}<p class="mx-head-side">{{ module.sg_intro }}</p>{% endif %}
  </div>
  <div class="mx-sg-flow">
    <div class="mx-sg-stage"><p class="mx-sg-tag"><b>01</b>{{ module.sg_tag1 }}</p><div class="mx-sg-box"><div class="mx-sg-rooms" aria-hidden="true">{% for n in range(0,12) %}<i style="--r:{{ n }}"></i>{% endfor %}</div><h3>{{ module.sg_src_title }}</h3>{% if module.sg_src_text %}<p>{{ module.sg_src_text }}</p>{% endif %}</div></div>
    <div class="mx-sg-stage"><p class="mx-sg-tag"><b>02</b>{{ module.sg_tag2 }}</p><div class="mx-sg-box is-core"><h3>{{ module.sg_core_title }}</h3>{% if module.sg_core_text %}<p>{{ module.sg_core_text }}</p>{% endif %}{% if module.sg_parts %}<ul class="mx-sg-parts">{% for p in module.sg_parts %}<li>{{ p.sg_part }}</li>{% endfor %}</ul>{% endif %}</div></div>
    <div class="mx-sg-stage"><p class="mx-sg-tag"><b>03</b>{{ module.sg_tag3 }}</p><ul class="mx-sg-list">{% for o in module.sg_outs %}<li><b>{{ o.sg_out }}</b>{% if o.sg_out_text %}<span>{{ o.sg_out_text }}</span>{% endif %}</li>{% endfor %}</ul></div>
    <div class="mx-sg-stage"><p class="mx-sg-tag"><b>04</b>{{ module.sg_tag4 }}</p><ul class="mx-sg-list">{% for a in module.sg_acts %}<li><b>{{ a.sg_act }}</b>{% if a.sg_act_text %}<span>{{ a.sg_act_text }}</span>{% endif %}</li>{% endfor %}</ul></div>
  </div>
  {% if module.sg_note or module.sg_link_label %}<div class="mx-sg-foot">{% if module.sg_note %}<p>{{ module.sg_note }}</p>{% endif %}{% if module.sg_link_label %}<a class="mx-link" href="{{ module.sg_link }}">{{ module.sg_link_label }}</a>{% endif %}</div>{% endif %}
</div></section>
"""),

    "versus": ("Managed Services: reactive or managed", [
        T("vs_eyebrow", "Eyebrow"), T("vs_head", "Heading"), T("vs_head_accent", "Heading, accent part"), T("vs_intro", "Intro"),
        T("vs_a_title", "Left column title"), T("vs_a_text", "Left column line"),
        T("vs_b_title", "Right column title"), T("vs_b_text", "Right column line"),
        G("vs_rows", "Rows", 8, [T("vs_topic", "Topic"), T("vs_before", "Left: reactive"), T("vs_after", "Right: managed")]),
    ], CSS + """<section class="mx mx-vs"><div class="mx-in">
  <div class="mx-head">
    <div class="mx-head-main">{% if module.vs_eyebrow %}<p class="mx-eyebrow">{{ module.vs_eyebrow }}</p>{% endif %}<h2 class="mx-h2">{{ module.vs_head }}{% if module.vs_head_accent %} <span>{{ module.vs_head_accent }}</span>{% endif %}</h2></div>
    {% if module.vs_intro %}<p class="mx-head-side">{{ module.vs_intro }}</p>{% endif %}
  </div>
  <div class="mx-vs-table">
    <div class="mx-vs-row is-head"><div class="mx-vs-topic"></div><div class="mx-vs-a"><h3>{{ module.vs_a_title }}</h3>{% if module.vs_a_text %}<p>{{ module.vs_a_text }}</p>{% endif %}</div><div class="mx-vs-b"><h3>{{ module.vs_b_title }}</h3>{% if module.vs_b_text %}<p>{{ module.vs_b_text }}</p>{% endif %}</div></div>
    {% for r in module.vs_rows %}<div class="mx-vs-row"><div class="mx-vs-topic">{{ r.vs_topic }}</div><div class="mx-vs-a"><span class="mx-vs-who">{{ module.vs_a_title }}</span><span class="mx-sr">{{ module.vs_a_title }}: </span>{{ r.vs_before }}</div><div class="mx-vs-b"><span class="mx-vs-who">{{ module.vs_b_title }}</span><span class="mx-sr">{{ module.vs_b_title }}: </span>{{ r.vs_after }}</div></div>{% endfor %}
  </div>
</div></section>
"""),

    "engage": ("Managed Services: ways to engage", [
        T("en_eyebrow", "Eyebrow"), T("en_head", "Heading"), T("en_head_accent", "Heading, accent part"), T("en_intro", "Intro"),
        I("en_image", "Photograph"), T("en_caption", "Photo caption"),
        G("en_items", "Ways to engage", 6, [T("en_title", "Title"), T("en_text", "Description"),
                                            T("en_tags", "Included (separate with commas)"),
                                            T("en_link_label", "Link label (optional)"), T("en_link", "Link")]),
    ], CSS + """<section class="mx mx-en" id="engage"><div class="mx-in mx-en-grid">
  <div class="mx-en-side">
    {% if module.en_eyebrow %}<p class="mx-eyebrow">{{ module.en_eyebrow }}</p>{% endif %}
    <h2 class="mx-h2">{{ module.en_head }}{% if module.en_head_accent %} <span>{{ module.en_head_accent }}</span>{% endif %}</h2>
    {% if module.en_intro %}<p class="mx-en-intro">{{ module.en_intro }}</p>{% endif %}
    {% if module.en_image.src %}<figure class="mx-en-fig"><img src="{{ module.en_image.src }}" alt="{{ module.en_image.alt }}" loading="lazy">{% if module.en_caption %}<figcaption class="mx-cap">{{ module.en_caption }}</figcaption>{% endif %}</figure>{% endif %}
  </div>
  <ol class="mx-en-list">{% for it in module.en_items %}<li class="mx-en-item"><span class="mx-en-n" aria-hidden="true">0{{ loop.index }}</span><div><h3>{{ it.en_title }}</h3>{% if it.en_text %}<p>{{ it.en_text }}</p>{% endif %}{% if it.en_tags %}<ul class="mx-en-tags">{% for t in it.en_tags|split(',') %}{% if t|trim %}<li>{{ t|trim }}</li>{% endif %}{% endfor %}</ul>{% endif %}{% if it.en_link_label %}<a class="mx-link" href="{{ it.en_link }}">{{ it.en_link_label }}</a>{% endif %}</div></li>{% endfor %}</ol>
</div></section>
"""),

    "team": ("Managed Services: the team that built the room", [
        T("tm_eyebrow", "Eyebrow"), T("tm_head", "Heading"), T("tm_head_accent", "Heading, accent part"), T("tm_intro", "Intro"),
        I("tm_image", "Photograph"), T("tm_caption", "Photo caption"),
        G("tm_steps", "Stages", 4, [T("tm_unit", "Business unit"), T("tm_stage", "Stage"), T("tm_stage_text", "Line"),
                                    T("tm_on", "Highlight this stage? (yes or leave empty)")]),
    ], CSS + """<section class="mx mx-dark mx-tm"><div class="mx-in">
  <div class="mx-head">
    <div class="mx-head-main">{% if module.tm_eyebrow %}<p class="mx-eyebrow">{{ module.tm_eyebrow }}</p>{% endif %}<h2 class="mx-h2">{{ module.tm_head }}{% if module.tm_head_accent %} <span>{{ module.tm_head_accent }}</span>{% endif %}</h2></div>
    {% if module.tm_intro %}<p class="mx-head-side">{{ module.tm_intro }}</p>{% endif %}
  </div>
  {% if module.tm_image.src %}<figure class="mx-tm-fig"><img src="{{ module.tm_image.src }}" alt="{{ module.tm_image.alt }}" loading="lazy">{% if module.tm_caption %}<figcaption class="mx-cap">{{ module.tm_caption }}</figcaption>{% endif %}</figure>{% endif %}
  {% if module.tm_steps %}<ol class="mx-tm-line">{% for s in module.tm_steps %}<li{% if s.tm_on %} class="is-on"{% endif %}><span>{{ s.tm_unit }}</span><b>{{ s.tm_stage }}</b>{% if s.tm_stage_text %}<em>{{ s.tm_stage_text }}</em>{% endif %}</li>{% endfor %}</ol>{% endif %}
</div></section>
"""),

    "proof": ("Managed Services: proof (awards, quotes, projects)", [
        T("pf_eyebrow", "Eyebrow"), T("pf_head", "Heading"), T("pf_head_accent", "Heading, accent part"), T("pf_intro", "Intro"),
        T("pf_work_title", "Projects heading"), T("pf_link_label", "Projects link label"), T("pf_link", "Projects link"),
        G("pf_marks", "Recognition", 3, [I("pf_mark_image", "Badge"), T("pf_mark", "Award"), T("pf_mark_text", "Who gave it, and when")]),
        G("pf_quotes", "Customer quotes (stacked)", 4, [T("pf_quote", "Quote"), T("pf_who", "Organization"), T("pf_role", "What IMS did for them")]),
        G("pf_work", "Award projects", 3, [T("pf_w_title", "Project"), T("pf_w_chip", "Award"), T("pf_w_line", "One line"),
                                         T("pf_w_link", "Link"), I("pf_w_image", "Photograph")]),
    ], CSS + """<section class="mx mx-pf" id="proof"><div class="mx-in">
  <div class="mx-head">
    <div class="mx-head-main">{% if module.pf_eyebrow %}<p class="mx-eyebrow">{{ module.pf_eyebrow }}</p>{% endif %}<h2 class="mx-h2">{{ module.pf_head }}{% if module.pf_head_accent %} <span>{{ module.pf_head_accent }}</span>{% endif %}</h2></div>
    {% if module.pf_intro %}<p class="mx-head-side">{{ module.pf_intro }}</p>{% endif %}
  </div>
  {% if module.pf_marks %}<ul class="mx-pf-marks">{% for m in module.pf_marks %}<li>{% if m.pf_mark_image.src %}<img src="{{ m.pf_mark_image.src }}" alt="{{ m.pf_mark_image.alt }}" loading="lazy" width="84" height="84">{% endif %}<div><b>{{ m.pf_mark }}</b>{% if m.pf_mark_text %}<span>{{ m.pf_mark_text }}</span>{% endif %}</div></li>{% endfor %}</ul>{% endif %}
  {% if module.pf_quotes %}<div class="mx-pf-quotes">{% for q in module.pf_quotes %}<figure class="mx-pf-q"><blockquote><p>&ldquo;{{ q.pf_quote }}&rdquo;</p></blockquote><figcaption><b>{{ q.pf_who }}</b>{% if q.pf_role %}<span>{{ q.pf_role }}</span>{% endif %}</figcaption></figure>{% endfor %}</div>{% endif %}
  {% if module.pf_work %}<div class="mx-pf-work-head">{% if module.pf_work_title %}<h3>{{ module.pf_work_title }}</h3>{% endif %}{% if module.pf_link_label %}<a class="mx-link" href="{{ module.pf_link }}">{{ module.pf_link_label }}</a>{% endif %}</div>
  <ul class="mx-pf-work">{% for w in module.pf_work %}<li><a href="{{ w.pf_w_link }}">{% if w.pf_w_image.src %}<span class="mx-pf-img"><img src="{{ w.pf_w_image.src }}" alt="{{ w.pf_w_image.alt }}" loading="lazy"></span>{% endif %}{% if w.pf_w_chip %}<span class="mx-pf-chip">{{ w.pf_w_chip }}</span>{% endif %}<strong>{{ w.pf_w_title }}</strong>{% if w.pf_w_line %}<em>{{ w.pf_w_line }}</em>{% endif %}</a></li>{% endfor %}</ul>{% endif %}
</div></section>
"""),
}

for key, (label, fields, html) in MODULES.items():
    d = os.path.join(SRC, "modules", f"quantum-msx-{key}.module")
    os.makedirs(d, exist_ok=True)
    meta = {"global": False, "content_types": ["LANDING_PAGE", "SITE_PAGE"], "host_template_types": ["PAGE"],
            "label": label, "is_available_for_new_content": True}
    open(os.path.join(d, "meta.json"), "w").write(json.dumps(meta, indent=2))
    open(os.path.join(d, "fields.json"), "w").write(json.dumps(fields, indent=2))
    open(os.path.join(d, "module.html"), "w").write(html)
    open(os.path.join(d, "module.css"), "w").write("/* styles live in css/quantum-msx.css */\n")


# ------------------------------------------------------------------ the page
def hl(v):
    return json.dumps(v, ensure_ascii=False).replace("{%", "{ %").replace("{{", "{ {")


def M(path, **p):
    return ('{% dnd_module path="../../modules/quantum-' + path + '", width=12,\n      '
            + ",\n      ".join(f"{k}={hl(v)}" for k, v in p.items()) + " %}{% end_dnd_module %}")


cards = dict((i[0], i[1]) for i in sec["cards"]["items"])
ba = sec["beforeafter"]
quotes = {i[1]: i for i in sec["testimonials"]["items"]}
work = {i["title"]: i for i in sec["work"]["items"]}
faq = dict(sec["faq"]["items"])
home_faq = dict(next(s for s in PAGES["index.html"]["sections"] if s["type"] == "faq")["items"])
avaas_faq = dict(next(s for s in PAGES["services/avaas.html"]["sections"] if s["type"] == "faq")["items"])
lf = sec["leadform"]


def wk(title, short, alt):
    w = work[title]
    return {"pf_w_title": short, "pf_w_chip": "Commercial Integrator, " + w["chip"], "pf_w_line": w["line"],
            "pf_w_link": "/" + w["href"].replace(".html", ""), "pf_w_image": img(w["image"].replace("assets/", ""), alt)}


def q(org):
    t = quotes[org]
    return {"pf_quote": t[0], "pf_who": t[1], "pf_role": t[2]}


parts = [
    # 1. hero: existing cinematic hero. Video fields stay empty until the film is ready; the slides are the fallback.
    M("cine-hero", ch_eyebrow="Managed Services",
      ch_line1="We do not install AV", ch_line2="and leave.", ch_line3="We run it.",
      ch_subhead="A proactive managed services model that keeps every room ready before it is needed, and accountable to leadership long after install day.",
      ch_p_label="Talk to IMS", ch_p_link="#contact", ch_s_label="See how it runs", ch_s_link="#closed-loop",
      ch_note="Monitored 24/7/365",
      ch_video=args.video, ch_video_small=args.video_small, ch_poster=args.poster,
      ch_slides=[
          {"ch_image": img("room-conference.jpg", "A conference room with its display on and the table set, an IMS project"),
           "ch_caption": "Conference room, IMS project photography", "ch_focus": "center"},
          {"ch_image": img("svc-ms-lobby.jpg", "Large displays in an open office commons, an IMS project"),
           "ch_caption": "Workplace commons and displays, IMS project photography", "ch_focus": "center"},
          {"ch_image": img("svc-managed-services.jpg", "Two wall displays showing the IMS Technology Services mark in a meeting room"),
           "ch_caption": "Meeting room displays, IMS project photography", "ch_focus": "left"},
          {"ch_image": img("svc-avaas.jpg", "A lobby display in a corporate office, an IMS project"),
           "ch_caption": "Corporate lobby display, IMS project photography", "ch_focus": "right"},
      ]),

    # 2. trust strip
    M("msx-trust", tr_aria="IMS Managed Services at a glance",
      tr_items=[
          {"tr_kicker": "Monitoring", "tr_value": "24/7/365", "tr_note": "Tiers that match coverage to what is mission-critical", "tr_badge": {"src": "", "alt": ""}},
          {"tr_kicker": "Platform", "tr_value": "4Sight", "tr_note": "Our proprietary monitoring and reporting platform", "tr_badge": {"src": "", "alt": ""}},
          {"tr_kicker": "Security", "tr_value": "ISO/IEC 27001", "tr_note": "27001:2022 certified, June 2026", "tr_badge": {"src": "", "alt": ""}},
          {"tr_kicker": "AVIXA", "tr_value": "APEX", "tr_note": "AV Provider of Excellence",
           "tr_badge": {"src": HUB + "/brand-hires/avixa-apex.jpeg", "alt": "AVIXA APEX Audiovisual Provider of Excellence badge", "loading": "lazy"}},
          {"tr_kicker": "InfoComm", "tr_value": "Diamond", "tr_note": "Diamond level certification", "tr_badge": {"src": "", "alt": ""}},
          {"tr_kicker": "SCN", "tr_value": "Top 50", "tr_note": "Systems Integrators 2023, 2024 and 2025", "tr_badge": {"src": "", "alt": ""}},
      ]),

    # 3. the closed loop
    M("msx-loop", lp_eyebrow="How IMS runs a room", lp_head="A closed loop,", lp_head_accent="not a ticket queue.",
      lp_intro="IMS runs the room after it is installed, so it is ready before anyone walks in. Six steps, one accountable owner, and the last step feeds the first.",
      lp_core="Ready before anyone walks in", lp_core_note="One contract. One accountable IMS team.",
      lp_foot="Most AV programs are built to succeed on day one, not day one thousand. This one is built for day one thousand.",
      lp_link_label="Talk to IMS", lp_link="#contact",
      lp_steps=[
          {"lp_step": "Monitor", "lp_step_text": "Rooms are watched around the clock, 24/7/365, with tiers that match coverage to what is mission-critical."},
          {"lp_step": "Detect", "lp_step_text": "4Sight finds a problem proactively, not when someone walks in to use the room."},
          {"lp_step": "Resolve", "lp_step_text": "Automatic Issue (AI) Resolution pairs automated detection with an IMS service team. Most issues are caught and resolved before a meeting starts."},
          {"lp_step": "Report", "lp_step_text": "4Sight turns AV into usage data, health analytics and trend reports."},
          {"lp_step": "Recommend", "lp_step_text": "What the data shows becomes advice leadership can act on."},
          {"lp_step": "Refresh", "lp_step_text": "Lifecycle and budget planning are built into the model, so equipment is renewed on a plan and rooms stay current."},
      ]),

    # 4. what leadership sees
    M("msx-signal", sg_eyebrow="What leadership sees", sg_head="AV you can", sg_head_accent="report on.",
      sg_intro=cards["Reporting with 4Sight"] + " Reporting becomes a record, not a status update.",
      sg_tag1="Source", sg_src_title="Your installed AV", sg_src_text="Rooms and digital signage, monitored continuously, 24/7/365.",
      sg_tag2="Platform", sg_core_title="4Sight", sg_core_text="Our proprietary monitoring platform. It pairs automated detection with an IMS service team.",
      sg_tag3="What you receive", sg_tag4="What leadership decides",
      sg_note="A schematic of how reporting flows through 4Sight. It is not a screenshot and shows no customer data.",
      sg_link_label="Ask IMS about 4Sight", sg_link="#contact",
      sg_parts=[{"sg_part": "Automated detection"}, {"sg_part": "Automatic Issue (AI) Resolution"}, {"sg_part": "An IMS service team"}],
      sg_outs=[{"sg_out": "Usage data", "sg_out_text": ""}, {"sg_out": "Health analytics", "sg_out_text": ""}, {"sg_out": "Trend reports", "sg_out_text": ""}],
      sg_acts=[{"sg_act": "Recommendations", "sg_act_text": "What the data shows becomes advice leadership can act on."},
               {"sg_act": "Lifecycle and budget", "sg_act_text": "Planning is built into the model, not started after something breaks."},
               {"sg_act": "Refresh", "sg_act_text": "Equipment is renewed on a plan, so rooms stay current."}]),

    # 5. reactive or managed
    M("msx-versus", vs_eyebrow=ba.get("eyebrow", ""), vs_head="Reactive AV,", vs_head_accent="or AV that is managed.", vs_intro="",
      vs_a_title=ba["before"]["title"], vs_a_text=ba["before"]["body"],
      vs_b_title=ba["after"]["title"], vs_b_text=ba["after"]["body"],
      vs_rows=[{"vs_topic": t, "vs_before": b, "vs_after": a} for t, b, a in zip(
          ["When a room fails", "Getting it fixed", "Planning the refresh", "Reporting"], ba["before"]["items"], ba["after"]["items"])]),

    # 6. four ways to engage
    M("msx-engage", en_eyebrow="Four ways to engage", en_head="Choose how much", en_head_accent="IMS runs.",
      en_intro="Start with support, add reporting, embed specialists or move the whole estate to one operating cost. The scope of every engagement is agreed in writing before we begin.",
      en_image=img("svc-ms-lobby.jpg", "Large displays in an open office commons, an IMS project"),
      en_caption="Workplace commons and displays. IMS project photography.",
      en_items=[
          {"en_title": "Service and support", "en_text": cards["Service and support"],
           "en_tags": "Support and maintenance, Critical meeting support, Remote monitoring, Digital signage", "en_link_label": "", "en_link": ""},
          {"en_title": "Reporting with 4Sight", "en_text": cards["Reporting with 4Sight"],
           "en_tags": "Usage data, Health analytics, Trend reports, Automatic Issue (AI) Resolution", "en_link_label": "", "en_link": ""},
          {"en_title": "Staff augmentation", "en_text": cards["Staff augmentation"],
           "en_tags": "Onsite or remote, Embedded or event-based, Defined scope and escalation, IMS oversight", "en_link_label": "", "en_link": ""},
          {"en_title": "AV as a Service", "en_text": cards["AV as a Service"] + " Technology becomes an operating cost, not a capital event.",
           "en_tags": "CapEx, Hybrid AVaaS, Full AV as a Service, Embedded staff", "en_link_label": "How AV as a Service works", "en_link": "/services/avaas"},
      ]),

    # 7. the team that built the room runs it
    M("msx-team", tm_eyebrow="One IMS", tm_head="The team that built the room", tm_head_accent="runs it.",
      tm_intro="One company designs, installs, monitors and stages, so nothing is lost in a handoff. One contract and a single point of accountability, with rooms watched 24/7/365 by the people who installed them.",
      tm_image=img("team-integrator-of-year.jpg", "The IMS team gathered at headquarters with the 2025 Integrator of the Year award"),
      tm_caption="The IMS team with the 2025 Integrator of the Year award.",
      tm_steps=[
          {"tm_unit": "Systems Integration", "tm_stage": "Design", "tm_stage_text": "Goals first, then the design.", "tm_on": ""},
          {"tm_unit": "Systems Integration", "tm_stage": "Build", "tm_stage_text": "Installed by the same company.", "tm_on": ""},
          {"tm_unit": "Managed Services", "tm_stage": "Run", "tm_stage_text": "Monitored, supported, reported on and refreshed.", "tm_on": "yes"},
          {"tm_unit": "Event Staging", "tm_stage": "Stage", "tm_stage_text": "The show, in a room we know.", "tm_on": ""},
      ]),

    # 8. proof
    M("msx-proof", pf_eyebrow="On the record", pf_head="Recognized by the industry.", pf_head_accent="Judged by the room.",
      pf_intro="Every award named with who gave it and for what, and customers in their own words.",
      pf_work_title="Award projects, integrated by IMS", pf_link_label="The full record", pf_link="/why-ims",
      pf_marks=[
          {"pf_mark_image": {"src": assets["assets/awards/integrator-of-the-year-2025.png"], "alt": "Integrator of the Year 2025 logo", "loading": "lazy"},
           "pf_mark": "Integrator of the Year, 2025", "pf_mark_text": "NSCA, Commercial Integrator and Security Sales & Integration"},
          {"pf_mark_image": {"src": assets["assets/awards/scn-top50-2025.png"], "alt": "SCN Top 50 Systems Integrators 2025 logo", "loading": "lazy"},
           "pf_mark": "SCN Top 50 Systems Integrators", "pf_mark_text": "2023, 2024 and 2025"},
          {"pf_mark_image": {"src": HUB + "/brand-hires/avixa-apex.jpeg", "alt": "AVIXA APEX Audiovisual Provider of Excellence badge", "loading": "lazy"},
           "pf_mark": "AVIXA APEX and ISO/IEC 27001:2022", "pf_mark_text": "AV Provider of Excellence, InfoComm Diamond level certification, and certified information security management"},
      ],
      pf_quotes=[q("Saint Joseph's University"), q("Clinical Immunology Society"), q("ECOG-ACRIN Cancer Research Group")],
      pf_work=[
          wk("Medallion Hall, Five Below headquarters", "Medallion Hall, Five Below headquarters", "Tiered colored seating facing three displays in Medallion Hall"),
          wk("Longwood Reimagined, Longwood Gardens", "Longwood Reimagined, Longwood Gardens", "The new glass conservatory at Longwood Gardens"),
          wk("U.S. Squash national center, Philadelphia", "U.S. Squash national center, Philadelphia", "Glass squash courts inside the 33rd Street Armory"),
      ]),

    # 9. questions (existing module, carries FAQPage schema)
    M("home-faq", fq_eyebrow="Questions", fq_heading=sec["faq"]["heading"],
      fq_text="What IT, facilities and procurement ask before a managed AV agreement.", fq_link_label="All questions", fq_link="/faq",
      fq_items=[{"fq_q": a, "fq_a": b} for a, b in [
          ("What does a managed AV program include?", faq["What does a managed AV program include?"]),
          ("What is 4Sight?", faq["What is 4Sight?"]),
          ("Can you manage rooms another integrator installed?", faq["Can you manage rooms another integrator installed?"]),
          ("Which certifications does IMS hold?", home_faq["Which certifications does IMS hold?"].replace("APEx", "APEX")),
          ("With AV as a Service, what does the monthly payment include?", avaas_faq["What does the monthly payment include?"]),
          ("Is it only for large enterprises?", faq["Is it only for large enterprises?"]),
      ]]),

    # 10. contact (existing module, working form)
    M("home-contact", ct_eyebrow="Talk to IMS", ct_heading="Tell us about your rooms.",
      ct_text=lf["body"], ct_phone=content["brand"]["phone"], ct_phone_link=content["brand"]["phone_href"], ct_phone_label="Or call IMS",
      ct_note=lf["note"], ct_form_title="Start the conversation",
      ct_form={"form_id": FORM, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."}),
]

html = ("<!--\n  templateType: page\n  label: IMS services-managed-services\n  isAvailableForNewContent: false\n-->\n"
        '{% extends "../layouts/base.html" %}\n{% block body %}\n<main id="main">\n  {% dnd_area "dnd_area" label="Main content" %}\n'
        + "\n".join("    {% dnd_section %}\n      " + c + "\n    {% end_dnd_section %}" for c in parts)
        + "\n  {% end_dnd_area %}\n</main>\n{% endblock %}\n")

if args.dry:
    print(html)
    sys.exit(0)

tok = os.environ["IMS_HUBSPOT_TOKEN"]
rs.verify_portal(tok, PORTAL)

css = open(os.path.join(SRC, "css", "quantum-msx.css")).read()
for env in ("published", "draft"):
    rs.put_file(f"{THEME}/css/quantum-msx.css", tok, css, env=env)
print("css pushed:", len(css), "chars")

for key in MODULES:
    d = os.path.join(SRC, "modules", f"quantum-msx-{key}.module")
    for fn in ("meta.json", "fields.json", "module.html", "module.css"):
        rs.put_file(f"{THEME}/modules/quantum-msx-{key}.module/{fn}", tok, open(os.path.join(d, fn)).read(), env="published")
    print("module pushed: quantum-msx-" + key)

rs.put_file(f"{THEME}/templates/ims/services-managed-services.html", tok, html, env="published")
print("template written:", len(html), "chars")

r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", "-H", "Authorization: Bearer " + tok,
                    "-H", "Content-Type: application/json",
                    f"https://api.hubapi.com/cms/v3/pages/site-pages/{PAGE_ID}/draft/push-live"], capture_output=True, text=True)
print("republish page", PAGE_ID, "->", r.stdout)
