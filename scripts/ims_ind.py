#!/usr/bin/env python3
"""IMS industries: the index and the six industry pages, hand-composed on one small system (quantum-ind-*).

Pushes css/quantum-ind.css, js/quantum-ind.js and the six quantum-ind-* modules, writes a template for /industries and
each /industries/<market> page in the client theme, and republishes those seven pages. Every section is a drag-and-drop
module with editable fields inside the dnd_area. All copy and every figure comes from the content JSON (the page itself,
or the award project's own page); the per-market choices below (photo, order of services, lead proof) only select from it.
Portal 51853976 only. Nothing else is touched.

  python3 scripts/ims_ind.py                 push everything and republish the seven pages
  python3 scripts/ims_ind.py css             push only the stylesheet and script
  python3 scripts/ims_ind.py industries-corporate ...   push modules, then only the named pages (slug with / as -)
  python3 scripts/ims_ind.py --dry ...       write the templates to the scratchpad instead of the portal
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)

PORTAL, THEME = "51853976", "IMS Technology Services - Showcase"
SCR = "/tmp/claude-0/-home-user/f660d863-dae3-5b14-91db-e613c44bbfde/scratchpad"
SRC = os.path.join(os.path.dirname(HERE), "themes", "source", "Quantum Showcase")
MODULES = ("hero", "map", "brief", "route", "proof", "contact")

content = json.load(open(f"{SCR}/ims-technology-services.content.json"))
assets = json.load(open(f"{SCR}/asset_urls.json"))
FORM = open(f"{SCR}/form_id.txt").read().strip()
PAGES = {p["file"]: p for p in content["pages"]}
PHONE = "610-361-1870"          # in the content JSON (government FAQ) and on every IMS page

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

def section(call):
    return "    {% dnd_section %}\n      " + call + "\n    {% end_dnd_section %}"

def split_heading(h):
    m = re.match(r"(.*?)<em>(.*?)</em>(.*)$", h)
    return (m.group(1).strip(), (m.group(2) + m.group(3)).strip()) if m else (h, "")

def hero(h, photo, alt, caption, pos="50% 50%", index="", total=""):
    a, b = split_heading(h["heading"])
    return section(M("ind-hero", ih_eyebrow=h.get("eyebrow", ""), ih_heading=a, ih_accent=b, ih_sub=h.get("subhead", ""),
                     ih_p_label=h["primary"]["label"], ih_p_link="#start", ih_s_label=h["secondary"]["label"], ih_s_link=route(h["secondary"]["href"]),
                     ih_photo=img(photo, alt), ih_pos=pos, ih_caption=caption, ih_index=index, ih_total=total))

def proof(eyebrow, heading, text="", items=(), specs=(), quotes=(), theme="dark"):
    p = {"pf_eyebrow": eyebrow, "pf_heading": heading, "pf_text": text}
    for i in range(4):
        v, l = specs[i] if i < len(specs) else ("", "")
        p[f"pf_s{i + 1}_v"], p[f"pf_s{i + 1}_l"] = v, l
    for i in range(2):
        q = quotes[i] if i < len(quotes) else ("", "", "")
        p[f"pf_q{i + 1}"], p[f"pf_q{i + 1}_who"], p[f"pf_q{i + 1}_role"] = q[0], q[1], q[2] if len(q) > 2 else ""
    p["pf_theme"] = theme
    p["pf_items"] = list(items)          # the nested group goes last: HubSpot drops every parameter that follows one
    return section(M("ind-proof", **p))

def contact(lf, faq, theme="ground"):
    return section(M("ind-contact", ic_eyebrow="Start here", ic_heading=lf["heading"], ic_text=lf["body"],
                     ic_phone_label="One number reaches IMS", ic_phone=PHONE, ic_phone_link="tel:+1" + PHONE.replace("-", ""),
                     ic_note=lf.get("note", ""), ic_faq_title=faq["heading"], ic_theme=theme,
                     ic_form={"form_id": FORM, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."},
                     ic_faqs=[{"ic_q": q, "ic_a": a} for q, a in faq["items"]]))

def quote_of(t, who):
    return next(tuple(i) for i in t["items"] if i[1] == who)

def work_item(w, title_starts):
    return next(i for i in w["items"] if i["title"].startswith(title_starts))

def project(i, label="See the project"):
    return {"pf_photo": {"src": assets[i["image"]], "alt": i.get("alt", i["title"]), "loading": "lazy"}, "pf_chip": i.get("chip", ""),
            "pf_title": i["title"], "pf_line": i.get("line", ""), "pf_link": route(i["href"]), "pf_link_label": label}

# ---------------------------------------------------------------- the six markets
# order: the route through the four services (all four are in the page's own services list), lead service first.
# notes: what that service means in this market, taken from the page's body, bullets or FAQ. Blank where the copy says nothing.
ES, VH, SI, MS = "Event Staging", "Virtual and Hybrid Events", "Systems Integration", "Managed Services"
MARKETS = [
    dict(slug="corporate", short="Corporate", name="Corporate", photo="ind-corporate.jpg", pos="50% 38%",
         alt="A corporate general session set with three IMS screens, staged by IMS", caption="Corporate general session, staged by IMS.",
         order=[ES, VH, SI, MS],
         notes={ES: "Annual meetings, product launches and tradeshows, with sets, lighting, video and audio at the host site.",
                VH: "Hybrid meetings stream from the host site to other locations and to employees' computers, phones and tablets.",
                SI: "A fixed installation to build on: a town hall in the main cafeteria, broadcast to every region."}),
    dict(slug="higher-education", short="Higher education", name="Higher education", photo="ind-higher-education.jpg", pos="50% 50%",
         alt="An IMS technician at the show control desk above a university commencement", caption="A university commencement, staged by IMS.",
         order=[ES, SI, MS, VH],
         notes={ES: "Commencements, convocations, galas, capital campaigns, alumni meetings and athletic events.",
                SI: "Classrooms, video walls and athletic center AV, designed and installed.",
                MS: "Keeps the permanent campus systems running.",
                VH: "Web streaming and digital event recording."}),
    dict(slug="pharmaceutical-medical", short="Pharma and medical", name="Pharmaceutical and medical", photo="ind-pharma-medical.jpg", pos="50% 30%",
         alt="A medical conference stage with a lectern, a panel table and two screens, set by IMS", caption="A medical conference stage set by IMS.",
         order=[ES, VH, SI, MS],
         notes={ES: "POA meetings, investigator meetings, symposia, national sales meetings and continuing medical education."}),
    dict(slug="associations-nonprofits", short="Associations", name="Associations and nonprofits", photo="ind-associations.jpg", pos="50% 50%",
         alt="A ballroom general session with two screens and a lit stage, staged by IMS", caption="General session, staged by IMS.",
         order=[ES, VH, SI, MS],
         notes={ES: "Board meetings, educational events, delegate assemblies and national congresses, with exhibit services and exhibitor management."}),
    dict(slug="government-politics", short="Government", name="Government and politics", photo="ind-government.jpg", pos="50% 45%",
         alt="A convention hall under a ring of IMS LED screens, staged by IMS", caption="General session hall, staged by IMS.",
         order=[ES, VH, SI, MS],
         notes={ES: "Press conferences, campaigns, plenary sessions and fundraisers, with set design, lighting, video projection, sound reinforcement and teleprompters."}),
    dict(slug="professional-financial", short="Professional services", name="Professional and financial services", photo="ind-professional-financial.jpg", pos="50% 30%",
         alt="A boardroom with a wall display and table microphones, integrated by IMS", caption="Conference rooms and boardrooms, integrated by IMS.",
         order=[ES, SI, MS, VH],
         notes={ES: "Sales meetings, state of the company, investor and due diligence meetings and community events.",
                SI: "Conference rooms and boardrooms, integrated by the same company.",
                MS: "Keeps boardrooms and conference rooms running.",
                VH: "Webcasting and audio visual conferencing that reach any audience."}),
]
BY_SLUG = {m["slug"]: m for m in MARKETS}

def market_proof(m, s):
    t, slug = s["testimonials"], m["slug"]
    if slug == "corporate":
        w = PAGES["work/five-below-medallion-hall.html"]["sections"]
        wh = w[0]; nums = next(x for x in w if x.get("eyebrow") == "By the numbers")
        item = project(work_item(secs("industries.html")["work"], "Medallion Hall"))
        item["pf_chip"] = wh["eyebrow"]; item["pf_line"] = wh["subhead"]
        labels = ["4K laser projectors, 7,000 lumens", "PTZ cameras, auto-tracking", "Video inputs and outbound routes", "Network ports, AV over IP with Dante"]
        specs = [(v.replace(" ports", ""), l) for (v, _l), l in zip(nums["items"], labels)]      # the values are the project page's own figures
        return proof("The work", nums["heading"], items=[item], specs=specs, quotes=[quote_of(t, "ETS")])
    if slug == "higher-education":
        w = s["work"]
        wcu = PAGES["work/west-chester-learning-stair.html"]["sections"]; wn = next(x for x in wcu if x.get("eyebrow") == "By the numbers")["items"]
        wh = next(x for x in PAGES["work/whitney-athletic-center.html"]["sections"] if x.get("metrics"))["metrics"]
        specs = [(wn[0][0], "Direct-view LED panels in the Learning Stair wall"), (wn[1][0], "The wall, two stories high"),
                 (wh[0][1], "Athletic, academic and game-day space at Whitney"), (wh[2][1], "Broadcast-ready cabling in the press box")]
        return proof(w["eyebrow"], w["heading"], w["intro"], items=[project(work_item(w, "Learning Stair")), project(work_item(w, "Whitney"))],
                     specs=specs, quotes=[quote_of(t, "Drexel University")])
    if slug == "pharmaceutical-medical":
        return proof("What customers say", "Confidentiality, compliance and national consistency.",
                     quotes=[quote_of(t, "ECOG-ACRIN Cancer Research Group"), quote_of(t, "Clinical Immunology Society")])
    if slug == "associations-nonprofits":
        i = project(work_item(secs("industries.html")["work"], "A national association congress"), "See Event Staging")
        return proof("The work", "Planned toward the mission and the budget.", items=[i],
                     quotes=[quote_of(t, "Clinical Immunology Society"), quote_of(t, "ECOG-ACRIN Cancer Research Group")])
    if slug == "government-politics":
        i = project(work_item(s["work"], "Awards galas"), "See Event Staging"); i["pf_chip"] = "Event Staging"
        return proof("On the record", "Events involving Presidents and Vice Presidents.",
                     "IMS works with both political parties and all branches of state and federal government.",
                     items=[i], quotes=[quote_of(t, "Saint Joseph's University")])
    if slug == "professional-financial":
        faq = dict(s["faq"]["items"])
        i = {"pf_photo": img("svc-systems-integration.jpg", "A boardroom and training room with IMS displays, integrated by IMS"), "pf_chip": "Systems Integration",
             "pf_title": "Conference rooms and boardrooms", "pf_line": faq["Can you build our conference rooms too?"].replace("Yes. ", ""),
             "pf_link": "/services/systems-integration", "pf_link_label": "See Systems Integration"}
        return proof("The work", "Compliance, confidentiality and strict adherence to non-disclosure.", items=[i],
                     quotes=[quote_of(t, "Clinical Immunology Society"), quote_of(t, "Saint Joseph's University")])

def page_market(slug):
    m = BY_SLUG[slug]; s = secs(f"industries/{slug}.html"); d = s["detail"]; sv = {i[0]: i for i in s["services"]["items"]}
    n = MARKETS.index(m) + 1
    return [
        hero(s["hero"], m["photo"], m["alt"], m["caption"], m["pos"], f"{n:02d}", f"{len(MARKETS):02d}"),
        section(M("ind-brief", ib_eyebrow=d["eyebrow"], ib_heading=d["heading"], ib_text=d["body"], ib_list_label="", ib_theme="paper",
                  ib_items=[{"ib_point": x} for x in d["bullets"]])),
        section(M("ind-route", ir_eyebrow="One IMS", ir_heading=s["services"]["heading"], ir_intro=s["services"]["intro"], ir_note_label=m["short"],
                  ir_go="See the service", ir_theme="ground",
                  ir_stops=[{"ir_title": k, "ir_text": sv[k][1], "ir_note": m["notes"].get(k, ""), "ir_link": route(sv[k][2])} for k in m["order"]])),
        market_proof(m, s),
        contact(s["leadform"], s["faq"]),
    ]

def page_index():
    s = secs("industries.html"); w = s["work"]; t = s["testimonials"]
    items = []
    for (_k, name, line, label, href), m in zip(s["resources"]["items"], MARKETS):
        assert href.endswith(m["slug"] + ".html")
        items.append({"im_name": name, "im_line": line, "im_link": route(href), "im_link_label": label, "im_photo": img(m["photo"], m["alt"])})
    return [
        hero(s["hero"], "hero-commencement.jpg", "A university commencement in an arena, staged by IMS", "A university commencement in an arena, staged by IMS.", "50% 78%"),
        section(M("ind-map", im_eyebrow="Industries", im_heading=s["resources"]["heading"], im_intro=s["resources"]["intro"], im_theme="paper", im_items=items)),
        section(M("home-work", wk_eyebrow=w.get("eyebrow", ""), wk_heading=w["heading"], wk_intro=w.get("intro", ""),
                  wk_items=[{"wk_title": i["title"], "wk_chip": i.get("chip", ""), "wk_image": {"src": assets[i["image"]], "alt": i.get("alt", i["title"]), "loading": "lazy"},
                             "wk_link": route(i["href"]), "wk_line": i.get("line", "")} for i in w["items"]])),
        proof(t["eyebrow"], t["heading"], quotes=[quote_of(t, "ECOG-ACRIN Cancer Research Group"), quote_of(t, "Drexel University")]),
        contact(s["leadform"], s["faq"]),
    ]

BUILD = {"industries": ("industries", page_index)}
for _m in MARKETS:
    BUILD["industries-" + _m["slug"]] = ("industries/" + _m["slug"], (lambda sl: (lambda: page_market(sl)))(_m["slug"]))

def template(name):
    return ("<!--\n  templateType: page\n  label: IMS " + name + "\n  isAvailableForNewContent: false\n-->\n"
            '{% extends "../layouts/base.html" %}\n{% block body %}\n<main id="main">\n  {% dnd_area "dnd_area" label="Main content" %}\n'
            + "\n".join(BUILD[name][1]()) + "\n  {% end_dnd_area %}\n</main>\n{% endblock %}\n")

def api(tok, method, p, body=None):
    cmd = ["curl", "-sS", "-w", "\n%{http_code}", "-X", method, "-H", "Authorization: Bearer " + tok,
           "-H", "Content-Type: application/json", "https://api.hubapi.com" + p]
    if body is not None:
        cmd += ["-d", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out, _, code = r.stdout.rpartition("\n")
    return int(code or 0), (json.loads(out) if out.strip() else {})

def main(argv):
    dry = "--dry" in argv; argv = [a for a in argv if a != "--dry"]
    if dry:
        os.makedirs(f"{SCR}/ind/tpl", exist_ok=True)
        for name in (argv or list(BUILD)):
            open(f"{SCR}/ind/tpl/{name}.html", "w").write(template(name)); print("dry:", name)
        return
    tok = os.environ["IMS_HUBSPOT_TOKEN"]
    rs.verify_portal(tok, PORTAL)
    for rel in ("css/quantum-ind.css", "js/quantum-ind.js"):
        text = open(os.path.join(SRC, rel)).read()
        for env in ("published", "draft"):
            rs.put_file(f"{THEME}/{rel}", tok, text, env=env)
        print("pushed", rel, len(text))
    if argv == ["css"]:
        return
    for k in MODULES:
        d = os.path.join(SRC, "modules", f"quantum-ind-{k}.module")
        for fn in ("meta.json", "fields.json", "module.html", "module.css", "module.js"):
            rs.put_file(f"{THEME}/modules/quantum-ind-{k}.module/{fn}", tok, open(os.path.join(d, fn)).read(), env="published")
        print("module pushed:", k)
    for name in (argv or list(BUILD)):
        slug = BUILD[name][0]; html = template(name)
        rs.put_file(f"{THEME}/templates/ims/{name}.html", tok, html, env="published")
        _c, found = api(tok, "GET", f"/cms/v3/pages/site-pages?limit=100&slug={slug}")
        pid = next(p["id"] for p in found["results"] if p["slug"] == slug)
        code, _b = api(tok, "POST", f"/cms/v3/pages/site-pages/{pid}/draft/push-live")
        print("template written and page republished:", name, len(html), "chars, page", pid, "push-live", code)

if __name__ == "__main__":
    main(sys.argv[1:])
