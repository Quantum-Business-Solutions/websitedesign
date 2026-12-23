#!/usr/bin/env python3
"""Proofreading of the case studies (Brian Courtney's final review, CASE-00 to CASE-19), applied at build time after the customer names are replaced.

Most of the faults he lists were made by the anonymiser ("a seed company's needed", "Rob an insurance agency", "their" for one organisation), so the fix runs
on the anonymised copy: scripts/vaf_anonymize.py calls apply(content) last. Nothing here touches the source customer names.

    python3 scripts/vaf_case_polish.py check      # list every fix that no longer finds its text, and any "their/they" left in a case study
"""
import re, sys

CASE = lambda f: f.startswith("case-studies/") and f != "case-studies.html"
SLUG = lambda f: re.sub(r"^case-studies/|\.html$", "", f)

# Applied to every case study page, in this order (CASE-00).
GLOBAL_RX = [
    (r"Van Ausdall and Farrar", "Van Ausdall & Farrar"),
    (r"Van Ausdall(?!\s*&)", "Van Ausdall & Farrar"),
    (r"\bon-site\b", "onsite"), (r"\bOn-site\b", "Onsite"), (r"\bOn site, full time", "Onsite, full time"),
]

# Applied to every page of the site: the sentences that also appear as cards and teasers (exact text only).
CARD_LITERALS = [
    ("Van Ausdall's process", "Van Ausdall & Farrar’s process"), ("Van Ausdall’s process", "Van Ausdall & Farrar’s process"),
    ("on-site", "onsite"),
    ("New print and copier fleet reduced overall equipment count and provided $1M in savings.",
     "A new print and copier fleet reduced the overall equipment count and provided $1M in savings."),
    ("A healthcare provider needed a new secure cloud solution for their patient records, and they needed it fast.",
     "A healthcare provider needed a new secure cloud solution for its patient records, and it needed it fast."),
]

SEED_CARD = "A seed company brought its seed tag printing in-house, with savings and faster print turnaround."
GLOBAL_CARD = "A growing Fortune 500 manufacturer moved its print production in-house, with one point of contact."

# Per page: (old, new) literal replacements on every string of the page. The first one that does not match is reported by "check".
PAGE = {
    "school-corporation-fleet-consolidation": [
        ("IT staff was spending 20% of their time", "IT staff were spending 20% of their time"),
        ("other projects an Indiana school corporation team had not had time to address", "other projects the school corporation’s team had not had time to address"),
        ("An Indiana school corporation was won over by", "The school corporation was won over by"),
        ("An Indiana school corporation was coordinating more than 10", "The school corporation was coordinating more than 10"),
    ],
    "community-bank-cost-savings": [
        ("experienced a 70% cost savings over the original arrangement", "experienced 70% cost savings over the original arrangement"),
        ("experienced a 70% cost savings over their original arrangement", "experienced 70% cost savings over its original arrangement"),
        ("A community bank's print vendor was slow to respond", "The bank’s print vendor was slow to respond"),
        ("the extraneous print waste a community bank was incurring", "the extraneous print waste the bank was incurring"),
        ("Once phase one of the print strategy was complete, a community bank experienced", "Once phase one of the print strategy was complete, the bank experienced"),
        ("A community bank is working with Van Ausdall & Farrar to add", "The bank is working with Van Ausdall & Farrar to add"),
        ("A community bank experienced 70% cost savings", "The bank experienced 70% cost savings"),
    ],
    "regional-hospital-patient-records": [
        ("let a regional hospital meet a high-pressure deadline", "lets the hospital meet a high-pressure deadline"),
    ],
    "city-facilities-management": [
        ("The City co-authored", "The city co-authored"),
        ("Van Ausdall & Farrar's Facilities Management program", "Van Ausdall & Farrar’s Facilities Management (FM) program"),
        ("Van Ausdall & Farrar’s Facilities Management program", "Van Ausdall & Farrar’s Facilities Management (FM) program"),
        ("2D bar code", "2D barcode"),
    ],
    "healthcare-provider-secure-cloud": [
        ('negotiated with their hardware partners', 'negotiated with its hardware partners'),
        ("save them over $300,000", "save the provider over $300,000"),
        ("achieved their goal of creating more savings", "achieved its goal of creating more savings"),
        ("to address their current security vulnerabilities, renegotiate their hardware contracts", "to address its current security vulnerabilities, renegotiate its hardware contracts"),
        ("address their current security vulnerabilities, renegotiate their hardware contracts", "address its current security vulnerabilities, renegotiate its hardware contracts"),
        ("for their patient records, and they needed it fast", "for its patient records, and it needed it fast"),
        ("to see how they could improve security", "to see how it could improve security"),
        ("eliminate technology they didn’t need, optimize the technology they had", "eliminate technology it didn’t need, optimize the technology it had"),
        ("was paying more than they should for equipment that didn’t offer the security and remote access they needed", "was paying more than it should for equipment that didn’t offer the security and remote access it needed"),
        ("for the provider's needs", "for the provider’s needs"),
        ("not offered by their past IT vendors", "not offered by the provider’s past IT vendors"),
        ("including archiving / retrieving documents", "including archiving and retrieving documents"),
        ("Now a healthcare provider is looking at", "Now the provider is looking at"),
    ],
    "seed-company-print-upgrade": [
        ('than they were getting from their current vendor', 'than it was getting from its current vendor'),
        ('produce their custom seed tags', 'produce its custom seed tags'),
        ('scale their production as they grow', 'scale its production as it grows'),
        ("A seed company's partnership with", "The company’s partnership with"),
        ("A seed company’s partnership with", "The company’s partnership with"),
        ("A seed company's needed", "The company needed"), ("A seed company’s needed", "The company needed"),
        ("A seed company's grew concerned", "The company grew concerned"), ("A seed company’s grew concerned", "The company grew concerned"),
        ("A seed company's thought", "The company thought"), ("A seed company’s thought", "The company thought"),
        ("where a seed company's can produce", "where the company can produce"), ("where a seed company’s can produce", "where the company can produce"),
        ("allows a seed company's to scale", "allows the company to scale"), ("allows a seed company’s to scale", "allows the company to scale"),
        ("The company's was so satisfied", "The company was so satisfied"), ("The company’s was so satisfied", "The company was so satisfied"),
        ("When a seed company faced the need to upgrade their print solutions for their seed tags, they knew they wanted a local company",
         "When a seed company faced the need to upgrade its print solutions for its seed tags, it knew it wanted a local company"),
        ("family owned seed business", "family-owned seed business"),
        ("They place a priority on partnerships with other Indiana-owned businesses and were in need of a technology upgrade to their print equipment and processes. Their current vendor was overcharging for their printing needs and, they were in the marker for a new partner.",
         "It places a priority on partnerships with other Indiana-owned businesses and needed a technology upgrade to its print equipment and processes. Its current vendor was overcharging for its printing needs, and it was in the market for a new partner."),
        ("Van Ausdall & Farrar was just the company they were looking for.", "Van Ausdall & Farrar was just the company it was looking for."),
        ("A seed company needed to upgrade and scale their print technology. Before meeting with Van Ausdall & Farrar, they were supported directly by the equipment manufacturer, and as a result, communication and service was not consistent.",
         "The company needed to upgrade and scale its print technology. Before meeting with Van Ausdall & Farrar, it was supported directly by the equipment manufacturer, and as a result, communication and service were not consistent."),
        ("could not meet their expanding needs, including print and print management of their new seed tags designs required for their product line",
         "could not meet its expanding needs, including print and print management of its new seed tag designs required for its product line"),
        ("to bring all their printing in-house. But in order to do so, they needed to know", "to bring all of its printing in-house. But in order to do so, it needed to know"),
        ("Through their Technology Strength Assessment process", "Through its Technology Strength Assessment process"),
        ("better print turnaround times for their company", "better print turnaround times for the company"),
        ("they recorded a testimonial video and published it on their You Tube page", "it recorded a testimonial video and published it on its YouTube page"),
    ],
    "global-manufacturer-print-fleet": [
        ("A global manufacturer, Inc. is a Fortune 500", "The company is a Fortune 500"),
        ("A global manufacturer needed a partner to run point on a new, in-house print production solution to handle the immense volume of printing needs for their entire corporation.",
         "The company needed a partner to run point on a new, in-house print production solution to handle the immense volume of printing needs for its entire corporation."),
        ("A global manufacturer was expanding through both organic growth and outside acquisitions.", "The company was expanding through both organic growth and outside acquisitions."),
        ("A global manufacturer needed an innovative solution to not only control cost across their 100+ locations", "The company needed an innovative solution to not only control cost across its 100+ locations"),
        ("because they were already managing and maintaining over 250 copiers", "because it was already managing and maintaining over 250 copiers"),
        ("to provide a global manufacturer that same level of service and support for their over 1,500 printers", "to provide the company that same level of service and support for its more than 1,500 printers"),
        ("Staffed with two highly-trained Van Ausdall & Farrar employees, they were able to offer", "Staffed with two highly trained Van Ausdall & Farrar employees, the program was able to offer"),
        ("a global manufacturer was able to cut printer and supply costs", "the company was able to cut printer and supply costs"),
        ("Now that their print needs and facilities management are taken care of, a global manufacturer has the time they need to focus on marketing.",
         "Now that its print needs and facilities management are taken care of, the company has the time it needs to focus on marketing."),
        ("The challenges of a growing international Fortune 500 company were exponential for an in-house marketing group that needed to control consistency and cost. Van Ausdall & Farrar’s print and facilities management solutions were just what this plastic manufacturer needed.",
         "Van Ausdall & Farrar’s print and facilities management solutions gave a growing international Fortune 500 manufacturer in-house print production with one point of contact."),
    ],
    "general-contractor-technology": [
        ("When Indianapolis-based general contractor, an Indiana general contractor found themselves in a technology challenge, they called on",
         "When an Indianapolis-based general contractor found itself in a technology challenge, it called on"),
        ("An Indiana general contractor is a self-performing general contractor", "The company is a self-performing general contractor"),
        ("An Indiana general contractor regularly executes", "The company regularly executes"),
        ("Because an Indiana general contractor's work", "Because the contractor’s work"), ("Because an Indiana general contractor’s work", "Because the contractor’s work"),
        ("An Indiana general contractor teams are typically", "The contractor’s teams are typically"),
        ("trim an Indiana general contractor's technology budget", "trim the contractor’s technology budget"), ("trim an Indiana general contractor’s technology budget", "trim the contractor’s technology budget"),
        ("with an Indiana general contractor's operations", "with the contractor’s operations"), ("with an Indiana general contractor’s operations", "with the contractor’s operations"),
        ("working with an Indiana general contractor for four years", "working with the contractor for four years"),
        ("would lesson the burden", "would lessen the burden"), ("onsite set up", "onsite setup"),
    ],
    "city-utility-data": [
        ('That’s why they called Van Ausdall & Farrar', 'That’s why it called Van Ausdall & Farrar'),
        ("An Indiana city Utilities Division is a busy municipal department in Monroe County, Indiana. This college town with a large transient population had immense challenges",
         "The city’s utility department is a busy municipal department. It had immense challenges"),
        ("An Indiana city needed to address a data problem within their utility division. Their existing system", "An Indiana city needed to address a data problem within its utility department. Its existing system"),
        ("The utilities division needed a solution fast.", "The utility department needed a solution fast."),
        ("The city also had a tremendous challenge in managing the numerous rental units across this college town.", "The city also had a tremendous challenge in managing the numerous rental units across the city."),
        ("but they didn’t know where to begin", "but it did not know where to begin"),
        ("integrated other lines of business shows the benefit", "integrated other lines of business show the benefit"),
        ("An Indiana city had an antiquated filing process.", "The city had an antiquated filing process."),
    ],
    "engineering-firm-infrastructure": [
        ("Who is an engineering firm?", "About the firm"),
        ("Indianapolis, IN-based an engineering firm was founded in 1966 with a spirit of innovation and providing unmatched service to its world-class clients.",
         "An Indianapolis-based engineering firm, founded in 1966, brings a spirit of innovation and unmatched service to its world-class clients."),
        ("which they do so by providing", "which it does by providing"),
        ("the problems an engineering firm faced", "the problems the firm faced"),
        ("worked closely with an engineering firm", "worked closely with the firm"), ("worked with an engineering firm to deploy", "worked with the firm to deploy"),
        ("minimal disruption to an engineering firm's operations", "minimal disruption to the firm’s operations"), ("minimal disruption to an engineering firm’s operations", "minimal disruption to the firm’s operations"),
        ("a success for both VAF and an engineering firm", "a success for both VAF and the firm"),
        ("including their hardware, software, and networking", "including its hardware, software and networking"), ("including its hardware, software, and networking", "including its hardware, software and networking"),
        ("all- in-one", "all-in-one"), ("can handle demands of any size and scale", "can handle the demands of any size and scale"),
        ("improved their operations and reduced costs", "improved its operations and reduced costs"),
        ("When an engineering firm's rapid growth was suddenly slowed by an outdated legacy infrastructure that was causing lost productivity and downtime, they reached out", "When an engineering firm’s rapid growth was suddenly slowed by an outdated legacy infrastructure that was causing lost productivity and downtime, it reached out"),
        ("to get their business back on track again", "to get its business back on track again"),
    ],
    "insurance-agency-communications": [
        ('They found their solution with Mitel’s Mi Voice Connect', 'It found its solution with Mitel’s MiVoice Connect'),
        ("to keep their customers on the line", "to keep its customers on the line"),
        ("an insurance agency is an independent insurance agency", "the agency is an independent insurance agency"),
        ("After opening their first office in Noblesville, an insurance agency began", "After opening its first office in Noblesville, the agency began"),
        ("An insurance agency also wasn’t able", "The agency also wasn’t able"),
        ("a nightmare an insurance agency couldn’t afford", "a nightmare the agency couldn’t afford"),
        ("these difficulties with their communications technology", "these difficulties with its communications technology"),
        ("The answer came to an insurance agency", "The answer came to the agency"),
        ("He worked closely with", "The agency’s team worked closely with"),
        ("integrated with their AMS 360", "integrated with its AMS 360"),
        ("An insurance agency experienced immediate benefits from their Mitel telephony", "The agency experienced immediate benefits from its Mitel telephony"),
        ("a feature for which Rob an insurance agency feels especially grateful", "a feature the agency’s staff especially appreciates"),
        ("As an insurance agency foresees the acquisition of several new locations in the next few years, they know their Mitel technology will continue meeting their needs",
         "As the agency foresees the acquisition of several new locations in the next few years, it knows its Mitel technology will continue meeting its needs"),
    ],
    "supply-company-private-line": [
        ('The company needed a solution and they needed it fast. They got it thanks', 'The company needed a solution and it needed it fast. It got it thanks'),
        ('in that area of their business', 'in that area of its business'),
        ('operations and services in their network', 'operations and services in its network'),
        ("A supply company Co., Inc. provides Michiana area contractors", "The company provides Michiana-area contractors"),
        ("well- trained", "well-trained"),
        ("spending a tremendous amount of money on their carrier-managed", "spending a tremendous amount of money on its carrier-managed"),
        ("managing the service themselves", "managing the service itself"),
        ("significantly over-spending on their carrier-managed", "significantly over-spending on its carrier-managed"),
        ("a supply company had very little flexibility", "the company had very little flexibility"),
        ("A supply company's current system left room for improvement in their wide area network", "The company’s current system left room for improvement in its wide area network"),
        ("A supply company’s current system left room for improvement in their wide area network", "The company’s current system left room for improvement in its wide area network"),
        ("evaluate their systems and find areas they could modify", "evaluate its systems and find areas it could modify"),
        ("to support their Mitel phone system", "to support its Mitel phone system"),
        ("Given the world-class service experience they receive in that area", "Given the world-class service experience it receives in that area"),
        ("to consult on their wide area network", "to consult on its wide area network"),
        ("at all a supply company locations to provide security at the edge while also extending a vast SD-WAN feature set into their corporate WAN",
         "at all of the company’s locations to provide security at the edge while also extending a vast SD-WAN feature set into its corporate WAN"),
        ("control over their operations and services", "control over its operations and services"),
        ("for a supply company. This solution", "for the company. This solution"),
        ("the company was given enhanced administration and control of their own network", "the company was given enhanced administration and control of its own network"),
    ],
    "school-network-remote-learning-print": [
        ('for their students’ learning during the school system shutdown', 'for its students’ learning during the school system shutdown'),
        ("A school network turned to Van Ausdall & Farrar (VAF) to support their scholars ongoing learning experience", "A school network turned to Van Ausdall & Farrar (VAF) to support its scholars’ ongoing learning experience"),
        ("many students do not have virtual access for e Learning", "many students do not have virtual access for e-learning"),
        ("A school network currently serves 10,000 scholars", "The network currently serves 10,000 scholars"),
        ("proactively takes action for their students’ learning", "proactively takes action for its students’ learning"),
        ("A school network is a new client of Van Ausdall & Farrar. During a strategic briefing, a school network officials contacted Van Ausdall & Farrar with expressed concerns over the limitations of their current process related to their ability to print",
         "The network is a new client of Van Ausdall & Farrar. During a strategic briefing, the network’s officials contacted Van Ausdall & Farrar with expressed concerns over the limitations of its current process related to its ability to print"),
        ("it was very important that a school network took immediate action in providing the best possible assistance to their students’ learning", "it was very important that the network took immediate action in providing the best possible assistance to its students’ learning"),
        ("A school network needed to print nearly 500,000 pages", "The network needed to print nearly 500,000 pages"),
        ("before the school shut down on Monday morning", "before the schools shut down on Monday morning"),
        ("shipping to numerous a school network schools in Michigan, Indiana, and Texas", "shipping to the network’s schools in Michigan, Indiana, and Texas"),
        ("could pick-up and disseminate", "could pick up and disseminate"),
        ("A school network has received all of their printed documents and were able to successfully send their scholars home", "The network has received all of its printed documents and was able to successfully send its scholars home"),
        ("did not interrupt their learning", "did not interrupt its learning"),
    ],
    "retailer-managed-it": [
        ('That’s why they count on Van Ausdall & Farrar to help with their technology strategy', 'That’s why it counts on Van Ausdall & Farrar to help with its technology strategy'),
        ('a business partner they could count on', 'a business partner it could count on'),
        ('at some of their retail locations', 'at some of its retail locations'),
        ('Now they can focus on what they do best', 'Now it can focus on what it does best'),
        ("counts of the reliability of it’s technology", "counts on the reliability of its technology"),
        ("Point of sales systems need", "Point-of-sale systems need"), ("for their point of sale systems", "for its point-of-sale systems"),
        ("trust in the midwest", "trust in the Midwest"), ("a program the worked best for the retailer", "a program that worked best for the retailer"),
        ("Van Ausdall & Farrar worked with Julie Toebbe, the Operations Director at a multi-location retailer.", "Van Ausdall & Farrar worked with the retailer’s Operations Director."),
        ("had outgrown their existing information technology company. With 5 locations, it was critical that they maintained", "had outgrown its existing information technology company. With 5 locations, it was critical that it maintained"),
        ("They turned to the technology experts at Van Ausdall & Farrar for the help they needed.", "It turned to the technology experts at Van Ausdall & Farrar for the help it needed."),
        ("They consistently receive awards for their excellent work.", "It consistently receives awards for its excellent work."),
        ("They provide complete pool management", "It provides complete pool management"),
        ("leverages information technology to enable their business success", "leverages information technology to enable its business success"),
        ("They had outgrown their previous provider and were looking for a fast response", "It had outgrown its previous provider and was looking for a fast response"),
        ("the concerns the retailer had about various system access issues and troubles they had experienced", "the concerns the retailer had about various system access issues and troubles it had experienced"),
        ("each of their locations", "each of its locations"), ("at each of their retail locations", "at each of its retail locations"),
        ("documenting the systems at a multi-location retailer, and at each of their locations", "documenting the systems at the retailer, and at each of its locations"),
        ("for each of the customer’s sites", "for each of the retailer’s sites"),
        ("works consistently with a multi-location retailer to help with day-to-day management of the devices at their sites", "works consistently with the retailer to help with day-to-day management of the devices at its sites"),
    ],
    "insurance-agency-communications": [
        ("After opening its first office in Noblesville, the agency", "After opening its first office, the agency"),
        ("After opening their first office in Noblesville, the agency", "After opening its first office, the agency"),
        ("After opening their first office in Noblesville, an insurance agency began", "After opening its first office, the agency began"),
    ],
    "construction-firm-print": [
        ('wasn’t meeting their needs, they engaged', 'wasn’t meeting its needs, it engaged'),
        ('That’s why they reached out', 'That’s why it reached out'),
        ('The firm decided they needed to find a way to get out of the contract with their existing vendor', 'The firm decided it needed to find a way to get out of the contract with its existing vendor'),
        ('equipment manufacturers, they were able to offer', 'equipment manufacturers, it was able to offer'),
        ('focus on their construction business', 'focus on its construction business'),
        ("Which means their print and copy equipment has to provide simplicity", "Which means its print and copy equipment has to provide simplicity"),
        ("When the firm realized their current vendor relationship", "When the firm realized its current vendor relationship"),
        ("to improve their support and reduce their costs", "to improve its support and reduce its costs"),
        ("A construction firm is a large, Indianapolis-based", "The firm is a large, Indianapolis-based"),
        ("Much of their success has been due to", "Much of its success has been due to"),
        ("A construction firm's existing print equipment", "The firm’s existing print equipment"), ("A construction firm’s existing print equipment", "The firm’s existing print equipment"),
        ("billed for services they didn’t receive", "billed for services it didn’t receive"),
        ("improve their level of service and save on costs", "improve its level of service and save on costs"),
        ("assessment of their current printer / copier inventory", "assessment of its current printer and copier inventory"),
        ("offer a construction firm the best equipment option for their needs", "offer the firm the best equipment option for its needs"),
        ("A construction firm is excited that they finally have a partner that’s taken ownership and leadership on their print and copy management solutions so they can continue to focus",
         "The firm is excited that it finally has a partner that has taken ownership and leadership of its print and copy management solutions so it can continue to focus"),
    ],
    "town-data-collection": [
        ("Their current technology was not able to handle the growing demands", "Its current technology was not able to handle the growing demands"),
        ("for that they turned to the business technology experts", "for that it turned to the business technology experts"),
        ("a growing economy just 20 miles south of Indianapolis", "a growing economy in central Indiana"),
        ("As an Indiana town grows, the town’s administration", "As the town grows, its administration"),
        ("An Indiana town was an existing client", "The town was an existing client"),
        ("limitations of their current process", "limitations of its current process"),
        ("An Indiana town had a software application", "The town had a software application"),
        ("Now that an Indiana town has a quality platform", "Now that the town has a quality platform"),
        ("required to setup an ACH auto-draft", "required to set up an ACH auto-draft"),
    ],
    "school-corporation-hr-records": [
        ("expand their HR department, they recognized the need to expand their office space", "expand its HR department, it recognized the need to expand its office space"),
        ("They needed to get the files out of their HR department", "It needed to get the files out of its HR department"),
        ('expand its HR department, they recognized', 'expand its HR department, it recognized'),
        ('out of their HR department', 'out of its HR department'),
        ('With their extensive offsite scanning resources', 'With its extensive offsite scanning resources'),
        ('for error, they turned to', 'for error, it turned to'),
        ("growth in their HR department", "growth in its HR department"),
        ("An Indiana school corporation digitally archived all of the school corporation’s employee files and imported them into their HR Information System", "It digitally archived all of its employee files and imported them into its HR Information System"),
        ("based in an Indiana school corporation County", "based in central Indiana"),
        ("expand their HR department", "expand its HR department"), ("expand their office space", "expand its office space"),
        ("An Indiana school corporation Schools needed to add two additional offices within their HR department", "The school corporation needed to add two additional offices within its HR department"),
        ("imported into their existing HRIS within 6-months", "imported into its existing HRIS within six months"),
        ("plan for an Indiana school corporation was to find", "plan for the school corporation was to find"), ("Van Ausdall & Farrar’s plan for an Indiana school corporation", "Van Ausdall & Farrar’s plan for the school corporation"),
        ("results an Indiana school corporation was looking for", "results the school corporation was looking for"),
        ("submitted an RFP to an Indiana school corporation. After receiving the proposal, an Indiana school corporation decided", "submitted an RFP to the school corporation. After receiving the proposal, the school corporation decided"),
        ("complete the project in 6-months within the budget set by an Indiana school corporation", "complete the project in six months within the budget set by the school corporation"),
        ("scanned and indexed securely for an Indiana school corporation", "scanned and indexed securely for the school corporation"),
        ("the help of Van Ausdall & Farrar, an Indiana school corporation was able", "the help of Van Ausdall & Farrar, the school corporation was able"),
    ],
}

# The "What did ... achieve?" answer states the result; "Which services ...?" names the services (CASE-00, 02, 03, 05).
RESULT = {
    "school-corporation-fleet-consolidation": "Equipment fell from 1,200 machines to just over 300 new machines, saving $1,000,000 over the life of the contract.",
    "community-bank-cost-savings": "A 70% cost savings over the original arrangement after phase one, with every contract managed through one vendor and one location.",
    "regional-hospital-patient-records": "All files were inventoried, scanned and indexed within 90 days and inside the allotted budget, and the paper records were safely destroyed with a certificate of destruction.",
    "city-facilities-management": "Over $40,000 in annual savings, stronger print and mail document security, and purchasing streamlined through fewer vendors.",
    "healthcare-provider-secure-cloud": "Van Ausdall & Farrar addressed the provider’s security vulnerabilities, renegotiated its hardware contracts and saved it over $300,000, while replacing outdated equipment.",
    "seed-company-print-upgrade": "More savings and better print turnaround times from a complete in-house print center, plus further process automation identified through the assessment.",
    "global-manufacturer-print-fleet": "By moving print in-house, the company saved an average of 38%, over $100,000 a year, on print costs, cut supply costs and simplified the coordination of multiple vendors, with Van Ausdall & Farrar as its sole point of contact for copiers, printers and marketing fulfillment.",
    "general-contractor-technology": "A rental program that replaced costly leases, with wins in flexibility, security and managing growth over four years.",
    "city-utility-data": "Greater efficiency: requests are made online and tracked in a document management system, with improved response time and fewer data errors.",
    "engineering-firm-infrastructure": "A new hyper-converged infrastructure with faster processing times and fewer system crashes, easier to manage and more cost-effective than the legacy system it replaced.",
    "insurance-agency-communications": "Smooth installation, swift training, customer information on screen during calls, and easy call transfers between locations, including during natural disasters.",
    "supply-company-private-line": "Drastic savings in monthly carrier service fees, with more control over its own network, improved analytics and a more survivable network overall.",
    "school-network-remote-learning-print": "The network received all of its printed course materials over the weekend and sent its scholars home with what they needed to keep learning.",
    "retailer-managed-it": "A firewall and wireless upgrade at every site with no downtime, remote and onsite support, monitored firewalls, and servers moved to the cloud with managed patching.",
    "construction-firm-print": "A 15% saving over its previous contract, a lease cut from 60 to 48 months, a new fleet from another manufacturer, less downtime, and an onsite support specialist.",
    "town-data-collection": "A quality content management platform that can be expanded to meet more needs, a first online form for residents, and potential for other town departments.",
    "school-corporation-hr-records": "The project finished within six months and significantly under budget, with over 500,000 employee documents digitized, indexed and kept confidential, freeing office space for the HR department.",
}
SERVICES = {
    "school-corporation-fleet-consolidation": "A Technology Strength Assessment, then copy and print management solutions and print application solutions, with mobile and cloud printing, that replaced over 900 outdated machines.",
    "community-bank-cost-savings": "The Technology Strength Assessment, a review and renegotiation of every lease, and a new print platform for print security, with document management and print management to follow.",
    "regional-hospital-patient-records": "Document scanning and indexing, with an onsite inventory of every box and a certificate of destruction for the paper records.",
    "city-facilities-management": "An onsite, full-time Facilities Management program: a print and billing technology refresh, postal optimization, 2D barcode document security and streamlined purchasing.",
}


def _walk(x, fn, key=""):
    if isinstance(x, str):
        return x if key in ("type", "id", "layout", "module") else fn(x)
    if isinstance(x, list):
        return [_walk(i, fn, key) for i in x]
    if isinstance(x, dict):
        return {k: _walk(v, fn, k) for k, v in x.items()}
    return x


def _sections(pg):
    return pg.get("sections", [])


def _faq(pg, starts, answer):
    for s in _sections(pg):
        if s.get("type") == "faq":
            for it in s["items"]:
                if it[0].startswith(starts):
                    it[1] = answer
                    return True
    return False


def _paras_without_dangling(pg):
    """A Results sentence that stops at "..." and never states the result is removed (the figure is a question for VAF, not ours to invent)."""
    for s in _sections(pg):
        for ch in s.get("chapters", []):
            ch["paras"] = [p for p in ch.get("paras", []) if not (isinstance(p, str) and p.rstrip().endswith("…"))]


def _results(new_paras):
    """CASE-08 / CASE-16: VAF's own published Results (vanausdall.com case study and PDF), restored in place of the dangling "Thanks to…" sentence. Names removed; numbers are VAF's."""
    def op(pg):
        for s in _sections(pg):
            for ch in s.get("chapters", []):
                if ch.get("title", "").lower() == "the results":
                    ch["paras"] = list(new_paras) + [p for p in ch.get("paras", []) if p not in new_paras]
    return op


def _engineering(pg):
    """CASE-11: the Problem section held the solution text twice; it now states the problem, and the Solution says it once."""
    for s in _sections(pg):
        for ch in s.get("chapters", []):
            if ch.get("title") == "The Problem":
                ch["paras"] = ["The firm’s rapid growth was suddenly slowed by an outdated legacy infrastructure that was causing lost productivity and downtime."]
            if ch.get("title") == "The Solution" and len(ch["paras"]) > 4:
                ch["paras"] = ch["paras"][:4]


def _bank_metrics(pg):
    for s in _sections(pg):
        for m in s.get("metrics", []):
            if m[0] == "Time" and m[2] == "To phase one results":
                m[2] = "To complete phase one"
            if m[0] == "Contracts" and m[2].startswith("Vendor and location"):
                m[2] = "One vendor and location manage every contract"


def _hospital_metrics(pg):
    for s in _sections(pg):
        for m in s.get("metrics", []):
            if m[0] == "Budget" and m[1] == "Under":
                m[1] = "Under budget"


def _fleet_metrics(pg):
    for s in _sections(pg):
        for m in s.get("metrics", []):
            if m[0] == "Vendors" and m[1] == "10 to 1":
                m[1] = "10+ to 1"


OPS = {"global-manufacturer-print-fleet": [_results([
            "Thanks to Van Ausdall & Farrar’s new in-house print and facilities management system, the company saved an average of 38%, over $100,000 per year, on print costs alone.",
            "It also gets higher quality and greater efficiency from dealing with one reputable vendor instead of relying on several to get the job done."])],
       "construction-firm-print": [_results([
            "Thanks to Van Ausdall & Farrar’s lease negotiation and new processes and equipment, the firm saved 15% over its previous contract.",
            "The lease length was reduced from 60 months to 48 months, which gives the firm more flexibility to upgrade as needed.",
            "An onsite resource from Van Ausdall & Farrar reduced service calls and downtime, which streamlined the whole process."])],
       "engineering-firm-infrastructure": [_engineering], "community-bank-cost-savings": [_bank_metrics],
       "regional-hospital-patient-records": [_hospital_metrics], "school-corporation-fleet-consolidation": [_fleet_metrics]}

_USED = set()


def apply(content, report=False):
    pages = content["pages"]
    card_summary = {}
    for pg in pages:
        f = pg["file"]
        if CASE(f):
            slug = SLUG(f)
            fns = [lambda s: s]
            def fix(s, slug=slug):
                for pat, rep in GLOBAL_RX:
                    s = re.sub(pat, rep, s)
                for old, new in PAGE.get(slug, []):
                    if old in s:
                        _USED.add((slug, old))
                        s = s.replace(old, new)
                return s
            for k in ("title", "description", "sections", "crumbs"):
                if k in pg:
                    pg[k] = _walk(pg[k], fix)
            _paras_without_dangling(pg)
            for op in OPS.get(slug, []):
                op(pg)
            if slug in RESULT:
                _faq(pg, "What did", RESULT[slug])
            if slug in SERVICES:
                _faq(pg, "Which services", SERVICES[slug])
            secs = _sections(pg)
            if len(secs) > 1 and secs[1].get("eyebrow") == "The numbers" and secs[1].get("heading"):
                secs[1]["heading"] = "The results, in numbers"                                   # it repeated the page headline word for word
            more = {it[-2] if False else it[4] for s in secs if s.get("type") == "resources" and s.get("heading") == "More customers on the record" for it in s["items"] if len(it) > 4}
            for s in list(secs):                                                              # a teaser that is already in "More customers" is not shown again
                if s.get("type") == "related" and s.get("heading") == "More case studies":
                    s["items"] = [it for it in s["items"] if not (len(it) > 3 and it[3] in more)]
                    if not s["items"]:
                        secs.remove(s)
    for pg in pages:                                                                          # card sentences (exact text), every page
        def cards(s):
            for old, new in CARD_LITERALS:
                s = s.replace(old, new)
            return s
        for k in ("description", "sections"):
            if k in pg:
                pg[k] = _walk(pg[k], cards)
        for s in pg.get("sections", []):                                                      # a card with no summary line (CASE-00)
            for it in s.get("items", []) if isinstance(s.get("items"), list) else []:
                if isinstance(it, list) and len(it) >= 5 and it[1] in ("Seed Company", "Global Manufacturer") and not it[2]:
                    it[2] = SEED_CARD if it[1] == "Seed Company" else GLOBAL_CARD
    return content


def check():
    import os, json
    os.environ["VAF_NAMED_CUSTOMERS"] = ""
    sys.path.insert(0, os.path.dirname(__file__))
    import vaf_case_polish as P            # the copy vaf_build uses (this file runs as __main__)
    import vaf_build as B
    for pg in B.CONTENT["pages"]:
        f = pg["file"]
        if not CASE(f):
            continue
        slug = SLUG(f)
        blob = json.dumps({k: pg.get(k) for k in ("title", "description", "sections")}, ensure_ascii=False)
        for old, new in PAGE.get(slug, []):
            if (slug, old) not in P._USED:
                print("   no match:", slug, "|", old[:70])
        left = re.findall(r"[^.]{0,60}\b(?:[Tt]heir|[Tt]hey|[Tt]hemselves)\b[^.]{0,40}", blob)
        faq = [s for s in pg["sections"] if s.get("type") == "faq"]
        print(f"{slug}: their/they left {len(left)}")
        for x in left[:6]:
            print("    ", x.replace("\\u2019", "’"))
        for s in pg["sections"]:
            if "Van Ausdall " in json.dumps(s) and "Van Ausdall &" not in json.dumps(s):
                print("    bare Van Ausdall")


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        check()
