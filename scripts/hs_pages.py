#!/usr/bin/env python3
"""Content JSON -> HubSpot drag-and-drop page templates and pages, in a client's own portal.

    hs_pages.py --portal 51853976 --token "$IMS_HUBSPOT_TOKEN" --theme "IMS Technology Services - Showcase" \
        --content brands/<slug>.content.json --assets asset_urls.json --form <guid> --pages index.html [--publish]

Each page becomes templates/<slug>/<page>.html in the client's theme: a dnd_area whose dnd_sections hold theme
modules with the content filled in. Every section stays a drag-and-drop module an editor can move and edit in
HubSpot's editor. Pages are created noindex. Writes only to the portal named, and only after verify_portal.
"""
import argparse, json, os, re, subprocess, sys, importlib.util, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "reskin.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)

def route(h):
    if not h or h.startswith(("#", "http", "tel:", "mailto:")): return h or ""
    anchor = ""
    if "#" in h: h, anchor = h.split("#", 1); anchor = "#" + anchor
    h = re.sub(r"(^|/)index\.html$", r"\1", h).replace(".html", "")
    return "/" + h.lstrip("/") + anchor if h else "/" + anchor

def hl(v):
    return json.dumps(v, ensure_ascii=False).replace("{%", "{ %").replace("{{", "{ {")

class Ctx:
    def __init__(s, assets, form):
        s.assets, s.form = assets, form
    def img(s, p, alt=""):
        if not p: return {"src": "", "alt": alt}
        url = s.assets.get(p) or s.assets.get(p.lstrip("./"))
        return {"src": url or p, "alt": alt, "loading": "lazy"}

def M(path, **params):
    return f'{{% dnd_module path="../../modules/quantum-{path}", width=12,\n      ' + ",\n      ".join(f"{k}={hl(v)}" for k, v in params.items()) + " %}{% end_dnd_module %}"

# ---- section type -> module call. Each returns (module_call, alt_background) or None when unmapped.
def s_hero_layered(s, c):
    return M("hero-layered", eyebrow=s["eyebrow"], heading=f'<span>{s["heading"]}</span>', subhead=s["subhead"],
             p_label=s["primary"]["label"], p_link=route(s["primary"]["href"]), s_label=s["secondary"]["label"], s_link=route(s["secondary"]["href"]),
             slides=[{"slide_image": c.img(p), "slide_caption": cap} for p, cap in zip(s["slides"], s.get("captions", [""] * 9))],
             stats=[{"stat_num": a, "stat_label": b} for a, b in s.get("stats", [])]), False
def s_partners(s, c):
    return M("logo-strip", caption=s["caption"], logos=[{"logo_label": x} for x in s["items"]]), False
def s_work(s, c):
    return M("work-grid", eyebrow=s["eyebrow"], heading=s["heading"], intro=s.get("intro", ""),
             items=[{"w_title": i["title"], "w_chip": i.get("chip", ""), "w_image": c.img(i["image"], i["title"]), "w_link": route(i["href"]), "w_line": i.get("line", "")} for i in s["items"]]), False
def s_wheel(s, c):
    return M("service-wheel", eyebrow=s["eyebrow"], heading=s["heading"], intro=s.get("intro", ""), center_title="One IMS", center_sub="three business units",
             items=[{"sw_name": i[0], "sw_text": i[1], "sw_link": route(i[2])} for i in s["items"]]), False
def s_planner(s, c):
    st = s["steps"][0]
    dest = {"build": "/services/systems-integration", "run": "/services/managed-services", "event": "/services/event-staging"}
    return M("planner", eyebrow=s.get("eyebrow", ""), heading=s["heading"], intro=s.get("intro", ""), question=st["q"],
             options=[{"o_title": o[0], "o_sub": o[2] if len(o) > 2 else "", "o_link": dest.get(o[1], "/contact")} for o in st["options"]]), True
def s_beforeafter(s, c):
    b, a = s["before"], s["after"]
    return M("vs-compare", eyebrow=s.get("eyebrow", ""), heading=s["heading"], l_eyebrow=b.get("eyebrow", ""), l_title=b["title"], l_body=b["body"],
             l_items=[{"l_point": x} for x in b["items"]], r_eyebrow=a.get("eyebrow", ""), r_title=a["title"], r_body=a["body"],
             r_items=[{"r_point": x} for x in a["items"]]), False
def s_flow(s, c):
    return M("timeline", eyebrow=s.get("eyebrow", ""), heading=f'<h2>{s["heading"]}</h2>',
             steps=[{"num": str(i + 1), "title": st["title"], "step_body": st["body"]} for i, st in enumerate(s["steps"])]), s.get("alt", False)
def s_awards(s, c):
    return M("awards", eyebrow=s.get("eyebrow", ""), heading=s["heading"], intro=s.get("intro", ""),
             items=[{"a_image": c.img(i[0], i[1]), "a_title": i[1], "a_by": i[2]} for i in s["items"]]), True
def s_timeline(s, c):
    return M("timeline", eyebrow=s.get("eyebrow", ""), heading=f'<h2>{s["heading"]}</h2>',
             steps=[{"num": i[0], "title": i[1], "step_body": i[2]} for i in s["items"]]), False
def s_map(s, c):
    return M("offices", heading=s["heading"], intro=s.get("intro", ""), phone="610-361-1870", phone_link="tel:+16103611870",
             items=[{"of_name": i["name"], "of_addr": i.get("sub", ""), "of_link": route(i["href"])} for i in s["items"]]), False
def s_testimonials(s, c):
    return M("testimonial-slider", items=[{"quote": i[0], "who": i[1], "role": i[2] if len(i) > 2 else ""} for i in s["items"]]), True
def s_faq(s, c):
    return M("faq", heading=f'<h2>{s["heading"]}</h2>', items=[{"q": i[0], "a": i[1]} for i in s["items"]]), False
def s_contact(s, c):
    return M("contact", heading=f'<h2>{s["heading"]}</h2>', body_text=f'<p>{s["body"]}</p>',
             meeting_url="", email="", form={"form_id": c.form, "response_type": "inline", "message": "Thank you. A person at IMS will call you back."}), True

MAP = {"hero-layered": s_hero_layered, "partners": s_partners, "work": s_work, "wheel": s_wheel, "planner": s_planner, "beforeafter": s_beforeafter,
       "flow": s_flow, "awards": s_awards, "timeline": s_timeline, "map": s_map, "testimonials": s_testimonials, "faq": s_faq, "contact": s_contact}


# ---- sections used by the other pages
def _single_hero(s, c, image_key):
    cap = s.get("image_alt") or s.get("note", "")
    return M("hero-layered", eyebrow=s.get("eyebrow", ""), heading=f'<span>{s["heading"]}</span>', subhead=s.get("subhead", ""),
             p_label=s["primary"]["label"], p_link=route(s["primary"]["href"]),
             s_label=(s.get("secondary") or {}).get("label", ""), s_link=route((s.get("secondary") or {}).get("href", "")),
             slides=[{"slide_image": c.img(s.get(image_key) or s.get("image") or "assets/hero-general-session.jpg", cap), "slide_caption": cap}], stats=[]), False
def s_hero(s, c): return _single_hero(s, c, "image")
def s_hero_video(s, c): return _single_hero(s, c, "poster")
def _cards(s, c, rows, alt=False, intro_key="intro"):
    return M("card-grid", eyebrow=s.get("eyebrow", ""), heading=s.get("heading", ""), intro=s.get(intro_key, ""), items=rows), s.get("alt", alt)
def s_cards(s, c): return _cards(s, c, [{"cg_title": i[0], "cg_text": i[1]} for i in s["items"]])
def s_values(s, c): return _cards(s, c, [{"cg_title": i[0], "cg_text": i[1]} for i in s["items"]])
def s_seal(s, c): return _cards(s, c, [{"cg_num": i[0], "cg_title": i[1], "cg_text": i[2]} for i in s["items"]])
def s_services(s, c): return _cards(s, c, [{"cg_title": i[0], "cg_text": i[1], "cg_link": route(i[2]), "cg_cta": "See the service"} for i in s["items"]])
def s_resources(s, c): return _cards(s, c, [{"cg_title": i[0], "cg_text": i[2], "cg_link": route(i[4]), "cg_cta": i[3]} for i in s["items"]])
def s_leadership(s, c): return _cards(s, c, [{"cg_title": p[0], "cg_text": p[1]} for p in s["people"]])
def s_detail(s, c):
    return M("detail-split", eyebrow=s.get("eyebrow", ""), heading=s["heading"], detail_text=s.get("body", ""), image=c.img(s.get("image"), s.get("image_alt", "")),
             bullets=[{"bp_text": b} for b in s.get("bullets", [])], flip=bool(s.get("flip"))), False
def s_casestudy(s, c):
    return M("case-proof", eyebrow=s.get("eyebrow", ""), heading=s["heading"], quote=s.get("quote", ""), attribution=s.get("attribution", ""),
             metrics=[{"cm_label": m[0], "cm_value": m[1], "cm_text": m[2] if len(m) > 2 else ""} for m in s.get("metrics", [])]), True
def s_stats(s, c):
    return M("case-proof", eyebrow="", heading="", quote="", attribution="", metrics=[{"cm_label": i[1], "cm_value": i[0], "cm_text": ""} for i in s["items"]]), True
def s_cta(s, c):
    pr = s["primary"]
    return M("cta-band", heading=f'<h2>{s["heading"]}</h2>', subhead=f'<p>{s.get("subhead", "")}</p>', cta_label=pr["label"], url={"type": "EXTERNAL", "href": route(pr["href"])}), False
def s_capex(s, c):
    return M("cta-band", heading=f'<h2>{s["heading"]}</h2>', subhead=f'<p>{s.get("intro", "")}</p>', cta_label=s["cta_label"], url={"type": "EXTERNAL", "href": route(s["cta_href"])}), False
def s_locations(s, c):
    return M("offices", heading=s["heading"], intro=s.get("intro", ""), phone="610-361-1870", phone_link="tel:+16103611870",
             items=[{"of_name": i[0], "of_addr": f"{i[1]}, {i[2]} \u00b7 {i[3]}", "of_link": i[4]} for i in s["items"]]), False
MAP.update({"hero": s_hero, "hero-video": s_hero_video, "cards": s_cards, "values": s_values, "seal": s_seal, "services": s_services, "resources": s_resources,
            "leadership": s_leadership, "detail": s_detail, "casestudy": s_casestudy, "stats": s_stats, "cta": s_cta, "capex-calc": s_capex,
            "locations": s_locations, "leadform": s_contact})

def build_template(page, ctx, label):
    out = [f"<!--\n  templateType: page\n  label: {label}\n  isAvailableForNewContent: false\n-->",
           '{% extends "../layouts/base.html" %}', "{% block body %}", '<main id="main">', '  {% dnd_area "dnd_area" label="Main content" %}']
    skipped = []
    secs = page["sections"]
    comp = (page.get("compose") or {}).get("showcase")
    if comp:  # the home page carries all three directions' sections; keep Showcase's, in its order
        byid = {x.get("id"): x for x in secs}
        secs = [byid[i] for i in comp if i in byid]
    for s in secs:
        fn = MAP.get(s["type"])
        if not fn: skipped.append(s["type"]); continue
        call, alt = fn(s, ctx)
        bg = ' background="alt"' if alt else ""
        out.append(f"    {{% dnd_section{bg} %}}\n      {call}\n    {{% end_dnd_section %}}")
    out += ["  {% end_dnd_area %}", "</main>", "{% endblock %}"]
    return "\n".join(out) + "\n", skipped

def api(method, path, token, body=None):
    cmd = ["curl", "-sS", "-X", method, "-H", "Authorization: Bearer " + token, "-H", "Content-Type: application/json", "https://api.hubapi.com" + path]
    if body is not None: cmd += ["-d", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try: return json.loads(r.stdout) if r.stdout.strip() else {}
    except Exception: return {"raw": r.stdout[:300]}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--portal", required=True); ap.add_argument("--token", required=True)
    ap.add_argument("--theme", required=True); ap.add_argument("--content", required=True); ap.add_argument("--assets", required=True)
    ap.add_argument("--form", required=True); ap.add_argument("--pages", nargs="+", required=True); ap.add_argument("--publish", action="store_true")
    ap.add_argument("--replace-page-id", help="repoint this existing page (the stand-in) instead of creating a new one")
    a = ap.parse_args()
    rs.verify_portal(a.token, a.portal)
    content = json.load(open(a.content)); ctx = Ctx(json.load(open(a.assets)), a.form)
    for key in a.pages:
        page = next(p for p in content["pages"] if p["file"] == key)
        name = re.sub(r"\.html$", "", key).replace("/", "-") or "index"
        tpath = f"{a.theme}/templates/ims/{name}.html"
        html, skipped = build_template(page, ctx, f"IMS {name}")
        rs.put_file(tpath, a.token, html, env="published")
        print(f"template {tpath} ({len(html)} chars)" + (f"  UNMAPPED sections: {skipped}" if skipped else ""))
        slug = "home" if key == "index.html" else re.sub(r"\.html$", "", key)
        body = {"name": page["title"], "htmlTitle": page["title"], "metaDescription": page.get("description", ""), "templatePath": tpath,
                "headHtml": '<meta name="robots" content="noindex, nofollow">'}
        if a.replace_page_id: r = api("PATCH", f"/cms/v3/pages/site-pages/{a.replace_page_id}", a.token, body); pid = a.replace_page_id
        else: r = api("POST", "/cms/v3/pages/site-pages", a.token, {**body, "slug": slug, "state": "DRAFT"}); pid = r.get("id")
        print("page", pid, r.get("message") or "ok")
        if a.publish and pid:
            if a.replace_page_id:  # already published once: push the draft live
                p = api("POST", f"/cms/v3/pages/site-pages/{pid}/draft/push-live", a.token)
            else:  # a new page stays DRAFT after push-live (204, no change): schedule it to publish
                import datetime
                when = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(seconds=30)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
                p = api("POST", "/cms/v3/pages/site-pages/schedule", a.token, {"id": pid, "publishDate": when})
            print("publish:", p.get("message") or "ok")
            print("url:", (api("GET", f"/cms/v3/pages/site-pages/{pid}", a.token)).get("url"))
main()
