#!/usr/bin/env python3
"""Authoring script for brands/astor-group.content.json (three directions from the Client Command brief).

Run:  python3 brands/astor-group.content.py

Every fact is sourced from astor-group.com (fetched 2 December 2026), the Client Command brief (brands/astor-group.brief.json)
or brief.seo (measured 1 December 2026). Anything not sourced is listed in pitch["confirm"]. No em dashes, no exclamation marks.
"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "astor-group.content.json")

CLIENT = "Astor Group"
SHORT = "Astor"
PHONE, PHONE_HREF = "800-342-9579", "tel:8003429579"
EMAIL = "info@astor-group.com"
SHOP = "https://shopforexhibits.com"
PORTAL = "https://www.astor-group.com/client-login/"   # existing Client Login page; the brief says it goes to Exhibit Force (URL to confirm)
BOOK = {"label": "Book a consultation", "href": "contact.html"}
SECOND = {"label": "See the portfolio", "href": "portfolio.html"}
LINKEDIN = "https://www.linkedin.com/company/shopforexhibits-com-inc/"
INSTAGRAM = "https://www.instagram.com/astorgroup/"
TWITTER = "https://twitter.com/trade_show_help"


def desc(text, n=157):
    if len(text) <= n:
        return text
    cut = text[:n]
    return cut[:cut.rfind(" ")].rstrip(",;:") + "."


def brief(text, n=150):
    if len(text) <= n:
        return text
    cut = text[:n]
    i = max(cut.rfind(". "), cut.rfind("? "))
    return cut[:i + 1] if i > 60 else cut[:cut.rfind(" ")].rstrip(",;:") + "."


def _flow(fid, eyebrow, heading, intro, steps, receive_label="What you receive"):
    return {"type": "flow", "id": fid, "alt": True, "eyebrow": eyebrow, "heading": heading, "intro": intro, "receive_label": receive_label,
            "steps": [{"label": a, "when": b, "summary": c, "title": d, "body": e, "receive": f} for a, b, c, d, e, f in steps]}


LEADFORM = {"type": "leadform", "alt": True, "id": "start", "heading": "Book a consultation",
            "body": "Tell us the show, the booth size and the date. An Astor advisor replies, and you can pick a time on the calendar.",
            "submit": "Book a consultation", "note": "A person replies, not an autoresponder.",
            "fields": [["Name", "text", "name"], ["Work email", "email", "email"], ["Company", "text", "organization"], ["Show and booth size", "text", "off"]]}

# ------------------------------------------------------------------ sourced facts
PARTNERS = ["HCA Healthcare", "HealthTrust", "Parallon", "OMNIA Partners", "Conifer Health Solutions", "Nextiva", "LJM Group", "Sidra Medical & Research Center", "Payer Compass"]

TESTIMONIALS = [  # client reviews page, excerpted; names are not published, only the company where the page names it
    ["The Astor Group team set high expectations for service and deliver, which is why they continue to be my sole vendor for all things exhibit-related.", "Payer Compass", "Client review"],
    ["I view Astor Group as an integral part of the Conifer Health team.", "Conifer Health Solutions", "Client review"],
    ["Our company has been fortunate enough to use the services of Lowell Nickens and the Astor Group for the last eight years.", "Astor Group client", "Client review"],
    ["AstorGroup has been a fantastic partner for years. Their attention to detail and ability to think outside of the box are amazing.", "Astor Group client", "Client review"],
]

TEAM = [
    ["Lowell Nickens, Founder", "Has owned businesses as a decorator, registration contractor, exhibit manufacturer, online exhibit retailer and program management provider."],
    ["Annie Marks, President and Managing Partner", "Leads the firm, with expertise in marketing, experience design and technology."],
    ["Rachel Borthwick, Project Manager", "Background in training and education; brings an audience-centered approach to trade shows."],
    ["Joe Blubaum, Exhibit Manager", "Oversees client inventory and the flow of materials to and from trade shows."],
    ["Ali Giaudrone, Strategic Experience and Brand Advisor", "Foundation in architecture; focuses on marketing, culture and experience design."],
    ["Haley Grey, Event Coordinator", "Keeps timelines moving across the programs she supports."],
]

# slug, name, sizes, image, alt, challenge, solution, features, one-line (index card)
PORTFOLIO = [
    ["omnia", "OMNIA Partners", "20x20 island", "assets/omnia-20x20-render.jpg", "Render of the OMNIA Partners 20x20 island with a black ring and backlit signage",
     "OMNIA Partners wanted backlit displays to match a black-and-white brand, flexible enough for demonstrations, live entertainment, food and beverage, or lounge seating, with a front reception that could take a crowd and a range of giveaways.",
     "An expandable 20x20 island with glowing white signage, lit faces and an overhead ring against glossy black panels. The display wall switches between backlit fabric, a 98 inch monitor or a full LED video wall.",
     ["Underlit countertop and base", "Backlit signage and floating shelves for giveaways", "Display wall that changes between fabric, monitor and LED video wall"],
     "Backlit 20x20 island with an expandable display wall. EXHIBITORLIVE People's Choice Award, 2023."],
    ["healthtrust", "HealthTrust", "Open-concept island, shared with Parallon", "assets/healthtrust-island.jpg", "The HealthTrust island exhibit with curved entranceways and video walls",
     "HealthTrust wanted an open-concept design that adapts to different booth sizes, can be used by sister company Parallon, and acts as a central hub at its conference, HealthTrust University.",
     "A central structure with custom curved entranceways, two video walls, glowing slats synchronized with the booth lighting and a custom fiber optic chandelier. Outfacing monitors, charging stations and seating work in spaces of varying sizes.",
     ["Custom curved entranceways", "Two video walls", "Fiber optic chandelier", "Custom white floor that reflects the lighting"],
     "One island for two brands, configured from 20x30 to 20x50. EXHIBITORLIVE People's Choice Award, 2018."],
    ["parallon", "Parallon", "20x20 island; 10x20 and 10x10 inline", "assets/parallon-20x50-hero.jpg", "The Parallon exhibit, shown as a 20x50 island",
     "Parallon wanted an open-concept design that adapts to various booth sizes and works for sister company HealthTrust, with technology for quick rebranding between the two, several conversation areas and overhead signage visible across the hall.",
     "An exhibit with color-changing lighting, adaptable technology and overhead components built into the structure. Slatted side walls, outfacing monitor stands, backlit counters and charging stations support seated conversation areas.",
     ["Color-changing lighting", "Outfacing monitors for daily messaging", "Backlit counters", "Charging stations in the conversation areas"],
     "Open island that rebrands between Parallon and HealthTrust. EXHIBITORLIVE People's Choice Award, 2018, with HealthTrust."],
    ["hca-healthcare", "HCA Healthcare", "20x20 island, 20x10 and 10x10 inline", "assets/hca-20x20.png", "The HCA Healthcare 20x20 island exhibit",
     "After a brand update, HCA needed consistent branding across all exhibit properties, a 20x20 island for recruiters, a 10x10 for national recruitment events and a portable option, with graphics other HCA divisions could reuse.",
     "A 20x20 island with lounges and rest areas, iPad stations for reviewing openings and two 82 inch monitors telling the company story. The 10x10 carries a large monitor, two iPad stations and a storage closet.",
     ["Two 82 inch monitors", "Self-serve iPad workstations", "Lounge and rest area for recruiters and candidates", "Graphics that other divisions can swap"],
     "A 20x20 island, a 10x10 and a portable solution for HCA recruiting."],
    ["conifer-health-solutions", "Conifer Health Solutions", "20x20 island, 20x10 and 10x10 inline", "assets/conifer-20x20.jpg", "The Conifer Health Solutions 20x20 island exhibit",
     "Conifer wanted an integrated exhibit program, with one theme from table top displays to the 20x20 island and room for many engagement solutions.",
     "A modern style carried across every display, using the client's red Pantone color on a glossy laminate. The spaces change easily as engagement solutions change.",
     ["Glossy laminate in the client's Pantone red", "One look from table top to island", "Spaces that change with the engagement"],
     "One look across table top, inline and 20x20 island."],
    ["nextiva", "Nextiva", "20x20 island", "assets/nextiva-20x20.jpg", "The Nextiva 20x20 interactive dog park exhibit",
     "Nextiva wanted to feature its new AI services with an interactive video, using existing components, with a demonstration area and a conversation area.",
     "A 20x20 interactive dog park built around a 20x8 LED video wall with a storage closet, outdoor furniture, a cocktail bar and high top tables with charging stations, flexible enough to customize for multiple events.",
     ["20x8 LED video wall", "Demo area with charging stations", "Layout that can be customized for each event"],
     "A 20x20 interactive dog park around a 20x8 LED video wall."],
    ["ljm-group", "LJM Group", "10x20 inline", "assets/ljm-10x20.jpg", "The LJM Group 10x20 exhibit with concrete-style flooring",
     "LJM Group wanted an exhibit that dominates the show floor and still feels modest at smaller events, with a large backlit graphic, a digital media monitor and a reception counter.",
     "A 10x20 display with custom counters and concrete-style flooring that nods to the client's industry, with textures, greenery and clear messaging.",
     ["Large backlit graphic", "Digital media monitor", "Custom counters and concrete-style flooring"],
     "A 10x20 that works at the biggest and the smallest shows on the calendar."],
    ["sidra", "Sidra Medical & Research Center", "20x20 island, 20x10 inline, 10x10 island", "assets/sidra-display.jpg", "A Sidra Medical and Research Center display",
     "Sidra wanted opulence in design, to recruit top medical talent and leave a strong first impression.",
     "A line of displays in three sizes in a modern Modulis design inspired by Middle Eastern culture, with fresh flowers, sculpted flooring and ample storage. Astor managed all of the client's U.S. trade show requirements.",
     ["Three sizes in one design language", "Fresh flowers and sculpted flooring", "Changeable graphics and storage"],
     "A three-size display program managed for all U.S. shows."],
]

SERVICES = [  # slug, nav label, short, one-line, image, eyebrow, heading, subhead, benefits, included, faq
    ["design", "Design", "design", "Custom exhibits, from the first sketch to the packed crate.", "assets/hca-20x20-render.jpg", "Design",
     "Exhibits that <em>win the show floor</em>, built for your brand.",
     "Astor designs custom displays and booths for one identity. Design starts with the space and the program, then sketches, then components, materials and technology.",
     [["Ideate", "The space constraints and a program come first, built on your branding and what the booth has to do."],
      ["Develop", "Rough sketches define the layout, then the design is refined with components, materials and technology."],
      ["Build", "Pieces come together, get a final review, and are packed into crates for storage between events."],
      ["Any size", "High-level design and technology-driven exhibits for trade shows of any budget or booth size."]],
     ["Branding and layout", "Interactive components such as touch screens and product demos", "Informational materials", "Technology such as digital signage and data capture", "Comfort and accessibility", "Engagement strategy and measurement"],
     [["Do you design for small booths?", "Yes. Astor designs for shows of any budget or booth size, and the portfolio includes 10x10 and 10x20 builds next to 20x20 islands."],
      ["Can one exhibit serve more than one brand?", "Yes. The HealthTrust and Parallon island rebrands between two companies and configures from 20x30 to 20x50."],
      ["Do you build for existing graphics?", "Astor works with a client's existing displays as well as new builds. Ask in the consultation what can be reused."]]],
    ["marketing", "Marketing", "marketing", "Sales enablement and brand marketing that carry from the booth to the follow-up.", "assets/omnia-20x20-detail.jpg", "Marketing",
     "A booth that <em>starts conversations</em> and captures the leads.",
     "Astor works with marketing technology, lead capture and sales enablement so the show floor presence matches the brand your buyers already know.",
     [["Branding", "Graphics, signage and displays shaped around your mission and audience."],
      ["Lead capture", "Engagement tools that collect leads and personalize the follow-up."],
      ["Sales enablement", "Tools that help your team demonstrate value and close more deals."],
      ["Brand engagement", "Giveaways, spatial elements and social media that carry the brand beyond the booth."]],
     ["Branding and name awareness", "Lead capture and engagement tools", "Sales and marketing automation", "Giveaways integrated with the display", "Social media"],
     [["What does Astor mean by sales enablement?", "Tools, people and automation that strengthen customer loyalty and close deals, mixing in-person and digital experiences."],
      ["Can Astor work behind the scenes?", "Yes. Astor partners can work behind the scenes or step into the front of the program, depending on what your team needs."]]],
    ["management", "Management", "management", "Event program management that takes the show planning off your desk.", "assets/parallon-floor.jpg", "Management",
     "Your show program, <em>run as one plan</em>.",
     "Astor acts as an extension of your event team: it reads the show rules, orders show services, manages logistics and sends a financial summary after each show.",
     [["Master plan", "A strategic plan for each year's shows and conferences, from small gatherings to national events."],
      ["Exhibitor partner", "Every item and service reviewed before you arrive, with Astor on site or supporting remotely."],
      ["Online portal", "A view of your trade show inventory and schedule, and a way to submit a show order in a few clicks."],
      ["After the show", "A financial summary for your accounting department at the end of each show."]],
     ["Show rules and service ordering", "Rental furniture at Astor's discounted pricing", "Direct access to industry vendors", "On-call support at each event", "Financial summary after each show"],
     [["Is there a way to see what exhibit property we own?", "Yes. Clients use an online portal that shows trade show inventory and schedule and lets them submit a show order."],
      ["Does Astor manage the show itself?", "Astor orders services and supplies, manages setup and dismantle activity, and tracks and solves problems as they arise."]]],
    ["logistics", "Logistics", "logistics", "Shipping, advance warehousing, install and dismantle, and storage.", "assets/parallon-20x50-hero.jpg", "Logistics",
     "Shipping, storage and install, <em>handled before you land</em>.",
     "Astor tracks and stores client exhibit property with inventory management software, orders services and rentals well before the event, and manages setup and dismantle.",
     [["Storage and inventory", "Exhibit properties and assets tracked and stored between events."],
      ["Ordering and tracking", "Services, supplies and rental items ordered ahead of the show and tracked."],
      ["Shipping", "Packed to protect the exhibit, with crates cut to fit each piece."],
      ["Install and dismantle", "Setup and dismantling managed on site, with problems solved as they come up."]],
     ["Storage and inventory management", "Ordering and tracking", "Rentals", "Shipping", "Cleaning and labor", "Setup and dismantle supervision"],
     [["Does Astor store exhibits between shows?", "Yes. Production ends with the pieces packed into crates and moved to a storage facility between events."],
      ["What does packaging have to do with cost?", "Astor builds and packages exhibits to reduce material handling costs, as in the shared HealthTrust and Parallon island."]]],
    ["rental", "Rental and purchase", "rental", "Custom and off-the-shelf exhibits, rented or bought.", "assets/omnia-20x20-floor.jpg", "Rental",
     "Rent it or own it. <em>Astor builds both</em>.",
     "Astor's shop carries custom and off-the-shelf exhibits and accessories for purchase or rental, and Astor clients get discounted pricing on high-end rental furniture.",
     [["Off-the-shelf", "Ready-made displays and accessories from the shop."],
      ["Custom", "A fully custom design when the program needs one."],
      ["Rental furniture", "Discounted pricing on high-end rental furniture and services for clients."],
      ["Clear pricing", "Astor explains how its pricing is calculated and says so when a better option exists elsewhere."]],
     ["Purchase or rental", "Custom and off-the-shelf exhibits", "Accessories", "Rental furniture"],
     [["Where do I browse rental and purchase options?", "Astor's shop at shopforexhibits.com lists custom and off-the-shelf exhibits and accessories for purchase or rental."],
      ["Should we rent or buy?", "It depends on how often you show and how much of the exhibit you reuse. The rental vs purchase page sets out the questions to ask."]]],
]


def service_page(slug, navlabel, short, one, image, eyebrow, heading, subhead, benefits, included, faq):
    secs = [
        {"type": "hero", "layout": "split", "eyebrow": eyebrow, "heading": heading, "subhead": subhead, "primary": BOOK,
         "secondary": {"label": "All services", "href": "services.html"}, "image": image, "image_alt": f"Astor Group {navlabel.lower()} work", "image_w": 1200, "image_h": 800},
        {"type": "cards", "alt": True, "eyebrow": "What it covers", "heading": f"What {SHORT} {short} covers", "items": benefits},
        {"type": "detail", "eyebrow": "What is included", "heading": "What you get", "body": one, "bullets": included, "image": image, "image_alt": navlabel, "flip": True},
        extra(f"How does Astor run {navlabel.lower()} for an exhibit program?", f"{subhead.replace('<em>', '').replace('</em>', '')} Every client and display has a distinct purpose, so Astor starts with a conversation about your goals and the shows on your calendar, then builds a proposal and an action plan around them.", None, True),
        {"type": "testimonials", "heading": "What clients say", "items": TESTIMONIALS[:2]},
        {"type": "faq", "alt": True, "heading": f"Questions about {navlabel.lower()}", "items": faq},
        LEADFORM,
    ]
    return {"file": f"services/{slug}.html", "title": f"{navlabel} for trade show exhibitors | {CLIENT}", "description": desc(f"{one} {subhead}".replace("<em>", "").replace("</em>", "")),
            "crumbs": [["Home", "index.html"], ["Services", "services.html"], [navlabel, f"services/{slug}.html"]], "sections": secs}


def portfolio_page(slug, name, sizes, image, alt, challenge, solution, features, one):
    return {"file": f"portfolio/{slug}.html", "title": f"{name} exhibit, {sizes.split(',')[0].split(';')[0]} | {CLIENT}",
            "description": desc(f"{name}: {sizes}. {one} Built by Astor Group, with the challenge, the solution and the features."),
            "crumbs": [["Home", "index.html"], ["Portfolio", "portfolio.html"], [name, f"portfolio/{slug}.html"]],
            "sections": [
                {"type": "hero", "layout": "split", "eyebrow": f"Portfolio: {sizes}", "heading": f"{name}: <em>built to be found</em> on the show floor.", "subhead": one,
                 "primary": BOOK, "secondary": {"label": "All work", "href": "portfolio.html"}, "image": image, "image_alt": alt, "image_w": 1200, "image_h": 800},
                {"type": "detail", "alt": True, "eyebrow": "Challenge", "heading": f"What {name} asked for", "body": challenge, "bullets": [f"Client: {name}", f"Booth size: {sizes}"]},
                {"type": "detail", "eyebrow": "Solution", "heading": "What Astor built", "body": solution, "bullets": features, "image": image, "image_alt": alt, "flip": True},
                HOW,
                {"type": "faq", "alt": True, "heading": "Questions about this build", "items": [
                    ["Can Astor build something like this for our show?", "Yes. Book a consultation, tell us the show, the booth size and the date, and an Astor advisor will respond."],
                    ["Can the same exhibit be used at other sizes?", "Astor designs exhibits to reconfigure, as in the shared HealthTrust and Parallon island that runs from 20x30 to 20x50."]]},
                LEADFORM]}


PROCESS_BULLETS = ["Ideate: the space constraints and a program, built on your branding and function", "Develop: rough sketches, then components, materials and technology", "Build: a final review, then pieces packed into crates for storage between events"]


def extra(q, body, bullets=None, alt=False):
    return {"type": "detail", "alt": alt, "eyebrow": "How Astor works", "heading": q, "body": body, "bullets": bullets or PROCESS_BULLETS}


HOW = extra("How does Astor approach a build like this?", "Astor's design process starts with the space and the program, then moves to rough sketches and then to components, materials and technology. Production ends with a final review and the pieces packed into crates for storage between events. Book a consultation to talk through your show, your booth size and your date.")


CITIES = [["las-vegas", "Las Vegas"], ["orlando", "Orlando"], ["chicago", "Chicago"]]


def show_city_page(slug, city):
    return {"file": f"shows/{slug}.html", "title": f"Trade show exhibits for {city} shows | {CLIENT}",
            "description": desc(f"Exhibiting in {city}? Astor Group designs and builds the exhibit, ships and stores it, and manages install and dismantle so your team just shows up and sells."),
            "crumbs": [["Home", "index.html"], ["Show cities", "shows/las-vegas.html"], [city, f"shows/{slug}.html"]],
            "sections": [
                {"type": "hero", "layout": "split", "eyebrow": f"Exhibiting in {city}", "heading": f"Your {city} show, <em>planned from the first sketch</em> to dismantle.",
                 "subhead": f"Astor Group designs the exhibit, orders the services, handles shipping and storage, and manages install and dismantle for {city} shows. You bring the team and the sales goals.",
                 "primary": BOOK, "secondary": {"label": "See 20x20 builds", "href": "booth-20x20.html"}, "image": "assets/parallon-20x50-hero.jpg",
                 "image_alt": "A large Astor Group island exhibit", "image_w": 1200, "image_h": 800},
                {"type": "cards", "alt": True, "eyebrow": "What Astor handles", "heading": f"What Astor handles for a {city} show", "items": [
                    ["Design and build", "A custom or modular exhibit sized for your space, from 10x10 to island."],
                    ["Show services", "Show rules read, services and rentals ordered well before the event."],
                    ["Shipping and warehousing", "Crated, shipped and held in advance, with inventory tracked."],
                    ["Install and dismantle", "Setup and dismantle managed on site, with problems solved as they arise."]]},
                {"type": "detail", "eyebrow": "Planning", "heading": f"Start the {city} plan early", "body": "Astor works from a master plan for the year's shows, so each show city is one line in a program, not a new project. Bring the show list and Astor sets the order of work.",
                 "bullets": ["Booth size and space layout", "Ship, storage and install schedule", "Rental furniture and show services", "Financial summary after the show"], "image": "assets/healthtrust-floor.jpg", "image_alt": "An Astor Group exhibit on a show floor", "flip": True},
                extra(f"What does a {city} show need from an exhibitor?", f"A show in {city} needs the same things as any show: a booth that fits the space, services ordered before the deadline, an exhibit that arrives and is installed on time, and a dismantle that ends with the exhibit packed and stored. Astor handles each of these as part of one plan, so your team can focus on the people it meets on the floor.", ["Booth sized and designed for the space", "Show rules read and services ordered ahead", "Exhibit shipped, installed and dismantled", "Inventory tracked and stored between shows"], True),
                {"type": "faq", "heading": f"Questions about exhibiting in {city}", "items": [
                    ["Does Astor travel to the show?", "Astor is on call at each event, and sends people to oversee installation or supports from a distance, depending on the program."],
                    ["Can you handle a 20x20 island?", "Yes. The 20x20 island is the booth size Astor builds most. See the 20x20 page for examples."],
                    ["Who ships and stores the exhibit?", "Astor coordinates shipping and stores the exhibit between shows, with inventory tracked in software."]]},
                LEADFORM]}


def build():
    brand = {
        "accent": "#3F8A24", "ink_secondary": "#1B2A1F", "chrome": "dark", "chrome_bg": "#16191B",
        "logo": "assets/logo-black.png", "logo_alt": "Astor Group", "logo_w": 262, "logo_h": 87,
        "logo_note": "The logo from astor-group.com: a green and grey mark with white type, so the header is dark.",
        "phone": PHONE, "phone_href": PHONE_HREF, "email": EMAIL,
        "utility": [{"label": "Client portal (existing clients)", "href": PORTAL}],
        "cta": BOOK,
        "sticky": {"primary": "Book a consultation", "primary_href": "contact.html", "secondary": f"Call {SHORT}", "secondary_href": PHONE_HREF},
        "social": {"linkedin": LINKEDIN, "instagram": INSTAGRAM, "twitter": TWITTER},
        "tagline": "Trade show exhibits, program management and logistics. Forty years in the trade show industry.",
        "footer_columns": [
            {"title": "Services", "links": [[s[1], f"services/{s[0]}.html"] for s in SERVICES]},
            {"title": "Plan your show", "links": [["20x20 booths", "booth-20x20.html"], ["Rental vs purchase and cost", "rental-vs-purchase.html"], ["Las Vegas", "shows/las-vegas.html"], ["Orlando", "shows/orlando.html"], ["Chicago", "shows/chicago.html"]]},
            {"title": "Company", "links": [["Portfolio", "portfolio.html"], ["Reviews", "reviews.html"], ["About and team", "about.html"], ["OMNIA Partners members", "omnia-partners.html"], ["Book a consultation", "contact.html"]]},
            {"title": "Existing clients", "links": [["Client portal (existing clients)", PORTAL], ["Shop for exhibits", SHOP]]},
        ],
        "legal": [],
    }
    schema = {"org_name": CLIENT, "org_url": "https://www.astor-group.com", "org_logo": "https://www.astor-group.com/wp-content/uploads/AG_StackedLogo_Blk.png",
              "org_description": "Trade show exhibit design, event program management, marketing and logistics. Two EXHIBITORLIVE People's Choice Awards.",
              "sameAs": [LINKEDIN, INSTAGRAM, TWITTER, "http://www.pinterest.com/tradeshowhelp"], "telephone": "+1-800-342-9579"}
    schema.update({"short_name": SHORT, "title_city": "Portland", "cities": ["Portland", "Oregon", "Las Vegas", "Orlando", "Chicago"],
                   "area_served": [{"@type": "Country", "name": "United States"}],
                   "service_globs": ["services/*", "services.html", "shows/*", "booth-20x20.html", "rental-vs-purchase.html", "omnia-partners.html"],
                   "meta_tail": "Astor Group, trade show exhibits and event program management, Portland, Oregon.", "local": []})
    nav = [
        {"label": "Services", "href": "services.html", "children": [[s[1], f"services/{s[0]}.html"] for s in SERVICES]},
        {"label": "Plan your show", "href": "booth-20x20.html", "children": [["20x20 booths", "booth-20x20.html"], ["Rental vs purchase and cost", "rental-vs-purchase.html"], ["Las Vegas", "shows/las-vegas.html"], ["Orlando", "shows/orlando.html"], ["Chicago", "shows/chicago.html"]]},
        {"label": "Portfolio", "href": "portfolio.html", "children": [["All work", "portfolio.html"], ["Reviews", "reviews.html"]]},
        {"label": "About", "href": "about.html", "children": [["About and team", "about.html"], ["OMNIA Partners members", "omnia-partners.html"], ["Contact", "contact.html"]]},
    ]

    steps = [
        ["Discovery", "Step 1", "A conversation about you and your business.", "Discovery", "It starts with a conversation: your goals, challenges and aspirations, and the shows on your calendar.", ["Your show schedule and goals", "A read of your current exhibit approach"]],
        ["Strategy and ideation", "Step 2", "A tailored proposal and action plan.", "Strategy and ideation", "Astor shapes a proposal and action plan to suit your specific objectives.", ["A proposal", "An action plan"]],
        ["Implementation", "Step 3", "Off-the-shelf or fully custom, with services.", "Implementation", "The right solution can sit among off-the-shelf items or a fully custom design, with program management, skilled labor, on-site supervision and storage.", ["Exhibit design and build", "Program management and storage"]],
    ]
    FLOW = _flow("flow", "How an engagement runs", "Three steps from first call to the show floor", "Click a step.", steps)

    home_sections = [
        {"type": "hero", "id": "hero-light", "layout": "split", "eyebrow": "Trade show exhibits and event programs",
         "stats": [["2", "EXHIBITORLIVE People's Choice Awards"], ["40", "Years in the trade show industry"], ["20x20", "The island size Astor builds most"]],
         "heading": "Exhibits that <em>win the show floor</em>, so your team just shows up and sells.",
         "subhead": "Astor Group designs and builds the exhibit, then handles the logistics, shipping, storage and dismantle. Book a consultation and tell us your show.",
         "primary": BOOK, "secondary": SECOND, "note": "Clients include HCA, HealthTrust, Parallon and OMNIA Partners",
         "image": "assets/parallon-20x50-hero.jpg", "image_alt": "A Parallon island exhibit built by Astor Group", "image_w": 1200, "image_h": 800,
         "badge": {"value": "2023", "label": "EXHIBITORLIVE People's Choice Award, OMNIA Partners"}},
        {"type": "partners", "id": "partners", "caption": "Built for", "items": PARTNERS},
        {"type": "wheel", "id": "wheel", "eyebrow": "One partner", "heading": "Design, marketing, management, logistics and rental", "intro": "Hover a segment. Five lines, one team.",
         "items": [[s[1], brief(s[3], 140), f"services/{s[0]}.html", s[1]] for s in SERVICES], "panel_eyebrow": "Hover a segment", "link_label": "See the service"},
        {"type": "services", "id": "services", "heading": "Everything between the sketch and the dismantle", "intro": "Each line has its own page.",
         "items": [[s[1], s[3], f"services/{s[0]}.html"] for s in SERVICES]},
        {"type": "proof", "id": "proof", "alt": True, "eyebrow": "Awards on the show floor", "value": "2", "text": "EXHIBITORLIVE People's Choice Awards: 2018 with HealthTrust and Parallon, and 2023 with OMNIA Partners.", "source": "Source: astor-group.com"},
        {"type": "band", "id": "work", "eyebrow": "Portfolio", "heading": "Recent builds", "subhead": "Client, booth size and what it does.",
         "items": [[p[1], p[2], f"portfolio/{p[0]}.html"] for p in PORTFOLIO[:4]]},
        {"type": "cards", "id": "sizes", "alt": True, "eyebrow": "Plan your show", "heading": "Start with your booth size, your show and your city", "items": [
            ["20x20 booths", "The island size Astor builds most, with examples."],
            ["Rental vs purchase and cost", "The questions that decide it."],
            ["Las Vegas, Orlando, Chicago", "What Astor handles for shows in each city."],
            ["Logistics", "Shipping, storage, install and dismantle."]]},
        FLOW,
        {"type": "testimonials", "id": "voices", "alt": True, "layout": "feature", "eyebrow": "What clients say", "heading": "In their words", "items": TESTIMONIALS},
        {"type": "faq", "id": "faq", "heading": "What do exhibit managers ask on the first call?", "items": [
            ["What does Astor Group do?", "Astor designs and builds custom trade show exhibits and manages the event program around them: ordering, shipping, storage, install and dismantle."],
            ["What booth size do you build?", "From 10x10 inline to 20x20 islands and larger. The 20x20 island is the size Astor builds most."],
            ["Can I rent instead of buy?", "Yes. Astor's shop carries custom and off-the-shelf exhibits and accessories for purchase or rental."],
            ["How do I start?", "Book a consultation. Tell us the show, the booth size and the date, and an Astor advisor replies."]]},
        {"type": "contact", "id": "contact", "heading": "Book a consultation", "body": "Tell us the show, the booth size and the date. A person at Astor replies, and you can pick a time on the calendar.",
         "options": ["Design and build", "Rental", "Logistics and storage", "Program management", "Marketing"], "submit": "Book a consultation", "note": "A person replies, not an autoresponder."},
    ]

    pages = []
    pages.append({"file": "index.html", "title": "Trade show exhibits and event programs | Astor Group",
                  "compose": {
                      "showcase": ["hero-light", "partners", "wheel", "work", "proof", "flow", "voices", "faq", "contact"],
                      "clean": ["hero-light", "partners", "services", "proof", "work", "sizes", "flow", "voices", "faq", "contact"],
                      "press": ["hero-light", "proof", "work", "services", "voices", "flow", "faq", "contact"]},
                  "description": "Astor Group designs and builds custom trade show exhibits and runs the logistics, shipping, storage and dismantle. Two EXHIBITORLIVE People's Choice Awards.",
                  "sections": home_sections})

    pages.append({"file": "services.html", "title": "Trade show exhibit services | Astor Group",
                  "description": "Design, marketing, management, logistics and rental from one trade show partner, with two EXHIBITORLIVE People's Choice Awards behind the work.",
                  "crumbs": [["Home", "index.html"], ["Services", "services.html"]],
                  "sections": [
                      {"type": "hero", "layout": "split", "eyebrow": "Services", "heading": "Five lines, <em>one exhibit program</em>.", "subhead": "Astor Group works as an extension of your event team, from the first sketch to the dismantle.",
                       "primary": BOOK, "secondary": SECOND, "image": "assets/healthtrust-island.jpg", "image_alt": "The HealthTrust island exhibit", "image_w": 1200, "image_h": 800},
                      {"type": "services", "alt": True, "heading": "What Astor does", "intro": "Each line has its own page.", "items": [[s[1], s[3], f"services/{s[0]}.html"] for s in SERVICES]},
                      FLOW,
                      extra("What does Astor do for an exhibitor?", "Astor designs and builds custom exhibits, manages the event program around them, and handles the logistics from shipping to storage. Marketing and sales enablement tools carry the brand from the booth to the follow-up, and the shop at shopforexhibits.com carries custom and off-the-shelf exhibits and accessories for purchase or rental.", ["Design and build of custom exhibits", "Event program management", "Logistics, storage and inventory", "Marketing and lead capture", "Rental and purchase"]),
                      {"type": "faq", "alt": True, "heading": "Questions about Astor services", "items": [
                          ["Which service should we start with?", "Most programs start with a conversation. Book a consultation, tell us the show and the booth size, and Astor recommends the next step."],
                          ["Can Astor take over our existing exhibit program?", "Astor can improve performance, refresh graphics or turn an existing booth into a scalable, repeatable system."]]},
                      LEADFORM]})
    for s in SERVICES:
        pages.append(service_page(*s))

    pages.append({"file": "booth-20x20.html", "title": "20x20 trade show booths and islands | Astor Group",
                  "description": "The 20x20 island is the booth size Astor builds most. See builds for OMNIA, HCA, Nextiva and Conifer, and book a consultation for your show.",
                  "crumbs": [["Home", "index.html"], ["Plan your show", "booth-20x20.html"], ["20x20 booths", "booth-20x20.html"]],
                  "sections": [
                      {"type": "hero", "layout": "split", "eyebrow": "20x20 booths and islands", "heading": "A 20x20 island, <em>built around how your team sells</em>.",
                       "subhead": "The 20x20 is the booth size Astor builds most. It has room for a demo area, a conversation area and storage, and for graphics that change between shows.",
                       "primary": BOOK, "secondary": SECOND, "image": "assets/omnia-20x20-render.jpg", "image_alt": "Render of the OMNIA Partners 20x20 island", "image_w": 1200, "image_h": 800},
                      {"type": "cards", "alt": True, "eyebrow": "Astor 20x20 builds", "heading": "What a 20x20 does in practice", "items": [
                          ["OMNIA Partners", "Backlit island with an expandable display wall and a reception for large crowds."],
                          ["HCA Healthcare", "Recruiting island with lounges, iPad stations and two 82 inch monitors."],
                          ["Nextiva", "Interactive dog park around a 20x8 LED video wall."],
                          ["Conifer Health Solutions", "Island in the client's red Pantone, matched to the smaller displays."],
                          ["Sidra Medical and Research Center", "An opulent island in a three-size display line."],
                          ["Parallon", "Open island with color-changing lighting and overhead signage."]]},
                      {"type": "detail", "eyebrow": "What to decide", "heading": "Questions that shape a 20x20", "body": "Every client and display has a distinct purpose. Astor starts from the program and the space.",
                       "bullets": ["What the booth has to do: meet, demonstrate, recruit or host", "How many conversations happen at once", "What technology belongs in the structure", "How the exhibit packs, ships and stores", "Which parts reconfigure for other booth sizes"], "image": "assets/omnia-20x20-floor.jpg", "image_alt": "The OMNIA Partners 20x20 on the show floor", "flip": True},
                      extra("What makes a 20x20 island work on the show floor?", "A 20x20 island is open on four sides, so the structure has to invite people in from every aisle. Astor builds islands with conversation areas, demo areas, lounges, charging stations and storage, and with overhead signage that can be seen across the hall. The best of them keep an open concept so the booth can be reconfigured for other sizes.", ["Open sides and clear sight lines", "Demo, conversation and lounge areas", "Overhead signage seen across the hall", "Storage closets for supplies"], True),
                      {"type": "faq", "heading": "Questions about 20x20 booths", "items": [
                          ["Can a 20x20 be reused at smaller sizes?", "Astor designs for reconfiguration. The HCA and Conifer programs pair a 20x20 island with 20x10 and 10x10 booths in one look."],
                          ["Can the display wall change?", "On the OMNIA 20x20 it switches between backlit fabric, a 98 inch monitor or a full LED video wall."],
                          ["Is a 20x20 rented or bought?", "Either. See the rental vs purchase page, and the shop at shopforexhibits.com."]]},
                      LEADFORM]})

    pages.append({"file": "rental-vs-purchase.html", "title": "Trade show exhibit rental vs purchase and cost | Astor Group",
                  "description": "Rent or buy a trade show exhibit? The questions to ask about how often you show, what you reuse and how it ships, from a firm that explains its pricing.",
                  "crumbs": [["Home", "index.html"], ["Plan your show", "booth-20x20.html"], ["Rental vs purchase and cost", "rental-vs-purchase.html"]],
                  "sections": [
                      {"type": "hero", "layout": "split", "eyebrow": "Rental vs purchase and cost", "heading": "Rent, buy or build, and <em>what each costs you</em>.",
                       "subhead": "Astor explains how its pricing is calculated and says so when a better option is elsewhere. Book a consultation for a quote for your show.",
                       "primary": BOOK, "secondary": {"label": "Browse the shop", "href": SHOP}, "image": "assets/hca-20x20-render.jpg", "image_alt": "Render of an HCA 20x20 island", "image_w": 1200, "image_h": 800},
                      {"type": "cards", "alt": True, "eyebrow": "The three routes", "heading": "Rental, off-the-shelf purchase and a custom build", "items": [
                          ["Rental", "Astor's shop carries exhibits and accessories for rental, and clients get discounted pricing on high-end rental furniture."],
                          ["Off-the-shelf purchase", "Ready-made displays and accessories for teams that want to own and reuse."],
                          ["Custom build", "A design made for one identity, with storage and shipping planned in from the start."]]},
                      {"type": "detail", "eyebrow": "What drives cost", "heading": "Where the money goes", "body": "Astor does not publish price lists on this page. These are the factors that Astor works through with you in a consultation.",
                       "bullets": ["Booth size and layout", "Technology such as video walls and LED", "How the exhibit packs and ships", "Storage between shows", "Show services and labor"], "image": "assets/healthtrust-floor.jpg", "image_alt": "A built exhibit on a show floor", "flip": True},
                      extra("How do you decide between renting and buying an exhibit?", "The decision turns on how often you exhibit, how much of the exhibit you can reuse, and how well it ships and stores. A program with a full calendar of shows often benefits from an owned exhibit that reconfigures, while a single show may suit a rental. Astor will say so when a better option exists elsewhere.", ["How many shows a year", "How much of the exhibit you reuse", "How the exhibit packs, ships and stores", "Which booth sizes you need"]),
                      {"type": "faq", "alt": True, "heading": "Questions about rental, purchase and cost", "items": [
                          ["How much does a custom exhibit cost?", "It depends on size, technology and logistics. Book a consultation and Astor will price your program."],
                          ["Has Astor compared its costs to another vendor?", "Yes. A healthcare company supplied its vendor costs for each booth size and Astor compared them to its posted rates for the same products and services."],
                          ["Can packaging lower cost?", "Astor designs and packs exhibits to reduce material handling costs, as with the shared HealthTrust and Parallon island."]]},
                      LEADFORM]})

    pages.append({"file": "portfolio.html", "title": "Trade show exhibit portfolio and case studies | Astor Group",
                  "description": "Custom exhibits for HCA, HealthTrust, Parallon, OMNIA, Conifer, Nextiva, LJM Group and Sidra, with booth sizes and two EXHIBITORLIVE People's Choice Awards.",
                  "crumbs": [["Home", "index.html"], ["Portfolio", "portfolio.html"]],
                  "sections": [
                      {"type": "hero", "layout": "split", "eyebrow": "Portfolio", "heading": "Booths that <em>stopped people in their tracks</em>.", "subhead": "Client, booth size and what each build does. Two EXHIBITORLIVE People's Choice Awards sit in this list.",
                       "primary": BOOK, "secondary": {"label": "20x20 booths", "href": "booth-20x20.html"}, "image": "assets/omnia-20x20-floor.jpg", "image_alt": "The OMNIA Partners 20x20 island", "image_w": 1200, "image_h": 800},
                      {"type": "services", "alt": True, "heading": "Eight builds", "intro": "Each opens to the challenge and the solution.",
                       "items": [[f"{p[1]}: {p[2]}", p[8], f"portfolio/{p[0]}.html"] for p in PORTFOLIO]},
                      extra("How do Astor builds differ from one client to the next?", "Every client and display has a distinct purpose. HCA needed recruiting space, Nextiva needed a demo area around an LED wall, OMNIA needed a backlit island for hospitality, and HealthTrust and Parallon needed one island that rebrands between two companies. Each started with the space and the program.", ["Recruiting at HCA", "Demonstration at Nextiva", "Hospitality at OMNIA", "Two brands on one island at HealthTrust and Parallon"], True),
                      {"type": "testimonials", "heading": "What clients say", "items": TESTIMONIALS[:2]},
                      {"type": "faq", "alt": True, "heading": "Questions about the portfolio", "items": [
                          ["Are these builds custom?", "Yes. Each was designed for one client's identity, from 10x10 booths to 20x20 islands."],
                          ["Do you publish the show and year for each build?", "Not on this page yet. Ask in the consultation and Astor will share what applies to your show."]]},
                      LEADFORM]})
    for p in PORTFOLIO:
        pages.append(portfolio_page(*p[:9]))

    for slug, city in CITIES:
        pages.append(show_city_page(slug, city))

    pages.append({"file": "reviews.html", "title": "Client reviews | Astor Group",
                  "description": "What exhibit managers say about working with Astor Group, from Payer Compass and Conifer Health Solutions, in their words and as published.",
                  "crumbs": [["Home", "index.html"], ["Reviews", "reviews.html"]],
                  "sections": [
                      {"type": "hero", "layout": "split", "eyebrow": "Reviews", "heading": "Clients, <em>in their words</em>.", "subhead": "Reviews as published on astor-group.com.", "primary": BOOK, "secondary": SECOND,
                       "image": "assets/conifer-20x20.jpg", "image_alt": "A Conifer Health Solutions exhibit", "image_w": 1200, "image_h": 800},
                      {"type": "testimonials", "alt": True, "layout": "feature", "heading": "Four reviews", "items": TESTIMONIALS},
                      extra("What do clients say about working with Astor?", "Clients describe Astor as a sole exhibit vendor, an integral part of their team and a partner for years. They mention attention to detail, packing that protects the exhibit, and service that continues from design through storage. These are the clients' own words, as published on astor-group.com.", ["A sole vendor for all things exhibit-related", "An integral part of the client team", "A partner for years, with attention to detail"]),
                      {"type": "faq", "alt": True, "heading": "Questions about Astor reviews", "items": [
                          ["Where are these reviews from?", "They are published on the client reviews page of astor-group.com."],
                          ["Can I speak to a client?", "Ask in the consultation and Astor will advise."]]},
                      LEADFORM]})

    pages.append({"file": "omnia-partners.html", "title": "Exhibit solutions for OMNIA Partners members | Astor Group",
                  "description": "As an OMNIA Partners supplier, Astor Group designs, builds and manages trade show and event programs for member organizations. Request a member consult.",
                  "crumbs": [["Home", "index.html"], ["OMNIA Partners members", "omnia-partners.html"]],
                  "sections": [
                      {"type": "hero", "layout": "split", "eyebrow": "Astor Group and OMNIA Partners", "heading": "Event and exhibit solutions for <em>OMNIA members</em>.", "subhead": "Turn trade shows into a repeatable growth channel, with an exhibit program that is easier to manage and more consistent.",
                       "primary": {"label": "Request a member consult", "href": "contact.html"}, "secondary": SECOND, "image": "assets/omnia-20x20-detail.jpg", "image_alt": "The OMNIA Partners exhibit", "image_w": 1200, "image_h": 800},
                      {"type": "cards", "alt": True, "eyebrow": "What you get", "heading": "A system for event marketing", "items": [
                          ["Exhibit design and production", "Custom, modular, rental, portable, inline or island exhibits that flex and stay on brand."],
                          ["Program and event management", "Show planning, logistics, vendor coordination, shipping, storage and on-site support."],
                          ["Engagement and sales enablement", "Layouts, demo zones and conversation areas built for engagement."]]},
                      extra("Why do OMNIA members work with Astor?", "As an OMNIA Partners supplier, Astor helps member organizations design, build and manage trade show and event programs that consistently represent their brand and perform across every event on the calendar. Astor built the OMNIA Partners 20x20 island that won the EXHIBITORLIVE People's Choice Award in 2023.", ["A consistent series of exhibits", "A cleaner, more predictable process", "Stronger on-site performance", "A true extension of your team"], True),
                      {"type": "faq", "heading": "Questions from members", "items": [
                          ["What happens after I reach out?", "An advisor contacts you to learn your show schedule and goals, review your current exhibit approach and recommend a next step."],
                          ["Already have a booth?", "Astor can improve performance, refresh graphics, or turn what you have into a scalable, repeatable system."]]},
                      LEADFORM]})

    pages.append({"file": "about.html", "title": "About Astor Group and the team | Astor Group",
                  "description": "Astor Group has worked in the trade show industry for 40 years. Meet the team, the three-step process and the values behind it.",
                  "crumbs": [["Home", "index.html"], ["About", "about.html"]],
                  "sections": [
                      {"type": "hero", "layout": "split", "eyebrow": "About Astor Group", "heading": "Trusted advisors to <em>your event marketing team</em>.", "subhead": "Astor advisors work as an extension of your team, with ready-made displays, program management and custom exhibits.",
                       "primary": BOOK, "secondary": SECOND, "image": "assets/hca-20x20.png", "image_alt": "An HCA Healthcare island exhibit", "image_w": 1200, "image_h": 800},
                      {"type": "cards", "alt": True, "eyebrow": "Values", "heading": "Four values", "items": [
                          ["Integrity", "Trust, respect and authenticity in every action, word and decision."],
                          ["Transparency", "A clear explanation of pricing, and a straight word when a better option is elsewhere."],
                          ["Partnership", "Stress-free event experiences so you can focus on what matters."],
                          ["Communication", "Forty years in the industry to anticipate and resolve issues."]]},
                      FLOW,
                      {"type": "team", "heading": "Who will I work with at Astor?", "eyebrow": "People", "items": TEAM},
                      {"type": "faq", "alt": True, "heading": "Questions about Astor Group", "items": [
                          ["How long has Astor worked in trade shows?", "The site cites 40 years of dedicated work in the trade show industry."],
                          ["What are Astor's awards?", "EXHIBITORLIVE People's Choice Awards in 2018 with HealthTrust and Parallon, and in 2023 with OMNIA Partners."]]},
                      LEADFORM]})

    pages.append({"file": "contact.html", "title": "Book a consultation | Astor Group",
                  "description": "Book a consultation with Astor Group. Tell us the show, the booth size and the date, and an advisor will reply. Phone 800-342-9579.",
                  "crumbs": [["Home", "index.html"], ["Book a consultation", "contact.html"]],
                  "sections": [
                      {"type": "hero", "layout": "split", "eyebrow": "Contact", "heading": "Start with a <em>conversation about your show</em>.", "subhead": "Tell us the show, the booth size and the date. Astor responds, and you can pick a time on the booking calendar.",
                       "primary": {"label": "Call 800-342-9579", "href": PHONE_HREF}, "secondary": SECOND, "image": "assets/omnia-20x20-render.jpg", "image_alt": "Render of the OMNIA Partners 20x20 island", "image_w": 1200, "image_h": 800},
                      {"type": "contact", "id": "contact", "heading": "Book a consultation", "body": "Tell us the show, the booth size and the date. A person at Astor replies, and you can pick a time on the calendar.",
                       "options": ["Design and build", "Rental", "Logistics and storage", "Program management", "Marketing"], "submit": "Book a consultation", "note": "A person replies, not an autoresponder."},
                      extra("What should I bring to a consultation?", "Bring the shows on your calendar, the booth sizes you use, and any exhibit you already own. Astor uses them to understand your goals and challenges, then shapes a proposal and action plan. The consultation is a conversation, not a sales presentation.", ["Your show list and dates", "Booth sizes you use", "Any exhibit you already own", "What did and did not work last year"]),
                      {"type": "faq", "heading": "Questions about booking", "items": [
                          ["How do I book?", "Use the form on this page, or call 800-342-9579."],
                          ["I am an existing client. Where do I log in?", "Use the Client portal (existing clients) link in the header or footer."]]},
                      {"type": "cards", "alt": True, "eyebrow": "Existing clients", "heading": "Already an Astor client?", "items": [
                          ["Client portal (existing clients)", "Client login and art upload sit with the portal, not this form."],
                          ["Phone", "800-342-9579"]]}]})

    pitch = {
        "qbs_contact": {"name": "Shawn", "email": "shawn@thequantumleap.business"},
        "prepared_for": "Astor Group", "heard_intro": "Everything here comes from your site and the brief. Tell us where it is wrong; your words outrank ours.",
        "heard": [
            "The promise: Exhibits that win the show floor, from design and build through logistics and dismantle, so your team just shows up and sells.",
            "The goal for 2027: drive consultation bookings. Nearly all business comes from meeting exhibit managers at shows.",
            "The buyer: mid-to-large exhibitors at spring and fall shows. 20x20 booths and islands are the sweet spot.",
            "Lead every direction with a Book a consultation button on the first screen, repeated on every page.",
            "Proof to feature: two EXHIBITORLIVE People's Choice Awards; clients HCA, HealthTrust, Parallon and OMNIA; the online inventory portal; logistics.",
            "Pages to include: 20x20 booth size, rental vs purchase and cost, logistics, a portfolio, and show-city pages for Las Vegas, Orlando and Chicago.",
            "Client Login and Upload Art move out of the main nav and footer into a small Client portal (existing clients) link. Client Login is not a lead form.",
        ],
        "found": [
            "The national exhibit searches buyers use (20x20 booth, rental, cost, logistics, show cities) have no page on the site today.",
            "The Client Login form creates HubSpot contacts, so 3 of 7 organic contacts in 12 months were not prospects. The new site links to the portal instead.",
            "46 organic keywords and an estimated 38 monthly organic visits, mostly the company name. None of the 10 national buyer questions named Astor.",
            "In the lab test, live pages took 8 to 40 seconds to show their main content on mobile. These directions use few, sized images.",
            "70 sitemap URLs, an average page score of 33, no FAQ or Service markup, and no address or location on the site.",
        ],
        "pick_reasons": [], "pick_change": "", "alternatives": [],
        "choice_intro": "All three are the whole site with the same words, the same pages and the same proof. The difference is temperament. Open each one and tell us which feels like Astor.",
        "choose_heading": "Three ways to design it. You choose.",
        "choose_reasons": [
            ["Showcase", "Image-led and contemporary. It lets the booth photography and renders carry the first screen."],
            ["Clean", "The plain, fast, easy-to-read option. It puts the proof and the Book a consultation button in front of an exhibit manager quickly."],
            ["Press", "Editorial and serif. It reads as the established firm that has built for forty years."],
        ],
        "plan": [
            ["Days 1 to 10", "You choose a direction and tell us what is wrong. One HubSpot form and the booking calendar are connected to every Book a consultation button."],
            ["Days 10 to 30", "The 20x20, rental vs purchase and cost, and logistics pages are built from your published content and your confirmations."],
            ["Days 30 to 45", "Portfolio pages get client, booth size, show, year and result for every build."],
            ["Days 45 to 60", "Address confirmed and added with local business markup. The directory profiles named in the SEO findings are claimed."],
            ["Days 60 to 90", "Show-city pages for Las Vegas, Orlando and Chicago go live with real build examples, and the first posts on cost are published."],
            ["Day 90", "The same measurements are re-run against the 1 December 2026 baseline."],
        ],
        "search": {"heading": "Where you stand in search today, and what changes", "intro": "Measured before we touched anything.", "as_of": "1 December 2026", "today_stats": [], "today": [], "after": [], "keep": [], "note": ""},
        "confirm": [
            "Address: no street address for the Portland, Oregon office appears on the site or in the brief. It is needed for the footer and local business markup.",
            "Show, year and result for each portfolio build: the site publishes client, booth size, challenge and solution, but not the show, the year or a result. Only the EXHIBITORLIVE awards (2018 and 2023) are dated.",
            "Booking: the Book a consultation button links to the contact page in this preview. The HubSpot form and the HubSpot booking calendar (annie102) are wired at build.",
            "Client portal: the link points at the existing /client-login/ page. The Exhibit Force address is needed.",
            "Show-city pages (Las Vegas, Orlando, Chicago): no show names, venues or local services are published, so the pages carry general content only. Real builds shown at those shows are needed.",
            "Testimonials: the site does not publish names. Two are attributed to the company only, two to Astor Group client. Confirm the attributions.",
            "The brief's notes were cut off after the words 'Design for fast mobile'. Anything after that was not read.",
            "Founding year: the site says 40 years in the industry and gives no year. The team photographs on the site were not reused here.",
            "Result figures, response times and pricing are not published, so none appear. The OMNIA member page says an advisor replies within 1 business day; that line was not carried over.",
            "Accent colour: the brief gave none and the stylesheet was not measured. The green is taken from the logo mark. Confirm it.",
            "Imagery: all photographs and renders are Astor's own from astor-group.com. Confirm usage rights, including the photo credit on the LJM Group image (Robb McCormick Photography).",
            "Services: the live site has three service lines (Management, Marketing, Design). Logistics and Rental were added from the brief's service lines and notes.",
        ],
        "footer": "Prepared for Astor Group. Nothing here is live or indexed.",
    }
    return {"client": CLIENT, "slug": "astor-group", "domain_hint": "astor-group.com", "brand": brand, "schema": schema, "nav": nav, "pages": pages, "pitch": pitch}


if __name__ == "__main__":
    data = build()
    with open(OUT, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"wrote {OUT}: {len(data['pages'])} pages")
