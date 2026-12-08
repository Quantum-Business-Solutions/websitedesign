#!/usr/bin/env python3
"""Apply Brian Courtney's page-by-page review (VAF Website Review v3.xlsx, 8 Dec 2026): HOME-41, COMM-*, INFO-*, PRINT-*, PROC-*, SOL-*, SITE-01.

    python3 scripts/vaf_apply_review_v3.py            # apply (idempotent: a second run changes nothing)
    python3 scripts/vaf_apply_review_v3.py --check    # list what is left (Mitel Gold, Kofax) after the rules ran

Decision (Shawn, 8 Dec): make every change the way Brian wants it, and where a change is sweeping make it everywhere the same text appears.
Blog posts are never edited. Page text lives in brands/vanausdall.content.json, or in an override file when one exists for that page."""
import copy, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = "--check" in sys.argv
B = "brands/vanausdall."

TEXT_FILES = ([B + "content.json", B + "extra-pages.json", B + "llms.txt", "scripts/vaf_launch_files.py"]
              + sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, B + "overrides.*.json")))
              + sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "themes/vaf/modules/*/fields.json"))))
REDIRECT_FILES = [B + "redirects.csv", B + "redirects.json"]

# (id, regex, replacement). Applied to the raw text of every file above, in order.
RULES = [
    # SITE-01, COMM-01, HOME-41: Mitel Gold comes out everywhere
    ("mg-boiler", r"Mitel Gold partner seven years running, in the telecom business since 1983 with more than 4,000 systems deployed\.",
     "In the telecom business since 1983, with more than 4,000 systems deployed."),
    ("mg-bps", r"a dedicated engineering staff, more than 4,000 systems deployed, and Mitel Gold status seven years running\.",
     "a dedicated engineering staff and more than 4,000 systems deployed."),
    ("mg-status", r"VAF has been in the telecom business since 1983, has deployed more than 4,000 systems, and holds Mitel Gold status for seven consecutive years, which places the company in the top 7% of 1,400 Mitel partners in North America\.",
     "VAF has been in the telecom business since 1983 and has deployed more than 4,000 systems."),
    ("mg-with", r", with Mitel Gold partner status for seven years running", ""),
    ("mg-loc", r"with more than 4,000 systems deployed and Mitel Gold status seven years running\.", "with more than 4,000 systems deployed."),
    ("mg-cloud", r"with more than 4,000 systems deployed, and has held Mitel Gold status seven years running\.", "with more than 4,000 systems deployed."),
    ("mg-expl", r"Mitel \(MiExclusive Gold Partner\)", "Mitel"),
    ("mg-support", r"Mitel for premise and cloud with Gold partner support", "Mitel for premise and cloud"),
    ("mg-card", r"MiExclusive Gold Partner seven consecutive years; MiVoice Connect, MiCloud Connect and Enterprise Contact Center Gold Certified\.",
     "MiVoice Connect and Enterprise Contact Center Certified."),
    # COMM-05, COMM-06: the Mitel line on the phone page
    ("mg-line", r"MiVoice Connect, MiCloud Connect and Enterprise Contact Center Gold Certified", "MiVoice Connect and Enterprise Contact Center Certified"),
    ("mg-cert", r"Gold Certified", "Certified"),
    ("mg-faq", r"It has been a Mitel (?:Gold )?partner for seven years running, in the top 7 percent of 1,400 Mitel partners in North America, and has deployed", "It is a Mitel partner and has deployed"),
    ("mg-partner", r"Mitel Gold ([Pp])artner", r"Mitel \1artner"),
    ("mg-facts", r"(NPS [0-9.]+), Mitel Gold,", r"\1,"),
    # COMM-07
    ("rc", r"RingCentral Customer Delivery Partner Certified", "RingCentral Certified Delivery Partner"),
    # COMM-03
    ("rec", r"OakSi RecordX unified recording for fixed line, mobile and VoIP that meets PCI DSS requirements\.",
     "Call recording built into Elevate, RingCentral and 8x8, for fixed line, mobile and VoIP, meeting PCI DSS and HIPAA requirements."),
    # PRINT-03, PRINT-15
    ("ifc", r"Award-winning imageRUNNER ADVANCE copiers", "Award-winning imageFORCE copiers"),
    ("pm", r"including preventative maintenance and same-day repairs for most metro-area calls", "including preventative maintenance and onsite response in an average of 4 hours"),
    # PROC-03, PROC-10, PROC-12: Kofax
    ("kofax1", r"with Kofax intelligent capture", "with intelligent capture"),
    ("kofax2", r"Kofax capture and exchange software", "Capture and exchange software"),
    # PROC-11
    ("finish", r"Automated forms processing, content management and workflow, document scanning and document finishing\.",
     "Automated forms processing, content management and workflow, and document scanning."),
    # SOL-01, SOL-02, SOL-10, SOL-11, SOL-12, SOL-15
    ("sol1", r"Four pillars\. Twelve solutions\.", "Four pillars. Fourteen solutions."),
    ("sol2", r"Four pillars, twelve solutions,", "Four pillars, fourteen solutions,"),
    ("iphone", r"Scan Documents with Your i Phone", "Scan Documents with Your iPhone"),
    ("kb4a", r"Know Be4, Get Your Free Ransomware Simulator Tool Servi\b", "KnowBe4, Get Your Free Ransomware Simulator Tool"),
    ("kb4", r"Know Be4", "KnowBe4"),
    ("score", r"Not sure where to start\? Start with the score\.", "Not sure where to start? Start with the Technology Strength Score."),
    # PRINT-13, SOL-13: the wide format page address (the old address stays out of the build; the redirect list points the old site's address here)
    ("wide", r"services/wids-format", "services/wide-format"),
]

# Metrics that come off the case studies (PRINT-11, PROC-06), wherever the same figure appears
DROP_METRICS = (["Next", "DM and MPS", "Document and print management being added"],
                ["Purchasing", "1 site manager", "Departmental purchases streamlined through FM"])


def load(f):
    raw = open(os.path.join(ROOT, f), encoding="utf-8").read()
    d = json.loads(raw)
    for ind in (1, 2, 3, 4):
        for ea in (False, True):
            if json.dumps(d, indent=ind, ensure_ascii=ea).strip() == raw.strip():
                return d, ind, ea, raw.endswith("\n")
    raise SystemExit("cannot round-trip " + f)


def save(f, d, ind, ea, nl):
    open(os.path.join(ROOT, f), "w", encoding="utf-8").write(json.dumps(d, indent=ind, ensure_ascii=ea) + ("\n" if nl else ""))


# ------------------------------------------------------------------ text rules
def apply_text():
    n = 0
    for f in TEXT_FILES:
        p = os.path.join(ROOT, f)
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8").read()
        t = s
        for _id, pat, rep in RULES:
            t = re.sub(pat, rep, t)
        if t != s:
            if f.endswith(".json"):
                json.loads(t)
            open(p, "w", encoding="utf-8").write(t)
            n += 1
    for f in REDIRECT_FILES:                      # the new address on the right-hand side only; the old site's own address (the left) never contains it
        p = os.path.join(ROOT, f)
        s = open(p, encoding="utf-8").read()
        t = s.replace("/services/wids-format", "/services/wide-format")
        if t != s:
            open(p, "w", encoding="utf-8").write(t)
            n += 1
    return n


# ------------------------------------------------------------------ structure
def walk_lists(o, fn):
    if isinstance(o, list):
        fn(o)
        for x in o:
            walk_lists(x, fn)
    elif isinstance(o, dict):
        for x in o.values():
            walk_lists(x, fn)


def drop_mitel_gold(lst):
    """Short list entries that are only a Mitel Gold claim (ribbon items, bullets, stat pairs) are removed."""
    def hit(e):
        if isinstance(e, str):
            return "Mitel Gold" in e and len(e) < 110
        if isinstance(e, dict):
            return any(isinstance(v, str) and "Mitel Gold" in v and len(v) < 110 for v in e.values())
        if isinstance(e, list) and len(e) <= 3 and all(isinstance(x, str) for x in e):
            return any(("Mitel Gold" in x or "MiExclusive" in x) and len(x) < 110 for x in e)
        return False
    keep = [e for e in lst if not hit(e)]
    if len(keep) != len(lst):
        lst[:] = keep


def drop_metrics(lst):
    keep = [e for e in lst if e not in DROP_METRICS]
    if len(keep) != len(lst):
        lst[:] = keep


def page_container(file):
    """(json file, the page's dict holding "sections") for a page: its override when it has one, else content.json or the extra pages."""
    for f in sorted(glob.glob(os.path.join(ROOT, B + "overrides.*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        if file in d and "sections" in d[file]:
            return os.path.relpath(f, ROOT), file
    return None, file


def edit_page(file, fn):
    """Run fn(sections) on the page's sections, wherever they are stored."""
    f, key = page_container(file)
    if f:
        d, ind, ea, nl = load(f)
        fn(d[key]["sections"])
        save(f, d, ind, ea, nl)
        return
    for f in (B + "content.json", B + "extra-pages.json"):
        d, ind, ea, nl = load(f)
        pages = d["pages"] if isinstance(d, dict) else d
        for pg in pages:
            if pg["file"] == file:
                fn(pg["sections"])
                save(f, d, ind, ea, nl)
                return
    raise SystemExit("page not found: " + file)


def sec(secs, type_=None, heading=None, id_=None):
    for s in secs:
        if (type_ is None or s["type"] == type_) and (heading is None or s.get("heading") == heading) and (id_ is None or s.get("id") == id_):
            return s
    return None


def no_proof(secs):
    """INFO-02, COMM-02, PRINT-02, PROC-02: the stats bar and the trust line under it come off this page (empty lists override the hero's defaults)."""
    h = sec(secs, "hero")
    h["stats"] = []
    h["ribbon"] = []


def phone(secs):
    no_proof(secs)


def managed_it(secs):
    no_proof(secs)
    secs[:] = [s for s in secs if s.get("id") != "flow"]                      # INFO-12
    if sec(secs, id_="managed-security"):
        return
    L = lambda href, text: f'<a href="{href}">{text}</a>'
    new = [
        ("managed-security", "Managed Cybersecurity for Companies with IT Teams",
         "<p>Already have an IT team? You can still get our security. Managed cybersecurity is a standalone offering for larger companies that keep day-to-day IT in-house but want best-in-class protection.</p>"
         f"<p>{L('/services/cybersecurity', 'See how it works: managed security services.')}</p>",
         ["We learn how your security framework compares to best-in-class standards", "We identify the gaps in your current protection",
          "We cover those gaps with proven security services", "We provide, implement, support, and maintain them: ongoing"]),
        ("managed-continuity", "Managed Continuity",
         "<p>Business continuity starts with a question: how long can you go without operating? Your recovery time objective (RTO) drives the solution, backup, disaster recovery, and the plan that gets you working again. "
         "Many SMBs believe they have continuity when they really only have backup. We close that gap, tailoring your continuity plan around the downtime you can actually survive. "
         f"{L('/services/business-continuity', 'Learn more about business continuity and compliance.')}</p>", []),
        ("managed-voice", "Managed Voice",
         "<p>Managed voice brings your phone system into the modern workplace, VoIP and hosted phone service, unified communications, and file sharing, managed by the same team that handles the rest of your IT. "
         f"{L('/services/business-phone-systems', 'Explore business phone systems from Van Ausdall &amp; Farrar.')}</p>", []),
        ("managed-cloud", "Managed Cloud",
         "<p>Move out of the server closet. Managed cloud puts your servers and files where they’re secure, redundant, and reachable from anywhere, hosted servers, SharePoint-type solutions, and highly governed file sharing through our Egnyte partnership. "
         "Every cloud deployment is built on security, redundancy, and trusted partners. "
         f"{L('/services/cloud', 'See what’s possible with cloud solutions from Van Ausdall &amp; Farrar.')}</p>", []),
        ("managed-ai", "Managed AI",
         "<p>AI is ready, right at the finish line. But we don’t just hand companies AI tools. We start with the business problem: the friction, the repeatable processes, the places where AI actually pays off. "
         "That starts with AI readiness, an AI policy and guardrails that let your team adopt it safely, then the use cases that deliver. "
         f"{L('/services/ai-consulting', 'Talk to us about AI consulting for your business.')}</p>", []),
        ("managed-soc", "24/7 Security Operations Center",
         "<p>Security never clocks out, and neither do we. Our security operations center delivers SOC-as-a-service with managed detection and response: trained analysts watching your network around the clock, "
         "finding and stopping threats before they become headlines. Most companies can’t, or can’t afford to, build a SOC of their own. With Van Ausdall &amp; Farrar, you don’t have to.</p>", []),
    ]
    at = next(i for i, s in enumerate(secs) if s["type"] == "cards") + 1
    for k, (id_, heading, body, bullets) in enumerate(new):
        secs.insert(at + k, {"type": "detail", "id": id_, "alt": k % 2 == 1, "eyebrow": "Managed services", "heading": heading, "body": body, "bullets": bullets,
                             "flip": k % 2 == 1})


def copiers(secs):
    no_proof(secs)
    h = sec(secs, "hero")
    h["eyebrow"] = "Copier sales, lease, rental and service"                      # PRINT-01
    secs[:] = [s for s in secs if s["type"] != "model3d"]                          # PRINT-04
    flow = sec(secs, "flow")
    for st in flow["steps"]:
        if st["title"] == "A free print assessment":                               # PRINT-05
            st["title"] = "A free print and security assessment"
        if st["title"] == "The right device, priced three ways":                   # PRINT-06
            st["title"] = "The right device for your environment"
        if st["label"] == "Support":                                               # PRINT-07
            st["receive"] = ["Onsite response in an average of 4 hours" if x.startswith("Same-day service for most metr") else x for x in st["receive"]]
    for it in sec(secs, "fleet")["items"]:
        if it["title"] == "Desktop printers":                                      # PRINT-08, PRINT-09
            if "Zebra" not in it["brands"]:
                it["brands"] = it["brands"] + ", Zebra"
            if "Thermal printer support" not in it["bullets"]:
                it["bullets"].append("Thermal printer support")


def doc_mgmt(secs):
    no_proof(secs)
    cards = sec(secs, "cards")
    cards["items"] = [c for c in cards["items"] if c[0] != "Document finishing"]   # PROC-04
    for s in secs:
        if s["type"] == "resources" and s.get("heading") == "Related document pages":
            for it in s["items"]:
                if it[4] == "services/document-conversion.html" and it[1] == "Document Scanning":
                    it[1] = "Back-File Scanning"                                   # PROC-13


def solutions(secs):
    hs = sec(secs, "hotspots")
    hs["items"] = [i for i in hs["items"] if i.get("title") != "The meeting area"]   # SOL-04


def rename_wide_format():
    """The wide format page's own address: the file key in the content and override files follows the text rule; nothing else to move."""


def main():
    changed = apply_text()
    for f in TEXT_FILES:
        if f.endswith(".json") and os.path.exists(os.path.join(ROOT, f)):
            d, ind, ea, nl = load(f)
            before = json.dumps(d, sort_keys=True)
            walk_lists(d, drop_mitel_gold)
            walk_lists(d, drop_metrics)
            if json.dumps(d, sort_keys=True) != before:
                save(f, d, ind, ea, nl)
                changed += 1
    for file, fn in (("services/business-phone-systems.html", phone), ("services/managed-it.html", managed_it), ("services/copiers.html", copiers),
                     ("services/document-management.html", doc_mgmt), ("solutions.html", solutions)):
        edit_page(file, fn)
    print("files touched by rules:", changed)
    left = []
    for f in TEXT_FILES:
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            s = open(p, encoding="utf-8").read()
            for m in re.finditer(r"Mitel Gold|Gold status|MiExclusive|Gold [Pp]artner|Kofax", s):
                left.append((f, s[max(0, m.start() - 60):m.end() + 60].replace("\n", " ")))
    if CHECK or left:
        print("still mentioned:", len(left))
        for f, c in left[:30]:
            print(" ", f.split("/")[-1], "|", c)


if __name__ == "__main__":
    main()
