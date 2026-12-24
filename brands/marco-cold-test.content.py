#!/usr/bin/env python3
"""Marco Technologies (St. Cloud, MN; local teams in 16 states): three directions. Every fact is from marconet.com
(fetched by newclient.py in this run) or the brief. Anything not sourced is on pitch["confirm"].
Run: python3 brands/marco-cold-test.content.py"""
import json
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "marco-cold-test.content.json")
CLIENT_REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "out-marco-cold-test")
SITE = "https://www.marconet.com"

CLIENT = "Marco Technologies"
SHORT = "Marco"
PHONE, PHONE_HREF = "800.847.3098", "tel:+18008473098"
EMAIL = "marco@marconet.com"
FOUNDED = "1973"
REGION = "us"

# ------------------------------------------------------------------ sourced facts
TESTIMONIALS = [  # published on marconet.com (home page and the Northern Cass case study)
    ["It was the people. Marco has been fantastic with response times and new ideas.", "Cory Steiner", "Superintendent, Northern Cass School District"],
    ["Our technology advisor was very helpful, understood what we needed and was able to come up with solutions and pricing geared to that.", "Kristi Wohlleber", "Iowa Wesleyan University"],
    ["Marco was very thorough in their process for bringing a customer onboard to the cloud. They had all of the steps we needed to go through laid out.", "Scott Larson", "Marshfield Area Chamber of Commerce and Industry"],
    ["Quality service, provided by a knowledgeable staff at a fair price.", "Sam Johnson", "Rides"],
    ["They have helped with a wide range of problems and always seem to have an answer for my specific issue.", "Joe Igo", "GP Companies"],
]
HOME_VOICES = [TESTIMONIALS[0]]  # one featured quote on the home page: it names the place, the service and the detail

# City, state, lon, lat. Street addresses are published for the headquarters only; the other offices are named by city on /locations.
OFFICES = [
    ["St. Cloud", "Minnesota", -94.16, 45.56], ["Milwaukee", "Wisconsin", -87.91, 43.04], 
    ["Des Moines", "Iowa", -93.62, 41.59], ["St. Louis", "Missouri", -90.20, 38.63], ["Louisville", "Kentucky", -85.76, 38.25],
    ["Hunt Valley", "Maryland", -76.65, 39.49], ["Basking Ridge", "New Jersey", -74.55, 40.69], ["Lincoln", "Rhode Island", -71.44, 41.92],
]
STATES = ["Illinois", "Indiana", "Iowa", "Kentucky", "Maryland", "Michigan", "Minnesota", "Missouri", "Nebraska", "New Jersey", "North Dakota", "Pennsylvania", "Rhode Island", "South Dakota", "Wisconsin"]  # fifteen named on /locations; the page says sixteen
PARTNERS = ["Microsoft", "Cisco Meraki", "Dell Technologies", "HP", "Canon", "Konica Minolta", "Arctic Wolf", "CrowdStrike", "Barracuda", "Crestron"]
AWARDS = [  # [mark, title, body]; each line is an award logo or news item on marconet.com/about
    ["2026", "Nexera Service Excellence Trustmark", "Awarded for consistent, high-quality service based on independently measured performance data."],
    ["2026", "Channel Futures MSP 501", "Marco Technologies is ranked on the 2026 MSP 501."],
    ["2026", "Arctic Wolf Partner of the Year, North Central", "Arctic Wolf named Marco its 2026 Partner of the Year for the North Central region."],
    ["2026", "CRN Solution Provider 500", "Marco is listed among the 2026 CRN Solution Provider 500."],
]
LEADERS = [["Brian Wyatt", "Chief Executive Officer"], ["Trevor Akervik", "President of Print Division"], ["Clay Ostlund", "President of SaaS and Technology"],
           ["Jolene Shaughnessy", "Vice President of Human Resources"], ["Paul Keller", "Chief Financial Officer"]]
TIMELINE = [
    ["1973", "A typewriter shop in St. Cloud", "Gary Marsden and Dave Marquardt, the Mar in Marco, buy a typewriter shop in St. Cloud, Minnesota."],
    ["1987", "One headquarters", "Three St. Cloud offices consolidate into a new corporate headquarters. Marco has 83 employees."],
    ["1997", "A technology company", "Marco is repositioned as a technology company."],
    ["2008", "Managed Print and IT", "Managed Print and IT Services are developed to give clients more effective ways to implement technology."],
    ["2012", "A 77,000 sq. ft. headquarters", "The St. Cloud headquarters moves to a new 77,000 sq. ft. office and distribution center. Marco has 21 offices in five states and 431 employees."],
    ["2021", "Twelve states", "Doug Albregts moves from President to CEO. Marco has locations in 12 states and over 1,200 employees."],
    ["2023", "Fifty years", "Marco celebrates its 50th anniversary with offices in 15 states."],
    ["2026", "A logistics center in Des Moines", "Marco opens a new logistics center in the Des Moines area to support national expansion."],
]
INDUSTRY_LIST = [  # name, one line (home page tile), image
    ["Manufacturing", "Bridge the gap between IT and OT, keeping systems secure, connected, and compliant.", ""],
    ["Healthcare", "Secure, compliant technology for organizations where protecting patient data and care are paramount.", "assets/photo-4.jpg"],
    ["Education", "Use our pre-negotiated contracts to get the tech and expertise you need for less.", "assets/photo-9.jpg"],
    ["Local and state government", "Modern IT and cybersecurity built around public accountability, tight budgets, and growing compliance requirements.", ""],
    ["Nonprofit", "Access reliable IT, print, and voice solutions scaled to fit a mission-driven budget.", ""],
    ["Construction", "Have one point of contact for IT, print, voice, and security across every jobsite.", ""],
    ["Retail", "Get technology that solves problems without creating more of its own.", ""],
    ["Legal", "Technology and document management for law firms.", ""],
    ["Financial services", "IT, print and security for financial organizations.", ""],
]

# slug, nav label, short, one-line, image, eyebrow, heading, subhead, benefits [[t,b]], included [..], faq [[q,a]]
SERVICES = [
    ["managed-it", "Managed IT", "managed IT", "Managed IT, Microsoft 365, cloud, networks, storage and an on-site IT resource you direct, from a regional team that knows you by name.", "assets/photo-5.jpg",
     "IT support", "IT support that {{keeps up}} with how you grow.",
     "Managed IT, Microsoft 365 and licensing, cloud, networks and data storage, backed by a regional team that knows your name.",
     [["Strategic resourcing", "A full-time IT resource you direct, while Marco handles the hiring and HR."],
      ["Microsoft 365 and licensing", "Targeted IT support and simpler license management in one place."],
      ["Network, access and connectivity", "Improve performance and efficiency across every site and every cloud workload."],
      ["The Insights Platform", "Follow tickets, order supplies, track devices and manage subscriptions from one dashboard."]],
     ["Managed IT services", "Microsoft 365 and licensing support", "Cloud services: backup, migration, infrastructure and SaaS", "Network, access and connectivity", "Data center and storage", "Strategic resourcing, a full-time IT resource you direct"],
     [["Who will we work with day to day?", "Managed services clients have their own regional team that gets to know them on a first-name basis."],
      ["How is pricing structured?", "It depends on the service. Marco designs its pricing to be transparent and predictable. The pricing page has a quick estimate for managed IT, automation and voice."],
      ["Can Marco add IT staff without a new hire?", "Yes. Strategic resourcing places a full-time IT resource you direct, while Marco handles hiring and HR. One manufacturer added an on-site IT professional this way and kept its managed IT and security monitoring."]]],
    ["cybersecurity", "Cybersecurity", "cybersecurity", "Cyber operations, security assessments, CMMC consulting and physical security, from one provider that also runs your IT.", "",
     "Cybersecurity", "Protection added where it does the {{most good}}.",
     "Cyber operations for prevention and incident response, security assessments, CMMC consulting and physical security under one roof.",
     [["Cyber operations", "Targeted support on prevention and incident response."],
      ["Security assessment", "Identify risks and get a 5-year roadmap."],
      ["CMMC consulting", "From the first gap analysis to ongoing compliance for CMMC Level 2."],
      ["Physical security", "Video surveillance and access control that run on your network and fit your IT."]],
     ["Cyber operations: prevention and incident response", "Security assessment with a 5-year roadmap", "CMMC consulting for Level 2", "Microsoft 365 security-gap diagnostic", "Video surveillance, on-premises or cloud-based", "Access control systems"],
     [["Can Marco work with the security equipment we already have?", "In many cases, yes. Marco's specialists assess your current setup first, and where existing hardware is compatible they build around it."],
      ["Are there contracts for schools and nonprofits?", "Yes. Marco holds CPC Contract #23.3, which covers security cameras, intrusion detection and door access controls for schools in Minnesota, North Dakota and South Dakota."],
      ["What is the difference between on-premises and cloud surveillance?", "On-premises systems store footage locally and typically offer higher image quality and more control. Cloud systems are easier to manage remotely and scale across locations."]]],
    ["managed-print", "Managed Print", "managed print", "Managed print for offices, schools and cities, with devices, software and service from one team.", "assets/photo-6.jpg",
     "Managed print", "Print costs you can {{see}}, and then lower.",
     "Marco typically saves clients 10-15% on print. Northern Cass School District printed 200,000 fewer pages in six months.",
     [["Less waste", "Northern Cass School District reduced print volume by 200,000 pages in six months."],
      ["Safer documents", "A passcode at the printer means a job waits for its owner."],
      ["Many sites, one program", "The City of Rockford has 40+ print machines across multiple locations under managed print."],
      ["Software included", "Print management software simplifies print management for your IT team."]],
     ["Print assessment", "Office copiers and printers", "Print management software such as PaperCut", "Wide format and production print", "Document management", "Office shredding"],
     [["Should I buy, lease or use managed print?", "It depends on how your team works and what you print. Marco recommends devices independently and can compare the three for your office."],
      ["Which devices does Marco provide?", "Marco is a Canon Authorized Dealer and works with Konica Minolta and HP, among others, so the recommendation follows your needs rather than a single brand."],
      ["How do I start?", "Request a print assessment. A print technology advisor reviews your fleet and recommends changes to reduce cost."]]],
    ["copiers-printers", "Copiers and Printers", "copiers and printers", "Office copiers, wide format, production and industrial print, document management and shredding.", "",
     "Copiers and printers", "The right {{device}} for how your team prints.",
     "Independent recommendations, national buying power and industry-specific experience on every copier, printer and document workflow.",
     [["Independent suggestions", "Marco helps you find the right print equipment and is paid to recommend what fits, not one brand."],
      ["National buying power", "Marco's scale gives it purchasing power and competitive pricing."],
      ["Industry-specific experience", "Equipment and workflows are matched to how your industry prints."],
      ["Document management", "Start automating paper-based processes with document management software."]],
     ["Office copiers and printers", "Wide format print for trade show materials and more, in-house", "Production print", "Industrial print", "Document management", "Print management software", "Office shredding"],
     [["Should I buy, lease or use managed print for my copiers?", "It depends on how your team works and what you print. Marco recommends devices independently and can compare the options for your office."],
      ["Does Marco offer shredding?", "Yes. Office shredding protects your data after it leaves your hands. Central Minnesota Credit Union and Quinlivan & Hughes both have shredding case studies."]]],
    ["communications", "Phone and Audio/Visual", "phone and audio/visual", "Cloud and on-premises phone systems, managed voice, meeting rooms and digital signage.", "assets/photo-2.jpg",
     "Communications", "Phones and rooms that work {{wherever}} people do.",
     "Cloud-based and on-premises phone systems, managed voice, collaboration software and audio/visual design through installation and support.",
     [["Cloud-based phone", "A system that supports work wherever it happens."],
      ["On-premises phone", "The reliability of a traditional system."],
      ["Audio/visual", "Meeting rooms and common spaces, designed, installed and supported."],
      ["Managed voice", "Marco manages updates and maintenance so your IT team does not have to."]],
     ["Cloud-based phone systems", "On-premises phone systems", "Managed voice services", "Meeting spaces and room automation", "Digital signage", "Paging and sound masking", "A/V support"],
     [["Which A/V brands does Marco work with?", "Cisco, Crestron, Neat and Poly, plus Extron, Toshiba and Sharp, so equipment follows your space and budget rather than a single brand."],
      ["Can digital signage do more than show static content?", "Yes. It supports interactive wayfinding maps, touch kiosks and live content feeds, managed centrally in the cloud."],
      ["Which cloud platform does Marco use for unified communications?", "Webex. Marco's managed voice guide explains why it chose it."]]],
    ["ai-automation", "AI and Automation", "AI and automation", "Business process automation, AI strategy, custom agentic AI tools and an AI risk assessment.", "assets/photo-1.jpg",
     "AI and automation", "Manual work turned into {{reliable}} workflows.",
     "Turn manual processes into reliable workflows that save time and cut rework, with AI planned and governed from the start.",
     [["Business process automation", "Start automating manual, repetitive processes."],
      ["AI strategy", "See where agentic AI could bring real value to your organization."],
      ["AI build", "Implement custom agentic AI tools."],
      ["AI risk and readiness", "Find every AI tool in use, the data it touches and your governance gaps, with a 90-day action plan."]],
     ["Business process automation", "Document workflow automation", "AI strategy", "Custom agentic AI tools", "AI Risk and Readiness Assessment"],
     [["What does the AI Risk and Readiness Assessment cover?", "It finds every AI tool in use, the data it touches and your governance gaps, and ends with a clear 90-day action plan."],
      ["Is my data ready for automation?", "Marco's automation page asks this first. The work starts from how your data and documents flow today."],
      ["How do I see where I stand?", "Take the technology checkup. It evaluates readiness across IT, cybersecurity, communications and AI."]]],
    ["consulting", "Consulting and Assessments", "consulting and assessments", "Fractional CIO and CISO, technology and security assessments, CMMC and AI readiness.", "",
     "Consulting and assessments", "See where a few smart changes make a {{big difference}}.",
     "Fractional vCIO and vCISO leadership, technology and security assessments, and a plan for what is next.",
     [["Fractional consulting", "A vCIO or vCISO to align your technology strategy with your goals."],
      ["Technology assessment", "See where your technology could be serving you better."],
      ["Security assessment", "Identify risks and get a 5-year roadmap."],
      ["Technology checkup", "Personalized recommendations in minutes, across IT, cybersecurity, communications and AI."]],
     ["Fractional consulting (vCIO and vCISO)", "Technology assessment", "Security assessment", "AI Risk and Readiness Assessment", "CMMC consulting", "Microsoft 365 diagnostic"],
     [["What does the Microsoft 365 diagnostic do?", "A secure, automated tool inside Marco's platform that finds security gaps and ways to save in your Microsoft 365 environment. Marco's IT specialists review the findings with you."],
      ["Is there an obligation?", "Marco's page says the specialist review of your findings comes with zero obligation."],
      ["Where do I begin?", "Take the technology checkup, or bring Marco a problem and it will connect you with the right person to solve it."]]],
]
SVC = {s[0]: s for s in SERVICES}


# ------------------------------------------------------------------ helpers
def desc(text, n=155):
    """A meta description: whole sentences up to the limit, never a clipped one."""
    if len(text) <= n:
        return text
    out = ""
    for sent in re.split(r"(?<=[.?]) ", text):
        if len((out + " " + sent).strip()) > n:
            break
        out = (out + " " + sent).strip()
    return out or text[:n].rsplit(" ", 1)[0].rstrip(",;:") + "."


def brief(text, n=150):
    """A blurb for a tile or card: the first whole sentence."""
    first = re.split(r"(?<=[.?]) ", text.strip(), maxsplit=1)[0]
    return first if first.endswith((".", "?")) else first.rstrip(",;:") + "."


def plain(t):
    return t.replace("{{", "").replace("}}", "")


def _flow(fid, eyebrow, heading, intro, steps, receive_label="What the district received", alt=True, result=None):
    d = {"type": "flow", "id": fid, "alt": alt, "eyebrow": eyebrow, "heading": heading, "intro": intro, "receive_label": receive_label,
         "steps": [{"label": a, "when": b, "summary": c, "title": d_, "body": e, "receive": f} for a, b, c, d_, e, f in steps]}
    if result:
        d["result"] = result
    return d


def _ba(bid, heading, b_title, b_body, b_items, a_title, a_body, a_items, b_eyebrow="Before", a_eyebrow=f"With {SHORT}"):
    return {"type": "beforeafter", "id": bid, "eyebrow": "Before and after", "heading": heading,
            "before": {"eyebrow": b_eyebrow, "title": b_title, "body": b_body, "items": b_items},
            "after": {"eyebrow": a_eyebrow, "title": a_title, "body": a_body, "items": a_items}}


LEADFORM = {"type": "leadform", "alt": True, "id": "start", "heading": "Bring us a problem. We will show you what is possible.",
            "body": "Marco will give you a clear picture and connect you with the right specialist.", "submit": "Talk to a Specialist", "note": "A person replies, not an autoresponder."}

SERVICE_MODULES = {
    "managed-print": [
        _ba("ba", "From documents left on the tray to a job that waits for its owner", "Printing by accident", "Documents were sent to the printer, sometimes by accident, costing the district machine and paper costs.",
            ["Confidential pages left on the printer until picked up", "Only five printers across the whole campus", "Many jobs printed and never collected"],
            "Konica Minolta copiers and PaperCut", "A passcode at the printer completes the job, so people print what needs printing.",
            ["200,000 fewer pages in six months", "Only five printers across the campus", "No limit on prints, only a check that they are needed"], b_eyebrow="Northern Cass School District, before", a_eyebrow="Northern Cass School District, after"),
    ],
    "managed-it": [
        _ba("ba", "From a district with gaps in coverage to wireless in nine buildings", "Wireless that could not support BYOD", "Alexandria Public Schools had good infrastructure but not the coverage a bring-your-own-device program needs.",
            ["Students asked for current technology", "Coverage gaps found by a network study", "A locked-down network"],
            "150 access points, nine buildings", "Marco and Cisco designed the wireless network for up to 2,000 users, with no network downtime during the upgrade.",
            ["Traffic went from 100 to 1,200 users overnight", "A Cisco content filtering appliance", "Parent consent and teacher approval built into the policy"], b_eyebrow="Alexandria Public Schools, before", a_eyebrow="Alexandria Public Schools, after"),
    ],
}


def service_page(slug, navlabel, short, one, image, eyebrow, heading, subhead, benefits, included, faq):
    hero = {"type": "hero", "layout": "split" if image else "centered", "eyebrow": eyebrow, "heading": heading, "subhead": subhead,
            "primary": {"label": "Talk to a Specialist", "href": "contact.html"}}
    if image:
        hero.update({"image": image, "image_alt": navlabel, "image_w": 800, "image_h": 460})
    secs = [hero, {"type": "cards", "alt": True, "eyebrow": "What it covers", "heading": f"What {SHORT} {short} covers", "items": benefits}]
    secs += SERVICE_MODULES.get(slug, [])
    secs.append({"type": "detail", "eyebrow": "What is included", "heading": "What you get", "body": f"{one} The list is what the {SHORT} team does under this line.", "bullets": included,
                 "image": image or "", "image_alt": f"{navlabel}: a photograph from a Marco customer site goes here", "flip": True})
    secs.append({"type": "faq", "heading": f"Questions about {navlabel.lower()}", "items": faq})
    rel = [s for s in SERVICES if s[0] != slug][:3]
    secs.append({"type": "resources", "alt": True, "heading": "Related solutions", "intro": "More of what Marco runs for the same customers.",
                 "items": [[r[1], r[1], brief(r[3], 110), f"See {r[1]}", f"services/{r[0]}.html"] for r in rel]})
    secs.append(LEADFORM)
    return {"file": f"services/{slug}.html", "title": f"{navlabel} | {CLIENT}", "description": desc(f"{one} {plain(subhead)}"),
            "crumbs": [["Home", "index.html"], ["Solutions", "services.html"], [navlabel, f"services/{slug}.html"]], "sections": secs}


WHEEL_ITEMS = [[s[1], brief(s[3], 140), f"services/{s[0]}.html", w] for s, w in zip(SERVICES, ["Managed IT", "Cybersecurity", "Managed print", "Copiers", "Phone and A/V", "AI", "Consulting"])]
CASE_FLOW = _flow("flow", "A district project, start to finish", "How Alexandria Public Schools got wireless for 2,000 {{users}}",
                  "Marco and Cisco built the network behind the district's bring-your-own-device program.",
                  [("Coverage study", "Marco and Cisco engineers", "A study of the existing networks showed good infrastructure, but not the coverage BYOD needs.", "Coverage study",
                    "Marco's senior systems engineers and Cisco studied the district's networks.", ["Wireless coverage gaps found in the schools"]),
                   ("Design and install", "Nine buildings", "150 wireless access points, built for up to 2,000 users.", "Design and install",
                    "Marco designed and implemented the wireless infrastructure for the district.", ["150 wireless access points", "Capacity for up to 2,000 users"]),
                   ("Content filtering", "Cisco appliance", "Students gained safe access to the sites and applications they need.", "Content filtering",
                    "Marco implemented a Cisco content filtering appliance that also sets bandwidth for every type of device.", ["A set-it-and-forget-it appliance"]),
                   ("Go live", "Network traffic", "Traffic grew from 100 to 1,200 users overnight.", "Go live",
                    "The district had approved the policy and informed parents before the access points went live.", ["No network downtime during the upgrade"])],
                  receive_label="What the district received", alt=True,
                  result={"figure": "150 access points across nine buildings", "label": "The switch-over was seamless, and we appreciated that there was no network downtime during the upgrade."})
PROOF_ITEMS = [{"n": "1973", "text": True, "label": "Founded in St. Cloud", "sub": "A typewriter shop that became a technology company"},
               {"n": "16", "count": 16, "label": "States with local Marco teams", "sub": "Backed by a national service network"},
               {"n": "200,000", "count": 200000, "label": "Fewer pages printed in six months", "sub": "Northern Cass School District, managed print"}]
PROOF_SOURCES = [{"label": "marconet.com/about", "href": SITE + "/about"}, {"label": "marconet.com/locations", "href": SITE + "/locations"},
                 {"label": "marconet.com/northern-cass", "href": SITE + "/northern-cass-school-district-case-study-managed-print-services"}]


def proofband(pid, heading):
    return {"type": "proofband", "id": pid, "dark": True, "eyebrow": "Marco in numbers", "heading": heading, "items": PROOF_ITEMS,
            "foot": "From Marco's own pages:", "sources": PROOF_SOURCES}


def services_tiles(items):
    return [[s[1], brief(s[3], 140), f"services/{s[0]}.html", s[4]] for s in items]


def build():
    brand = {
        "accent": "#FFC937", "ink_secondary": "#183B67", "navy": "#183B67", "bg_alt": "#F1F5FB", "chrome": "light", "chrome_bg": "#FFFFFF",
        "fonts": {"heading": "Poppins", "body": "Montserrat"}, "radius": 20, "button_radius": 100,
        "logo": "assets/logo-1.svg", "logo_alt": CLIENT, "logo_w": 156, "logo_h": 62,
        "logo_note": "Their own logo file from marconet.com (navy wordmark, gold arc) on a light header.",
        "phone": PHONE, "phone_href": PHONE_HREF, "email": EMAIL,
        "utility": [{"label": "Support", "href": "support.html"}, {"label": "Locations", "href": "locations.html"}],
        "cta": {"label": "Talk to a Specialist", "href": "contact.html"},
        "sticky": {"primary": "Talk to a Specialist", "primary_href": "contact.html", "secondary": f"Call {SHORT}", "secondary_href": PHONE_HREF},
        "launcher": {"label": "Already a customer?", "eyebrow": "The fast lane", "title": "What do you need today?",
                     "links": [["Support and service requests", "support.html"], [f"Call {PHONE}", PHONE_HREF]],
                     "note": "Most Marco offices are open Monday through Friday, 8 a.m. to 5 p.m. local time.", "phone": PHONE, "phone_href": PHONE_HREF},
        "social": {}, "tagline": "Technology made clear.",
        "footer_columns": [
            {"title": "Solutions", "links": [[s[1], f"services/{s[0]}.html"] for s in SERVICES]},
            {"title": "Company", "links": [["About", "about.html"], ["Industries", "industries.html"], ["Locations", "locations.html"], ["Support", "support.html"], ["Contact", "contact.html"]]},
            {"title": "Reach Marco", "links": [[PHONE, PHONE_HREF], [EMAIL, "mailto:" + EMAIL], ["4510 Heatherwood Road, St. Cloud, MN 56301", "locations.html"]]},
        ],
        "legal": [["Privacy Policy", SITE + "/privacy-policy"], ["Cookie Policy", SITE + "/cookie-policy"]],
    }
    schema = {"org_name": CLIENT, "org_url": SITE, "org_logo": SITE + "/hubfs/raw_assets/public/Marco_2026/images/marco-logo.svg",
              "org_description": "Managed IT, cybersecurity, managed print, phone and audio/visual, and AI and automation for organizations in 16 states, since 1973.",
              "sameAs": [], "telephone": "+1-800-847-3098",
              "short_name": SHORT, "title_city": "St. Cloud", "cities": [o[0] for o in OFFICES] + ["Peoria", "Rockford", "Evansville", "Cedar Rapids", "Sioux City", "Owensboro", "Bowling Green", "Jefferson City", "Omaha", "Middletown", "Williamsport", "Wausau"],
              "area_served": [{"@type": "State", "name": s} for s in STATES],
              "meta_tail": "Marco Technologies, managed IT, cybersecurity and print.",
              "local": [{"slug": "st-cloud", "name": f"{CLIENT} headquarters", "street": "4510 Heatherwood Road", "city": "St. Cloud", "region": "MN", "postal": "56301",
                         "telephone": "+1-800-847-3098", "openingHours": "Mo-Fr 08:00-17:00", "lat": 45.56, "lon": -94.16}]}
    nav = [
        {"label": "Solutions", "href": "services.html", "children": [[s[1], f"services/{s[0]}.html"] for s in SERVICES] + [["All solutions", "services.html"]]},
        {"label": "Industries", "href": "industries.html", "children": [["All industries", "industries.html"]]},
        {"label": "About", "href": "about.html", "children": [["About", "about.html"], ["Locations", "locations.html"], ["Support", "support.html"], ["Contact", "contact.html"]]},
    ]
    lead = [SVC[k] for k in ("managed-print", "managed-it", "cybersecurity")]
    rest = [SVC[k] for k in ("copiers-printers", "communications", "ai-automation", "consulting")]
    pages = []
    pages.append({"file": "index.html", "title": f"Managed IT, Cybersecurity and Print | {CLIENT}",
        "description": "Managed IT, cybersecurity, managed print, phone systems and AI for organizations in 16 states. A regional team that knows your name, since 1973.",
        "compose": {
            "showcase": ["hero", "partners", "voices", "proofband", "wheel", "map", "faq", "contact"],
            "clean": ["hero-light", "partners", "proofband-l", "feat-print", "feat-it", "voices-l", "services-l", "doors-l", "faq", "contact"],
            "press": ["hero-press", "voices-p", "services-p", "feat-it", "proofband-p", "story", "seal", "faq", "contact"]},
        "sections": [
        {"type": "hero-layered", "id": "hero", "eyebrow": "St. Cloud, Minnesota, since 1973", "heading": "Technology {{made clear}}.",
         "subhead": "IT support, managed print, cybersecurity, phones and everything else, with a regional team in 16 states that knows you by name.",
         "primary": {"label": "Talk to a Specialist", "href": "contact.html"},
         "art": False, "image": "assets/photo-1.jpg", "image_w": 800, "image_h": 460, "alt": "A hand typing on a laptop beside a glowing analytics display, from Marco's own website", "note": ""},
        {"type": "hero", "id": "hero-light", "layout": "split", "eyebrow": "Managed IT, print and security", "heading": "One team for IT, print and {{security}}.",
         "subhead": "Marco runs managed IT, print, cybersecurity and phones for businesses, schools and public agencies, with local teams in 16 states. One team owns the answer.",
         "primary": {"label": "Talk to a Specialist", "href": "contact.html"},
         "image": "assets/photo-5.jpg", "image_alt": "An IT professional at a dual-monitor workstation in an evening office, from Marco's own website", "image_w": 800, "image_h": 460},
        {"type": "hero-press", "id": "hero-press", "masthead": ["Since 1973", "St. Cloud, Minnesota", "Local teams in 16 states"],
         "heading": "Fifty years of making business {{technology}} clear.",
         "subhead": "Marco manages IT, cybersecurity, print and communications for businesses, schools and public agencies, with local teams in 16 states. It began as a typewriter shop in St. Cloud in 1973.",
         "primary": {"label": "Talk to a Specialist", "href": "contact.html"},
         "lead": {"kicker": "Managed print", "title": "Northern Cass School District printed 200,000 fewer pages in six months",
                  "body": "Konica Minolta copiers and PaperCut software, with a passcode at the printer.", "image": "assets/photo-6.jpg",
                  "alt": "A hand operating the touchscreen panel of a Marco-supplied copier", "href": "services/managed-print.html", "label": "Read about managed print"},
         "side": [["IT support", "150 access points across nine buildings at Alexandria Public Schools", "services/managed-it.html"],
                  ["Cybersecurity", "From a first gap analysis to ongoing CMMC Level 2 compliance", "services/cybersecurity.html"],
                  ["AI and automation", "An AI risk assessment that ends in a 90-day action plan", "services/ai-automation.html"]]},
        {"type": "partners", "id": "partners", "caption": "Technology partners named on Marco's pages", "items": PARTNERS},
        {"type": "testimonials", "id": "voices", "alt": True, "layout": "feature", "eyebrow": "Northern Cass School District", "heading": "What {{changed}} at Northern Cass School District", "items": [t[:3] for t in HOME_VOICES]},
        {"type": "testimonials", "id": "voices-l", "alt": True, "layout": "feature", "eyebrow": "Northern Cass School District", "heading": "What {{changed}} at Northern Cass School District", "items": [t[:3] for t in HOME_VOICES]},
        {"type": "testimonials", "id": "voices-p", "layout": "feature", "eyebrow": "Northern Cass School District", "heading": "What {{changed}} at Northern Cass School District", "items": [t[:3] for t in HOME_VOICES]},
        proofband("proofband", "Fifty years in, still {{measured}} by what customers keep."),
        proofband("proofband-l", "Fifty years in, still {{measured}} by what customers keep."),
        proofband("proofband-p", "A company built on one {{commitment}}."),
        {"type": "wheel", "id": "wheel", "eyebrow": "Our solutions", "heading": "Seven lines of work, one {{regional}} team", "intro": "From a copier to a cybersecurity roadmap, your first call goes to the same Marco team.", "items": WHEEL_ITEMS, "panel_eyebrow": "Start here", "link_label": "See the solution"},
        CASE_FLOW,
        {"type": "map", "id": "map", "heading": "Local teams in 16 {{states}}", "intro": "Offices across the Midwest, Mid-Atlantic and Northeast, backed by a national service network and a logistics hub in Des Moines. Pins mark a selection of the cities Marco names.", "region": REGION, "zoom": False, "ring": 0,
         "items": [{"name": o[0], "lon": o[2], "lat": o[3], "href": "locations.html", "sub": f"{o[1]} office", "hq": i == 0, "link": "Office details", "ring": False} for i, o in enumerate(OFFICES)]},
        {"type": "detail", "id": "feat-print", "eyebrow": "Managed print", "heading": "Less paper, and a job that waits for its {{owner}}", "body": "A school district with only five printers on campus stopped unintended printing by adding a passcode at the machine.",
         "bullets": ["40+ print machines across multiple locations at the City of Rockford, under one managed print program", "Passcode release at the printer, so confidential pages never wait on the tray", "Devices recommended independently, with national buying power"], "image": "assets/photo-6.jpg",
         "image_alt": "A hand operating the touchscreen panel of a Marco-supplied copier", "image_w": 800, "image_h": 460, "cta": {"label": "See managed print", "href": "services/managed-print.html"}},
        {"type": "detail", "id": "feat-it", "flip": True, "eyebrow": "IT support", "heading": "An on-site IT professional, {{without}} the full-time hire", "body": "A fast-growing manufacturer already had Marco managed IT and Arctic Wolf security monitoring, and added a full-time Marco IT professional at its facility.",
         "bullets": ["On-site support for daily operations", "Remote monitoring and management for the infrastructure", "Security monitoring running in the background"], "image": "assets/photo-2.jpg",
         "image_alt": "The desk phone in a conference room, where the meeting starts", "image_w": 800, "image_h": 460, "cta": {"label": "See managed IT", "href": "services/managed-it.html"}},
        {"type": "services", "id": "services-l", "heading": "More ways {{Marco helps}}", "intro": "Phones, rooms, AI and the plan behind them.", "items": [t if t[3] else t[:3] + [img] for t, img in zip(services_tiles([SVC["communications"], SVC["ai-automation"], SVC["copiers-printers"], SVC["consulting"]]), ["", "", "assets/photo-6.jpg", "assets/photo-5.jpg"])]},
        {"type": "services", "id": "services-p", "heading": "From copiers to {{cybersecurity}}", "intro": "Seven lines of work, each with its own page.", "items": services_tiles(lead) + services_tiles(rest)},
        {"type": "doors", "id": "doors-l", "dark": True, "eyebrow": "Whoever you are", "heading": "New to Marco, a customer, or buying on {{contract}}?", "intro": "Three ways in, each with the answer people ask first.",
         "items": [{"kicker": "New to Marco", "title": "Find out where your technology stands.", "image": "assets/photo-9.jpg", "alt": "Collage of professionals across healthcare, manufacturing and education using Marco", "bullets": ["A technology checkup across IT, security, communications and AI", "A specialist who connects you with the right person"], "href": "contact.html", "cta": "Talk to a Specialist", "icon": "partner"},
                   {"kicker": "Already a customer", "title": "Open a request or call the help desk.", "image": "assets/shots/home-laptop.png", "alt": "Marco's own website on a laptop, screenshot of the live page", "bullets": [f"Help desk: {PHONE}", "Service requests and the knowledge base"], "href": "support.html", "cta": "Get support", "icon": "support"},
                   {"kicker": "Schools and nonprofits", "title": "Buy through a pre-negotiated contract.", "image": "assets/shots/page3-laptop.png", "alt": "Marco's industries page on a laptop, screenshot of the live page", "bullets": ["CPC Contract #23.3 covers cameras, intrusion detection and door access", "Available to schools in Minnesota, North Dakota and South Dakota"], "href": "industries.html", "cta": "See industries", "icon": "lock"}]},
        {"type": "timeline", "id": "story", "eyebrow": "Our story", "heading": "From a typewriter shop to {{national}} technology", "intro": "Milestones from Marco's own history.", "items": [TIMELINE[0], TIMELINE[3], TIMELINE[4], TIMELINE[7]]},
        {"type": "seal", "id": "seal", "eyebrow": "Recognition", "heading": "What the industry says, in {{2026}}", "intro": "Awards and rankings shown on Marco's pages.", "items": AWARDS, "source": "Source: marconet.com/about"},
        {"type": "faq", "id": "faq", "alt": True, "heading": "Questions before the {{first call}}", "items": [
            ["Who will we work with day to day?", "Managed services clients have their own regional team that gets to know them on a first-name basis."],
            ["What if we are outside an office area?", "Marco provides support nationwide. Most tech issues are resolved remotely, and a logistics hub in Des Moines, Iowa, enables 2-day shipping."],
            ["How does Marco price its services?", "It depends on the service. Marco designs its pricing to be transparent and predictable, and the pricing page has a quick estimate."],
            ["Where do I start if I do not know what I need?", "Take the technology checkup, or bring Marco a problem and it will connect you with the right person to solve it."]]},
        {"type": "contact", "id": "contact", "dark": True, "heading": "Talk to your regional {{Marco}} team", "body": "Bring an IT problem, a print fleet to review or a security question. Marco will give you a clear picture and connect you with the right specialist.", "options": ["Not sure yet, tell us what you need"] + [s[1] for s in SERVICES], "submit": "Talk to a Specialist", "note": "A person replies, not an autoresponder."},
    ]})
    pages.append({"file": "services.html", "title": f"Solutions: Managed IT, Security, Print and AI | {CLIENT}", "description": "Managed IT, cybersecurity, managed print, copiers, phone and audio/visual, AI and automation, and consulting from one regional team.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Solutions", "heading": "Solutions that fix problems without {{adding more}}.", "subhead": "Seven lines of work from one partner, with a regional team that knows your name.", "primary": {"label": "Talk to a Specialist", "href": "contact.html"}},
        {"type": "resources", "alt": True, "heading": "The seven {{solutions}}", "intro": "What each covers, and the questions people ask.", "items": [[s[1], s[1], brief(s[3], 110), f"See {s[1]}", f"services/{s[0]}.html"] for s in SERVICES]},
        {"type": "faq", "heading": "Questions about our {{solutions}}", "items": [["What size businesses does Marco work with?", "Marco's solutions page covers organizations of many sizes, from schools and cities to manufacturers and law firms."], ["Can we start with one solution?", "Yes. Bring Marco a problem and it will connect you with the right person to solve it."], ["How is pricing structured?", "It depends on the service, and Marco designs its pricing to be transparent and predictable."]]},
        LEADFORM]})
    for s in SERVICES:
        pages.append(service_page(*s))
    pages.append({"file": "industries.html", "title": f"Industries We Serve | {CLIENT}", "description": "Manufacturing, healthcare, education, government, nonprofit, construction, retail, legal and financial services. Marco brings industry expertise to each.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Industries", "heading": "A partner that already knows {{your world}}.", "subhead": "Marco brings industry expertise across nine kinds of organization.", "primary": {"label": "Talk to a Specialist", "href": "contact.html"}},
        {"type": "tabs", "id": "markets", "eyebrow": "Nine industries", "heading": "Where Marco brings {{expertise}}",
         "items": [{"label": i[0], "title": i[0], "body": i[1], "bullets": [], "image": i[2], "image_alt": f"{i[0]}: a photograph of a Marco customer site goes here", "href": "contact.html", "link_label": f"Talk about {i[0].lower()}"} for i in INDUSTRY_LIST]},
        {"type": "cards", "alt": True, "eyebrow": "Public sector", "heading": "Pre-negotiated {{contracts}}", "items": [["Education", "Pre-negotiated contracts get schools the technology and expertise they need for less."], ["Physical security", "CPC Contract #23.3 covers security cameras, intrusion detection and door access for schools in Minnesota, North Dakota and South Dakota."]]},
        LEADFORM]})
    pages.append({"file": "about.html", "title": f"About {CLIENT}: Since 1973 | {CLIENT}", "description": "Marco opened in St. Cloud, Minnesota in 1973 and now has local teams in 16 states. Meet the leadership team and read the history.",
        "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "About Marco", "heading": "We start with understanding {{everything}}.", "subhead": "Marco does not start by selling you something. The mission is to bring clarity and strategic execution to business technology, so organizations can pursue their goals with confidence.",
         "primary": {"label": "Find locations", "href": "locations.html"}, "image": "assets/photo-9.jpg", "image_alt": "Collage of professionals across healthcare, manufacturing and education using Marco", "image_w": 1400, "image_h": 1354},
        {"type": "stats", "alt": True, "items": [["1973", "Founded in St. Cloud"], ["16", "States with local teams"], ["77,000 sq. ft.", "Headquarters and distribution center, opened 2012"], ["2-day", "Shipping from the Des Moines logistics hub"]]},
        {"type": "detail", "eyebrow": "Values", "heading": "What makes Marco {{Marco}}", "body": "The values are hired on, trained on and fixed when the company falls short: be curious, move fast together, bring solutions, and act with integrity, care and respect. The leadership team is Brian Wyatt, Chief Executive Officer; Trevor Akervik, President of Print Division; Clay Ostlund, President of SaaS and Technology; Jolene Shaughnessy, Vice President of Human Resources; and Paul Keller, Chief Financial Officer.",
         "bullets": ["Be curious", "Move fast, together", "Bring solutions", "Act with integrity, care and respect"], "image": "", "image_alt": "Marco leadership and team at the St. Cloud headquarters, to be photographed", "flip": True},
        {"type": "timeline", "id": "story", "eyebrow": "Our story", "heading": "Fifty years of {{change}}, one commitment", "items": TIMELINE},
        {"type": "seal", "id": "seal", "eyebrow": "Recognition", "heading": "When you love what you do, it {{shows}}", "items": AWARDS, "source": "Source: marconet.com/about"},
        {"type": "faq", "heading": "About {{Marco}}", "items": [["Where is Marco headquartered?", "At 4510 Heatherwood Road in St. Cloud, Minnesota."], ["Who is the CEO?", "Brian Wyatt, appointed in October 2025."], ["Does Marco have a partner program?", "Yes. The channel partner program is for agents, copier dealers, and MSPs and MSSPs."]]}]})
    pages.append({"file": "locations.html", "title": f"Marco Locations in 16 States | {CLIENT}", "description": "Marco has local teams in 16 states across the Midwest, Mid-Atlantic and Northeast, with national support. Headquarters: 4510 Heatherwood Road, St. Cloud, MN.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Locations", "heading": "Local teams in 16 {{states}}.", "subhead": "Offices across the Midwest, Mid-Atlantic and Northeast, backed by a national service network that reaches the rest of the continental United States.", "primary": {"label": "Talk to a Specialist", "href": "contact.html"}},
        {"type": "map", "heading": "Where Marco has {{offices}}", "intro": "Pins mark a selection of the cities named on Marco's locations page. Others include Peoria, Rockford, Evansville, Cedar Rapids, Sioux City, Omaha, Williamsport and Wausau, and Minnesota, North Dakota and South Dakota have more.", "region": REGION, "zoom": False, "ring": 0,
         "items": [{"name": o[0], "lon": o[2], "lat": o[3], "href": "locations.html", "sub": f"{o[1]} office", "hq": i == 0, "link": "Contact", "ring": False} for i, o in enumerate(OFFICES)]},
        {"type": "cards", "alt": True, "eyebrow": "Headquarters", "heading": "St. Cloud corporate {{office}}", "items": [["Address", "4510 Heatherwood Road, St. Cloud, MN 56301"], ["Phone", PHONE], ["Email", EMAIL], ["Hours", "Most Marco offices are open Monday through Friday, 8 a.m. to 5 p.m. local time."]]},
        {"type": "faq", "heading": "Before you {{visit}}", "items": [["Do I need an appointment?", "For sales consultations, reach out first so Marco can connect you with the right specialist."], ["Is there parking?", "All Marco office locations offer free on-site parking."], ["Who do I call after hours for IT support?", f"The help desk is available 24/7 at {PHONE}."]]}]})
    pages.append({"file": "contact.html", "title": f"Contact {CLIENT} | Talk to a Specialist", "description": f"Talk to a Marco specialist about IT, cybersecurity, print, phones or AI. Call {PHONE} or email {EMAIL}.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Contact", "heading": "Bring us a {{problem}}.", "subhead": "Marco will give you a clear picture of what is possible."},
        {"type": "contact", "id": "form", "heading": "Talk to a specialist", "body": f"Tell us what you need, or call {PHONE}.", "options": ["Not sure yet, tell us what you need"] + [s[1] for s in SERVICES], "submit": "Talk to a Specialist", "note": "A person replies, not an autoresponder."},
        {"type": "faq", "heading": "Before you {{write}}", "items": [["What are your office hours?", "Most Marco offices are open Monday through Friday, 8 a.m. to 5 p.m. local time."], ["I am already a customer.", f"Use the support page or call the help desk at {PHONE}."]]}]})
    pages.append({"file": "support.html", "title": f"Client Support and Help Desk | {CLIENT}", "description": f"Existing Marco customers: open a service request, use the platform or call the help desk at {PHONE}.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Support", "heading": "Existing customers, {{the fast lane}}.", "subhead": f"Call {PHONE} for after-hours IT support, or submit a request.", "primary": {"label": f"Call {PHONE}", "href": PHONE_HREF}},
        {"type": "cards", "alt": True, "eyebrow": "The Insights Platform", "heading": "One platform, complete IT {{visibility}}", "items": [["Tickets", "Start a service request and follow its progress."], ["Supplies", "Get ink, toner, laptops and more in a few clicks."], ["Devices", "Track meters, monitor status and stay ahead of what needs attention."], ["Subscriptions", "Manage Microsoft 365 from a user-friendly dashboard."], ["Reports", "See ticket metrics and performance data at any time."], ["Planning", "Get tips on what updates to prioritize and when."]]},
        {"type": "faq", "heading": "Support {{questions}}", "items": [["When is the help desk available?", f"For after-hours IT support, the help desk is available 24/7 at {PHONE}."], ["Where do I sign in?", "The platform login and the service request link are in the Marco site header."], ["Can I find answers myself first?", "Yes. Marco keeps a knowledge base, and the platform shows tickets, devices and subscriptions in one place."]]}]})
    pitch = {
        "qbs_contact": {"name": "Shawn", "email": "shawn@thequantumleap.business", "phone": ""},
        "prepared_for": CLIENT,
        "heard_intro": "Everything here comes from your site and the form our team filled in. Tell us where it is wrong; your words outrank ours.",
        "heard": ["No single sentence was supplied as the promise, so the first screen uses your own headline, Technology Made Clear, and the problems your visitors say they come with.",
                  "No colour, ground, likes, dislikes or notes were given. The brand shown is measured from your live site: gold buttons, navy, Poppins headings, Montserrat body and pill buttons.",
                  "Cold-start test of the new pipeline. Not prepared for the client."],
        "found": ["The home page title is 63 characters; the audit asks for 30 to 60. It carries no FAQ, Service or review markup.",
                  "119 pages were fetched and scored: average 60 out of 100, with 34 pages graded D or F. Case studies and blog posts are the weakest.",
                  "Your site already has real proof, such as 200,000 fewer pages at Northern Cass and 150 access points for Alexandria Public Schools, buried in case studies that are not linked from the home page.",
                  "No office pages carry a street address except headquarters, so most of the 16-state footprint is invisible to local search."],
        "pick_reasons": [], "pick_change": "",
        "alternatives": [["Quantum Showcase", "Layered and image-led. Opens on the technology photograph, then the Northern Cass proof, the seven solutions, a walk-through of the Alexandria wireless project and the office map."],
                         ["Quantum Clean", "White ground and hairline cards, the numbers doing the talking: two photo-led features, the other solutions as tiles and three doors in."],
                         ["Quantum Press", "Editorial and serif. A front page of the strongest customer stories, then the 1973 story and the 2026 recognition."]],
        "choice_intro": "All three are the whole site with the same words and the same proof. The difference is temperament. Open each one and tell us which feels like you.",
        "plan": [["Days 1 to 10", "Choose a direction and confirm the items under To confirm. Shorten the home title and add the FAQ, Service and review markup."],
                 ["Days 10 to 45", "Build the solution and industry pages with the case studies linked from each."],
                 ["Days 45 to 60", "Give every office its own page with an address, a phone number and hours."],
                 ["Days 60 to 90", "Connect the forms to HubSpot with a source field and retire duplicate pages."],
                 ["Day 90", "Re-measure search and answer-engine visibility and compare with the baseline."],
                 ["Launch", "QA on the same gate this preview passed, then redirects tested one by one."]],
        "search": {"heading": "Where you stand in search today, and what changes", "intro": "Not pulled.", "as_of": "", "today_stats": [], "today": [], "after": [], "keep": [], "note": "Client Command had not run its SEO and AEO analysis on this domain."},
        "confirm": [
            "The promise. None was supplied; the hero uses your headline, Technology Made Clear. Tell us the one sentence a visitor must believe.",
            "Colour and type are measured, not supplied: gold #FFC937 (the primary button), navy #183B67, Poppins for headings and Montserrat for body, pill buttons (100px) and 20px cards, all read from your stylesheet. Client Command's branding measure was empty.",
            "Photography is the weakest part of this build. The photographs on your home page are mostly stock: the hero image is a pale gradient, and several show people at desks, so Showcase opens on the AI laptop image (800px wide, so it is soft on a large screen) and Clean on a woman at a monitor. Send real photographs of your people, offices, customers and equipment. Where none exists the build shows a labelled photo placeholder.",
            "Locations: only the St. Cloud headquarters has a street address on your pages. The other offices are named by city from the locations page, and the Minnesota, North Dakota and South Dakota offices are not named at all. Pin positions are city centres. Send the addresses, phone numbers and hours for each office.",
            "Your about page says offices in 15 states (2023); your locations page says local teams in 16 states. This build uses 16.",
            "The 1,200 employees figure on your about page is dated 2021, so it is not shown as a current number.",
            "Awards: the 2026 Nexera Trustmark and MSP 501 are from your about-page news items; the Arctic Wolf and CRN 2026 lines are from award-logo alt text on the same page. Confirm the exact wording and permission to show each.",
            "The Northern Cass quote is the featured proof. Confirm Cory Steiner, the Northern Cass School District and Alexandria Public Schools are happy to be named; both case studies are dated.",
            "The typical managed print saving of 10-15% is from your solutions menu. It is shown as your own statement; confirm what it is based on.",
            "Testimonials: five are shown, all from your site. The GP Companies quote on your home page is cut off mid-sentence, so only its first sentence is used.",
            "Partner names (Microsoft, Cisco Meraki, Dell Technologies, HP, Canon, Konica Minolta, Arctic Wolf, CrowdStrike, Barracuda, Crestron) come from logo alt text on your about page. The logo files were not fetched, so they are set as names. Confirm permission to show each mark.",
            "Industries: nine are listed. Legal and financial services have only a short line here because their pages were not fetched. There are no per-industry pages in this build; say whether to build them.",
            "Services: seven lines were made from your navigation. Document management and shredding sit inside Copiers and Printers; Physical Security sits inside Cybersecurity. Say if either should be its own page.",
            "Only two services carry a before-and-after, both from published case studies. The other service pages have none because no case study backs them, and no process chart was added where none is published.",
            "Social profiles were linked in your footer (Facebook, LinkedIn, Instagram, Twitter, YouTube) but the addresses were not read, so sameAs is empty.",
            "The Insights Platform address was not read; the support page links to the support page only. Send the portal and service-request URLs.",
            "Blog, news, events, podcast (Let's Tech), careers, media kit and partner program pages were not rebuilt. Decide what carries over as it is.",
            "A typeface check: Poppins and Montserrat are on Google Fonts, so they ship as they are. Your pages also load Inter.",
            "Claims taken from your own pages: 10-15% typical print savings, 24/7 help desk, 2-day shipping. They are listed in the claims register with sources.",
            "Scores come from my own reading of the contact sheet, not a person's review. All three sit at the 16 bar mainly because Marco's photography is thin. The first-direction build score is 79, one under the 80 target. The preview notice bar sits off-centre on all three directions (template defect, not content). Blueprint warns: Clean has no process section and only two signature modules, by choice, since no generic process is used.",
            "Open items from the launch list: the lead product line, forms to reuse and who receives each, privacy, terms and cookie text for counsel, DNS and registrar access, the HubSpot tier and page cap.",
        ],
        "review": {"showcase": 16, "clean": 16, "press": 16},
        "footer": "Prepared for Marco Technologies as an internal test. Nothing here is live or indexed. Every fact comes from marconet.com or the brief; what we could not source is listed under To confirm.",
    }
    return {"client": CLIENT, "short": SHORT, "slug": "marco-cold-test", "domain_hint": "marconet.com", "brand": brand, "schema": schema, "nav": nav, "pages": pages, "pitch": pitch,
            "claims_ok": CLAIMS_OK}


CLAIMS_OK = [
    {"text": "Marco typically saves clients 10-15% on print.", "source": SITE + "/"},
    {"text": "Marco typically saves clients 10-15% on print. Northern Cass School District printed 200,000 fewer pages in six months.", "source": SITE + "/"},
    {"text": "A school district with only five printers on campus stopped unintended printing by adding a passcode at the machine.", "source": SITE + "/"},
    {"text": "The help desk is available 24/7 at " + PHONE + ".", "source": SITE + "/locations"},
    {"text": "For after-hours IT support, the help desk is available 24/7 at " + PHONE + ".", "source": SITE + "/locations"},
    {"text": "A logistics hub in Des Moines, Iowa, enables 2-day shipping.", "source": SITE + "/locations"},
    {"text": "Most tech issues are resolved remotely, and a logistics hub in Des Moines, Iowa, enables 2-day shipping.", "source": SITE + "/locations"},
    {"text": "Marco's page says the specialist review of your findings comes with zero obligation.", "source": SITE + "/"},
    {"text": "All Marco office locations offer free on-site parking.", "source": SITE + "/locations"},
    {"text": "The switch-over was seamless, and we appreciated that there was no network downtime during the upgrade.", "source": SITE + "/alexandria-public-schools"},
    {"text": "No network downtime during the upgrade", "source": SITE + "/alexandria-public-schools"},
    {"text": "A passcode at the printer means a job waits for its owner.", "source": SITE + "/northern-cass-school-district-case-study-managed-print-services"},
    {"text": "Security monitoring running in the background", "source": SITE + "/how-a-growing-outdoor-products-manufacturer-strengthened-its-it-strategy"},
    {"text": "The values are hired on, trained on and fixed when the company falls short", "source": SITE + "/about"},
]

if __name__ == "__main__":
    data = build()
    with open(OUT, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"wrote {OUT}: {len(data['pages'])} pages")
