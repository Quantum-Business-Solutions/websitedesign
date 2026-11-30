#!/usr/bin/env python3
"""Apply Brian Courtney's "Current vs new site" review (tab 2 of VAF_Homepage_Review.xlsx, 30 Nov 2026, rows DIFF-01 to DIFF-32).

    python3 scripts/vaf_apply_diff_review.py            # apply (idempotent)

Decision (Shawn, 30 Nov): what VAF states is fact; make every "Needs edit" change the way Brian wants. Items he only marked "needs reviewed"
(Gartner wording, Mitel Gold wording, noindex, addresses, industry tabs) are left as they are.

  DIFF-07 Voice processing link in the Solutions menu and footer      DIFF-08 Business process solutions link in the menu and footer
  DIFF-10 "Managed security services" in the Information list         DIFF-12 (TM) on Technology Strength Assessment, (R) on SOC 2
  DIFF-16 Service areas footer column (11 cities)                     DIFF-18 Google Business profile link (the old site's own link)
  DIFF-19 Disclaimer and Do Not Sell links in the footer legal row    DIFF-22 dates on the home page blog cards
"""
import copy, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(f):
    p = os.path.join(ROOT, f)
    raw = open(p, encoding="utf-8").read()
    d = json.loads(raw)
    for ind in (1, 2, 3, 4):
        for ea in (False, True):
            if json.dumps(d, indent=ind, ensure_ascii=ea).strip() == raw.strip():
                return d, ind, ea, raw.endswith("\n")
    raise SystemExit("cannot round-trip " + f)


def save(f, d, ind, ea, nl):
    open(os.path.join(ROOT, f), "w", encoding="utf-8").write(json.dumps(d, indent=ind, ensure_ascii=ea) + ("\n" if nl else ""))


def fld(d, name):
    return next(x for x in d if x["name"] == name)


def link(label_key, to_key, label, href, new_tab=False):
    return {label_key: label, to_key: {"url": {"content_id": None, "type": "EXTERNAL", "href": href}, "open_in_new_tab": new_tab, "no_follow": False}}


CITIES = [("Indianapolis", "indianapolis"), ("Bloomington", "bloomington"), ("Columbus", "columbus"), ("Evansville", "evansville"), ("Fort Wayne", "fort-wayne"),
          ("Muncie", "muncie"), ("South Bend", "south-bend"), ("Fishers", "fishers"), ("Carmel", "carmel"), ("Noblesville", "noblesville"), ("Greenwood", "greenwood")]
GOOGLE = "https://goo.gl/maps/ekbY63gHTu56ifBd8"            # the Google Business profile link on vanausdall.com today
CCPA = "/policies/do-not-share"                                # VAF's own page (the old site sent this link to its former web agency)
BLOG_DATES = {"blog/print-copy-solutions-where-document-workflows-start.html": "Oct 22, 2026",
              "blog/data-discovery-and-classification.html": "Oct 17, 2026",
              "blog/digital-transformation-what-it-looks-like-mid-market.html": "Oct 15, 2026"}
n = 0


def header():
    global n
    f = "themes/vaf/modules/vaf-header.module/fields.json"
    d, ind, ea, nl = load(f)
    kids = next(x for x in fld(d, "nav")["default"] if x["item_label"] == "Solutions")["children"]
    labels = [k["sub_label"] for k in kids]
    for new, after, href in (("Voice processing", "Business phone systems", "/services/voice-recognition"),
                             ("Business process solutions", "Document management", "/services/business-process-solutions")):
        if new in labels:
            continue
        src = copy.deepcopy(next(k for k in kids if k["sub_label"] == after))
        src["sub_label"] = new
        src["sub_to"]["url"]["href"] = href
        kids.insert(labels.index(after) + 1, src)
        labels = [k["sub_label"] for k in kids]
        n += 1
    s = json.dumps(d, ensure_ascii=False)
    d = json.loads(re.sub(r"Technology Strength Assessment(?!™)", "Technology Strength Assessment™", s))
    save(f, d, ind, ea, nl)


def footer():
    global n
    f = "themes/vaf/modules/vaf-footer.module/fields.json"
    d, ind, ea, nl = load(f)
    cols = fld(d, "columns")["default"]
    sol = next(c for c in cols if c["col_title"] == "Solutions")["links"]
    have = [l["link_label"] for l in sol]
    for new, after, href in (("Voice processing", "Business phone systems", "/services/voice-recognition"),
                             ("Business process solutions", "Document management", "/services/business-process-solutions")):
        if new not in have:
            sol.insert(have.index(after) + 1, link("link_label", "to", new, href))
            have = [l["link_label"] for l in sol]
            n += 1
    if not any(c["col_title"] == "Service areas" for c in cols):
        cols.insert([c["col_title"] for c in cols].index("Company"),
                    {"col_title": "Service areas", "wide": False, "links": [link("link_label", "to", name, f"/locations/{slug}") for name, slug in CITIES]})
        n += 1
    legal = fld(d, "legal")["default"]
    names = [l["legal_label"] for l in legal]
    if "Disclaimer" not in names:
        legal.append(link("legal_label", "legal_to", "Disclaimer", "/policies/disclaimer"))
        n += 1
    if "Do Not Sell or Share My Personal Information" not in names:
        legal.append(link("legal_label", "legal_to", "Do Not Sell or Share My Personal Information", CCPA))
        n += 1
    soc = fld(d, "social")["default"]
    if not any(s["social_label"].startswith("Google") for s in soc):
        soc.append(link("social_label", "social_to", "Google Business Profile", GOOGLE, True))
        n += 1
    s = json.dumps(d, ensure_ascii=False)
    d = json.loads(re.sub(r"Technology Strength Assessment(?!™)", "Technology Strength Assessment™", s))
    save(f, d, ind, ea, nl)


def walk(o, fn):
    if isinstance(o, list):
        if fn(o):
            return
        for x in o:
            walk(x, fn)
    elif isinstance(o, dict):
        for x in o.values():
            walk(x, fn)


def home():
    global n
    f = "brands/vanausdall.overrides.home.json"
    d, ind, ea, nl = load(f)

    # DIFF-10: Managed security services in the Information list
    def add_sec(lst):
        if lst[:2] == ["Help desk", "Cybersecurity"] and "Managed security services" not in lst:
            lst.insert(2, "Managed security services")
            return True
    walk(d, add_sec)
    s = json.dumps(d, ensure_ascii=False)
    s = s.replace("Managed IT|Cybersecurity|Cloud and backup", "Managed IT|Cybersecurity|Managed security services|Cloud and backup")
    d = json.loads(s)

    # DIFF-22: dates on the blog cards (sixth item field, shown by the related module)
    def dates(lst):
        if len(lst) >= 4 and isinstance(lst[3], str) and lst[3] in BLOG_DATES and len(lst) == 4:
            lst.extend(["", BLOG_DATES[lst[3]]])
            return True
        if len(lst) == 5 and isinstance(lst[3], str) and lst[3] in BLOG_DATES:
            lst.append(BLOG_DATES[lst[3]])
            return True
    walk(d, dates)

    # DIFF-12: trademark marks
    s = json.dumps(d, ensure_ascii=False)
    s = re.sub(r"Technology Strength Assessment(?!™)", "Technology Strength Assessment™", s)
    s = re.sub(r'"SOC 2( certified)?"', lambda m: '"SOC 2®%s"' % (m.group(1) or ""), s)
    d = json.loads(s)
    save(f, d, ind, ea, nl)


def related_module():
    f = "themes/vaf/modules/vaf-related.module/fields.json"
    d, ind, ea, nl = load(f)
    items = fld(d, "items")
    kids = items["children"]
    if not any(k["name"] == "rel_date" for k in kids):
        tag = next(k for k in kids if k["name"] == "rel_tag")
        new = copy.deepcopy(tag)
        for k in list(new):
            if k not in ("name", "type", "label", "required", "locked", "id", "default"):
                pass
        new["name"], new["label"], new["default"] = "rel_date", "Date (optional, for articles)", ""
        new.pop("id", None)
        kids.insert([k["name"] for k in kids].index("rel_copy"), new)
    save(f, d, ind, ea, nl)
    h = os.path.join(ROOT, "themes/vaf/modules/vaf-related.module/module.html")
    t = open(h, encoding="utf-8").read()
    if "rel_date" not in t:
        t = t.replace('{% if it.rel_tag %}<span class="vr__tag">{{ it.rel_tag }}</span>{% endif %}',
                      '{% if it.rel_tag %}<span class="vr__tag">{{ it.rel_tag }}</span>{% endif %}\n          {% if it.rel_date %}<time class="vr__date">{{ it.rel_date }}</time>{% endif %}')
        open(h, "w", encoding="utf-8").write(t)
    m = os.path.join(ROOT, "scripts/vaf_map_c.py")
    t = open(m, encoding="utf-8").read()
    old = '''"items": [{"rel_tag": tag, "rel_title": t, "rel_copy": d, "rel_link": _lnk(h), "rel_image": image(img or "", "", 1200, 675)}
                            for tag, t, d, h, img in s.get("items", [])]})'''
    new = '''"items": [{"rel_tag": it[0], "rel_title": it[1], "rel_copy": it[2], "rel_link": _lnk(it[3]), "rel_image": image((it[4] if len(it) > 4 else "") or "", "", 1200, 675),
                               "rel_date": it[5] if len(it) > 5 else ""} for it in s.get("items", [])]})'''
    if old in t:
        open(m, "w", encoding="utf-8").write(t.replace(old, new))


if __name__ == "__main__":
    header(); footer(); home(); related_module()
    print("edits:", n)
