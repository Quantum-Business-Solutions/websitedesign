#!/usr/bin/env python3
"""Apply Brian Courtney's final website review (VAF Website Review Final.xlsx, 23 Dec 2026: SITE, HOME, ABOUT, PARTNERS, LOC, VSV, CAREERS, CONTACT,
BLOG, BCKUP, MPRINT, CSERV, DOCCONV, COMMPIL, PRINTPIL, PROCPIL, VOICE, IND and CASE rows).

    python3 scripts/vaf_apply_review_final.py            # apply (idempotent: a second run changes nothing)
    python3 scripts/vaf_apply_review_final.py --check    # report what is still left to change

Same method as the earlier rounds: text rules on the source files (content, overrides, extra pages, module defaults), so that every page that says the
same thing changes together; structural edits for sections that go. Blog posts are never touched. The case study proofreading (CASE-00 to CASE-19) runs
at build time in scripts/vaf_case_polish.py, because most of those faults were created by the customer-name anonymiser.
Not applied, by design (open questions for VAF): COMMPIL-02 (the Elevate certification card needs VAF's wording), SITE-19/CLOUDVOIP-01 (Elevate on the
Cloud VoIP page's "powered by Mitel and 8x8"), PROCPIL-01 (is the "finishing" on the Process pillar document finishing), HOME-05 (new stat wording)."""
import copy, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import vaf_apply_review_v3 as V
from vaf_apply_review_v3 import load, save, edit_page, page_container, ROOT, B, walk_lists, sec

CHECK = "--check" in sys.argv
TEXT_FILES = V.TEXT_FILES + [B + "overrides.about.json"]
TEXT_FILES = sorted(set(TEXT_FILES + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, B + "overrides.*.json"))]
                        + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "themes/vaf/modules/*/fields.json"))]))
FW = "1241 N Wells Street"

# (id, regex, replacement, rows). Specific wording first, then the general forms.
RULES = [
    # ---- SITE-18 / LOC-04 / HOME-29: the Fort Wayne street address goes; the phone number stays
    ("fw-map-sub", r'"sub": "1241 N Wells Street"', '"sub": "(260) 432-1547"', "HOME-29"),
    ("fw-card-1", r'\[(\s*)"Fort Wayne",(\s*)"1241 N Wells Street",(\s*)"Fort Wayne, IN 46808",', r'[\1"Fort Wayne",\2"Serving northeast Indiana",\3"Fort Wayne, IN",', "SITE-18"),
    ("fw-schema-street", r'\s*"streetAddress": "1241 N Wells Street",', "", "SITE-18"),
    ("fw-contact-bullet", r"Fort Wayne: 1241 N Wells Street, Fort Wayne, IN 46808, \(260\) 432-1547", "Fort Wayne: (260) 432-1547", "SITE-18"),
    ("fw-south-bend", r"The closest VAF office is Fort Wayne, 1241 N Wells Street, \(260\) 432-1547", "The closest VAF office is Fort Wayne, (260) 432-1547", "LOC-04"),
    ("fw-card-text", r"1241 N Wells Street, Fort Wayne, IN 46808\. Call \(260\) 432-1547 for hours\.", "Call (260) 432-1547 for hours.", "LOC-04"),
    ("fw-where", r'"1241 N Wells Street, Fort Wayne, IN 46808\. Call \(260\) 432-1547 for hours\."', '"In Fort Wayne, serving northeast Indiana. Call (260) 432-1547 for hours."', "LOC-04"),
    ("fw-intro-1", r"Call the office for hours\. 1241 N Wells Street, Fort Wayne, IN 46808\. ", "Call the office for hours. ", "LOC-04"),
    ("fw-intro-2", r"Call the office for hours\. 1241 N Wells Street, Fort Wayne, IN 46808\.", "Call the office for hours.", "LOC-04"),
    ("fw-meta", r"from the 1241 N Wells Street office", "from the Fort Wayne office", "LOC-04"),
    ("fw-hero", r"Fort Wayne office at 1241 N Wells Street supports them", "Fort Wayne office supports them", "LOC-04"),
    ("fw-any-1", r"1241 N Wells Street, Fort Wayne, IN 46808, ", "", "SITE-18"),
    ("fw-any-2", r"1241 N Wells Street, Fort Wayne, IN 46808\.? ?", "", "SITE-18"),
    ("fw-any-3", r"1241 N Wells Street, ", "", "SITE-18"),
    ("fw-any-4", r"1241 N Wells Street", "the Fort Wayne office", "SITE-18"),

    # ---- SITE-04 / LOC-02 / CONTACT-03 / PRINTPIL-03 / CSERV-02: onsite response is "an average of 4 hours"; no same-day claims
    ("sd-contact-faq", r"Requests are processed and answered within 24 hours\. Most metro-area copier calls are same day\.",
     "Customer Care responds right away. Onsite response for copier calls anywhere in Indiana is an average of 4 hours.", "CONTACT-03"),
    ("sd-resp-receipt", r"The Customer Care Center responds within 24 hours of receipt, with same-day service for most metro-area copier calls\.",
     "Customer Care responds right away, and onsite response for copier calls anywhere in Indiana is an average of 4 hours.", "SITE-04"),
    ("sd-panel-fleet", r"and responds within 24 hours, with same-day service for most metro calls\.", "and responds right away, with onsite response in an average of 4 hours.", "SITE-04"),
    ("sd-publishes-24", r"VAF publishes same-day service for most metro-area calls, and (?:the|its) Customer Care Center responds within 24 hours",
     "VAF's onsite response is an average of 4 hours, and Customer Care responds right away", "LOC-02"),
    ("sd-south-bend-q", r"Is same-day service available in South Bend\?", "How fast is onsite service in South Bend?", "LOC-02"),
    ("sd-south-bend-a", r"VAF publishes same-day service for most metro-area calls\. South Bend is outside the Indianapolis metro, so the Customer Care Center confirms timing when you call, and remote diagnostics resolve many issues without a visit\.",
     "Onsite response is an average of 4 hours anywhere in Indiana, South Bend included. Customer Care responds right away, and remote diagnostics resolve many issues without a visit.", "LOC-02"),
    ("sd-publishes-confirm", r"VAF publishes same-day service for most metro-area calls, so confirm timing for your address with the Customer Care Center",
     "VAF's onsite response is an average of 4 hours anywhere in Indiana, so confirm timing for your address with the Customer Care Center", "LOC-02"),
    ("sd-technicians", r"Our Indianapolis-based technicians provide same-day service for most metro-area calls, with remote",
     "Our Indianapolis-based technicians arrive onsite in an average of 4 hours, with remote", "SITE-04"),
    ("sd-how-fast", r"Same-day service for most metro-area calls, with remote diagnostics resolving many issues without a visit\.",
     "Onsite response is an average of 4 hours anywhere in Indiana, with remote diagnostics resolving many issues without a visit.", "SITE-04"),
    ("sd-metro-card", r"Certified technicians with same-day service for most metro-area calls, and remote", "Certified technicians with onsite response in an average of 4 hours, and remote", "LOC-02"),
    ("sd-bullet-metro", r"Same-day service for most Indianapolis metro (?:copier )?calls", "Onsite response in an average of 4 hours", "HOME-36"),
    ("sd-week-two", r"Under agreement the response is same day, and The technician is certified\.", "Under agreement the onsite response is an average of 4 hours, and the technician is certified.", "SITE-04"),
    ("sd-general-cap", r"Same-day service for most metro-area calls", "Onsite response in an average of 4 hours", "SITE-04"),
    ("sd-general", r"same-day service for most metro(?:-area)? calls", "onsite response in an average of 4 hours", "SITE-04/PRINTPIL-03"),
    ("sd-claims-note", r"Your copier pages say same-day service for most metro-area calls and a 24-hour response from the Customer Care Center\. We printed both exactly as written; tell us if you want them tightened or removed\.",
     "Per the final review, the copier and service pages now say Customer Care responds right away and onsite response is an average of 4 hours.", "SITE-04"),
    ("hero-4h-home", r"Our average response time for copier calls anywhere in Indiana is under 4 hours\.", "Onsite response for copier calls anywhere in Indiana is an average of 4 hours.", "HOME-35"),

    # ---- CSERV-01: the copier service hero paragraph (the sentence is matched by its first words, see main())
    # ---- SITE-17: Customer Care "responds right away", never "within 24 hours"
    ("r17-panel", r"(processes requests Monday through Friday, 7:00am to 5:00pm(?: EST)?,? and) responds within 24 hours", r"\1 responds right away", "SITE-17"),
    ("r17-answered-panel", r"(Requests processed Monday through Friday, 7:00am to 5:00pm, and) answered within 24 hours", r"\1 Customer Care responds right away", "SITE-17"),
    ("r17-hero-em", r"service that <em>answers within 24 hours</em>", "service that <em>responds right away</em>", "PRINT-18"),
    ("r17-which", r"which answers within 24 hours", "which responds right away", "SITE-17"),
    ("r17-one-cc-1", r"([Oo]ne agreement with one Customer Care Center), answered within 24 hours", r"\1 that responds right away", "SITE-17"),
    ("r17-one-cc-2", r"([Oo]ne Customer Care Center), answered within 24 hours", r"\1 that responds right away", "SITE-17/IND-02"),
    ("r17-24-response", r"with a 24[- ]hour response from the Customer Care Center", "with a Customer Care Center that responds right away", "BCKUP-02"),
    ("r17-expect", r"expect a response within 24 hours", "expect a response right away", "SITE-17"),
    ("r17-with-response", r"with a response within 24 hours", "with a response right away", "SITE-17"),
    ("r17-requests-answered", r"Customer Care Center: Monday through Friday, 7:00am to 5:00pm, requests answered within 24 hours", "Customer Care Center: Monday through Friday, 7:00am to 5:00pm, Customer Care responds right away", "SITE-17"),
    ("r17-service-requests", r"Service requests answered within 24 hours", "Customer Care responds right away", "CONTACT-02"),
    ("r17-requests-answered-2", r"requests answered within 24 hours", "Customer Care responds right away", "SITE-17"),
    ("r17-responds", r"responds within 24 hours", "responds right away", "SITE-17"),

    # ---- SITE-05: no time claims for the Technology Strength Assessment
    ("t5-home-links", r"Not sure\? Take the five-minute assessment", "Not sure? Take the assessment", "HOME-15"),
    ("t5-foot", r"Ten to fifteen minutes online, ", "", "HOME-17/21"),
    ("t5-full", r"Ten to fifteen minutes gives you the full score\.\s*", "", "HOME-16"),
    ("t5-stage", r"10 to 15 minutes, then a visit", "Then a visit", "HOME-20"),
    ("t5-promo", r"Ten to fifteen minutes across ", "Across ", "HOME-02/06"),
    ("t5-about-five", r" in about five minutes", "", "HOME-14"),
    ("t5-plan-five", r"Plan about five minutes\. ", "", "SITE-05"),

    # ---- SITE-06 / SITE-03 / SITE-12 / SITE-13 / SITE-10 / SITE-11 / SITE-09
    ("n-ccc", r"Client Service Center", "Customer Care Center", "SITE-06"),
    ("n-knowbe4", r"Know Be4", "KnowBe4", "SITE-12"),
    ("n-iphone", r"\bi Phone\b", "iPhone", "SITE-13"),
    ("n-imageforce", r"imageRUNNER ADVANCE", "imageFORCE", "SITE-10"),
    ("n-imagerunner", r"imageRUNNER", "imageFORCE", "SITE-10"),
    ("n-rc-1", r"Customer Delivery Partner Certified", "Certified Delivery Partner", "SITE-11"),
    ("n-rc-2", r"Customer Delivery Partner", "Certified Delivery Partner", "SITE-11"),
    ("n-finishing-fwd", r"Forms processing, content management, scanning and finishing from one team", "Forms processing, content management and scanning from one team", "PARTNERS-05"),
    ("gailey-faq", r"Johnson Memorial Health, Gailey Eye Clinic, Aspire", "Johnson Memorial Health, Aspire", "CASE-01"),
    ("ricoh-logo-img", r'<img src=\\"[^"]*?/ricoh\.jpg\\" alt=\\"Ricoh\\" height=\\"22\\"> ?', "", "SITE-07"),
    ("n-barcode", r"2D bar code", "2D barcode", "CASE-05"),
    ("n-onsite-meta", r"on-site facilities management program saved", "onsite facilities management program saved", "CASE-05"),

    # ---- SITE-08 Kofax (the Automated Forms Processing page stays; the brand goes)
    ("k-title", r"Automated Forms Processing with Kofax", "Automated Forms Processing", "SITE-08"),
    ("k-poss", r"Kofax(?:’|')s Intelligent", "Intelligent", "SITE-08"),
    ("k-ice", r"Kofax Intelligent Capture and Exchange", "Intelligent Capture and Exchange", "SITE-08"),
    ("k-ics", r"Kofax Communication Server", "Communication Server", "SITE-08"),
    ("k-cap", r"Kofax Capture", "Intelligent Capture", "SITE-08"),
    ("k-solutions", r"Kofax solutions, products and technologies", "These solutions, products and technologies", "SITE-08"),
    ("k-software", r"VAF provides Kofax software for capture and exchange", "VAF provides software for capture and exchange", "SITE-08"),
    ("k-also", r"Kofax also supplies software", "The same product family also includes software", "SITE-08"),
    ("k-desc", r"Kofax intelligent capture and exchange from VAF", "Intelligent capture and exchange from VAF", "SITE-08"),
    ("k-partners-caption", r"OnBase by Hyland, Square 9, Kofax, OPEX, Fujitsu and Canon", "OnBase by Hyland, Square 9, OPEX, Fujitsu and Canon", "PROCPIL-02"),
    ("k-see-pages", r"OnBase, Square 9 Smart Search and Kofax", "OnBase and Square 9 Smart Search", "SITE-08"),
    ("k-platforms", r"OnBase by Hyland, Square 9 Smart Search and Kofax for capture and forms", "OnBase by Hyland and Square 9 Smart Search, with intelligent capture for forms", "SITE-08"),
    ("k-list-and", r"(OnBase|Square 9)(?:,| and) Kofax\b", r"\1", "SITE-08"),

    # ---- SITE-07 Ricoh (support pages for existing Ricoh customers go too)
    ("ric-grid", r"Match software to your Ricoh, Canon, Kyocera or HP fleet", "Match software to your Canon, Kyocera or HP fleet", "SITE-07"),
    ("ric-drivers-1", r"Ricoh drivers, specifications and “how to” self-help\. Online interactive Ricoh training\. ", "", "SITE-07"),
    ("ric-drivers-2", r"Ricoh drivers, specifications and “how to” self-help\.\s*Online interactive Ricoh training\.\s*", "", "SITE-07"),
    ("ric-page", r"This page links Ricoh drivers, specifications and how-to self-help, plus online interactive Ricoh training\.", "This page links manufacturer drivers, specifications and how-to self-help.", "SITE-07"),
    ("ric-link-sent", r"for Ricoh, Canon, HP, scanners and phone systems", "for Canon, HP, scanners and phone systems", "SITE-07"),
    ("ric-link-sent-2", r"for Ricoh, Canon, HP,", "for Canon, HP,", "SITE-07"),
    ("ric-from", r"from Ricoh, Canon, PaperCut and more", "from Canon, PaperCut and more", "SITE-07"),
    ("ric-tools-1", r"Ricoh FlexRelease CX Cloud Print Service, ", "", "SITE-07"),
    ("ric-tools-2", r"Ricoh Device Manager NX, ", "", "SITE-07"),
    ("ric-tools-3", r"including Ricoh FlexRelease CX, ", "including ", "SITE-07"),
    ("ric-tools-4", r"such as Ricoh Enhanced Lock Print NX, ", "such as ", "SITE-07"),
    ("ric-tools-5", r"Ricoh, Canon, Kyocera", "Canon, Kyocera", "SITE-07"),

    # ---- SITE-19 Elevate alongside the other phone platforms
    ("el-pillar", r"RingCentral, Mitel and 8x8 certified, serving Indiana and beyond", "Partnerships with RingCentral, Mitel, 8x8 and Elevate, serving Indiana and beyond", "SITE-19"),
    ("el-evv", r"Mitel, 8x8 in Indiana", "Mitel, 8x8, Elevate in Indiana", "SITE-19"),

    # ---- ABOUT-12 / SITE-16 / BLOG-01 / CONTACT / HOME text
    ("foot-label", r'"foot_label": "Not sure\? Take the assessment"', '"foot_label": "Not sure? Take the assessment."', "HOME-15"),
    ("slug-hospital", r"community-hospital-patient-records", "regional-hospital-patient-records", "CASE-04"),
    ("chair-faq", r"Van Ausdall & Farrar, Inc\. is privately owned and operated in Indianapolis\. Eric von Grimmenstein, who joined in 1977, has been president since 1994\.",
     "Privately owned and operated in Indianapolis. Eric von Grimmenstein, who joined in 1977, is Chairman.", "ABOUT-12"),
    ("home-timeline-87", r'"VAF enters the copier business\."', '"Entered the copier business."', "HOME-23"),
    ("home-timeline-15", r'"VAF opens the Document Conversion Center\."', '"Opened the Document Conversion Center."', "HOME-24"),
    ("home-timeline-16", r'"VAF opens the Print Fulfillment Center\."', '"Opened the Print Fulfillment Center."', "HOME-25"),
    ("contact-next", r"If the question is about an existing device or agreement, it is routed to the Customer Care Center, which responds right away and dispatches a certified technician locally\.(?! Service calls get an onsite)",
     "If the question is about an existing device or agreement, it is routed to the Customer Care Center, which responds right away and dispatches a certified technician locally. Service calls get an onsite response in an average of 4 hours anywhere in Indiana.", "CONTACT-01"),
    ("cserv-faq", r"Customer Care responds right away, and onsite response for copier calls anywhere in Indiana is an average of 4 hours\.(?= Remote)", "Customer Care responds right away, and a technician arrives onsite in an average of 4 hours anywhere across the state of Indiana.", "CSERV-02"),
    ("comm-diff", r"Through our partnerships with RingCentral, Mitel and 8x8,", "Through our partnerships with RingCentral, Mitel, 8x8 and Elevate,", "COMMPIL-01"),
    ("comm-diff-2", r"Through our partnerships with RingCentral, Mitel, and 8x8,", "Through our partnerships with RingCentral, Mitel, 8x8 and Elevate,", "COMMPIL-01"),
]

REMOVED_PAGES = ("virtualsitevisit.html", "case-studies/gailey-eye-clinic.html")


def text_pass():
    n = 0
    for f in TEXT_FILES:
        p = os.path.join(ROOT, f)
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8").read()
        t = s
        for _id, pat, rep, _rows in RULES:
            t = re.sub(pat, rep, t)
        if t != s:
            if f.endswith(".json"):
                json.loads(t)
            if not CHECK:
                open(p, "w", encoding="utf-8").write(t)
            n += 1
    return n


# ------------------------------------------------------------------ structure helpers
def mentions(o, needle):
    if isinstance(o, str):
        return needle in o
    if isinstance(o, list):
        return any(mentions(i, needle) for i in o)
    if isinstance(o, dict):
        return any(mentions(v, needle) for v in o.values())
    return False


def prune(o, pred):
    """Remove, from every list in o, the elements pred() says go (cards, menu entries, bullets). Returns the number removed."""
    n = 0
    if isinstance(o, list):
        keep = []
        for i in o:
            if pred(i):
                n += 1
            else:
                keep.append(i)
        o[:] = keep
        for i in o:
            n += prune(i, pred)
    elif isinstance(o, dict):
        for v in o.values():
            n += prune(v, pred)
    return n


def drop_vsv(x):
    if isinstance(x, str):
        return bool(re.search(r"virtualsitevisit|[Vv]irtual [Ss]ite [Vv]isit|[Tt]ake the virtual site visit", x)) and len(x) < 60
    if isinstance(x, list):
        return len(x) <= 6 and any(isinstance(i, str) and ("virtualsitevisit" in i or i in ("Virtual site visit", "Virtual Site Visit")) for i in x)
    if isinstance(x, dict):
        return len(x) <= 8 and any(isinstance(v, str) and (v in ("Virtual site visit", "Virtual Site Visit") or "virtualsitevisit" in v) for v in x.values()) or \
            ("sub_label" in x and x.get("sub_label") == "Virtual site visit") or ("link_label" in x and x.get("link_label") == "Virtual site visit")
    return False


def drop_gailey(x):
    if isinstance(x, str):
        return x in ("Gailey Eye Clinic", "Gailey")
    if isinstance(x, dict) and x.get("partner_name") == "Ricoh":
        return True
    if isinstance(x, list) and x and x[0] == "Document finishing":
        return True
    if isinstance(x, list):
        return len(x) <= 6 and any(isinstance(i, str) and ("gailey-eye-clinic" in i or "eye-care-practice" in i) for i in x)
    if isinstance(x, dict):
        return len(x) <= 8 and any(isinstance(v, str) and ("gailey-eye-clinic" in v or "eye-care-practice" in v) for v in x.values())
    return False


def drop_ricoh_item(x):
    if isinstance(x, str):
        return "Ricoh" in x and len(x) < 90
    if isinstance(x, list):
        return len(x) <= 6 and isinstance(x[0], str) and x[0].startswith("Ricoh") or (len(x) == 2 and isinstance(x[0], str) and "Ricoh drivers" in x[0])
    return False


def drop_kofax_item(x):
    return isinstance(x, list) and 1 < len(x) <= 6 and x[0] == "Kofax"


def drop_stat_4000(x):
    return isinstance(x, list) and len(x) == 2 and isinstance(x[1], str) and re.match(r"Phone systems deployed since 1983", x[1] or "") is not None


def drop_pages():
    n = 0
    for f in [B + "content.json", B + "extra-pages.json"]:
        d, ind, ea, nl = load(f)
        pages = d["pages"] if isinstance(d, dict) else d
        keep = [p for p in pages if p["file"] not in REMOVED_PAGES]
        if len(keep) != len(pages):
            if isinstance(d, dict):
                d["pages"] = keep
            else:
                d[:] = keep
            n += len(pages) - len(keep)
            if not CHECK:
                save(f, d, ind, ea, nl)
    for f in sorted(glob.glob(os.path.join(ROOT, B + "overrides.*.json"))):
        rf = os.path.relpath(f, ROOT)
        d, ind, ea, nl = load(rf)
        gone = [k for k in d if k in REMOVED_PAGES]
        for k in gone:
            del d[k]
            n += 1
        if gone and not CHECK:
            save(rf, d, ind, ea, nl)
    return n


def prune_files():
    n = 0
    for f in TEXT_FILES:
        p = os.path.join(ROOT, f)
        if not f.endswith(".json") or not os.path.exists(p):
            continue
        d, ind, ea, nl = load(f)
        before = json.dumps(d, sort_keys=True)
        prune(d, drop_vsv)
        prune(d, drop_gailey)
        prune(d, drop_kofax_item)
        if "overrides" in f or f.endswith("content.json") or f.endswith("extra-pages.json"):
            prune(d, drop_ricoh_item)
        if json.dumps(d, sort_keys=True) != before:
            if not CHECK:
                save(f, d, ind, ea, nl)
            n += 1
    return n


# ------------------------------------------------------------------ per-page edits
def drop_where(secs, pred):
    secs[:] = [s for s in secs if not pred(s)]


def home(secs):
    for s in secs:
        if s.get("type") == "video" and s.get("id") == "film":      # HOME-34: no "filmed with VAF people" line
            s["intro"] = ""
        if s.get("type") == "contact" and s.get("id") == "contact":  # HOME-37
            s["body"] = "Tell us what you run and what is not working. One of our technology advisors will set up a time to review your situation. Or start with our complimentary assessment."


def about(secs):
    drop_where(secs, lambda s: s.get("id") in ("nps", "leadership") or s.get("heading") in ("Real customer comments", "Community"))
    for s in secs:
        if s.get("type") == "hero" and s.get("image") == "assets/gen-hq-1200.jpg":      # ABOUT-02: the picture is not the headquarters
            for k in ("image", "image_alt", "image_w", "image_h"):
                s.pop(k, None)
            s["layout"] = "centered"
        if s.get("id") == "why":
            s["bullets"] = []                                                        # ABOUT-06
        if s.get("type") == "video" and s.get("id") == "film":
            s["intro"] = ""                                                          # ABOUT-09
            s["caption"] = ""
        if s.get("type") == "resources" and s.get("heading") == "Keep exploring VAF":
            for it in s["items"]:
                it[2] = re.sub(r"Eighteen Indiana organizations", "Seventeen Indiana organizations", it[2])


def blog(secs):
    for s in secs:
        if s.get("type") == "hero":
            s["heading"] = "Insights from Van Ausdall & Farrar"
            s["subhead"] = "Practical guidance on managed IT, cybersecurity, cloud, business phone systems, print, and document management for Indianapolis businesses."


def managed_print(secs):                              # MPRINT-01
    drop_where(secs, lambda s: s.get("type") == "comparison" and "Lease, rent or buy" in s.get("heading", ""))


def copier_service(secs):                             # CSERV-01
    for s in secs:
        if s.get("type") == "hero":
            s["subhead"] = ("Certified field service technicians are on the road across the state of Indiana every day. Our Customer Care Center responds right away, "
                            "Monday through Friday, 7:00am to 5:00pm, and a technician arrives onsite in an average of 4 hours. Remote diagnostics fix many problems without a visit at all.")


def doc_conversion(secs):                             # DOCCONV-01: the seven timing tags go, the stage names and descriptions stay
    for s in secs:
        if s.get("type") == "flow":
            for st in s.get("steps", []):
                st["when"] = ""


def voice(secs):                                      # VOICE-01 / VOICE-02
    hero = [s for s in secs if s.get("type") == "hero"]
    lead = [s for s in secs if s.get("type") == "leadform"]
    paras = [
        "Van Ausdall & Farrar’s Voice Processing, Digital Dictation and Speech Recognition technology solutions date back to 1914. So it’s safe to say we have the region’s most experienced team, delivering automation with advanced technological features such as voice speech system recognition, automated distribution and report workflows that address fast ROI and drive down total cost of ownership. Our goal is to implement a front-end solution that helps you address the bottom-line benefit.",
        "For the first 70 years of our history, we serviced the healthcare and legal industries exclusively. Today, we continue to design HIPAA-compliant solutions for healthcare companies, hospitals and specialty care facilities as well as sole proprietor and enterprise law firms. In addition, professionals in law enforcement, court room recording and automatic business meeting transcription seek our complete line of enterprise class voice recognition and text technology solutions. Our long standing relationships with well-known manufacturers like M*Modal, SpeechMotion, Winscribe, Dragon Speak, Olympus, Philips and VIQ Solutions help make our speech voice processing and speech recognition system solutions 112 years above the rest.",
        "The artistry of voice processing and words recognition are a very detailed discipline of creating documentation suitable for sophisticated information technology management systems and designed to deliver automatic correction based on voice recognition. Using templates customized for different industries, our voice processing solutions compute electronic medical records (EMR) and other highly regulated documents with state-of-the-art precision.",
    ]
    body = {"type": "detail", "alt": False, "eyebrow": "Communication", "heading": "Voice processing, digital dictation and speech recognition",
            "body": "\n\n".join(paras) if False else " ".join(paras[:1]), "bullets": []}
    new = []
    new += hero
    new.append(body)
    for t in paras[1:]:
        new.append({"type": "detail", "alt": len(new) % 2 == 0, "eyebrow": "Communication", "heading": "", "body": t, "bullets": []})
    new.append({"type": "detail", "alt": len(new) % 2 == 0, "eyebrow": "Communication", "heading": "Our services include", "body": "",
                "bullets": ["SpeechMotion", "Dictation", "Voice Recognition", "Court Recording", "Voice Capture", "Voice Workflow"]})
    new += lead
    secs[:] = new


def contact(secs):                                    # CONTACT-02: add the 4-hour line to the checklist, keep the other three
    for s in secs:
        b = s.get("bullets")
        if isinstance(b, list) and "Customer Care responds right away" in b and "Onsite response in an average of 4 hours" not in b:
            b.insert(b.index("Customer Care responds right away") + 1, "Onsite response in an average of 4 hours")


def pillars_print(secs):
    pass


def final_pages():
    for file, fn in (("index.html", home), ("about.html", about), ("blog.html", blog), ("services/managed-print.html", managed_print),
                     ("services/copier-service.html", copier_service), ("services/document-conversion.html", doc_conversion),
                     ("services/voice-recognition.html", voice), ("contact.html", contact)):
        if CHECK:
            continue
        edit_page(file, fn)


def redirects():
    n = 0
    for f in (B + "redirects.csv", B + "redirects.json"):
        p = os.path.join(ROOT, f)
        s = open(p, encoding="utf-8").read()
        t = s
        t = re.sub(r'("from": "/virtualsitevisit",\s*"to": )"/virtualsitevisit"', r'\1"/about"', t)
        t = re.sub(r"(/virtualsitevisit,)/virtualsitevisit\b", r"\1/about", t)
        t = t.replace("/case-studies/community-hospital-patient-records", "/case-studies/regional-hospital-patient-records")
        if t != s:
            n += 1
            if not CHECK:
                open(p, "w", encoding="utf-8").write(t)
    return n


def migration_map():
    """The old-address map (it feeds the redirect files): the two removed pages point at their nearest live page."""
    f = B + "content.json"
    d, ind, ea, nl = load(f)
    n = 0
    for m in (d["pitch"]["migration"]["map"], d["pitch"]["search"]["site_audit"]["migration"]["map"]):
        for k, v in (("/virtualsitevisit", "about.html"), ("/case-studies/gailey-eye-clinic", "case-studies.html")):
            if k in m and m[k] != v:
                m[k] = v
                n += 1
    if n and not CHECK:
        save(f, d, ind, ea, nl)
    p = os.path.join(ROOT, B + "redirects.csv")
    t = open(p, encoding="utf-8").read()
    if "/virtualsitevisit," not in t:
        if not CHECK:
            open(p, "w", encoding="utf-8").write(t.rstrip("\n") + "\n/virtualsitevisit,/about,301,Page removed in the final review\n")
        n += 1
    return n


def main():
    steps = {}
    steps["migration map"] = migration_map()
    steps["drop pages"] = drop_pages()
    steps["prune cards/menus"] = prune_files()
    steps["text rules"] = text_pass()
    final_pages()
    steps["redirects"] = redirects()
    print("changed:", steps)
    left = []
    pats = r"MiCloud|Client Service Center|Ricoh|Kofax|imageRUNNER|Customer Delivery Partner|within 24 hours|1241 N Wells|[Vv]irtual [Ss]ite [Vv]isit|virtualsitevisit|gailey|Gailey|Know Be4|Pro-Bind"
    for f in TEXT_FILES:
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            s = open(p, encoding="utf-8").read()
            for m in re.finditer(pats, s):
                left.append((f, s[max(0, m.start() - 70):m.end() + 70].replace("\n", " ")))
    print("still mentioned:", len(left))
    for f, c in left[:60]:
        print(" ", f.split("/")[-1], "|", c)


if __name__ == "__main__":
    main()
