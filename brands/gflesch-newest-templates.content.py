#!/usr/bin/env python3
"""Gordon Flesch Company (Madison, WI): three directions. Every fact is from gflesch.com (fetched 22 Dec 2026) or the brief.
Anything not sourced is on pitch["confirm"].
Run: python3 brands/gflesch-newest-templates.content.py"""
import json
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gflesch-newest-templates.content.json")
CLIENT_REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "out-gflesch-newest-templates")
SITE = "https://www.gflesch.com"

CLIENT = "Gordon Flesch Company"
SHORT = "Gordon Flesch"
PHONE, PHONE_HREF = "800.333.5905", "tel:+18003335905"
FOUNDED = ""        # the live site gives "70 years" (2026) and "more than 60 years"; no founding year is stated, see confirm
REGION = "midwest"

# ------------------------------------------------------------------ sourced facts
TESTIMONIALS = [  # [quote, name, company]; all published on gflesch.com
    ["GFC is the Managed Print expert. That's why I know I can rely on them. They are 100% dialed in and take care of the details.", "Steven Inman, Vice President of Technology", "Chicago Cubs"],
    ["I've dealt with Gordon Flesch for over 35 years. From their sales team, machine techs, and Accounts Receivable staff, I've received nothing but the best.", "Bruce Goldade, Copy Center Manager", "University of Wisconsin-Madison Chemistry"],
    ["Gordon Flesch Company is my favorite vendor that I use for our firm. The individuals I work with are always incredibly knowledgeable, can help me with our needs for every single one of our branches all across the United States, and after using them for 6+ years I have never had a single complaint.", "Brandon Boeck, IT Manager", "Matthiesen, Wickert, Lehrer, S.C."],
    ["GFC has been a great partner to help with our needs on campus. They are quick to reply to us when we have issues or questions, and always work for the best solution.", "John Meyer, IT Director", "Wisconsin Lutheran College"],
    ["The service and support is great. I enjoy working with every employee from Sales to support. The Gordon Flesch Company products and services are a great value.", "Jason Thelen, Infrastructure and Security Manager", "Batteries Plus Bulbs"],
]
# slug, city, a1, a2, phone, phone href, label, lon, lat, postal, others [[name, a1, a2, phone, href]]
def _t(p):
    return "tel:+1" + re.sub(r"\D", "", p)

HUBS = [
    ["madison-wi", "Madison", "2675 Research Park Drive", "Madison, WI 53711", "608.271.2100", _t("608.271.2100"), "Corporate headquarters", -89.50, 43.05, "53711",
     [["Technology and Logistics Center, Monona", "2501 Kilgust Road", "Monona, WI 53713", "800.333.5905", PHONE_HREF],
      ["Elevity headquarters", "2675 Research Park Drive", "Madison, WI 53711", "888.733.4060", _t("888.733.4060")]]],
    ["milwaukee-wi", "Milwaukee", "11021 West Lincoln Avenue", "West Allis, WI 53227", "414.321.8844", _t("414.321.8844"), "Regional headquarters", -88.03, 43.01, "53227",
     [["Elevity office, Brookfield", "20300 Water Tower Blvd, Suite 125", "Brookfield, WI 53045", "888.733.4060", _t("888.733.4060")]]],
    ["appleton-wi", "Appleton", "2913 Tempest Court", "Appleton, WI 54913", "920.757.2700", _t("920.757.2700"), "Appleton office", -88.40, 44.25, "54913",
     [["Elevity office, Appleton", "2913 Tempest Court", "Appleton, WI 54913", "888.733.4060", _t("888.733.4060")]]],
    ["geneva-il", "Geneva", "401 North Kirk Road", "Geneva, IL 60134", "630.262.8300", _t("630.262.8300"), "Regional headquarters", -88.31, 41.88, "60134",
     [["Chicago", "200 South Wacker Drive, Suite 675", "Chicago, IL 60606", "630.262.8300", _t("630.262.8300")],
      ["Lake Zurich", "One Corporate Drive, Suite 103", "Lake Zurich, IL 60047", "800.950.4718", _t("800.950.4718")],
      ["Rockford", "6437 E. Riverside Blvd, Suite 107", "Rockford, IL 61114", "815.316.7698", _t("815.316.7698")],
      ["Woodstock", "1290 Lake Avenue, Suite 200", "Woodstock, IL 60098", "815.338.0549", _t("815.338.0549")]]],
    ["indianapolis-in", "Indianapolis", "5602 West 73rd Street", "Indianapolis, IN 46278", "317.284.6700", _t("317.284.6700"), "Regional headquarters", -86.25, 39.87, "46278",
     [["Terre Haute", "1301 Ohio Street", "Terre Haute, IN 47807", "812.232.7784", _t("812.232.7784")],
      ["Columbus, Indiana", "3128 North National Road", "Columbus, IN 47201", "812.372.7871", _t("812.372.7871")]]],
    ["cedar-falls-ia", "Cedar Falls", "5801 Westminster Drive", "Cedar Falls, IA 50613", "319.260.4100", _t("319.260.4100"), "Regional headquarters", -92.47, 42.53, "50613",
     [["Cedar Rapids", "2347 Blairs Ferry NE, Suite 1", "Cedar Rapids, IA 52402", "800.333.5905", PHONE_HREF],
      ["Davenport", "3516 Jersey Ridge Road", "Davenport, IA 52807", "563.359.1458", _t("563.359.1458")],
      ["Dubuque", "998 Fremont Avenue, Suite L6", "Dubuque, IA 52003", "563.585.1087", _t("563.585.1087")],
      ["Fairfield", "406 West Burlington Street", "Fairfield, IA 52556", "641.451.6102", _t("641.451.6102")],
      ["Fort Dodge", "1220 Central Avenue", "Fort Dodge, IA 50501", "515.955.2140", _t("515.955.2140")],
      ["Mason City", "509 S. Federal Avenue, Suite B", "Mason City, IA 50401", "641.423.9154", _t("641.423.9154")],
      ["Spencer", "2712 Highway Blvd, Suite B", "Spencer, IA 51301", "712.580.4214", _t("712.580.4214")]]],
    ["columbus-oh", "Dublin", "5655 Venture Drive", "Dublin, OH 43017", "614.789.5700", _t("614.789.5700"), "Regional headquarters, Columbus area", -83.13, 40.10, "43017",
     [["Mansfield", "2756 Lexington Avenue", "Mansfield, OH 44904", "419.884.2031", _t("419.884.2031")],
      ["Chillicothe", "76 East Main Street", "Chillicothe, OH 45601", "740.772.4991", _t("740.772.4991")],
      ["Findlay", "117 West Sandusky Street", "Findlay, OH 45840", "800.756.1174", _t("800.756.1174")],
      ["Lancaster", "123 South Broad Street, #234", "Lancaster, OH 43130", "740.653.4727", _t("740.653.4727")],
      ["Wooster", "142 West Liberty Street, 2B", "Wooster, OH 44691", "330.263.1114", _t("330.263.1114")]]],
    ["sioux-falls-sd", "Sioux Falls", "2600 West 49th Street", "Sioux Falls, SD 57105", "605.221.0102", _t("605.221.0102"), "Sioux Falls office", -96.77, 43.52, "57105", []],
]
HUB_STATE = {"madison-wi": "Wisconsin", "milwaukee-wi": "Wisconsin", "appleton-wi": "Wisconsin", "geneva-il": "Illinois", "indianapolis-in": "Indiana",
             "cedar-falls-ia": "Iowa", "columbus-oh": "Ohio", "sioux-falls-sd": "South Dakota"}
PARTNERS = ["Canon", "Ricoh", "Lexmark", "HP", "Sharp", "EFI", "Duplo", "Zebra", "PaperCut", "Kofax", "Elevity"]
AWARDS = [  # [mark, title, body]; each line is on gflesch.com/the-gfc-difference (2023 and 2024 listings)
    ["Canon", "Top Dollar Volume Award", "Ten consecutive years, 2023 listing."],
    ["Canon", "Advanced Partner Program", "2023 listing."],
    ["Lexmark", "Largest Independent Dealer Award", "2023 listing."],
    ["Lexmark", "Advisory Council Dealer", "2023 listing."],
    ["Ricoh", "ProVision Certified Dealer", "2024 listing."],
    ["Ricoh", "Highest Major Account Growth Dealer", "2023 listing."],
    ["EFI", "Platinum Partner", "2023 listing."],
    ["ENX", "Elite Dealer", "Named to the 2026 ENX Magazine Elite Dealer list."],
]

IMG = {  # the client's own photographs, from their home page, and screenshots of their real pages
    "hall": ["assets/hallway.webp", 1800, 1200, "Two Gordon Flesch colleagues talking as they walk down a bright office corridor"],
    "lobby": ["assets/milwaukee-chat.webp", 1800, 1201, "Two Gordon Flesch colleagues talking in the lobby of a regional office"],
    "touch": ["assets/printer-scanner.webp", 1200, 800, "A hand tapping the touch panel of a multifunction printer, with a colleague presenting at a display behind"],
    "demo": ["assets/demo-room.webp", 900, 601, "The Appleton demonstration room with a row of multifunction devices"],
    "wide": ["assets/demo-room-2.webp", 900, 601, "A wide-format printer in the demonstration room, with large printed posters beside it"],
    "meet": ["assets/meeting-room.webp", 900, 601, "A Gordon Flesch consultant presenting at a display in a meeting room, with a multifunction device behind"],
    "voice": ["assets/support-headset.jpg", 1200, 800, "A support team member wearing a headset"],
    "shot": ["assets/shots/page2-laptop.jpg", 1200, 784, "The Gordon Flesch integrated solutions page on a laptop"],
    "award": ["assets/photo-3.jpg", 1200, 630, "Four Gordon Flesch sales leaders holding a milestone award for 70 years in business"],
    "assess": ["assets/shots/page3-laptop.jpg", 1200, 784, "The Gordon Flesch business technology needs assessment page on a laptop"],
    "give": ["assets/photo-4.png", 1200, 630, "Gordon Flesch Charitable Foundation grant presentation in Appleton"],
}


def img(k):
    return IMG[k][0]


# ------------------------------------------------------------------ helpers (do not edit)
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


def _flow(fid, eyebrow, heading, intro, steps, receive_label="What you receive", alt=True):
    return {"type": "flow", "id": fid, "alt": alt, "eyebrow": eyebrow, "heading": heading, "intro": intro, "receive_label": receive_label,
            "steps": [{"label": a, "when": b, "summary": c, "title": d, "body": e, "receive": f} for a, b, c, d, e, f in steps]}


def _ba(bid, heading, b_title, b_body, b_items, a_title, a_body, a_items, b_eyebrow="Today", a_eyebrow=f"With {SHORT}"):
    return {"type": "beforeafter", "id": bid, "eyebrow": "Before and after", "heading": heading,
            "before": {"eyebrow": b_eyebrow, "title": b_title, "body": b_body, "items": b_items},
            "after": {"eyebrow": a_eyebrow, "title": a_title, "body": a_body, "items": a_items}}


CTA = "Free Assessment"
LEADFORM = {"type": "leadform", "alt": True, "id": "start", "heading": "Start with a {{free assessment}} of your office technology.",
            "body": "A business technology assessment takes about 30 minutes and usually takes place at your office.", "submit": CTA, "note": "A person replies, not an autoresponder."}

PACKERS_STEPS = [
    ("Walkthrough", "Step 1", "GFC met the team and walked the facilities.", "A walkthrough of the Packers' facilities",
     "GFC met with the Packers to discuss their needs, then walked through their facilities to understand the current setup and find ways to improve office productivity.", ["Needs discussion", "Facility walkthrough"]),
    ("Fleet playbook", "Step 2", "A written plan for the print fleet.", "A print fleet playbook",
     "The playbook included specialized paper trays for the retail team, customized device interface settings and Fiery print servers configured and connected to selected devices.", ["Paper trays for retail", "Custom device settings", "Fiery print servers"]),
    ("Delivery in waves", "Step 3", "Devices arrived around the NFL schedule.", "Delivered in multiple waves",
     "GFC worked around the Packers' hectic schedule and delivered devices in waves. The Packers' IT staff provided networking information and GFC made sure the devices were communicating properly.", ["Staged delivery", "Network setup"]),
    ("Onsite training", "Step 4", "Each group was trained on its own processes.", "Training for each group of users",
     "GFC held onsite user training tailored to the different processes of each group of business users. The Packers said their staff was shockingly excited about the refresh.", ["Onsite training by group"]),
]
PACKERS_FLOW = ("flow", "A real project, step by step", "How the Green Bay Packers' print fleet {{came together}}", "From the Packers case study on the Gordon Flesch site. Click a step.")


def packers_flow(fid="flow", alt=False):
    return _flow(fid, PACKERS_FLOW[1], PACKERS_FLOW[2], PACKERS_FLOW[3], PACKERS_STEPS, "What it included", alt)


CUBS = {"type": "casestudy", "id": "cs", "eyebrow": "Managed print case study, Wrigley Field", "heading": "How the Cubs keep {{game-day printing}} moving",
        "quote": TESTIMONIALS[0][0], "attribution": "Steven Inman, Vice President of Technology, Chicago Cubs",
        "metrics": [["Fleet", "Smaller", "small standalone devices replaced by shared multifunction printers"], ["Output", "200,000+", "prints per season on each of the Home Base and Media Relations machines"],
                    ["Release", "Badge scan", "jobs held in a digital queue until staff scan to print"], ["Areas", "4", "everyday office, game notes, shared areas and the press box"]]}

# slug, nav label, short, one-line, image key, eyebrow, heading, subhead, benefits [[t,b]], included [..], faq [[q,a]]
SERVICES = [
    ["managed-print", "Managed Print Services", "managed print", "GFC takes over updating, maintaining and repairing your printers so your IT team can get back to the work it was hired for.", "meet",
     "Managed print", "Hassle-free print management, {{run for you}}.",
     "Supplies are replenished and preventive check-ups keep things running, so your IT team can get back to what it does best.",
     [["Increase productivity", "Ink and toner supplies are replenished and preventive check-ups keep things running smoothly."],
      ["Save money", "Predictable fixed monthly payments even out cash flow. Less power, paper waste, supplies and downtime add savings."],
      ["Enhance security", "Timely software updates, password protection and follow-me printing close the doors network printers leave open."],
      ["Improve focus", "Your IT department gets back to computers, software, servers and data security."]],
     ["Device management and supply management", "Security protocols and follow-me printing", "Print optimization and print output management", "Cloud and mobile printing", "Print monitoring analytics and user tracking", "Waste reduction and fleet consolidation", "Employee training", "Flexible leasing terms and consolidated spreadsheet invoicing"],
     [["What is print management?", "It can mean different things. A strong provider goes past equipment and a service agreement to address device management, security, optimization, output management, cloud and mobile printing, analytics, supplies, waste, training and fleet consolidation."],
      ["Can we end up with fewer printers?", "Often, yes. GFC notes that many businesses it works with can reduce their fleet, and a print assessment shows where."],
      ["Where do we start?", "With a free business technology needs assessment. It takes about 30 minutes, usually at your office."]]],
    ["copiers-printers", "Copiers, Printers and Scanners", "copiers, printers and scanners", "Office copiers, all-in-one printers, scanners and interactive displays from Canon, Ricoh, Lexmark and other brands, for lease or sale.", "demo",
     "Office equipment", "Copiers and printers sized to your {{office and budget}}.",
     "Canon, Ricoh and Lexmark devices for lease or sale, with technicians behind them and in-house leasing options.",
     [["Office copiers and all-in-ones", "Print, scan, copy and fax in one machine. With the right software they improve workflow and cut waste."],
      ["Printers", "Printers for practically any size of business and budget, with expert technicians to back them up."],
      ["Scanners", "A wide range, from high-resolution color scans to hands-free, high-volume imaging."],
      ["Interactive displays", "Ricoh interactive whiteboards and Sharp AQUOS BOARD displays in a variety of sizes and resolutions."]],
     ["Canon, Ricoh and Lexmark devices", "In-house flexible leasing options", "An interactive product catalog and selection tool", "Supplies, support and product support for existing customers", "Interactive whiteboards and flat panel displays"],
     [["How do we pick the right device?", "Use the interactive product catalog and selection tool on gflesch.com, or ask for a free assessment and a consultant will recommend equipment."],
      ["Can we lease instead of buy?", "Yes. GFC Leasing finances equipment in-house, with leases from 12 to 63 months."],
      ["Who services the equipment?", "GFC's own technicians, from the regional offices."]]],
    ["production-print", "Production and Wide-Format Print", "production and wide-format print", "Production printers, print finishing, large format and thermal printers, installed and supported by GFC's print team.", "wide",
     "Production print", "Production output that {{pays its way}}.",
     "Production printers, finishing, wide format and thermal devices, with in-house technicians and consultants who design the process with you.",
     [["Production printers", "For advertising, high-volume printing, packaging and other business, industrial and marketing output."],
      ["Print finishing", "GFC partners with Duplo USA for inline, near-line and offline finishing, from cutters and folders to UV coaters."],
      ["Wide format", "Posters, banners and technical drawings, including architecture, engineering, construction and GIS work."],
      ["Thermal printers", "Managed print for Zebra thermal printers, with visibility into their location, status and cost."]],
     ["Delivery and installation by in-house technicians", "Digital printing consultants who design the production process with you", "Preventive maintenance and ongoing support", "Inline, near-line and offline finishing with Duplo USA", "Financing through GFC Leasing"],
     [["Do you finish jobs as well as print them?", "Yes. GFC and Duplo USA offer a full line of professional finishing options, available from GFC branch locations."],
      ["Can you manage our thermal printers?", "GFC has joined forces with Zebra to provide Managed Print Services for Zebra thermal printers."],
      ["Can equipment be financed?", "Yes. GFC Leasing provides financing for production and finishing equipment."]]],
    ["print-security", "Print Security", "print security", "Remote monitoring, print management software and security bulletins that protect the printers on your network.", "touch",
     "Print security", "The printers on your network need {{protecting too}}.",
     "Multifunction printers touch networks, cloud programs, mobile devices and more, so GFC deploys enterprise-level print security around them.",
     [["Remote monitoring", "Central management tools watch printers and multifunction devices to help detect, address and prevent external threats."],
      ["Print management software", "GFC deploys tools such as PaperCut, uniFLOW and FMAudit to protect the print environment."],
      ["Security bulletins", "Review current printer security bulletins by brand, or subscribe to updates in your inbox."],
      ["Best-practice guidance", "A five-step infographic on cybersecurity for printers, and articles on threats and solutions."]],
     ["Remote monitoring of printers and multifunction devices", "Print management software", "Timely software updates and password protection", "Follow-me printing", "Security bulletin notifications by brand"],
     [["Why do printers need security?", "Today's multifunction printers connect to networks, cloud programs, mobile devices and IoT technology, so they can be vulnerable like any other endpoint."],
      ["How do I see bulletins for my printers?", "The print security page on gflesch.com lists current bulletins by brand, and a form signs you up for notifications."],
      ["Does this connect to managed print?", "Yes. Updates, password protection and follow-me printing are part of GFC Managed Print."]]],
    ["output-management", "Output Management and Integrated Solutions", "output management", "Software that controls who prints what, when and at what cost, plus scanning and workflow tools that fit your business.", "shot",
     "Integrated solutions", "Know who prints {{what, when}} and what it costs.",
     "Before recommending anything, GFC spends time on your situation, goals and budget, then matches hardware and software to the need.",
     [["Print from any device", "Cloud-based secure printing and scanning from a single platform."],
      ["Secure documents", "Protect documents before, during and after printing."],
      ["Reduce waste", "See how printers are used and cut the pages and cost nobody needed."],
      ["Fit your workflow", "Canon uniFLOW, Kofax eCopy, Tungsten Power PDF, EFI Fiery and Digital StoreFront, and more."]],
     ["Canon uniFLOW output management", "Kofax eCopy", "Tungsten Power PDF", "Canon ImageWARE Accounting Manager for MEAP, for usage reports and cost recovery", "EFI Workflow Server and Fiery Central for production environments"],
     [["What is output management?", "Software that configures with your printer fleet and network to unify the print environment, manage devices, streamline workflows and show how printers are used."],
      ["Can it help with cost recovery?", "Yes. Canon ImageWARE Accounting Manager for MEAP generates usage reports and supports cost recovery."],
      ["Who decides what we get?", "You do, with advice. GFC reviews your situation, goals and budget first."]]],
    ["leasing", "Leasing and Financing", "leasing", "In-house financing since 1974, with leases from 12 to 63 months and no third party involved.", "lobby",
     "Leasing and financing", "In-house financing, {{since 1974}}.",
     "GFC Leasing manages leases in-house, for printers, phone systems, computers, network equipment and more.",
     [["No third parties", "Leasing is fully managed in-house by associates who average 15 years of leasing experience."],
      ["Flexible terms", "Leases run from 12 to 63 months, with step payment or deferred payment terms available."],
      ["No surprises", "No hidden fees or surprises for end-of-term buyouts."],
      ["Many kinds of asset", "Printers, telephone systems, computers, network equipment, software and manufacturing equipment."]],
     ["Customer leasing", "Vendor programs", "Credit application online", "Step payment and deferred payment terms", "More than 8,500 leases serviced"],
     [["Why lease instead of buy?", "Leasing helps conserve capital, provides a hedge against inflation and reduces the risk of equipment obsolescence."],
      ["How long has GFC offered financing?", "GFC created its own in-house financing division in 1974."],
      ["What can be leased?", "Much of the equipment in a typical office. The To Lease or Not to Lease infographic on gflesch.com lists the types."]]],
    ["managed-voice", "Managed Voice Services", "managed voice", "Cloud-based unified communications that bring office, remote and mobile staff onto one managed system.", "voice",
     "Managed voice", "One system for every way your people {{talk}}.",
     "Elevate Managed Voice Services brings your communication channels into one cloud-based system managed and monitored by a service provider.",
     [["Voice, fax and email", "Traditional communication methods, kept."], ["Chat, text and messaging", "Chat, SMS and instant messaging in the same system."],
      ["Video and audio conferencing", "Virtual meetings with screen sharing."], ["Mobile and calendar integration", "Work from an app-enabled computer or phone and join meetings in one click."]],
     ["Desktop phone, computer app or mobile app", "Call recording and a customer call center option", "Advanced reporting and analytics", "Encryption and security management", "Quick and simple upgrades and user installations"],
     [["Who supports it?", "Managed Voice is supported through Elevity. The customer support page lists the support address."],
      ["Does it work for remote staff?", "Yes. It is built to bridge in-office workers, remote employees and customers on a single platform."],
      ["Is it a replacement for our phone system?", "It is an all-in-one communications solution intended to replace separate, older systems. Ask for an assessment to see how it fits."]]],
    ["managed-it", "Managed IT and Security", "managed IT", "Elevity, a division of Gordon Flesch Company, provides technology management with a right-sized plan and robust security.", "hall",
     "Managed IT", "An IT team behind you, at {{a fraction of the cost}}.",
     "Elevity takes a holistic approach with a tailored strategy, robust security and support, so you get the benefits of an in-house IT team.",
     [["Right-sized plan", "A tailored strategy that fits your organization and budget."], ["Robust security", "Protection built into the plan, not added afterward."],
      ["Enterprise-level tools", "Software, hardware, data security and IT infrastructure."], ["Technology360", "An analysis that follows a 30-minute introductory consultation."]],
     ["Introductory 30-minute consultation", "Technology360 analysis", "Software, hardware and infrastructure", "Data security", "Ongoing technical support"],
     [["Who is Elevity?", "A division of Gordon Flesch Company that provides comprehensive technology management services."],
      ["How do we begin?", "With an introductory managed IT consultation: 30 minutes to explore technology management options."],
      ["Who answers support calls?", "Elevity support is on 888.733.4060, listed on the customer support page."]]],
]
SVC = {s[0]: s for s in SERVICES}
SERVICE_MODULES = {
    "managed-print": [packers_flow("flow", False)],
}
SERVICE_QUOTE = {"managed-print": 0}

# slug, name, h1, one, benefits [[t, b]], quote index or None, image key, faq
INDUSTRIES = [
    ["education", "Education", "Schools run better when {{print stops being a project}}.", "More than 4,000 educational institutions and school districts rely on GFC for printing and content management.",
     [["Record safety and confidentiality", "Create secure, electronic versions of paper files with Enterprise Content Management."],
      ["Billing and payments", "Easy billing or card scanning systems make printing simple and efficient, from one department to a whole campus."],
      ["Less paper waste", "Route print jobs to available, budget-friendly printers to cut waste."],
      ["IT time back", "A print assessment often shows a school can reduce the printers it has on hand."]], 3, "lobby",
     [["Which schools do you work with?", "K-12 school districts, private schools, colleges and universities."], ["Is there a guide for schools?", "Yes. The Back to School Print Guide covers how managed print supports current school initiatives."]]],
    ["healthcare", "Healthcare", "More patient care, {{less paperwork}}.", "More than 3,000 healthcare organizations rely on GFC for printing and content management.",
     [["Patient confidentiality", "Enterprise Content Management replaces paper systems with permissions-based electronic folders."],
      ["Pull printing", "Jobs print only when an authorized user scans a card key at the device."],
      ["Secure scanning", "Scan and route documents directly to email or an ECM system."],
      ["More time for care", "Staff spend less time on administrative tasks, printer issues and searching for files."]], None, "touch",
     [["Which healthcare organizations do you work with?", "Health clinics, hospitals and nursing facilities, from independent clinics to major hospital systems."], ["How does this relate to HIPAA?", "Managed print and ECM help clinics and hospitals meet compliance expectations and cut administrative work. Ask your compliance team how they apply to you."]]],
    ["legal", "Legal", "Law firms bill back with {{accuracy}}.", "GFC works with more than 1,800 law offices on workflow, document security, billing and cost-efficiency.",
     [["Accurate bill backs", "Output management with printers or multifunction devices makes cost recovery simple and accurate."],
      ["IT that scales", "Managed IT services help firms improve security and uptime with server, computer and mobile device support."],
      ["Less waste and redundancy", "Enterprise Content Management reduces waste, improves collaboration and raises security."],
      ["Compliance support", "Help staying in compliance with information security laws."]], 2, "hall",
     [["How many law firms do you serve?", "More than 1,800 law offices of all sizes."], ["Can you manage our IT too?", "Yes. Managed IT services are available so firms can focus on their work."]]],
    ["finance", "Finance", "Banks and credit unions get {{security with savings}}.", "Banks, accounting firms, credit unions and wealth management organizations rely on GFC.",
     [["Recapture time and resources", "A phased approach to new multifunction devices with an output management strategy often pays for itself over time."],
      ["Track and manage client records", "An ECM system gives employees an electronic repository with permissions-based access."],
      ["Improve security and compliance", "Protect printed, stored and scanned data from outside breaches and from internal sharing."]], None, "demo",
     [["Who counts as a financial customer?", "Banks, accounting firms, credit unions, wealth management organizations and financial institutions of all sizes."], ["Does GFC offer financing?", "Yes. GFC Leasing has financed equipment in-house since 1974."]]],
    ["insurance", "Insurance", "Nearly 800 insurance organizations run on {{our devices}}.", "From large carriers to agencies and brokers, GFC builds security and billing efficiency into the office.",
     [["Improve compliance", "Paperless files help protect client information and support HIPAA and other regulations."],
      ["Improve workflows", "Multifunction devices reduce the number of machines and interfaces."],
      ["Billing and payments", "Payment and billing systems built for efficiency."]], None, "wide",
     [["How many insurance organizations do you serve?", "Nearly 800, from large carriers to agents, brokers and services."]]],
    ["manufacturing", "Manufacturing", "From job shops to plants, {{documents move faster}}.", "Hundreds of manufacturers, from small job shops to industrial equipment makers, work with GFC.",
     [["Workflows", "Customized solutions such as document management systems store and retrieve data conveniently."],
      ["Customer service", "Better workflows support faster, clearer service to your own customers."],
      ["Thermal printers", "Managed print for Zebra thermal printers gives visibility into labels and cost."]], None, "wide",
     [["Which manufacturers do you work with?", "Hundreds, in a variety of industries, from small job shops to industrial equipment manufacturers."]]],
]
IND = {i[0]: i for i in INDUSTRIES}
FORM_OPTIONS = ["Managed Print", "Copiers, Printers and Scanners", "Production and Wide-Format Print", "Print Security", "Output Management", "Leasing and Financing", "Managed Voice", "Managed IT", "Not sure yet"]


def service_page(slug, navlabel, short, one, imgk, eyebrow, heading, subhead, benefits, included, faq):
    im = IMG[imgk]
    secs = [
        {"type": "hero", "layout": "split", "eyebrow": eyebrow, "heading": heading, "subhead": subhead,
         "primary": {"label": CTA, "href": "contact.html"},
         "image": im[0], "image_alt": im[3], "image_w": im[1], "image_h": im[2]},
        {"type": "cards", "alt": True, "eyebrow": "What changes", "heading": f"What changes with {SHORT} {short}", "items": benefits},
    ]
    secs += SERVICE_MODULES.get(slug, [])
    secs.append({"type": "detail", "eyebrow": "What is included", "heading": "What you get", "body": f"{one} The list is what the {SHORT} team does under this line.", "bullets": included, "image": im[0], "image_alt": im[3], "flip": True})
    if slug in SERVICE_QUOTE:
        secs.append({"type": "testimonials", "alt": True, "heading": "What customers say", "items": [TESTIMONIALS[SERVICE_QUOTE[slug]][:3]]})
    secs.append({"type": "faq", "heading": f"Questions about {navlabel.lower()}", "items": faq})
    secs.append(LEADFORM)
    rel = [x for x in SERVICES if x[0] != slug][:3]
    secs.insert(-2, {"type": "resources", "heading": "Related services", "intro": "Technology your office runs on, from one regional company.",
                     "items": [[r[1], r[1], brief(r[3], 110), f"See {r[1]}", f"services/{r[0]}.html"] for r in rel]})
    return {"file": f"services/{slug}.html", "title": f"{navlabel} in Madison and the Midwest | {CLIENT}", "description": desc(f"{one} {plain(subhead)}"),
            "crumbs": [["Home", "index.html"], ["Services", "services.html"], [navlabel, f"services/{slug}.html"]], "sections": secs}


IND_SVC = {"education": ["managed-print", "output-management", "copiers-printers"], "healthcare": ["managed-print", "print-security", "output-management"], "legal": ["output-management", "managed-it", "managed-print"],
           "finance": ["output-management", "print-security", "leasing"], "insurance": ["managed-print", "copiers-printers", "output-management"], "manufacturing": ["production-print", "managed-print", "managed-it"]}
ALT_IMG = {"education": "meet", "healthcare": "demo", "legal": "lobby", "finance": "hall", "insurance": "voice", "manufacturing": "touch"}


def industry_page(ind):
    slug, name, h1, one, benefits, qi, imgk, faq = ind
    im = IMG[imgk]
    secs = [
        {"type": "hero", "layout": "split", "eyebrow": f"Industries: {name}", "heading": h1, "subhead": one,
         "primary": {"label": CTA, "href": "contact.html"}, "image": im[0], "image_alt": im[3], "image_w": im[1], "image_h": im[2]},
        {"type": "cards", "alt": True, "eyebrow": f"What {name.lower()} organizations get", "heading": f"Technology fitted to {name.lower()}", "items": [[b[0], b[1]] for b in benefits]},
        {"type": "detail", "eyebrow": "Where to begin", "heading": f"A free assessment for {name.lower()} offices", "body": "A business technology assessment takes about 30 minutes and usually takes place at your office. GFC reviews firmware and security, hardware, software and servers, printers, copiers and scanners, data storage and compliance, and service agreements and budget.",
         "bullets": ["Firmware and security", "Printers, copiers and scanners", "Data storage and compliance", "Service agreements and budget"], "image": IMG[ALT_IMG[slug]][0], "image_alt": IMG[ALT_IMG[slug]][3], "flip": True},
    ]
    if qi is not None:
        secs.append({"type": "testimonials", "alt": True, "heading": f"What {name.lower()} customers say", "items": [TESTIMONIALS[qi][:3]]})
    rel = [SVC[k] for k in IND_SVC[slug]]
    secs.append({"type": "resources", "heading": f"Services {name.lower()} organizations ask for", "intro": "Where GFC usually starts for this kind of office.",
                 "items": [[r[1], r[1], brief(r[3], 130), f"See {r[1]}", f"services/{r[0]}.html"] for r in rel]})
    secs.append({"type": "faq", "heading": f"Questions from {name.lower()} offices", "items": faq + [["How do I start?", "Request a free assessment. A business technology assessment takes about 30 minutes and usually takes place at your office, and it ends with practical recommendations for your budget."]]})
    secs.append(LEADFORM)
    return {"file": f"industries/{slug}.html", "title": f"Print, IT and Documents for {name} | {CLIENT}",
            "description": desc(f"{one} Managed print, content management and IT from {CLIENT} in Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota."),
            "crumbs": [["Home", "index.html"], ["Industries", "industries.html"], [name, f"industries/{slug}.html"]], "sections": secs}


def hub_page(h):
    slug, city, a1, a2, phone, href, label, lon, lat, postal, others = h
    items = [[f"{city}: {label.lower()}", a1, a2, phone, href]] + [[o[0], o[1], o[2], o[3], o[4]] for o in others]
    state = HUB_STATE[slug]
    return {"file": f"locations/{slug}.html", "title": f"{CLIENT} in {city}, {a2.split(', ')[1][:2]}: {a1} | Print and IT",
            "description": desc(f"{CLIENT} at {a1}, {a2}. Managed print, copiers, voice and IT from a regional team. Call {phone}."),
            "crumbs": [["Home", "index.html"], ["Locations", "locations.html"], [city, f"locations/{slug}.html"]],
            "sections": [
                {"type": "hero", "layout": "centered", "eyebrow": label, "heading": f"{city} technology, {{{{serviced by people who live here}}}}.",
                 "subhead": f"{a1}, {a2}. Call {phone}.", "primary": {"label": f"Call {phone}", "href": href}},
                {"type": "locations", "heading": f"Offices in the {city} area" if others else f"Visit or call the {city} office", "intro": f"{state} offices and phone numbers, as listed on gflesch.com.", "items": items},
                {"type": "cards", "alt": True, "eyebrow": f"From {city}", "heading": "What the team here does", "items": [[x[1], brief(x[3], 100)] for x in SERVICES[:4]]},
                {"type": "resources", "heading": f"More from the {city} team", "intro": f"{CLIENT} serves {state} from this office with the same services as every region.",
                 "items": [[x[1], x[1], brief(x[3], 120), f"See {x[1]}", f"services/{x[0]}.html"] for x in SERVICES[4:]]},
                {"type": "faq", "heading": f"Questions about the {city} office", "items": [
                    ["How do I reach the office?", f"Call {phone}, or call toll-free sales at {PHONE}."],
                    ["Where do I get service?", "Onsite service is 866.680.2679 and remote tech support is 888.432.5556. Managed IT and managed voice support is 888.733.4060."],
                    ["How do I get started?", "Request a free assessment. It takes about 30 minutes and usually takes place at your office."]]},
                LEADFORM]}


def hubs_cards():
    return [[HUB_STATE[h[0]], f"{h[1]} (regional office), {h[4]}"] for h in HUBS]


WHEEL_ITEMS = [[s[1].replace(' and Integrated Solutions','').replace('Copiers and Printers','Copiers'), brief(s[3], 140), f"services/{s[0]}.html", s[1]] for s in SERVICES]
SVC_IMG = {"managed-print": "meet", "copiers-printers": "demo", "production-print": "wide", "print-security": "touch", "output-management": "meet", "leasing": "lobby", "managed-voice": "voice", "managed-it": "hall"}
STATS = [{"n": "40,000", "text": True, "label": "Customers served, nearly", "sub": "Across six states"},
         {"n": "70", "count": 70, "label": "Years in business", "sub": "Honored at the Conway Center for Family Business awards"},
         {"n": "#1", "text": True, "label": "Independent Canon dealer in the U.S.", "sub": "Canon dealer ranking"},
         {"n": "6", "count": 6, "label": "States", "sub": "Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota"}]


def proofband(pid, heading):
    return {"type": "proofband", "id": pid, "dark": True, "eyebrow": "Family owned, regionally rooted", "heading": heading, "items": STATS, "foot": "Figures as stated on the Gordon Flesch Company website."}


def tile(s, k=None):
    return [s[1], brief(s[3], 120), f"services/{s[0]}.html", img(k or SVC_IMG[s[0]])]


def feature(fid, slug, eyebrow, heading, body, bullets, flip=False):
    s = SVC[slug]
    im = IMG[SVC_IMG[slug]]
    d = {"type": "detail", "id": fid, "eyebrow": eyebrow, "heading": heading, "body": body, "bullets": bullets, "image": im[0], "image_alt": im[3], "image_w": im[1], "image_h": im[2],
         "cta": {"label": f"See {s[1].lower()}", "href": f"services/{slug}.html"}}
    if flip:
        d["flip"] = True
    return d


def build():
    brand = {
        "accent": "#9ad32a", "ink_secondary": "#003892", "navy": "#00143b", "bg_alt": "#eef2f9", "chrome": "light", "chrome_bg": "#ffffff",
        "fonts": {"heading": "Poppins", "body": "Poppins"}, "radius": 6, "button_radius": 999,
        "logo": "assets/logo-1.svg", "logo_alt": CLIENT, "logo_w": 125, "logo_h": 72,
        "logo_note": "Their own blue logo SVG from gflesch.com, on the white header.",
        "phone": PHONE, "phone_href": PHONE_HREF, "email": "",
        "utility": [{"label": "Client Portal", "href": "support.html"}, {"label": "Locations", "href": "locations.html"}, {"label": f"Call {PHONE}", "href": PHONE_HREF}],
        "cta": {"label": CTA, "href": "contact.html"},
        "sticky": {"primary": CTA, "primary_href": "contact.html", "secondary": f"Call {SHORT}", "secondary_href": PHONE_HREF},
        "launcher": {"label": "Already a customer?", "eyebrow": "The fast lane", "title": "What do you need today?",
                     "links": [["Customer support and portal", "support.html"], ["Onsite service 866.680.2679", _t("866.680.2679")], ["Remote tech support 888.432.5556", _t("888.432.5556")], ["Elevity IT support 888.733.4060", _t("888.733.4060")]],
                     "note": "", "phone": PHONE, "phone_href": PHONE_HREF},
        "social": {}, "tagline": "Business Technology Managed.",
        "footer_columns": [
            {"title": "Services", "links": [[x[1], f"services/{x[0]}.html"] for x in SERVICES]},
            {"title": "Industries", "links": [[i[1], f"industries/{i[0]}.html"] for i in INDUSTRIES] + [["All industries", "industries.html"]]},
            {"title": "Company", "links": [["About", "about.html"], ["Case studies", "case-studies.html"], ["Locations", "locations.html"], ["Contact", "contact.html"]]},
            {"title": "Support", "links": [["Customer support", "support.html"], [f"Sales {PHONE}", PHONE_HREF], ["Onsite service 866.680.2679", _t("866.680.2679")], ["Remote tech support 888.432.5556", _t("888.432.5556")]]},
        ],
        "legal": [["Security policy", SITE + "/security-policy"], ["Terms and conditions", SITE + "/terms-and-conditions"]],
    }
    schema = {"org_name": CLIENT, "org_url": SITE, "org_logo": SITE + "/hubfs/Gordon-Flesch-Site/Logos/GFC-2021-Logo_Blue.svg",
              "org_description": "Managed print, copiers and printers, leasing, managed voice and managed IT for businesses in Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota.",
              "sameAs": [], "telephone": "+1-800-333-5905",
              "short_name": SHORT, "title_city": "Madison", "cities": ["Madison", "Milwaukee", "Appleton", "Chicago", "Geneva", "Indianapolis", "Cedar Falls", "Dublin", "Columbus", "Sioux Falls", "Wisconsin", "Illinois", "Indiana", "Iowa", "Ohio", "South Dakota", "WI", "IL", "IN", "IA", "OH", "SD"],
              "area_served": [{"@type": "State", "name": n} for n in ("Wisconsin", "Illinois", "Indiana", "Iowa", "Ohio", "South Dakota")],
              "meta_tail": "Gordon Flesch Company, managed print, copiers and IT in the Midwest.",
              "local": [{"slug": h[0], "name": f"{CLIENT} {h[1]}", "street": h[2], "city": h[3].split(",")[0], "region": h[3].split(", ")[1][:2], "postal": h[9],
                         "telephone": "+1-" + h[4].replace(".", "-"), "lat": h[8], "lon": h[7]} for h in HUBS]}
    nav = [
        {"label": "Services", "href": "services.html", "children": [[x[1], f"services/{x[0]}.html"] for x in SERVICES] + [["All services", "services.html"]]},
        {"label": "Industries", "href": "industries.html", "children": [[i[1], f"industries/{i[0]}.html"] for i in INDUSTRIES] + [["All industries", "industries.html"]]},
        {"label": "Case studies", "href": "case-studies.html"},
        {"label": "About", "href": "about.html", "children": [["About", "about.html"], ["Locations", "locations.html"], ["Support", "support.html"], ["Contact", "contact.html"]]},
    ]
    services_list = [[x[1], x[3], f"services/{x[0]}.html", img(SVC_IMG[x[0]])] for x in SERVICES]
    map_items = []
    dy = {"madison-wi": -12, "milwaukee-wi": 4, "appleton-wi": 4, "geneva-il": 4, "indianapolis-in": 4, "cedar-falls-ia": 4, "columbus-oh": 4, "sioux-falls-sd": 4}
    for i, h in enumerate(HUBS):
        map_items.append({"name": h[1], "lon": h[7], "lat": h[8], "href": f"locations/{h[0]}.html", "sub": f"{h[2]}, {h[3]}", "hq": i == 0, "link": "Office page", "label_dy": dy[h[0]], "ring": False})
    pages = []
    pages.append({"file": "index.html", "title": f"Managed Print, Copiers and IT in Madison and the Midwest | {CLIENT}",
        "description": "Managed print, copiers, printers, leasing, managed voice and managed IT for businesses in Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota.",
        "compose": {
            "showcase": ["hero", "partners", "proofband", "voices", "wheel", "doors", "map", "faq", "contact"],
            "clean": ["hero-light", "partners", "proofband-l", "voices-one", "feat-mps", "flow", "feat-print", "services-more", "markets", "faq", "contact"],
            "press": ["hero-press", "cs", "services", "story", "proofband-p", "seal-p", "map", "partners", "faq", "contact"]},
        "sections": [
        {"type": "hero-layered", "id": "hero", "eyebrow": "Madison and the Midwest", "heading": "We take the worry out of managing your office {{technology}}.",
         "subhead": "Managed print, voice and IT from one regional company, family owned for decades.",
         "primary": {"label": CTA, "href": "contact.html"},
         "art": False, "image": img("hall"), "image_w": 1800, "image_h": 1200, "alt": IMG["hall"][3], "note": ""},
        {"type": "hero", "id": "hero-light", "layout": "split", "eyebrow": "Madison and the Midwest", "heading": "Business technology, {{managed}}.",
         "subhead": "Managed print, voice and IT for offices in Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota.",
         "primary": {"label": CTA, "href": "contact.html"},
         "image": img("lobby"), "image_alt": IMG["lobby"][3], "image_w": 1800, "image_h": 1201},
        {"type": "hero", "id": "hero-press", "layout": "centered", "image": img("lobby"), "image_alt": IMG["lobby"][3], "image_w": 1800, "image_h": 1201, "eyebrow": "Family owned and operated", "heading": "The Midwest's {{independent}} partner for print, voice and IT.",
         "subhead": "Nearly 40,000 customers rely on Gordon Flesch Company, with regional offices in six states.",
         "primary": {"label": CTA, "href": "contact.html"}},
        {"type": "partners", "id": "partners", "caption": "Authorized dealer for leading brands", "items": PARTNERS},
        {"type": "wheel", "id": "wheel", "eyebrow": "Our services", "heading": "Eight services, one {{regional}} team", "intro": "From a copier repair to a phone system, your first call goes to a Gordon Flesch office near you.", "items": WHEEL_ITEMS, "panel_eyebrow": "Start here", "link_label": "See the service"},
        proofband("proofband", "Family owned for decades, and still {{local}} in six states."),
        proofband("proofband-l", "Family owned for decades, and still {{local}} in six states."),
        proofband("proofband-p", "Nearly 40,000 customers, and family owned for {{70 years}}."),
        {"type": "doors", "id": "doors", "dark": True, "eyebrow": "Whoever you are", "heading": "How can we {{help}} today?", "intro": "New to Gordon Flesch, already a customer, or planning to finance equipment.",
         "items": [{"kicker": "New to Gordon Flesch", "title": "A free look at your office technology.", "image": img("meet"), "alt": IMG["meet"][3], "bullets": ["A 30-minute business technology assessment", "Usually at your office"], "href": "contact.html", "cta": CTA, "icon": "partner"},
                   {"kicker": "Already a customer", "title": "Your portal, supplies and service lines in one place.", "image": img("voice"), "alt": IMG["voice"][3], "bullets": ["Client portal, invoices and supplies", "Onsite service 866.680.2679"], "href": "support.html", "cta": "Get support", "icon": "support"},
                   {"kicker": "Financing", "title": "Lease equipment through GFC Leasing.", "image": img("lobby"), "alt": IMG["lobby"][3], "bullets": ["Leases from 12 to 63 months", "In-house since 1974"], "href": "services/leasing.html", "cta": "See leasing", "icon": "lock"}]},
        {"type": "map", "id": "map", "heading": "Eight regional offices, one {{company}}", "intro": "Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota..", "region": REGION, "ring": 18, "items": map_items},
        {"type": "testimonials", "id": "voices", "alt": True, "layout": "feature", "eyebrow": "What customers say", "heading": "What customers say about our {{service}}", "items": [t[:3] for t in (TESTIMONIALS[0], TESTIMONIALS[2], TESTIMONIALS[1])]},
        {"type": "testimonials", "id": "voices-one", "alt": True, "layout": "feature", "eyebrow": "What customers say", "heading": "What the Cubs say about {{GFC service}}", "items": [TESTIMONIALS[0][:3]]},
        {"type": "seal", "id": "seal-p", "eyebrow": "Awards and certifications", "heading": "Recognized by the {{brands we sell}}", "intro": "Awards as listed on the GFC Difference page.", "items": AWARDS, "source": "Source: gflesch.com/the-gfc-difference"},
        {"type": "tabs", "id": "markets", "eyebrow": "Industries", "heading": "We know how your {{kind of office}} works",
         "items": [{"label": i[1], "title": i[1], "body": i[3], "bullets": [b[0] for b in i[4][:3]], "href": f"industries/{i[0]}.html", "link_label": f"{i[1]} solutions"} for i in INDUSTRIES]},
        {"type": "testimonials", "id": "voices-press", "alt": True, "layout": "feature", "eyebrow": "What customers say", "heading": "Thirty-five years and {{counting}}", "items": [TESTIMONIALS[1][:3]]},
        feature("feat-mps", "managed-print", "Managed print", "Hassle-free print management, {{run for you}}", "GFC removes the stress of updating, maintaining or repairing your printers so your team can get back to what it does best.",
                ["Supplies replenished and preventive check-ups", "Predictable fixed monthly payments", "Security updates and follow-me printing"]),
        packers_flow("flow", True),
        feature("feat-print", "copiers-printers", "Office equipment", "Copiers and printers with {{12 to 63 month}} leases", "Canon, Ricoh and Lexmark devices for lease or sale, backed by expert technicians and in-house flexible leasing.",
                ["Office copiers and all-in-one printers", "An interactive product catalog and selection tool", "Leases from 12 to 63 months"], True),
        {"type": "services", "id": "services-more", "heading": "More ways {{we help}}", "intro": "Production print, print security, voice and IT, from the same regional team.",
         "items": [tile(SVC[k]) for k in ("production-print", "print-security", "managed-voice", "managed-it")]},
        {"type": "services", "id": "services", "heading": "Everything your office prints, calls and {{runs on}}", "intro": "Print, voice and IT backed by regional offices across six states.", "items": [x for x in services_list if not x[2].endswith(("leasing.html", "output-management.html"))]},
        {"type": "detail", "id": "story", "eyebrow": "70 years", "heading": "A family company that {{gives back}}", "body": "Gordon Flesch Company was honored for 70 years in business at the Conway Center for Family Business Awards and Expo. Team members donate their time through the Gordon Flesch Charitable Foundation, which has contributed more than $2.6 million since 2002.",
         "bullets": ["Family owned and operated", "Associate-run charitable foundation since 2002", "Regional offices in six states"], "image": img("award"), "image_alt": IMG["award"][3], "image_w": 1200, "image_h": 630, "flip": True},
        dict(CUBS),
        {"type": "faq", "id": "faq", "alt": True, "heading": "Questions before the first {{call}}", "items": [
            ["What happens in a free assessment?", "It takes about 30 minutes and usually takes place at your office. A GFC consultant reviews firmware and security, hardware, software and servers, printers, copiers and scanners, obsolete equipment, cloud and remote worker support, data storage and compliance, and service agreements and budget."],
            ["Who do I call if something breaks?", "Onsite service is 866.680.2679 and remote tech support is 888.432.5556. Managed IT and managed voice support is 888.733.4060."],
            ["Can you lease equipment?", "Yes. GFC Leasing has financed equipment in-house since 1974, with leases from 12 to 63 months."],
            ["Which brands do you carry?", "Canon, Ricoh, Lexmark and others. GFC lists itself on its website as the Number 1 Canon independent dealer in the U.S."]]},
        {"type": "contact", "id": "contact", "dark": True, "heading": "Talk to your {{regional team}}", "body": "Request a free assessment and a consultant will reach out. Prefer to call? Sales is 800.333.5905.", "options": FORM_OPTIONS, "submit": CTA, "note": "A person replies, not an autoresponder."},
    ]})
    pages.append({"file": "services.html", "title": f"Services: Managed Print, Copiers, Voice and IT | {CLIENT}", "description": "Managed print, copiers and printers, production print, print security, output management, leasing, managed voice and managed IT from Gordon Flesch Company.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Services", "heading": "Everything your office prints, calls and {{runs on}}.", "subhead": "Eight services, one regional company.", "primary": {"label": CTA, "href": "contact.html"}},
        {"type": "wheel", "id": "wheel", "eyebrow": "Our services", "heading": "Eight services, one {{regional}} team", "intro": "From copiers to phone systems, one regional company.", "items": WHEEL_ITEMS, "panel_eyebrow": "Start here", "link_label": "See the service"},
        {"type": "resources", "alt": True, "heading": "The eight {{services}}", "intro": "What changes, what is included and the questions people ask.", "items": [[x[1], x[1], brief(x[3], 110), f"See {x[1]}", f"services/{x[0]}.html"] for x in SERVICES]},
        {"type": "faq", "heading": "Questions about our {{services}}", "items": [["Can we start with one service?", "Yes. Many customers start with managed print or a copier and add voice or IT later."], ["Is there a free place to start?", "Yes. The business technology needs assessment is free and takes about 30 minutes."]]},
        LEADFORM]})
    for x in SERVICES:
        pages.append(service_page(*x))
    pages.append({"file": "industries.html", "title": f"Industries We Serve in the Midwest | {CLIENT}", "description": "Education, healthcare, legal, finance, insurance and manufacturing. Print, content management and IT shaped around how each industry works.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Industries", "heading": "We know how your {{kind of office}} works.", "subhead": "Print, content management and IT shaped around each industry.", "primary": {"label": CTA, "href": "contact.html"}},
        {"type": "tabs", "id": "markets", "eyebrow": "Six industries", "heading": "Find {{yours}}",
         "items": [{"label": i[1], "title": i[1], "body": i[3], "bullets": [b[0] for b in i[4][:3]], "image": img(i[6]), "image_alt": IMG[i[6]][3], "href": f"industries/{i[0]}.html", "link_label": f"{i[1]} solutions"} for i in INDUSTRIES]},
        {"type": "faq", "heading": "Questions about {{industries}}", "items": [["Do you serve other industries?", "Yes. The GFC site also lists commercial, enterprise, nonprofit and small to medium business customers."]]},
        LEADFORM]})
    for i in INDUSTRIES:
        pages.append(industry_page(i))
    pages.append({"file": "case-studies.html", "title": f"Managed Print Case Studies: Cubs, Packers and Bucks | {CLIENT}", "description": "How Gordon Flesch Company refreshed the print fleets of the Chicago Cubs, the Green Bay Packers and the Milwaukee Bucks.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Case studies", "heading": "Print fleets built for {{game day}}.", "subhead": "Three Midwest sports organizations and how their print environments changed.", "primary": {"label": CTA, "href": "contact.html"}},
        dict(CUBS, id="cs-cubs"),
        packers_flow("packers", True),
        {"type": "detail", "eyebrow": "Milwaukee Bucks", "heading": "A game-ready print fleet for the {{Bucks}}", "body": "The Bucks needed a fleet refresh for everyday and game day work. GFC used assessment tools to count printed pages, then designed a fleet that includes locker room printers for coaching workflows, office printers with finishing attachments, just-in-time toner replenishment and a wide-format device for arena signage. Equipment was delivered and networked in stages around the team's schedule.",
         "bullets": ["Locker room printers for coaching workflows", "Just-in-time toner for the whole fleet", "Wide-format signage for the arena"], "image": img("wide"), "image_alt": IMG["wide"][3], "image_w": 900, "image_h": 601},
        {"type": "faq", "heading": "About these {{projects}}", "items": [["Where are the full stories?", "Each case study is published on gflesch.com, with more for universities, health systems and retailers."]]},
        LEADFORM]})
    pages.append({"file": "about.html", "title": f"About {CLIENT}: Family Owned for 70 Years", "description": "A family owned business technology provider with regional offices in six states, honored for 70 years in business. Awards, giving and the GFC difference.",
        "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "About Gordon Flesch Company", "heading": "A technology provider {{unlike any other}}.", "subhead": "It is not just a list of things. It is a team of people, backed by authorized dealer status for the technology that fits your budget.",
         "primary": {"label": CTA, "href": "contact.html"}, "image": img("award"), "image_alt": IMG["award"][3], "image_w": 1200, "image_h": 630},
        {"type": "stats", "alt": True, "items": [["Nearly 40,000", "Customers"], ["70 years", "In business"], ["6", "States"], ["$2.6 million", "Given by the foundation since 2002"]]},
        {"type": "detail", "eyebrow": "The GFC difference", "heading": "Business technology consultants, {{not just a dealer}}", "body": "Gordon Flesch Company is not simply a business equipment dealer. It is a team of consultants who help customers achieve long-lasting results that align with their business goals. Team members at each regional office are an active part of their communities.",
         "bullets": ["Attentive business consultants, experienced service technicians and caring customer service representatives", "Family owned and operated", "Regional offices across Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota"], "image": img("lobby"), "image_alt": IMG["lobby"][3], "flip": True},
        {"type": "seal", "id": "awards", "eyebrow": "Awards and certifications", "heading": "Recognized by the {{brands we sell}}", "intro": "Awards as listed on the GFC Difference page.", "items": AWARDS, "source": "Source: gflesch.com/the-gfc-difference"},
        {"type": "detail", "eyebrow": "Giving back", "heading": "The Gordon Flesch {{Charitable Foundation}}", "body": "Managed entirely by company associates, the foundation enriches lives through local community organizations that help people dealing with disabilities, illness, hardship or disaster. Donations exceed $2.6 million since its start in 2002.",
         "bullets": ["Associates nominate organizations close to their communities", "A board of directors selects recipients", "501(c)(3) organizations may apply for grants"], "image": img("give"), "image_alt": IMG["give"][3], "image_w": 1200, "image_h": 630},
        {"type": "faq", "heading": "About {{Gordon Flesch}}", "items": [["Who owns the company?", "It is family owned and operated, as stated on gflesch.com."], ["Where is the headquarters?", "2675 Research Park Drive, Madison, WI 53711."]]},
        LEADFORM]})
    pages.append({"file": "locations.html", "title": f"Locations in Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota | {CLIENT}", "description": "Gordon Flesch Company offices across six states, with addresses and phone numbers. Corporate headquarters in Madison, Wisconsin.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Locations", "heading": "Eight regional hubs, {{one company}}.", "subhead": f"Corporate headquarters in Madison. Sales toll-free at {PHONE}.", "primary": {"label": CTA, "href": "contact.html"}},
        {"type": "map", "heading": "Where we are", "intro": "Wisconsin, Illinois, Indiana, Iowa, Ohio and South Dakota.", "region": REGION, "ring": 18, "items": map_items},
        {"type": "locations", "alt": True, "detailed": True, "heading": "Regional offices", "intro": "Each regional page lists the other offices nearby.", "items": [[h[1], h[2], h[3], h[4], h[5]] for h in HUBS]},
        {"type": "cards", "eyebrow": "By state", "heading": "Which office serves you", "items": [[st, ", ".join([h[1]] + [o[0] for o in h[10]])] for st, h in (("Wisconsin", HUBS[0]), ("Illinois", HUBS[3]), ("Indiana", HUBS[4]), ("Iowa", HUBS[5]))]},
        {"type": "faq", "heading": "Before you {{visit}}", "items": [["Which number do I call for sales?", f"Toll-free sales is {PHONE}."], ["Which number is for service?", "Onsite service is 866.680.2679."]]}]})
    for h in HUBS:
        pages.append(hub_page(h))
    pages.append({"file": "contact.html", "title": f"Contact {CLIENT}: Free Assessment and Sales", "description": "Request a free business technology assessment or call Gordon Flesch Company sales at 800.333.5905. Corporate headquarters in Madison, Wisconsin.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Contact", "heading": "Talk to a {{regional team}}.", "subhead": "Request a free assessment, or call sales at 800.333.5905."},
        {"type": "contact", "id": "form", "heading": "Request your free assessment", "body": "A business technology assessment takes about 30 minutes and usually takes place at your office.", "options": FORM_OPTIONS, "submit": CTA, "note": "A person replies, not an autoresponder."},
        {"type": "locations", "alt": True, "heading": "Or call an {{office}}", "intro": "Regional hubs and their phone numbers.", "items": [[h[1], h[2], h[3], h[4], h[5]] for h in HUBS]},
        {"type": "faq", "heading": "Before you {{write}}", "items": [["I am already a customer.", "Use the support page for the client portal, supplies, invoices and service numbers."], ["Where is the headquarters?", "2675 Research Park Drive, Madison, WI 53711."]]}]})
    pages.append({"file": "support.html", "title": f"Customer Support: Portal, Supplies and Service | {CLIENT}", "description": "Existing customers: the client portal, supplies, onsite service, remote tech support and Elevity IT support numbers.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Support", "heading": "Existing customers, {{the fast lane}}.", "subhead": "Service lines, the client portal and customer tools.", "primary": {"label": "Call onsite service", "href": _t("866.680.2679")}, "secondary": {"label": "Call remote tech support", "href": _t("888.432.5556")}},
        {"type": "cards", "alt": True, "eyebrow": "Service lines", "heading": "Who to {{call}}", "items": [["Managed print, onsite service", "866.680.2679"], ["Managed print, remote tech support", "888.432.5556"], ["Managed print supplies", "866.680.2679"], ["Managed IT and managed voice", "888.733.4060"]]},
        {"type": "cards", "eyebrow": "Customer tools", "heading": "Everything in one {{portal}}", "items": [["Client portal", "Manage your account online with a secure portal."], ["Pay invoice", "Pay by major credit card or check."], ["Drivers and utilities", "Drivers and utilities for GFC equipment."], ["Remote support", "A TeamViewer tool lets technicians help in real time."]]},
        {"type": "faq", "heading": "Support {{questions}}", "items": [["Where do I order supplies?", "Call 866.680.2679 or use the client portal. Managed print supplies and onsite service share that number, and a Madison customer care email is listed on the support page of gflesch.com."], ["Can I recycle cartridges?", "Yes. The support page lists a recycle services option for ink and toner cartridges."], ["Who supports managed voice and managed IT?", "Elevity. Call 888.733.4060 or use the support address listed on the customer support page of gflesch.com."], ["Is there a tool for remote help?", "Yes. A TeamViewer remote support tool lets a technician connect to your devices for real-time maintenance and troubleshooting, with your permission."]]}]})
    pitch = {
        "qbs_contact": {"name": "Shawn", "email": "shawn@thequantumleap.business", "phone": ""},
        "prepared_for": CLIENT,
        "heard_intro": "Everything here comes from your site and the form our team filled in. Tell us where it is wrong; your words outrank ours.",
        "heard": ["No promise, ground, colour, likes or dislikes were supplied. The first screen uses your own home page line: we take the worry out of managing your office equipment, phones and IT needs.",
                  "The brief names no service lines, so the pages follow your menu order: hardware, leasing, managed print, print security, integrated solutions, managed voice, managed IT.",
                  "Built from a form with no portal data, SEO analysis or measured branding, so brand values come from your live stylesheet and logo."],
        "found": ["Your site runs about 120 URLs: eight regional city pages, 18 case studies, a large blog and six assessment landing pages.",
                  "The home page says WI, IL, IN and OH while your contact page lists offices in Iowa and South Dakota too.",
                  "Your most specific proof is in the case studies: the Cubs, Packers and Bucks stories name the project, the steps and the result.",
                  "The free assessment is your clearest first step, and it appears on the header button of the live site."],
        "pick_reasons": [], "pick_change": "",
        "alternatives": [["Quantum Showcase", "Layered and image-led. Your corridor photograph opens it, with the proof band, eight services, three doors in and the regional map."],
                         ["Quantum Clean", "White ground and the proof doing the talking: two photo-led features, the Packers project step by step and the other services as photo tiles."],
                         ["Quantum Press", "Editorial and serif, built around the family story, the Cubs case study and the 70-year milestone."]],
        "choice_intro": "All three are the whole site with the same words and the same proof. The difference is temperament. Open each one and tell us which feels like you.",
        "plan": [["Days 1 to 10", "Choose a direction and confirm the items under To confirm."],
                 ["Days 10 to 45", "Build the service, industry and regional pages with FAQ and service markup."],
                 ["Days 45 to 60", "Carry over the case studies and the blog you want to keep, and retire duplicate pages."],
                 ["Days 60 to 90", "Connect the assessment form to HubSpot and add review and local markup."],
                 ["Day 90", "Re-measure search and answer-engine visibility and compare with the baseline."],
                 ["Launch", "QA on the same gate this preview passed, then redirects tested one by one."]],
        "search": {"heading": "Where you stand in search today, and what changes", "intro": "Not pulled for this build.", "as_of": "", "today_stats": [], "today": [], "after": [], "keep": [], "note": "No SEO analysis was run for this domain."},
        "confirm": [
            "Template note: the gate's alignment check flags the shared \"Design preview\" notice bar as off-centre at 1440px on all three directions; it is template-level, not client content. Also: the generated Madison skyline in art.json was not used, since your own corridor photograph leads Showcase.",
            "Photography gate warning: Clean and Press both open on the Milwaukee lobby photograph (the client has too few own photographs to give each direction a different first screen without placeholder tiles lower down). Swap one hero when more photographs arrive. Also, 25 location pages overlap by more than half because the client publishes little office-specific text; send office details to differentiate them.",
        "The promise. None was supplied; the hero uses a line from your home page. Tell us the one sentence a visitor must believe.",
            "Accent colour: the brief gave none and Client Command could not measure the site. The live stylesheet uses blue #003892 for headings and links, deep blue #00143b, and a lime #9ad32a on the Free Assessment and Careers buttons; the lime is used as the accent and the blues as the deep colours. Confirm which is primary.",
            "Type: your site uses Poppins, which these previews ship. Corners were read from the stylesheet (6px cards, pill buttons); the branding measure was empty.",
            "Photography: the corridor, lobby, touch panel, demo room, wide-format and meeting room images are from your own home page. Several are 900px wide and may need larger originals. Confirm permission to reuse every photograph. The support card now uses a framed page screenshot in place of a stock-looking headset photo. Four others are press-release graphics with text.",
            "Logo: your blue SVG logo is used on a white header. Partner marks (Canon, Ricoh, Lexmark and others) were not fetched; the partner row shows names only until approved logo files arrive.",
            "Years in business: your site says 70 years in business (2026 news) on one page and family owned for more than 60 years on another, and gives no founding year. The Press proof band says more than 60 years; confirm one number and the founding year.",
            "Foundation giving: the giving page says more than $2.6 million since 2002, the GFC Difference page says over $2 million. This preview uses $2.6 million.",
            "States: the home title says WI, IL, IN and OH while the contact page lists Iowa and South Dakota offices too. This preview says six states. Confirm.",
            "Customer counts: nearly 40,000 customers, 4,000 educational institutions, 3,000 healthcare organizations, 1,800 law offices, nearly 800 insurance organizations and 8,500 leases are as stated on your pages. Confirm each is current.",
            "Testimonials are the published ones: Steven Inman (Chicago Cubs), Bruce Goldade (UW-Madison Chemistry), Brandon Boeck, John Meyer and Jason Thelen. Confirm each person is happy to be quoted on the new site.",
            "Case studies: the Cubs, Packers and Bucks stories are summarized from your pages. Confirm the teams approve use of their names and the details shown.",
            "Hours of operation are not on your pages and are left out of the schema and office pages.",
            "Map pins are approximate, and the Midwest outline is schematic. Eight regional hubs are shown; 27 offices are listed on your contact page.",
            "Social profiles: none were read, so sameAs is empty. Send the profiles to list.",
            "Pages not rebuilt: 18 case studies beyond these three, the blog, events, careers, news, videos, resources, the product catalog, the eight city landing pages beyond the regional office pages, six needs-assessment landing pages and the production showroom tour. Decide what carries over.",
            "Client portal, pay invoice and supplies links are listed as functions on the support page; the real login addresses were not read.",
            "Open design defects that need a template change: the preview notice bar sits off-centre on all three directions; 25 location, industry and service page pairs share template wording (duplicate-pages warn). Press leads with the services before the story, with fewer dated milestones than the blueprint expects: no history page was found.",
            "Open items from the launch list: the lead product line, forms to reuse and who receives each, privacy, terms and cookie text for counsel, DNS and registrar access, the HubSpot tier and page cap.",
        ],
        "review": {"showcase": 17, "clean": 16, "press": 16},
        "footer": f"Prepared for {CLIENT}. Nothing here is live or indexed. Every fact comes from gflesch.com or the brief; what we could not source is listed under To confirm.",
    }
    return {"client": CLIENT, "short": SHORT, "slug": "gflesch-newest-templates", "domain_hint": "gflesch.com", "brand": brand, "schema": schema, "nav": nav, "pages": pages, "pitch": pitch,
            "claims_ok": CLAIMS_OK}


CLAIMS_OK = [
    {"text": "Canon, Ricoh, Lexmark and others. GFC lists itself on its website as the Number 1 Canon independent dealer in the U.S.", "source": SITE + "/"},
    {"text": "Number 1 Canon Independent Dealer in the U.S.", "source": SITE + "/"},
    {"text": "GFC Leasing currently services more than 8,500 leases", "source": SITE + "/financing-solutions"},
    {"text": "No hidden fees or surprises for end-of-term buyouts.", "source": SITE + "/financing-solutions"},
    {"text": "Leasing is fully managed in-house by associates who average 15 years of leasing experience.", "source": SITE + "/financing-solutions"},
    {"text": "No third parties", "source": SITE + "/financing-solutions"},
    {"text": "No surprises", "source": SITE + "/financing-solutions"},
]

if __name__ == "__main__":
    data = build()
    with open(OUT, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"wrote {OUT}: {len(data['pages'])} pages")
