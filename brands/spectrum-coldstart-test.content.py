import re
#!/usr/bin/env python3
"""Spectrum Technologies (El Paso, TX and Las Cruces, NM): three directions. Every fact is from spectrumistechnology.com
(fetched 14 Dec 2026) or the brief. Anything not sourced is on pitch["confirm"].
Run: python3 brands/spectrum-coldstart-test.content.py"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "spectrum-coldstart-test.content.json")
CLIENT_REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "out-spectrum-coldstart-test")
SITE = "https://spectrumistechnology.com"

CLIENT = "Spectrum Technologies"
SHORT = "Spectrum"
PHONE, PHONE_HREF = "(915) 781-2000", "tel:+19157812000"
PHONE_LC, PHONE_LC_HREF = "(575) 522-6776", "tel:+15755226776"
FOUNDED = "1903"
REGION = "borderplex"
PORTAL = "https://spectrumtechnologies.myportallogin.com/"

# ------------------------------------------------------------------ sourced facts
TESTIMONIALS = [  # Google reviews published on the home page
    ["The professionalism, attention to detail, on-time delivery and overall support throughout the project was outstanding!", "Bill Skov", "Google review"],
    ["If you are looking for a trusted IT partner that provides timely and competent IT support in the El Paso area, these guys are the real deal.", "Cesar Echavarria", "Google review"],
    ["From day one I felt comfortable with this company. Everything was very well explained and until this day I haven't had any issues on my services.", "Rosa Reyes", "Google review"],
    ["They are responsive and provide a dedicated support person to your account. Overall it was a great experience.", "Tabitha Burke", "Google review"],
    ["We are extremely pleased with our new website. The process was seamless and the outcome is phenomenal.", "Henry Brutus", "Google review"],
    ["Definitely recommend this place! Amazing company and amazing customer service.", "Janessa Garcia", "Google review"],
]
HOME_VOICES = [TESTIMONIALS[1], TESTIMONIALS[2], TESTIMONIALS[5]]
LOCATIONS = [  # slug, city, address 1, address 2, phone, phone href, region label, lon, lat (pins approximate, see confirm)
    ["el-paso", "El Paso", "11550 Pellicano Dr.", "El Paso, TX", PHONE, PHONE_HREF, "East El Paso", -106.30, 31.77],
    ["el-paso", "El Paso", "4500 Doniphan Dr.", "El Paso, TX", PHONE, PHONE_HREF, "West El Paso", -106.57, 31.83],
    ["las-cruces", "Las Cruces", "1135 Commerce Dr.", "Las Cruces, NM", PHONE_LC, PHONE_LC_HREF, "Las Cruces", -106.76, 32.32],
]
PARTNERS = ["Canon", "Dell", "Microsoft", "HP", "Sharp", "Lexmark", "Cisco Meraki", "SMART", "Scale Computing", "SentinelOne"]
SEAL_ITEMS = [  # [mark, title, body]; each line is on spectrumistechnology.com
    ["1903", "Founded in El Paso", "Serving the region since 1903, from three local offices."],
    ["Local", "Local technicians", "Local technicians, not a call center three states away."],
    ["Stock", "Toner and parts stocked locally", "Fixes do not wait on shipping."],
    ["Print", "Our own print shop", "Jobs bigger than your office copier are done locally by our own team."],
    ["DIR", "Public sector contracts", "Buy through Texas DIR, Region 19, New Mexico and GSA."],
    ["Google", "A Google Partner", "For search, ads and analytics on the websites we build."],
]
LEADERS = [["Kyle Elliott", "President & CEO"], ["Jake Elliott", "VP & Chief Revenue Officer"], ["John Buraczyk", "VP & Chief Technology Officer"],
           ["Matt Elliott", "VP of Operations"], ["Chris Plesant", "VP & Chief Culture Officer"], ["Ruth Godfrey", "VP of Administration"]]
TIMELINE = [
    ["1903", "Our beginning", "The company is founded in El Paso."],
    ["1911", "The mimeograph", "Fred Norton, Sr. signs on as the local authorized distributor for the A.B. Dick mimeograph machine."],
    ["1958", "A.B. Dick Products of El Paso", "The business takes the name A.B. Dick Products of El Paso."],
    ["1970", "The first office copiers", "Office copiers join the line."],
    ["2013", "Kyle Elliott named President and CEO", "Kyle Elliott becomes President and CEO."],
    ["2017", "Web Services division", "The Web Services division is established."],
    ["2019", "Cybersecurity division", "The Cybersecurity division is established."],
    ["2026", "AI services introduced", "AI services join the line."],
]

# slug, nav label, short, one-line, image, eyebrow, heading, subhead, benefits [[t,b]], included [..], faq [[q,a]]
SERVICES = [
    ["managed-it", "Managed IT", "managed IT", "Help desk, monitoring, Microsoft 365, security and senior engineering from a local team.", "assets/photo-3.webp",
     "Managed IT", "IT that drives business forward, from a team {{down the road}}.",
     "Help desk, monitoring, Microsoft 365, security and senior engineering from a local team in El Paso and Las Cruces.",
     [["Monitoring that does not clock out", "Workstations and servers report in around the clock, so trouble shows up before you feel it."],
      ["Backups that get tested", "Backups are monitored daily and restores are tested, with a written plan for getting you running again."],
      ["Patching after hours", "Security and system updates are tested and installed on a schedule, after hours."],
      ["Security built in", "Multi-factor sign-in, endpoint protection, email filtering and staff awareness training come standard."],
      ["Microsoft 365, kept right", "Mailboxes, Teams, SharePoint, OneDrive, licences and security settings set up properly and kept that way."],
      ["A roadmap and a budget", "A senior advisor reviews what has happened, plans what is next and explains the costs."]],
     ["Help desk support", "Monitoring and maintenance", "Security tools and updates", "Backup monitoring and test restores", "Microsoft 365 administration", "Strategy reviews and roadmap", "Hardware procurement and lifecycle: Dell and HP computers, Cisco Meraki networking and Scale Computing servers"],
     [["What does managed IT include?", "Help desk support, monitoring and maintenance, security tools and updates, backup monitoring with test restores, Microsoft 365 administration, and strategy reviews with a roadmap, at one predictable monthly cost."],
      ["Do you work with our own IT staff?", "Yes. Spectrum offers co-managed IT and staff augmentation for offices that have their own IT people and want a team beside them."],
      ["What hardware do you supply?", "Dell and HP computers, Cisco Meraki networking and Scale Computing servers, sourced, set up, delivered and retired on a plan."],
      ["Who answers the phone?", "A local help desk. Level 1 handles everyday fixes, Level 2 takes advanced problems, and Level 3 senior systems engineers stand behind the hard projects."]]],
    ["cybersecurity", "Cybersecurity", "cybersecurity", "Consulting, protection, monitoring and training for organizations across the Borderplex.", "assets/photo-4.webp",
     "Cybersecurity", "Security watched over by people you can {{actually meet}}.",
     "Consulting, protection, monitoring and training for organizations across the Borderplex.",
     [["A real-looking invoice", "Criminals take over an email account and send payment changes that look routine. A call-back habit stops it."],
      ["One reused password", "Without multi-factor sign-in, a single stolen password opens email, files and everything connected to them."],
      ["Ransomware on a Friday", "Whether you recover in hours or weeks depends on backups nobody has tested. We test them."],
      ["The questionnaire you cannot answer", "Cyber insurers and larger customers ask detailed security questions. We help you answer them accurately."]],
     ["Security assessment", "Multi-factor sign-in", "Endpoint protection", "Email security", "Monitoring and response", "Backup and recovery", "Security awareness training", "Policies and questionnaires"],
     [["What does a security assessment give me?", "Findings ranked by risk, in plain language, then a practical plan that fits your budget."],
      ["Does Texas law affect small businesses?", "Since September 1, 2025, a Texas law (SB 2610) limits certain damages after a data breach for businesses with fewer than 250 employees that maintain a cybersecurity program based on a recognized framework. This is general information, not legal advice; ask your attorney how it applies to you."],
      ["Can you help with insurance forms?", "Yes. We help with security policies, insurance forms and customer requirements, and with the technical program behind the answers."],
      ["Is there a quick way to see where we stand?", "Run the free outside-in security check on spectrumistechnology.com. It takes under a minute."]]],
    ["copiers-printers", "Copiers & Printers", "copiers and printers", "Canon, Sharp and HP devices, installed and serviced by a local team.", "assets/photo-6.webp",
     "Copiers and printers", "Copiers and printers, {{handled}}.",
     "Canon, Sharp and HP devices, installed and serviced by a local team with parts and toner already in stock.",
     [["Desktop printers", "Reliable, compact printing for small teams."], ["Office multifunction", "Print, scan and copy for busy workplaces."],
      ["Production print", "High-volume, professional output."], ["Wide format", "Plans, posters and large-format prints."]],
     ["Canon imageFORCE, imageRUNNER ADVANCE DX, imageCLASS, imagePRESS and imagePROGRAF", "Sharp BP Advanced, BP Essentials and BP High-Speed Color Office series", "HP LaserJet, Color LaserJet Enterprise, OfficeJet Pro and DesignJet", "On-Demand Print Shop for jobs bigger than your office copier"],
     [["Which brands do you install and service?", "Canon, Sharp and HP. The list of product families on the page is not exhaustive: if you run it or want it, ask us."],
      ["Can you replace a lease?", "Yes. The print planner on the page starts with three choices: a new device, replacing a lease, or managed print."],
      ["Do you do commercial printing?", "Yes. The On-Demand Print Shop handles commercial printing for everyday business documents, booklets, promotional products and wide-format output, with graphic design help to get files print-ready."]]],
    ["managed-print", "Managed Print Services", "managed print", "We monitor every printer, deliver toner before you run out and fix what breaks, for one predictable cost per page.", "assets/mps-1-1200.jpg",
     "SPARK managed print", "Printing you {{never have to think about}}.",
     "We monitor printers, deliver toner before you run out, and fix what breaks, for one predictable cost per page.",
     [["The cheaper the printer, the more each page costs", "Small desktop printers cost little to buy and a lot to run. Their cartridges are small and expensive."],
      ["Nobody sees the whole bill", "Cartridges on a credit card, a service call here, an hour of IT time there. The real cost of printing is invisible."],
      ["You run out at the worst moment", "Then comes the rush order, or the closet full of cartridges for printers you no longer own."],
      ["Your IT person is fixing printers", "Jams, drivers and scan-to-email problems eat hours that should go to real IT work."]],
     ["Fleet assessment", "Remote monitoring of page counts and toner levels", "Just-in-time toner", "Service and parts from our own technicians", "Right-sizing", "Print rules and secure release at the device", "Reporting by device and department", "One invoice for devices, toner, parts and service"],
     [["What is SPARK?", "Spectrum's managed print process: Scan, Plan, Adapt, Refine, and Keep improving."],
      ["How does toner arrive?", "We see a cartridge running low and ship the next one before it is empty. Page counts and toner levels are reported automatically, so there are no meter reads."],
      ["Can you help with scanning and document workflows?", "Yes. Scan to email, folders or the systems you already use, searchable digital files, secure print release, and print management software such as uniFLOW and PaperCut."]]],
    ["imaging-asset-tagging", "Imaging & Asset Tagging", "imaging and asset tagging", "We procure, image, tag, store and deliver your computers so people open a device that simply works.", "assets/it-1200.jpg",
     "Imaging and asset tagging", "New devices, ready to work the {{moment they arrive}}.",
     "We procure, image, tag, store and deliver your computers, so your people open a device that simply works.",
     [["Pallets in the hallway", "Hundreds of boxes arrive at once and there is nowhere to put them. We stage them in our warehouse."],
      ["Your IT team is not an assembly line", "Weeks of imaging and labelling pull technicians away from the people they support. We do it instead."],
      ["Know where everything is", "Tags recorded against serial numbers and a live inventory view, from our dock to your desk."],
      ["The calendar does not move", "The school year starts or the fiscal year ends whether the devices are ready or not. We release stock in waves."]],
     ["Procurement of Dell, HP and Lenovo devices", "Gold image: yours, or help building one", "Autopilot and Intune enrollment", "Asset tagging to your numbering", "Warehousing in our 25,000 sq ft local operations center", "Inventory dashboard", "Scheduled delivery in waves", "On-site setup and profile migration"],
     [["Which devices do you handle?", "Dell, HP and Lenovo."],
      ["Where is stock held?", "In our 25,000 sq ft local operations center, until you need it."],
      ["Can you deliver in stages?", "Yes. Devices are released in waves, by campus, department or floor."]]],
    ["web-automation", "Web & Automation", "web and automation", "Websites, online stores and automated processes, designed and run by a local team that sticks around after launch.", "assets/photo-8.webp",
     "Web and automation", "Websites and workflows that {{earn their keep}}.",
     "Websites, online stores and automated processes, designed and run by a local team that sticks around after launch.",
     [["Informational sites for professional firms", "Law, medical, financial and other service firms get clean, fast pages that make it easy to call, book or ask."],
      ["E-commerce", "Stores with fast product pages, a short checkout and monitoring, so problems are caught before customers find them."],
      ["Web applications and customer portals", "Quoting tools, order tracking, customer logins and internal dashboards, connected to the systems you already use."],
      ["Built to be found", "Technical SEO and Google Search Console set up properly, by a Google Partner."]],
     ["Search: technical SEO and Google Search Console", "Leads: forms and calls tracked to the page and ad that produced them", "Speed: pages tuned to load fast on a phone", "Uptime: hosting, SSL, backups and monitoring handled", "Business process automation and AI for business"],
     [["How is a site built?", "Design, build, then launch and improve: real page designs to react to, built and tested on phones first, with tracking from day one."],
      ["Can my team update the site?", "Yes. Sites are built so your team can update them without waiting on a developer."],
      ["Will AI assistants be able to read it?", "Sites are built so both search engines and AI assistants can read them."]]],
]
# slug, name, h1, intro, briefing [[label, heading, text, service slug]], source, stops [[stop, line, bullet, bullet]], image
INDUSTRIES = [
    ["healthcare", "Healthcare", "Every room in your practice runs on {{technology}}.", "Print, IT, cybersecurity and AI for clinics and practices.",
     [["Print and records", "Paper still carries patient data.", "Forms, labels and charts leave the tray every day. Secure release and scan-to-chart keep them out of the wrong hands.", "copiers-printers"],
      ["IT and uptime", "Texas now limits where records can live.", "Since September 2025, Texas law bars storing electronic medical records outside the United States, including through cloud vendors.", "managed-it"],
      ["Cybersecurity", "Tighter HIPAA security rules are proposed.", "Federal regulators have proposed requiring multi-factor sign-in, encryption and regular testing. A final rule is projected for 2027.", "cybersecurity"],
      ["AI in the practice", "Texas requires AI disclosure in care.", "Since January 2026, Texas providers must tell patients when AI is used in their diagnosis or treatment.", "web-automation"]],
     "Sources: Texas SB 1188, Texas HB 149 (TRAIGA), HHS Office for Civil Rights.",
     [["Front desk", "Check-in runs on paper and scans.", "Secure print release at the device", "Scan straight to the patient record"], ["Exam room", "When a workstation is down, the room is down.", "Workstations and sign-in that just work", "A local help desk that knows your office"],
      ["Back office", "The closet nobody thinks about protects everything.", "Backups you can actually restore", "Staff trained to spot phishing"], ["Charting", "AI can save time on notes, if it is set up responsibly.", "Clear rules for what AI can touch", "Disclosure and review built into the workflow"]]],
    ["legal", "Legal", "Client confidence runs on your {{technology}}.", "Print, IT, cybersecurity and AI for law firms.",
     [["Print and records", "Paper still carries the case.", "Filings, exhibits and discovery still get printed and scanned. Secure release and searchable scans keep them controlled.", "copiers-printers"],
      ["IT and uptime", "Cloud files carry the same duty.", "Texas ethics guidance treats cloud storage as acceptable when a firm takes reasonable care to protect client information.", "managed-it"],
      ["Cybersecurity", "Confidentiality is a technology question now.", "Email, remote access and shared drives are where client information actually leaks.", "cybersecurity"],
      ["AI", "The Texas Bar has spoken on AI.", "Ethics Opinion 705 (February 2025) says lawyers may use generative AI, but must protect confidential information and verify what it produces.", "web-automation"]],
     "Sources: State Bar of Texas Professional Ethics Committee Opinions 680 and 705; ABA Formal Opinion 512.",
     [["Front office", "Every matter starts as paper somewhere.", "Scan to the matter file, searchable", "Secure print release for sensitive documents"], ["Attorney's desk", "Billable hours stop when the computer does.", "Workstations and Microsoft 365 kept running", "A local help desk that knows your firm"],
      ["File room", "Decades of client files deserve real protection.", "Backups you can actually restore", "Sign-in security and staff phishing training"], ["Drafting", "AI can speed up a draft, if client data stays protected.", "Clear rules for which tools can see client information", "Review steps built into the workflow"]]],
    ["finance", "Finance", "Your clients' numbers deserve better {{protection}}.", "Print, IT, cybersecurity and AI for accounting, tax and financial offices.",
     [["Print and records", "Returns and statements still get printed.", "Tax documents sitting in an output tray are client data. Secure release and scan-to-folder keep them accounted for.", "copiers-printers"],
      ["IT and uptime", "Tax season leaves no room for downtime.", "When the tax or accounting software is down in March, nothing else matters.", "managed-it"],
      ["Cybersecurity", "The FTC Safeguards Rule covers tax preparers.", "It requires a written security program, multi-factor sign-in and encryption, at firms of any size, and FTC notice of breaches affecting 500 or more people.", "cybersecurity"],
      ["AI", "AI tools are another place client data can go.", "Decide which tools may see client financial information before staff start pasting it in.", "web-automation"]],
     "Sources: FTC Safeguards Rule (16 CFR Part 314); IRS Publication 4557.",
     [["Front desk", "Client paperwork arrives in every format.", "Scan straight to the client folder", "Secure print release for returns and statements"], ["Advisor's desk", "The meeting goes better when everything just opens.", "Workstations and software kept current", "A local help desk that answers"],
      ["Back office", "The Safeguards Rule lives in this closet.", "Multi-factor sign-in and encryption set up properly", "Backups you can actually restore"], ["After hours", "AI can help with the busywork, with guardrails.", "Clear rules for what AI can touch", "Client data kept out of public tools"]]],
    ["education", "Education", "Every classroom runs on {{technology}} now.", "Print, IT, cybersecurity and AI for schools and districts.",
     [["Print and records", "Schools still run on copies.", "Worksheets, packets and notices add up. Managed print keeps devices working and costs predictable.", "managed-print"],
      ["IT and uptime", "Buying through contracts you already use.", "We sell through Texas DIR and Allied States Cooperative (ESC Region 19), so purchasing stays simple.", "imaging-asset-tagging"],
      ["Cybersecurity", "Texas districts must have a cybersecurity plan.", "State law requires each district to adopt a cybersecurity policy, name a cybersecurity coordinator and report qualifying incidents to TEA.", "cybersecurity"],
      ["AI", "AI training is now on the calendar.", "Texas added annual AI awareness training for district cybersecurity coordinators in 2025.", "web-automation"]],
     "Sources: Texas Education Code 11.175 (SB 820); Texas HB 3512; Texas Education Agency K-12 Cybersecurity Initiative.",
     [["Workroom", "The copier is the busiest machine on campus.", "Devices sized for real classroom volume", "Toner and service from a local team"], ["Classroom", "A lesson stalls when the display will not connect.", "Interactive displays and devices that work together", "Help that understands a bell schedule"],
      ["Network closet", "Student data sits behind this door.", "Backups you can actually restore", "Staff trained to spot phishing"], ["Planning period", "AI is already in the building. A policy should be too.", "Clear rules for staff use of AI tools", "Student information kept out of public tools"]]],
    ["government", "Government", "Public service runs on reliable {{systems}}.", "Print, IT, cybersecurity and AI for cities, counties and agencies.",
     [["Print and records", "Records requests start at the scanner.", "Scanning paper records into searchable files makes retention and open-records work faster.", "copiers-printers"],
      ["IT and uptime", "Buy through the contracts you already use.", "We sell through Texas DIR, Allied States Cooperative (ESC Region 19) and GSA.", "managed-it"],
      ["Cybersecurity", "Texas created a Cyber Command.", "A 2025 law set up the Texas Cyber Command to lead cybersecurity for state and local government. Local governments report security incidents to the state.", "cybersecurity"],
      ["AI", "AI training now reaches local government.", "Texas law added AI awareness training requirements for certain local government employees and officials in 2025.", "web-automation"]],
     "Sources: Texas HB 150 (Texas Cyber Command); Texas HB 3512; Texas Government Code Chapter 2054.",
     [["Records", "Every ledger is a records request waiting to happen.", "Scan paper records into searchable files", "Devices that handle large and bound originals"], ["The counter", "Residents notice when the system is down.", "Workstations and Microsoft 365 kept running", "A local help desk that knows your offices"],
      ["Server room", "Small governments are targets too.", "Backups you can actually restore", "Staff trained to spot phishing"], ["Agenda prep", "AI can draft the summary. A person still signs it.", "Clear rules for staff use of AI tools", "Sensitive information kept out of public tools"]]],
    ["manufacturing", "Manufacturing", "The line runs on more than {{machines}}.", "Print, IT, cybersecurity and AI for plants, warehouses and front offices.",
     [["Print and records", "A label that will not print stops a shipment.", "Packing lists, labels and work orders are part of production. Local toner and parts keep them moving.", "managed-print"],
      ["IT and uptime", "The office and the floor share a network.", "Scheduling, inventory and shipping systems all depend on it staying up.", "managed-it"],
      ["Cybersecurity", "Defense work now comes with CMMC.", "CMMC self-assessments have been showing up in defense contracts since November 2025. The third-party certification phase was suspended in July 2026, so the timeline is still moving.", "cybersecurity"],
      ["AI", "AI is arriving through the tools you already use.", "Decide what drawings, pricing and customer data those tools are allowed to see.", "web-automation"]],
     "Sources: U.S. Department of Defense CMMC program announcements (November 2025, July 2026); NIST SP 800-171.",
     [["Shipping", "Nothing ships without the paperwork.", "Label and document printers kept running", "Toner and parts stocked locally"], ["The floor", "A frozen workstation idles a whole cell.", "Floor and office computers kept current", "A local help desk that picks up"],
      ["The cabinet", "The network on the wall runs the plant.", "Backups you can actually restore", "Office and floor networks kept separate"], ["Quality office", "AI can find patterns in your data, on your terms.", "Clear rules for what AI can touch", "Drawings and pricing kept out of public tools"]]],
    ["construction", "Construction", "Every job site runs on good {{information}}.", "Print, IT, cybersecurity and AI for contractors and builders.",
     [["Print and records", "Plans still get printed big.", "Current sets on site prevent expensive mistakes. Wide-format devices and local supplies keep them coming.", "copiers-printers"],
      ["IT and uptime", "The trailer is an office now.", "Job sites need the same connectivity, file access and support as headquarters.", "managed-it"],
      ["Cybersecurity", "Invoice fraud targets builders.", "Criminals take over an email account and send real-looking invoices with new bank details. In a 2026 Travelers survey, 48% of construction firms said they did not see themselves as big or complex enough to be a target.", "cybersecurity"],
      ["AI", "AI is showing up in estimating and scheduling.", "Decide what bids, pricing and client data those tools are allowed to see.", "web-automation"]],
     "Sources: 2026 Travelers Risk Index as reported by Construction Dive.",
     [["Plan room", "The crew builds what is on the sheet.", "Wide-format printing for full plan sets", "Supplies and service from a local team"], ["The trailer", "A job site with no connection is flying blind.", "Laptops and file access that work in the field", "A local help desk that picks up"],
      ["Accounts payable", "One fake invoice can cost a whole job's margin.", "Email protection and sign-in security", "Staff trained to verify payment changes"], ["Estimating", "AI can speed up a takeoff, with a person checking it.", "Clear rules for what AI can touch", "Bids and pricing kept out of public tools"]]],
    ["engineering", "Engineering", "Every drawing depends on the systems {{behind it}}.", "Print, IT, cybersecurity and AI for engineering and design firms.",
     [["Print and records", "The plotter is still mission-critical.", "Review sets, submittals and record drawings need accurate large-format output.", "copiers-printers"],
      ["IT and uptime", "Design files are huge and irreplaceable.", "CAD and model files need fast storage, version control and backups that actually restore.", "managed-it"],
      ["Cybersecurity", "Your seal is a security responsibility.", "Texas rules require licensed engineers to keep their electronic seals and signatures secure.", "cybersecurity"],
      ["AI", "The Texas board treats AI as a tool.", "A November 2024 policy advisory says licensees may use AI software, and remain responsible for the work they seal.", "web-automation"]],
     "Sources: Texas Board of Professional Engineers and Land Surveyors Policy Advisory Opinion 71; 22 Texas Administrative Code Chapter 137.",
     [["Plotter", "A drawing is not real until it is on the table.", "Wide-format printing and scanning", "Supplies and service from a local team"], ["Workstation", "Slow machines cost engineering hours.", "Workstations sized for CAD and modeling", "A local help desk that knows your software stack"],
      ["Server closet", "Years of project files live here.", "Backups you can actually restore", "Access limited to the people who need it"], ["Review", "AI can check a spec. An engineer still seals it.", "Clear rules for what AI can touch", "Client designs kept out of public tools"]]],
    ["real-estate", "Real Estate", "Every closing depends on technology that {{works}}.", "Print, IT, cybersecurity and compliance for brokerages, title and property offices.",
     [["Print and records", "Closings still mean paper.", "Contracts, disclosures and flyers need fast colour printing and scanning to the transaction file.", "copiers-printers"],
      ["IT and uptime", "Agents work from everywhere.", "Email, documents and e-signatures need to work from the car as well as the desk.", "managed-it"],
      ["Cybersecurity", "Wire fraud follows the closing.", "Criminals watch email for closing dates and send changed wiring instructions. Email security and a call-back habit stop most of it.", "cybersecurity"],
      ["Compliance", "Federal reporting rules are in flux.", "FinCEN's residential real estate reporting rule took effect in March 2026 and was vacated by a federal court in Texas the same month. Ask your attorney where it stands.", "web-automation"]],
     "Sources: FinCEN Residential Real Estate Rule notices (2026); American Land Title Association.",
     [["Front office", "A listing packet has to look the part.", "Fast colour printing for flyers and packets", "Scan to the transaction file"], ["In the field", "The deal moves at the speed of your phone.", "Email and documents that work anywhere", "A local help desk that picks up"],
      ["Closing table", "The biggest wire of someone's life goes through here.", "Email protection and sign-in security", "Staff trained to verify wiring changes"], ["Marketing", "AI can write the first draft of a listing.", "Clear rules for what AI can touch", "Client information kept out of public tools"]]],
    ["hospitality", "Hospitality", "Good service runs on systems that stay {{up}}.", "Print, IT, cybersecurity and AI for hotels, restaurants and venues.",
     [["Print and records", "Folios, tickets and menus still print.", "When the front desk or kitchen printer stops, the line backs up.", "managed-print"],
      ["IT and uptime", "Guests expect the Wi-Fi to work.", "Guest and back-office networks should be separate, fast and watched.", "managed-it"],
      ["Cybersecurity", "Card security rules got stricter.", "The newer PCI DSS requirements became mandatory on March 31, 2025, including longer passwords and wider use of multi-factor sign-in.", "cybersecurity"],
      ["AI", "AI is arriving in reservations and reviews.", "Decide what guest information those tools are allowed to see.", "web-automation"]],
     "Sources: PCI Security Standards Council, PCI DSS v4.0.1.",
     [["Front desk", "Check-in should not wait on a printer.", "Front desk and back-office printers kept running", "Toner and parts stocked locally"], ["Back office", "Schedules, payroll and ordering all live here.", "Workstations and Microsoft 365 kept running", "A local help desk that picks up"],
      ["Point of sale", "Every card swipe is a responsibility.", "Payment and guest networks kept separate", "Sign-in security and staff training"], ["After close", "AI can help with the paperwork, with guardrails.", "Clear rules for what AI can touch", "Guest information kept out of public tools"]]],
    ["non-profit", "Non-Profit", "Your mission deserves technology that {{works}}.", "Print, IT, cybersecurity and AI for nonprofits and community organizations.",
     [["Print and records", "Mailers and reports are still part of fundraising.", "The right device and a managed plan keep per-page costs predictable.", "managed-print"],
      ["IT and uptime", "Microsoft changed its nonprofit grants.", "Microsoft ended the free Microsoft 365 Business Premium grant at renewals after July 1, 2025. Business Basic grants and nonprofit discounts remain.", "managed-it"],
      ["Cybersecurity", "Donor data is a target.", "Small organizations hold names, addresses and giving history. Basic protections go a long way.", "cybersecurity"],
      ["AI", "AI can stretch a small staff.", "Decide what donor and client information those tools are allowed to see.", "web-automation"]],
     "Sources: Microsoft nonprofit program announcement (May 2025).",
     [["Mailing day", "The appeal letter goes out on your printer.", "Devices sized for campaign volume", "Predictable costs with managed print"], ["Shared desk", "Donated laptops still need to work.", "Older equipment kept secure and usable", "A local help desk for a small staff"],
      ["Supply closet", "The router on the shelf guards your donor list.", "Backups you can actually restore", "Sign-in security and staff training"], ["Grant season", "AI can help draft the grant. Your story stays yours.", "Clear rules for what AI can touch", "Donor and client information kept out of public tools"]]],
]
INDUSTRY_IMG = {"healthcare": "assets/photo-6.webp", "legal": "assets/photo-8.webp", "finance": "assets/photo-4.webp", "education": "assets/photo-11.webp", "government": "assets/photo-4.webp",
                "manufacturing": "assets/photo-6.webp", "construction": "assets/photo-8.webp", "engineering": "assets/photo-4.webp", "real-estate": "assets/photo-6.webp",
                "hospitality": "assets/photo-3.webp", "non-profit": "assets/photo-10.webp"}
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
    """A blurb for a tile or card: the first whole sentence. Never cut a sentence to fit (a clipped line reads as a publishing error)."""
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


LEADFORM = {"type": "leadform", "alt": True, "id": "start", "heading": "Tell us about your office. We will call you.",
            "body": "An account executive will call you first thing next business day.", "submit": "Talk to an Expert", "note": "A person calls back, not an autoresponder."}

SERVICE_MODULES = {
    "managed-it": [
        _ba("ba", "From the help desk you hold for to the one you know", "Hold music and strangers", "IT is a person who left, a vendor who answers when they can, or nobody.",
            ["Passwords, email and printers wait in a queue", "Backups nobody has tested", "Updates that land mid-morning"],
            "A local team that knows your office", "One partner for IT, security and print, with a named escalation path.",
            ["Level 1 fixes answered by a person who knows your office", "Restores tested, with a written recovery plan", "Patches installed after hours"]),
        _flow("flow", "Your help desk", "Level 1 to Level 3, so the right person has the problem", "The right expertise at every level, from quick fixes to complex projects.",
              [("Level 1", "Everyday fixes", "Passwords, email, printers and software questions.", "Everyday fixes", "Passwords, email, printers and software questions, answered by a person who knows your office.", ["Fast answers to common questions"]),
               ("Level 2", "Advanced support", "Servers, networks and Microsoft 365.", "Advanced support", "Stubborn problems with servers, networks and Microsoft 365.", ["A specialist on the harder problem"]),
               ("Level 3", "Senior systems engineers", "The people who stand behind the hard projects.", "Senior systems engineers", "The people who design, rebuild and stand behind the hard projects.", ["Design and rebuild work from senior engineers"])]),
    ],
    "cybersecurity": [
        _ba("ba", "From not knowing to a plan you can show", "The questionnaire you cannot answer", "Insurers and larger customers ask detailed questions, and guessing is its own risk.",
            ["A reused password opens everything", "Backups nobody has tested", "No written plan"],
            "Findings ranked by risk", "An honest assessment, then a practical plan that fits your budget.",
            ["Findings in plain language, not a hundred-page scare", "Multi-factor sign-in on email and key systems", "Training that takes minutes, with phishing tests that teach"]),
        _flow("flow", "How it works", "Assess, prioritize, protect, then keep watch", "Four stages, from the first look to the habit.",
              [("Assess", "Stage 1", "Find the gaps and rank them.", "Assess", "We look at your business the way an attacker would.", ["Findings ranked by risk"]),
               ("Prioritize", "Stage 2", "Fix what matters most first.", "Prioritize", "A practical plan that fits your budget.", ["A plan in order of risk"]),
               ("Protect", "Stage 3", "Put the right tools and settings in place.", "Protect", "Multi-factor sign-in, endpoint protection, email security and protected backups.", ["Tools and settings in place"]),
               ("Monitor and train", "Stage 4", "Keep watch, and keep your people sharp.", "Monitor and train", "Alerts watched by people, short lessons and phishing tests for employees, and a call-back habit for payment changes.", ["Monitoring with a plan for what happens next", "Staff training"])]),
    ],
    "copiers-printers": [
        _ba("ba", "From whatever was cheapest to the right class of device", "A mix of desktop printers", "Small printers cost little to buy and a lot to run.",
            ["Several cartridge types to stock", "Nobody owns the service call", "Wrong class of device for the volume"],
            "A device class matched to how you print", "Canon, Sharp or HP, installed and serviced locally.",
            ["Desktop, office multifunction, production or wide format as needed", "Parts and toner already in stock", "One local team to call"]),
        _flow("flow", "Choosing a device", "Four steps from a question to a device that is installed", "The print planner on this page asks five questions and points you to a device class.",
              [("Tell us", "Step 1", "A new device, a lease to replace, or managed print.", "Tell us what you need", "Tell us what you need and how much you print.", ["Your answers to five short questions"]),
               ("Match", "Step 2", "We point you to a device class.", "We match a device class", "A starting point. We confirm the right model after a quick walkthrough.", ["A device class and a walkthrough"]),
               ("Install", "Step 3", "Installed by a local team.", "Installed locally", "Canon, Sharp and HP devices installed by a local team.", ["A device that is installed"]),
               ("Service", "Step 4", "Serviced with parts and toner in stock.", "Serviced locally", "Parts and toner already in stock.", ["A local team to call"])]),
    ],
    "managed-print": [
        _ba("ba", "From five printers and five cartridges to one invoice", "Nobody tracking any of it", "Five printers, five different cartridges and nobody tracking any of it.",
            ["Cartridges on a credit card", "A service call here, an hour of IT time there", "Running out at the worst moment"],
            "One predictable cost per page", "Devices, toner, parts and service on a single bill.",
            ["Toner shipped before the cartridge is empty", "Page counts reported automatically", "Our own technicians, with parts stocked locally"]),
        _flow("flow", "The SPARK process", "Scan, Plan, Adapt, Refine, Keep improving", "How a managed print program runs.",
              [("Scan", "S", "Evaluate the devices you have.", "Scan", "We evaluate your existing print devices and how they are being used today.", ["A count of every device and what each page costs"]),
               ("Plan", "P", "Build a plan around your office.", "Plan", "We analyze what we find and build a print plan around your office.", ["A print plan"]),
               ("Adapt", "A", "Streamline document workflows.", "Adapt", "We automate and streamline document workflows so printing stops landing on your IT team.", ["Workflows that take work off IT"]),
               ("Refine", "R", "Review costs on an ongoing basis.", "Refine", "We review costs on an ongoing basis and apply savings where they show up.", ["Cost reviews"]),
               ("Keep improving", "K", "Keep monitoring performance and supplies.", "Keep improving", "We keep monitoring device performance, maintenance and supply levels.", ["Ongoing monitoring"])], alt=True),
    ],
    "imaging-asset-tagging": [
        _ba("ba", "From pallets in the hallway to devices at the desk", "Buying the devices is the easy part", "Hundreds of boxes arrive at once and nobody is free to unbox them.",
            ["Technicians imaging for weeks", "Nobody knows where anything is", "Deadlines that do not move"],
            "Devices that arrive ready", "Imaged, tagged and ready to hand out.",
            ["Tags matched to serial numbers", "A live view from our dock to your desk", "Stock released in the waves you choose"]),
        _flow("flow", "How it works", "Procure, stage, tag, deliver", "Four stages from purchase order to the desk.",
              [("Procure", "01", "We source your standard hardware.", "Procure", "Dell, HP and Lenovo devices sourced to your standard.", ["Devices to your standard"]),
               ("Stage and image", "02", "Every device configured the same way.", "Stage and image", "To your image or Autopilot profile.", ["Configured devices"]),
               ("Tag and stock", "03", "Tagged, recorded and held in our warehouse.", "Tag and stock", "Asset tags applied to your scheme and matched to serial numbers.", ["Records ready to load into your inventory system"]),
               ("Deliver and set up", "04", "Released on your schedule, installed if you want.", "Deliver and set up", "On-site setup and profile migration available.", ["Devices at the desk"])]),
    ],
    "web-automation": [
        _ba("ba", "From a brochure nobody finds to a site that is built to be found", "A site that was built and left", "More buyers ask Google or an AI assistant before they call anyone.",
            ["Pages that load slowly on a phone", "Forms nobody tracks", "Updates wait on a developer"],
            "A site that works for you", "Built so search engines and AI assistants can read it.",
            ["Technical SEO and Search Console set up properly", "Forms and calls tracked to the page and ad that produced them", "Hosting, SSL, backups and monitoring handled"]),
        _flow("flow", "How a site gets built", "Design, build, launch and improve", "You see real pages in days.",
              [("Design", "Step 1", "Real page designs to react to.", "Design", "Real page designs to react to, not wireframes.", ["Page designs to react to"]),
               ("Build", "Step 2", "Built fast and tested on phones first.", "Build", "Built fast and tested on phones first.", ["A working site"]),
               ("Launch and improve", "Step 3", "Tracking from day one.", "Launch and improve", "Tracking from day one, steady improvements after.", ["Tracking and steady improvements"])]),
    ],
}
SERVICE_QUOTE = {"managed-it": 3, "imaging-asset-tagging": 0, "web-automation": 4}


def service_page(slug, navlabel, short, one, image, eyebrow, heading, subhead, benefits, included, faq):
    secs = [
        {"type": "hero", "layout": "split", "eyebrow": eyebrow, "heading": heading, "subhead": subhead,
         "primary": {"label": "Talk to an Expert", "href": "contact.html"}, "secondary": {"label": "All solutions", "href": "services.html"},
         "image": image, "image_alt": ("Generated illustration: " + navlabel) if image.endswith(".jpg") else navlabel, "image_w": 1200, "image_h": 800},
        {"type": "cards", "alt": True, "eyebrow": "What changes", "heading": f"What changes with {SHORT} {short}", "items": benefits},
    ]
    secs += SERVICE_MODULES.get(slug, [])
    secs.append({"type": "detail", "eyebrow": "What is included", "heading": "What you get", "body": f"{one} The list is what the {SHORT} team does under this line.", "bullets": included, "image": image, "flip": True})
    if slug in SERVICE_QUOTE:
        secs.append({"type": "testimonials", "alt": True, "heading": "What customers say", "items": [TESTIMONIALS[SERVICE_QUOTE[slug]][:3]]})
    secs.append({"type": "faq", "heading": f"Questions about {navlabel.lower()}", "items": faq})
    secs.append(LEADFORM)
    rel = [s for s in SERVICES if s[0] != slug][:3]
    secs.insert(-2, {"type": "resources", "heading": "Related solutions", "intro": "One partner for the technology your office runs on.",
                     "items": [[r[1], r[1], brief(r[3], 110), f"See {r[1]}", f"services/{r[0]}.html"] for r in rel]})
    return {"file": f"services/{slug}.html", "title": f"{navlabel} in El Paso | {CLIENT}", "description": desc(f"{one} {plain(subhead)}"),
            "crumbs": [["Home", "index.html"], ["Solutions", "services.html"], [navlabel, f"services/{slug}.html"]], "sections": secs}


def industry_page(ind):
    slug, name, h1, one, brief4, source, stops = ind[:7]
    img = INDUSTRY_IMG[slug]
    flow = _flow("day", f"A day in {name.lower()}", "Four stops, and what changes at each", "Click a stop.",
                 [(s[0], f"Stop {i + 1}", s[1], s[0], s[1], [s[2], s[3]]) for i, s in enumerate(stops)], receive_label="What helps", alt=True)
    cards = [[b[1], b[2]] for b in brief4]
    secs = [
        {"type": "hero", "layout": "centered", "eyebrow": f"Industries: {name}", "heading": h1, "subhead": f"{one} From a local team that has served this region since 1903.",
         "primary": {"label": "Talk to an Expert", "href": "contact.html"}, "secondary": {"label": "All industries", "href": "industries.html"}},
        {"type": "cards", "alt": True, "eyebrow": f"What is changing for {name.lower()} in Texas and New Mexico", "heading": "The regional briefing", "intro": "Updated November 2026. General information, not legal advice. " + source, "items": cards},
        flow,
        {"type": "detail", "eyebrow": "Local matters", "heading": f"Close by when {name.lower()} offices need it", "body": "Local technicians, not a call center three states away.",
         "bullets": ["Toner and parts stocked locally", "Serving this region since 1903, from three local offices"] + [f"Core services for {name.lower()}: " + ", ".join(SVC[b[3]][1] for b in brief4[:3])], "image": img, "flip": True},
        {"type": "resources", "alt": True, "heading": f"Core services for {name.lower()}", "intro": f"What we run for {name.lower()} teams, with a page for each.",
         "items": [[SVC[b[3]][1], SVC[b[3]][1], brief(SVC[b[3]][3], 100), f"See {SVC[b[3]][1]}", f"services/{b[3]}.html"] for b in brief4[:3]]},
        {"type": "faq", "heading": f"Questions from {name.lower()} offices", "items": [
            ["Where are your offices?", "Two in El Paso, on Pellicano Dr. and Doniphan Dr., and one in Las Cruces on Commerce Dr."],
            [f"What is {SHORT} watching for {name.lower()}?", " ".join(b[1] for b in brief4)],
            ["How do I start?", "Talk to an Expert. An account executive will call you first thing next business day."]]},
        LEADFORM]
    return {"file": f"industries/{slug}.html", "title": f"IT, Print and Security for {name} in El Paso | {CLIENT}",
            "description": desc(f"{plain(one)} Managed IT, cybersecurity, print and AI from a local team in El Paso and Las Cruces."),
            "crumbs": [["Home", "index.html"], ["Industries", "industries.html"], [name, f"industries/{slug}.html"]], "sections": secs}


def location_page(loc):
    slug, city, a1, a2, phone, phone_href = loc[:6]
    label = loc[6]
    mates = [l for l in LOCATIONS if l[0] == slug]
    if len(mates) > 1:
        a1 = " and ".join(m[2] for m in mates)
        label = "El Paso"
    hq_note = "Two offices serve El Paso. " if city == "El Paso" else "The New Mexico office. "
    return {"file": f"locations/{slug}.html", "title": f"{SHORT} in {city}, {a2[-2:]}: {a1} | {CLIENT}",
            "description": desc(f"{CLIENT} at {a1}, {a2}. Managed IT, cybersecurity, print and web from a local team. Call {phone}. Monday to Friday, 8 a.m. to 5 p.m. Mountain."),
            "crumbs": [["Home", "index.html"], ["Locations", "locations.html"], [f"{city}, {a1}", f"locations/{slug}.html"]],
            "sections": [
                {"type": "hero", "layout": "centered", "eyebrow": label, "heading": f"{city} {{{{technology}}}}, serviced by people who live here.",
                 "subhead": f"{hq_note}{a1}, {a2}. Monday to Friday, 8:00 a.m. to 5:00 p.m. Mountain.", "primary": {"label": f"Call {phone}", "href": phone_href}, "secondary": {"label": "Talk to an Expert", "href": "contact.html"}},
                {"type": "locations", "heading": f"Visit or call the {label} office", "intro": "Monday to Friday, 8:00 a.m. to 5:00 p.m. Mountain.", "items": [[m[1], m[2], m[3], m[4], m[5]] for m in mates]},
                {"type": "cards", "alt": True, "eyebrow": f"From {city}", "heading": "What the team here does", "items": [[s[1], brief(s[3], 100)] for s in SERVICES[:4]]},
                LEADFORM]}


WHEEL_ITEMS = [[s[1], brief(s[3], 140), f"services/{s[0]}.html", s[1]] for s in SERVICES]
SPARK = _flow("flow", "The SPARK process", "Scan, Plan, Adapt, Refine, {{Keep improving}}", "How our managed print program runs. Click a step.",
              SERVICE_MODULES["managed-print"][1]["steps"] and [(st["label"], st["when"], st["summary"], st["title"], st["body"], st["receive"]) for st in SERVICE_MODULES["managed-print"][1]["steps"]], alt=False)
HOURS = "Monday to Friday, 8:00 a.m. to 5:00 p.m. Mountain"
FORM_OPTIONS = ["Copiers & Printers", "Managed Print", "Managed IT", "Cybersecurity", "Web & Automation", "Document Management", "AI", "Imaging & Asset Tagging", "Business Process Optimization", "Not sure yet"]


def build():
    brand = {
        "accent": "#005dac", "ink_secondary": "#061a47", "navy": "#061a47", "bg_alt": "#f1f4fa", "chrome": "dark", "chrome_bg": "#06122e",
        "fonts": {"heading": "Montserrat", "body": "Montserrat"}, "radius": 12, "button_radius": 999,
        "logo": "assets/logo-1.png", "logo_alt": CLIENT, "logo_w": 172, "logo_h": 64,
        "logo_note": "Their own white logo file from spectrumistechnology.com, on the dark header.",
        "phone": PHONE, "phone_href": PHONE_HREF, "email": "",
        "utility": [{"label": "Customer Portal", "href": PORTAL}, {"label": "Support", "href": "support.html"}, {"label": f"Las Cruces {PHONE_LC}", "href": PHONE_LC_HREF}],
        "cta": {"label": "Talk to an Expert", "href": "contact.html"},
        "sticky": {"primary": "Talk to an Expert", "primary_href": "contact.html", "secondary": f"Call {SHORT}", "secondary_href": PHONE_HREF},
        "launcher": {"label": "Already a customer?", "eyebrow": "The fast lane", "title": "What do you need today?",
                     "links": [["Customer Portal", PORTAL], ["Support and help desk", "support.html"], [f"Call El Paso {PHONE}", PHONE_HREF], [f"Call Las Cruces {PHONE_LC}", PHONE_LC_HREF]],
                     "note": HOURS + ".", "phone": PHONE, "phone_href": PHONE_HREF},
        "social": {}, "tagline": "Helping businesses thrive since 1903.",
        "footer_columns": [
            {"title": "Solutions", "links": [[s[1], f"services/{s[0]}.html"] for s in SERVICES]},
            {"title": "Industries", "links": [[i[1], f"industries/{i[0]}.html"] for i in INDUSTRIES[:6]] + [["All industries", "industries.html"]]},
            {"title": "Company", "links": [["About", "about.html"], ["Locations", "locations.html"], ["Contact", "contact.html"]]},
            {"title": "Support", "links": [["Help desk and portals", "support.html"], ["Customer Portal", PORTAL], [f"El Paso {PHONE}", PHONE_HREF], [f"Las Cruces {PHONE_LC}", PHONE_LC_HREF]]},
        ],
        "legal": [["Privacy Policy", SITE + "/privacy"], ["Terms of Use", SITE + "/terms"], ["Cookie and Tracking Notice", SITE + "/cookies"]],
    }
    schema = {"org_name": CLIENT, "org_url": SITE, "org_logo": SITE + "/__l5e/assets-v1/c9540d30-ae64-42d4-8ca6-a9993b1c83a4/spectrum-logo-white.png",
              "org_description": "Managed IT, cybersecurity, cloud, managed print and web for businesses in El Paso, Texas and Las Cruces, New Mexico, serving the region since 1903.",
              "sameAs": [], "telephone": "+1-915-781-2000",
              "short_name": SHORT, "title_city": "El Paso", "cities": ["El Paso", "Las Cruces", "Texas", "New Mexico", "TX", "NM", "Borderplex"],
              "area_served": [{"@type": "City", "name": "El Paso"}, {"@type": "City", "name": "Las Cruces"}, {"@type": "State", "name": "Texas"}, {"@type": "State", "name": "New Mexico"}],
              "meta_tail": "Spectrum Technologies, managed IT, cybersecurity and print in El Paso and Las Cruces.",
              "local": [{"slug": l[0], "name": f"{CLIENT} {l[6]}", "street": l[2], "city": l[1], "region": l[3][-2:], "postal": "", "telephone": "+1-" + l[4].replace("(", "").replace(") ", "-"),
                         "openingHours": "Mo-Fr 08:00-17:00", "lat": l[8], "lon": l[7]} for l in LOCATIONS]}
    nav = [
        {"label": "Solutions", "href": "services.html", "children": [[s[1], f"services/{s[0]}.html"] for s in SERVICES] + [["All solutions", "services.html"]]},
        {"label": "Industries", "href": "industries.html", "children": [[i[1], f"industries/{i[0]}.html"] for i in INDUSTRIES] + [["All industries", "industries.html"]]},
        {"label": "About", "href": "about.html", "children": [["About", "about.html"], ["Locations", "locations.html"], ["Support", "support.html"], ["Contact", "contact.html"]]},
    ]
    services_list = [[s[1], s[3], f"services/{s[0]}.html", s[4]] for s in SERVICES]
    pages = []
    pages.append({"file": "index.html", "title": f"Managed IT, Cybersecurity and Print in El Paso | {CLIENT}",
        "description": "Managed IT, cybersecurity, cloud, managed print and web for businesses in El Paso, TX and Las Cruces, NM. One local team, serving the region since 1903.",
        "compose": {
            "showcase": ["hero", "partners", "proofband", "voices", "wheel", "range", "journey", "doors", "map", "faq", "contact"],
            "clean": ["hero-light", "partners", "proofband-l", "doors-l", "feat-print", "feat-sec", "services", "flow-desk", "markets", "voices", "faq", "contact"],
            "press": ["hero-press", "services", "voices", "proofband-l", "feat-print", "partners", "range", "flow-sec", "story", "leaders", "map", "faq", "contact"]},
        "sections": [
        {"type": "hero-layered", "id": "hero", "eyebrow": "El Paso and Las Cruces, since 1903", "heading": "One partner for the technology your {{office runs on}}.",
         "subhead": "Managed IT, cybersecurity, print and web, delivered by one local team.",
         "primary": {"label": "Talk to an Expert", "href": "contact.html"},
         "art": True, "image": "assets/gen-hero.webp", "image_w": 1536, "image_h": 1024, "alt": "Generated illustration: the El Paso skyline at dusk with a ribbon of light joining the office towers",
                 "note": ""},
        {"type": "hero", "id": "hero-light", "layout": "split", "eyebrow": "El Paso and Las Cruces, since 1903", "heading": "Business technology that {{keeps you moving}}.",
         "subhead": "Managed IT, cybersecurity, cloud and print solutions built for today's business demands, by one local team.",
         "ribbon": ["Managed IT", "Cybersecurity", "Print and document", "Web and automation"],
         "primary": {"label": "Talk to an Expert", "href": "contact.html"},
         "image": "assets/photo-3.webp", "image_alt": "Two Spectrum Technologies technicians working together at a help desk", "image_w": 1616, "image_h": 1080},
        {"type": "hero", "id": "hero-press", "layout": "split", "image": "assets/photo-2.webp", "image_alt": "El Paso in black and white from the early 1900s, fading into the city skyline at night", "image_w": 1920, "image_h": 1081, "eyebrow": "Since 1903", "heading": "El Paso's local team for {{IT, security}} and print.",
         "subhead": "A lot has changed since the mimeograph, and our promise has not: the same El Paso company, helping businesses thrive since 1903.",
         "primary": {"label": "Talk to an Expert", "href": "contact.html"}},
        {"type": "partners", "id": "partners", "caption": "Trusted technology partners", "items": PARTNERS},
        {"type": "wheel", "id": "wheel", "eyebrow": "Our solutions", "heading": "Six services, {{one El Paso}} support team", "intro": "Hover a segment to see what each one covers.", "items": WHEEL_ITEMS, "panel_eyebrow": "Hover a segment", "link_label": "See the solution"},
        {"type": "proofband", "id": "proofband", "dark": True, "eyebrow": "Local since 1903", "heading": "A company this old has earned the right to be boring about reliability.",
         "items": [{"n": "1903", "text": True, "label": "Founded in El Paso", "sub": "From the mimeograph to managed IT"},
                   {"n": "3,000+", "text": True, "label": "Customers", "sub": "Across El Paso and Las Cruces"},
                   {"n": "3", "count": 3, "label": "Local offices", "sub": "Two in El Paso, one in Las Cruces"},
                   {"n": "25,000", "count": 25000, "label": "Square feet of local operations", "sub": "Where devices are staged and parts are stocked"}],
         "foot": "Figures as stated on the Spectrum website."},
        {"type": "showcase3d", "id": "range", "dark": True, "eyebrow": "What we put in your office", "heading": "The hardware and the help behind it.", "intro": "Drag, swipe or click one to open it. Illustrations are generated.",
         "items": [["Copiers and printers", "assets/gen-copier.webp", "services/copiers-printers.html", "Canon, Sharp and HP devices, installed and serviced by a local team."],
                   ["Managed IT", "assets/gen-laptop.webp", "services/managed-it.html", "Help desk, monitoring and Microsoft 365, run from a local team you can meet."],
                   ["Servers, networks and backup", "assets/gen-rack.webp", "services/managed-it.html", "The unglamorous layer that keeps everything else on: set up, watched and tested."]]},
        {"type": "journey", "id": "journey", "alt": True, "eyebrow": "How managed print runs", "heading": "Follow one office from the first scan to {{fewer calls}}",
         "intro": "Five steps, one local team. Select a step to see what happens and what you receive.", "detail_eyebrow": "What happens", "receive_label": "What you receive",
         "steps": SERVICE_MODULES["managed-print"][1]["steps"]},
        {"type": "doors", "id": "doors", "dark": True, "eyebrow": "Whoever you are", "heading": "Three doors in. Pick the one you came for.", "intro": "New buyers, current customers and public-sector teams each get a front door with the answers they ask for first.",
         "items": [{"kicker": "New to Spectrum", "title": "A no-pressure look at your technology.", "image": "assets/gen-print.webp", "alt": "Generated illustration: a technician checking printers in a bright office", "bullets": ["A free technology assessment", "IT, security and print in one conversation"], "href": "contact.html", "cta": "Talk to an Expert", "icon": "partner"},
                   {"kicker": "Already a customer", "title": "Your portal and the help desk, one click away.", "image": "assets/gen-laptop.webp", "alt": "Generated illustration: a laptop showing a monitoring dashboard", "bullets": ["Customer portal sign-in", f"El Paso {PHONE}, Las Cruces {PHONE_LC}"], "href": "support.html", "cta": "Get support", "icon": "support"},
                   {"kicker": "Public sector", "title": "Buy through a contract you already hold.", "image": "assets/gen-security.webp", "alt": "Generated illustration: a security operations corner with a shield on the wall display", "bullets": ["Texas DIR and Region 19 contracts", "New Mexico and GSA contracts"], "href": "industries/government.html", "cta": "See public sector", "icon": "lock"}]},
        SPARK,
        dict(SERVICE_MODULES["cybersecurity"][1], id="flow-sec", alt=False, heading="Assess, prioritize, protect, {{keep watch}}"),
        dict(SERVICE_MODULES["managed-it"][1], id="flow-desk", alt=False, heading="Level 1 to Level 3, so the {{right person}} has the problem"),
        {"type": "proofband", "id": "proofband-l", "dark": True, "eyebrow": "Local since 1903", "heading": "A company this old has earned the right to be boring about reliability.",
         "items": [{"n": "1903", "text": True, "label": "Founded in El Paso", "sub": "From the mimeograph to managed IT"},
                   {"n": "3,000+", "text": True, "label": "Customers", "sub": "Across El Paso and Las Cruces"},
                   {"n": "3", "count": 3, "label": "Local offices", "sub": "Two in El Paso, one in Las Cruces"},
                   {"n": "25,000", "count": 25000, "label": "Square feet of local operations", "sub": "Where devices are staged and parts are stocked"}],
         "foot": "Figures as stated on the Spectrum website."},
        {"type": "doors", "id": "doors-l", "dark": True, "eyebrow": "Whoever you are", "heading": "Get a quote, get support or {{buy on contract}}.", "intro": "New buyers, current customers and public-sector teams each get a front door with the answers they ask for first.",
         "items": [{"kicker": "New to Spectrum", "title": "A no-pressure look at your technology.", "image": "assets/gen-print.webp", "alt": "Generated illustration: a technician checking printers in a bright office", "bullets": ["A free technology assessment", "IT, security and print in one conversation"], "href": "contact.html", "cta": "Talk to an Expert", "icon": "partner"},
                   {"kicker": "Already a customer", "title": "Your portal and the help desk, one click away.", "image": "assets/gen-laptop.webp", "alt": "Generated illustration: a laptop showing a monitoring dashboard", "bullets": ["Customer portal sign-in", f"El Paso {PHONE}, Las Cruces {PHONE_LC}"], "href": "support.html", "cta": "Get support", "icon": "support"},
                   {"kicker": "Public sector", "title": "Buy through a contract you already hold.", "image": "assets/gen-security.webp", "alt": "Generated illustration: a security operations corner with a shield on the wall display", "bullets": ["Texas DIR and Region 19 contracts", "New Mexico and GSA contracts"], "href": "industries/government.html", "cta": "See public sector", "icon": "lock"}]},
        {"type": "detail", "id": "mission", "eyebrow": "Our mission", "heading": "Technology that makes customers {{more productive}}", "body": "Our daily mission is to provide technology-based products, services, ideas and energy that bring value to our customers and partner with them to make their businesses and organizations more productive, efficient and successful.", "bullets": ["Document imaging devices", "Network and IT infrastructure and software", "Website development and optimization", "Print reproduction services and related support programs"], "image": "assets/photo-8.webp", "image_alt": "A Spectrum web and automation team member at work on code"},
        _ba("ba", "Five printers, five cartridges, {{one invoice}}", "Nobody tracking any of it", "Five printers, five different cartridges and nobody tracking any of it.",
            ["Cartridges on a credit card", "A service call here, an hour of IT time there", "Your IT person fixing printers"],
            "One predictable cost per page", "SPARK managed print: we monitor, deliver toner before you run out and fix what breaks.",
            ["Toner delivered before the cartridge is empty", "Page counts reported automatically", "Our own technicians, parts stocked locally"]),
        {"type": "proof", "id": "proof", "alt": True, "eyebrow": "Customers served", "value": "3,000+", "text": "Customers across El Paso and Las Cruces, from three local offices.", "source": "Source: spectrumistechnology.com"},
        {"type": "stats", "id": "stats", "alt": True, "items": [["1903", "Founded in El Paso"], ["3,000+", "Customers"], ["3", "Local offices"], ["25,000 sq ft", "Operations center"]]},
        {"type": "detail", "id": "feat-print", "eyebrow": "Print and document", "heading": "Toner arrives {{before it runs out}}", "body": "Canon, Sharp and HP devices, monitored and serviced by our own technicians with parts stocked in El Paso.",
         "bullets": ["Toner delivered before the cartridge is empty", "Page counts reported automatically", "One predictable cost per page"], "image": "assets/photo-6.webp", "image_alt": "A Canon multifunction copier in a bright office", "image_w": 1280, "image_h": 714,
         "cta": {"label": "See managed print", "href": "services/managed-print.html"}},
        {"type": "detail", "id": "feat-sec", "flip": True, "eyebrow": "Cybersecurity", "heading": "A local team {{watches}} for threats, even after five", "body": "Assess, prioritize, protect and keep watch: a local team monitors your systems and trains your people.",
         "bullets": ["A risk assessment that ranks what to fix first", "Monitoring that does not stop at five o'clock", "Staff training so one reused password does not open your email"], "image": "assets/photo-4.webp", "image_alt": "A Spectrum technician watching a security monitoring dashboard", "image_w": 1280, "image_h": 721,
         "cta": {"label": "See cybersecurity", "href": "services/cybersecurity.html"}},
        {"type": "seal", "id": "seal", "eyebrow": f"What every {SHORT} customer gets", "heading": "Not a slogan. {{A list}} you can check.", "intro": "Each line is on the Spectrum website.", "items": SEAL_ITEMS, "source": "Source: spectrumistechnology.com"},
        {"type": "checklist", "id": "is-this-you", "alt": True, "eyebrow": "Is this you?", "heading": "Six signs your technology is {{costing you more}} than it should", "intro": "Count how many sound like your office.",
         "items": ["Cartridges go on a credit card and nobody sees the whole print bill", "Your IT person is fixing printers", "Nobody has tested a restore of your backups", "You cannot answer the cyber insurance questionnaire with confidence", "A reused password would open your email", "New computers pile up in the hallway before anyone can set them up"],
         "messages": ["One is normal.", "Two is worth a conversation.", "Three or more, and it is time to talk."], "cta_label": "Talk to an Expert", "cta_href": "contact.html"},
        {"type": "tabs", "id": "markets", "eyebrow": "Industries", "heading": "We know how your {{kind of office}} works",
         "items": [{"label": i[1], "title": i[1], "body": i[4][0][2], "bullets": [b[1] for b in i[4][1:4]], "image": INDUSTRY_IMG[i[0]], "image_alt": i[1], "href": f"industries/{i[0]}.html", "link_label": f"{i[1]} solutions"} for i in INDUSTRIES[:5]]},
        {"type": "services", "id": "services", "heading": "Six solutions, one team", "intro": "Managed IT, cybersecurity, print and web.", "items": services_list},
        {"type": "timeline", "id": "story", "eyebrow": "Our story", "heading": "A legacy of {{innovation}} in El Paso", "intro": "Milestones from the Spectrum story.", "items": TIMELINE},
        {"type": "resources", "id": "industries", "alt": True, "heading": "Industries we serve", "intro": "Technology shaped around the way each industry operates.",
         "items": [[i[1], i[1], brief(i[3], 100), f"{i[1]} solutions", f"industries/{i[0]}.html"] for i in INDUSTRIES[:6]]},
        {"type": "leadership", "id": "leaders", "heading": "The people behind {{the promise}}", "intro": "The leadership team at Spectrum.", "people": LEADERS},
        {"type": "map", "id": "map", "heading": "Three offices, {{one local team}}", "intro": "Two in El Paso and one in Las Cruces. Pin positions are approximate.", "region": REGION, "zoom": True, "ring": 18,
         "items": [{"name": f"{l[1]}, {l[2].split(' ', 1)[1]}", "lon": l[7], "lat": l[8], "href": f"locations/{l[0]}.html", "sub": f"{l[2]}, {l[3]}", "hq": i == 0, "link": "Office page", "label_dy": [22, -12, 4][i], "ring": False} for i, l in enumerate(LOCATIONS)]},
        {"type": "testimonials", "id": "voices", "alt": True, "layout": "feature", "eyebrow": "What our customers say", "heading": "In customers' own words", "items": [t[:3] for t in HOME_VOICES]},
        {"type": "faq", "id": "faq", "alt": True, "heading": "Questions we get on the first call", "items": [
            ["What does the free technology assessment cover?", "A no-pressure review of your IT, security and print environment, so you know where you stand before you decide anything."],
            ["Who handles service in Las Cruces?", "The Las Cruces office on Commerce Dr. has its own local team, and the help desk answers from El Paso or Las Cruces."],
            ["Can we buy through a public contract?", "Yes. Spectrum sells through Texas DIR, Region 19, New Mexico and GSA contracts."],
            ["Is there a quick way to check our exposure?", "The free outside-in security check on spectrumistechnology.com takes under a minute and needs no sign-up."]]},
        {"type": "contact", "id": "contact", "dark": True, "heading": "Talk to your {{local team}} next business day", "body": "Tell us about your office and an account executive will call you first thing next business day.", "options": FORM_OPTIONS, "submit": "Talk to an Expert", "note": "A person calls back, not an autoresponder."},
    ]})
    pages.append({"file": "services.html", "title": f"Solutions: Managed IT, Security, Print and Web | {CLIENT}", "description": "Managed IT, cybersecurity, copiers and managed print, imaging and asset tagging, and web and automation. One local team in El Paso and Las Cruces.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Solutions", "heading": "One partner for the technology your {{office runs on}}.", "subhead": "Managed IT, cybersecurity, print and web, delivered by one local team.", "primary": {"label": "Talk to an Expert", "href": "contact.html"}},
        {"type": "wheel", "id": "wheel", "eyebrow": "Our solutions", "heading": "Hover a segment", "intro": "Each solution has its own page.", "items": WHEEL_ITEMS, "panel_eyebrow": "Hover a segment", "link_label": "See the solution"},
        {"type": "resources", "alt": True, "heading": "The six solutions", "intro": "What changes, what is included, and the questions people ask.", "items": [[s[1], s[1], brief(s[3], 110), f"See {s[1]}", f"services/{s[0]}.html"] for s in SERVICES]},
        {"type": "faq", "heading": "Questions about our solutions", "items": [["Can we start with one solution?", "Yes. Spectrum is one partner for IT, security, print and web, and you can begin with the line that matters most."], ["Is there a free place to start?", "Yes. The free technology assessment is a no-pressure review of your IT, security and print environment."]]},
        LEADFORM]})
    for s in SERVICES:
        pages.append(service_page(*s))
    pages.append({"file": "industries.html", "title": f"Industries We Serve in El Paso | {CLIENT}", "description": "Healthcare, legal, finance, education, government, manufacturing, construction and more. Technology shaped around how each industry operates, from a local team.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Industries", "heading": "We know how your {{kind of office}} works.", "subhead": "Technology shaped around the way each industry operates, with a regional briefing on what is changing in Texas and New Mexico.", "primary": {"label": "Talk to an Expert", "href": "contact.html"}},
        {"type": "tabs", "id": "markets", "eyebrow": "Eleven industries", "heading": "Pick yours",
         "items": [{"label": i[1], "title": i[1], "body": i[3], "bullets": [b[1] for b in i[4][:3]], "image": INDUSTRY_IMG[i[0]], "image_alt": i[1], "href": f"industries/{i[0]}.html", "link_label": f"{i[1]} solutions"} for i in INDUSTRIES]},
        {"type": "cards", "alt": True, "eyebrow": "Public sector", "heading": "Purchasing contracts", "items": [["Texas DIR", "Buy through Texas DIR."], ["Region 19", "Allied States Cooperative, ESC Region 19."], ["New Mexico", "New Mexico contracts."], ["GSA", "Federal purchasing through GSA."]]},
        LEADFORM]})
    for i in INDUSTRIES:
        pages.append(industry_page(i))
    pages.append({"file": "about.html", "title": f"About {CLIENT}: Helping Businesses Thrive Since 1903", "description": "A business technology solutions provider in El Paso and Las Cruces, founded in 1903. Our mission, values, story and leadership.",
        "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "About Spectrum", "heading": "We are family at Spectrum. {{We serve humbly.}}", "subhead": "We serve humbly, look out for one another, and treat every customer the way we would treat our own.",
         "primary": {"label": "Talk to an Expert", "href": "contact.html"}, "image": "assets/photo-10.webp", "image_alt": "A Spectrum team member laughing as he holds up a shirt", "image_w": 600, "image_h": 660},
        {"type": "stats", "alt": True, "items": [["3,000+", "Customers served"], ["3", "Local offices"], ["25,000 sq ft", "Operations center"], ["1903", "Founded in El Paso"]]},
        {"type": "detail", "eyebrow": "Mission", "heading": "Technology that makes customers more productive", "body": "We are a business technology solutions provider specializing in document imaging devices, network and IT infrastructure and software, website development and optimization, print reproduction services and related management and support programs. Our daily mission is to provide technology-based products, services, ideas and energy that bring value to our customers and partner with them to make their businesses and organizations more productive, efficient and successful.",
         "bullets": ["Customer values: high-quality, competitively priced solutions supported by a caring and courteous team", "Employee values: the opportunity to maximize their potential", "Country and community values: giving back to our community as we are led and able to do"], "image": "assets/photo-11.webp"},
        {"type": "timeline", "id": "story", "eyebrow": "Our story", "heading": "A legacy of innovation in El Paso", "items": TIMELINE},
        {"type": "leadership", "id": "team", "heading": "The people behind the promise", "intro": "The leadership team at Spectrum.", "people": LEADERS, "orgs_intro": "Technology partners", "orgs": PARTNERS[:8]},
        {"type": "faq", "heading": "About Spectrum", "items": [["How long has Spectrum been in El Paso?", "Since 1903."], ["Who leads the company?", "Kyle Elliott is President and CEO, named in 2013."], ["Where are the offices?", "Two in El Paso and one in Las Cruces."]]},
        LEADFORM]})
    pages.append({"file": "locations.html", "title": f"Locations in El Paso and Las Cruces | {CLIENT}", "description": "Two Spectrum offices in El Paso and one in Las Cruces, New Mexico. Addresses, phone numbers and hours.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Locations", "heading": "Three offices, {{one local team}}.", "subhead": f"Two in El Paso, one in Las Cruces. {HOURS}.", "primary": {"label": "Talk to an Expert", "href": "contact.html"}},
        {"type": "map", "heading": "Where we are", "intro": "Pin positions are approximate.", "region": REGION, "zoom": True, "ring": 18,
         "items": [{"name": f"{l[1]}, {l[2].split(' ', 1)[1]}", "lon": l[7], "lat": l[8], "href": f"locations/{l[0]}.html", "sub": f"{l[2]}, {l[3]}", "hq": i == 0, "link": "Office page", "label_dy": [22, -12, 4][i], "ring": False} for i, l in enumerate(LOCATIONS)]},
        {"type": "locations", "alt": True, "detailed": True, "heading": "Addresses and phone", "intro": HOURS + ".", "items": [[l[1], l[2], l[3], l[4], l[5]] for l in LOCATIONS]},
        {"type": "cards", "eyebrow": "Reaching us", "heading": "Which office, which number", "items": [["El Paso", f"Two offices, on Pellicano Dr. and Doniphan Dr. Call {PHONE}."], ["Las Cruces", f"One office, on Commerce Dr. Call {PHONE_LC}."], ["Hours", HOURS + "."], ["Existing customers", "Use the Customer Portal, or call the office nearest you."]]},
        {"type": "faq", "heading": "Before you visit", "items": [["What are the hours?", HOURS + "."], ["Which number do I call?", f"El Paso is {PHONE}. Las Cruces is {PHONE_LC}."]]}]})
    seen = set()
    for l in LOCATIONS:
        if l[0] not in seen:
            seen.add(l[0])
            pages.append(location_page(l))
    pages.append({"file": "contact.html", "title": f"Contact Spectrum Technologies in El Paso and Las Cruces", "description": "Talk to a local team. Tell us what you need and an account executive will call you. El Paso (915) 781-2000, Las Cruces (575) 522-6776.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Contact", "heading": "Talk to a {{local team}}.", "subhead": "Tell us what you need and an account executive will call you."},
        {"type": "contact", "id": "form", "heading": "Let's get you a quote", "body": "An account executive will call you first thing next business day.", "options": FORM_OPTIONS, "submit": "Have Sales Call Me", "note": "A person calls back, not an autoresponder."},
        {"type": "locations", "alt": True, "heading": "Or call an office", "intro": HOURS + ".", "items": [[l[1], l[2], l[3], l[4], l[5]] for l in LOCATIONS]},
        {"type": "faq", "heading": "Before you write", "items": [["When will someone call?", "An account executive will call you first thing next business day."], ["I am already a customer.", "Use the Customer Portal or the IT Support Portal, or call your office."]]}]})
    pages.append({"file": "support.html", "title": f"Customer Support: Portals and Help Desk | {CLIENT}", "description": "Existing Spectrum customers: the Customer Portal, the IT Support Portal and the help desk numbers for El Paso and Las Cruces.",
        "sections": [
        {"type": "hero", "layout": "centered", "eyebrow": "Support", "heading": "Existing customers, {{the fast lane}}.", "subhead": f"Portals and phone numbers. {HOURS}.", "primary": {"label": "Open the Customer Portal", "href": PORTAL}, "secondary": {"label": f"Call {PHONE}", "href": PHONE_HREF}},
        {"type": "cards", "alt": True, "eyebrow": "Help desk", "heading": "Level 1 to Level 3", "items": [["Level 1: everyday fixes", "Passwords, email, printers and software questions, answered by a person who knows your office."], ["Level 2: advanced support", "Stubborn problems with servers, networks and Microsoft 365."], ["Level 3: senior systems engineers", "The people who design, rebuild and stand behind the hard projects."]]},
        {"type": "locations", "heading": "Call your office", "intro": HOURS + ".", "items": [[l[1], l[2], l[3], l[4], l[5]] for l in LOCATIONS]},
        {"type": "faq", "heading": "Support questions", "items": [["Where do I sign in?", "The Customer Portal and the IT Support Portal are linked from the top of every page."], ["Who answers the phone?", "A local help desk, in El Paso or Las Cruces."]]}]})
    pitch = {
        "qbs_contact": {"name": "Shawn", "email": "shawn@thequantumleap.business", "phone": ""},
        "prepared_for": CLIENT,
        "heard_intro": "Everything here comes from your site, the form our team filled in and the search measurement run on 14 September 2026. Tell us where it is wrong; your words outrank ours.",
        "heard": ["No single sentence was supplied as the promise, so the first screen uses your own line from the solutions menu: one partner for the technology your office runs on.",
                  "No colour, ground, likes or dislikes were given. The brand shown is measured from your live site: its blue, its navy header, Montserrat and 12px corners.",
                  "Internal cold-start test of the new pipeline. Not prepared for the client; their real site is the reference for brand and photography."],
        "found": ["The live site now carries a new title and headline (A Lot Has Changed.) and a 1903 story, three offices and 3,000+ customers; the search baseline below was measured on 14 September 2026, before that rebuild.",
                  "On 14 September 2026 the site held no top-10 result for managed IT services in El Paso (590 searches a month, difficulty 5) and appeared in 2 of 9 local searches; cmmc certification el paso held position 1.",
                  "Asked six El Paso buyer questions, Claude with web search answered two and named Spectrum in neither; four failed on timeout or error.",
                  "Every service line, eleven industries and three offices are already described in your own words, so this build gives each its own page with a title that names the place.",
                  "The live pages carry no FAQ markup or review markup in the sitemap crawl; the build adds both."],
        "pick_reasons": [], "pick_change": "",
        "alternatives": [["Quantum Showcase", "Dark, layered and image-led. Your night skyline photograph stays the hero, with the SPARK process, a before and after, and the three-office map."],
                         ["Quantum Clean", "White ground and hairline cards, the proof doing the talking: stats, the checklist and an industry explorer."],
                         ["Quantum Press", "Editorial and serif, built around the 1903 story, the leadership and the industries you serve."]],
        "choice_intro": "All three are the whole site with the same words and the same proof. The difference is temperament. Open each one and tell us which feels like you.",
        "plan": [["Days 1 to 10", "Choose a direction and confirm the items under To confirm. Fix the home page title and headline, write usable meta descriptions."],
                 ["Days 10 to 45", "Build the El Paso service pages from the search plan, each with FAQ and service markup."],
                 ["Days 45 to 60", "Add review markup from named reviews, retire duplicate pages and claim the directory profiles the answer engines read."],
                 ["Days 60 to 90", "Publish the first posts against measured question demand and connect the forms to HubSpot with a source field."],
                 ["Day 90", "Re-run the nine live searches and the six answer-engine questions and compare with the baseline."],
                 ["Launch", "QA on the same gate this preview passed, then redirects tested one by one."]],
        "search": {"heading": "Where you stand in search today, and what changes", "intro": "Measured before we touched anything.", "as_of": "14 September 2026", "today_stats": [], "today": [], "after": [], "keep": [], "note": ""},
        "confirm": [
            "The promise. None was supplied; the hero uses a line from your solutions menu. Tell us the one sentence a visitor must believe.",
            "Colour and type are measured, not supplied: accent #005dac, navy #061a47, Montserrat. Your site also uses Instrument Serif and Figtree in places; Instrument Serif is not shipped in these previews. Confirm what the new site should carry.",
            "Corner shape: your buttons are pills (999px) and cards use a 12px radius, read from your stylesheet. Client Command's branding measure was empty.",
            "Photography: the hero is your own skyline artwork. Team, copier, security and web photographs are yours from the live site; two service pages use generated stand-in images labelled generated. Confirm permission to reuse every photograph and logo.",
            "Logo and partner marks were fetched from your site (white logo, partner SVGs). Confirm permission to show Canon, Dell, Microsoft, HP, Sharp, Lexmark, Cisco Meraki, SMART, Scale Computing and SentinelOne.",
            "Testimonials are six Google reviews published on your home page. Confirm each reviewer is happy to be quoted. Each quote appears on one page only.",
            "Map pins are approximate (no coordinates on your site), and the map outline is a schematic clip of far west Texas and southern New Mexico. Postal codes are not on your pages and are left out of the schema.",
            "Timeline: the story lists nine dates with a title only, except 1911. The bodies are plain restatements of the titles. Supply real text and photographs.",
            "Leadership: only the six executives with full names are shown. The later list gives first names only (Pat, Felix, Michelle and others); say who may be named in full. The bios behind Read bio were not read.",
            "Our Heavenly Values, one of four values on your About page, is not on this preview. Decide how the new site should handle it.",
            "Social profiles: none were found in the footer, so sameAs is empty. Send the profiles to list.",
            "Customer Portal link is the one on your home page. The IT Support Portal address was not read; the support page points to the help desk numbers.",
            "Learning Center: 24 articles exist on your live site. This preview does not rebuild them and has no blog index. Decide whether they carry over as they are.",
            "Regulatory notes on the industry pages (Texas SB 2610, SB 1188, TRAIGA, CMMC dates, FinCEN) are copied from your pages dated November 2026. Counsel should confirm each before launch.",
            "Claims taken from your own pages: around-the-clock monitoring, toner shipped before it runs out, parts stocked locally. They are listed in the claims register with sources.",
            "The search baseline predates your rebuilt live site (new title and headline). Re-measure before using it with the client.",
            "Open design defects that need a template change, not a content change: the preview notice bar sits off-centre on all three directions and the Replay and Pause bar in the Showcase journey is off the axis of its neighbours (qa_alignment); the Press timeline year labels render at 12px on a phone (type-floor warn).",
            "Open items from the launch list: the lead product line, forms to reuse and who receives each, privacy, terms and cookie text for counsel, DNS and registrar access, the HubSpot tier and page cap.",
        ],
        "review": {"showcase": 15, "clean": 15, "press": 15},
        "footer": "Prepared for Spectrum Technologies as an internal test. Nothing here is live or indexed. Every fact comes from spectrumistechnology.com or the brief; what we could not source is listed under To confirm.",
    }
    return {"client": CLIENT, "short": SHORT, "slug": "spectrum-coldstart-test", "domain_hint": "spectrumistechnology.com", "brand": brand, "schema": schema, "nav": nav, "pages": pages, "pitch": pitch,
            "claims_ok": CLAIMS_OK}


CLAIMS_OK = [
    {"text": "We serve humbly, look out for one another, and treat every customer the way we would treat our own.", "source": SITE + "/about"},
    {"text": "Workstations and servers report in around the clock, so trouble shows up before you feel it.", "source": SITE + "/solutions/managed-it"},
    {"text": "Toner shipped before the cartridge is empty", "source": SITE + "/solutions/managed-print-services"},
    {"text": "Toner delivered before the cartridge is empty", "source": SITE + "/solutions/managed-print-services"},
    {"text": "We see a cartridge running low and ship the next one before it is empty.", "source": SITE + "/solutions/managed-print-services"},
    {"text": "Parts and toner already in stock", "source": SITE + "/solutions/copiers-printers"},
    {"text": "Parts and toner already in stock.", "source": SITE + "/solutions/copiers-printers"},
    {"text": "Toner and parts stocked locally", "source": SITE + "/solutions/managed-print-services"},
    {"text": "Backups you can actually restore", "source": SITE + "/industries/healthcare"},
    {"text": "Every classroom runs on technology now.", "source": SITE + "/industries/education"},
    {"text": "Every room in your practice runs on technology.", "source": SITE + "/industries/healthcare"},
    {"text": "Every job site runs on good information.", "source": SITE + "/industries/construction"},
    {"text": "Every drawing depends on the systems behind it.", "source": SITE + "/industries/engineering"},
    {"text": "Every closing depends on technology that works.", "source": SITE + "/industries/real-estate"},
    {"text": "Printing you never have to think about.", "source": SITE + "/solutions/managed-print-services"},
    {"text": "Every device configured the same way", "source": SITE + "/solutions/imaging-asset-tagging"},
]

if __name__ == "__main__":
    data = build()
    with open(OUT, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"wrote {OUT}: {len(data['pages'])} pages")
