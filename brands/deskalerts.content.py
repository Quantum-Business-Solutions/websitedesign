#!/usr/bin/env python3
"""DeskAlerts content file. Every fact is from alert-software.com (fetched 2 December 2026), the Client Command brief,
or brief.seo. Anything not published there is listed under pitch["confirm"].
No em dashes anywhere. No exclamation marks. No response-time or pricing promises the client has not published.

Run:
    python3 brands/deskalerts.content.py
    python3 scripts/build.py deskalerts --shots
"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "deskalerts.content.json")
CLIENT_REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "out-deskalerts")

CLIENT = "DeskAlerts"
SHORT = "DeskAlerts"
PHONE, PHONE_HREF = "+1 703 881 3166", "tel:+17038813166"      # contact page and footer
PHONE_UK, PHONE_UK_HREF = "+44 203 514 2353", "tel:+442035142353"
EMAIL = "sales@deskalerts.com"
FOUNDED = ""                          # not published; the about page says "17 years"
REGION = "nc"                         # unused: one office, no map

# ------------------------------------------------------------------ sourced facts
TESTIMONIALS = [  # [quote, name, company], all published on alert-software.com
    ["DeskAlerts gave our company a tool to instantly inform users about all types of events. It was easy to configure and deploy and has helped to decrease the call volume to our helpdesk.", "Juan C Rosique", "Corporate Information Technology, Massanutten Resort"],
    ["We have information monitors in several locations throughout our building where we broadcast system alerts and other important information that affect our peoples' daily work.", "Bo B. Jørgensen", "Service Desk, Topdanmark"],
    ["The perfect choice for a company needing a centralized alert solution spread across different locations. We use it to inform in-store labs in retail sites across Australia and New Zealand about updates and issues.", "Arash Rostami", "Solution Delivery Manager, Fujifilm Australia"],
    ["The value of Desk Alerts for us is letting our staff know when there are IT issues that can affect their clinical workflow so we aren't flooded with phone calls at the helpdesk.", "Jeff Meyer", "Director, IT Services, altaPACS"],
    ["DeskAlerts has helped in getting important info to the employees in a very quick manner. I would definitely recommend DeskAlerts to other contacts.", "Philip Weiss", "MedAmerica"],
]
CLIENT_LOGOS = [  # logos the home page shows under "Trusted by Companies Worldwide"
    ["Deloitte", "assets/logo-deloitte.png"], ["NHS", "assets/logo-nhs.png"], ["Roche", "assets/logo-roche.png"], ["The Savola Group", "assets/logo-savola.png"],
    ["KPMG", "assets/logo-kpmg.png"], ["Raiffeisen Bank", "assets/logo-raiffeisen.png"], ["DHL", "assets/logo-dhl.png"], ["Fujifilm", "assets/logo-fujifilm.png"],
]
PARTNERS = [i[0] for i in CLIENT_LOGOS]
CASE_STUDIES = [  # title, one line, live url (all on alert-software.com)
    ["Healthcare", "Delivering Critical Alerts Across NHS Infrastructure", "A 3,000-employee NHS organization in the United Kingdom, with strictly controlled publishing rights so the system is used only for emergency communication.", "https://www.alert-software.com/customers/case-studies/delivering-critical-alerts-across-nhs-infrastructure"],
    ["Digital imaging", "Fujifilm Australia Streamlines IT Communication and Reduces Support Calls", "Proactive store notifications from one centralized console, across retail sites in Australia and New Zealand.", "https://www.alert-software.com/customers/case-studies/fujifilm-streamlines-it-communication-and-reduces-support-calls"],
    ["Government", "Replacing Ineffective Email with Real-Time IT and Outage Communications", "A 2,000-employee organization in the United States that replaced email as its primary internal channel for IT and facilities announcements.", "https://www.alert-software.com/customers/case-studies/replacing-ineffective-email-with-real-time-it-and-outage-communications"],
    ["Government", "Instant Emergency and Operational Update Alerts for a Government Office", "Staff notifications for emergencies, office closures and system outages at an 800-employee office in the United States.", "https://www.alert-software.com/customers/case-studies/instant-emergency-and-operational-update-alerts-for-government"],
    ["Education", "Reducing Helpdesk Overload with Proactive IT Service Notifications", "A 1,000-employee education provider in the United Kingdom that stopped unnecessary calls to the helpdesk.", "https://www.alert-software.com/customers/case-studies/reducing-helpdesk-overload-with-proactive-it-service-notifications-education"],
    ["Healthcare", "Enterprise-Wide IT Notifications for a Healthcare Organization", "One of the published case studies on alert-software.com, sorted by industry and use case.", "https://www.alert-software.com/customers/case-studies/enterprise-wide-it-notifications-for-a-healthcare-organization"],
]
SEAL_ITEMS = [  # [mark, title, body], every line is published on alert-software.com
    ["SOC 2", "SOC 2 Type II audit completed", "The report is available under NDA. DeskAlerts is also GDPR compliant."],
    ["ACK", "Acknowledgment that holds the screen", "With acknowledgment on, the alert stays on screen until the employee clicks Acknowledge."],
    ["LOG", "A log of every delivery", "Received, not received and acknowledged, per person, with charts and CSV export."],
    ["AD", "Audiences from your directory", "Target users and groups synchronized from Active Directory, Microsoft Entra ID or Google Workspace."],
    ["HOST", "Cloud or on-premises", "Run DeskAlerts in the cloud, or host a full copy inside your own network."],
    ["API", "REST API", "Other systems can send alerts through DeskAlerts."],
]
SERVICES = [  # slug, nav label, short, one-line, image, eyebrow, heading, subhead, benefits [[t,b]], included [..], faq [[q,a]]
    ["desktop-alerts", "Desktop Alerts", "desktop alerts",
     "A pop-up alert that opens on top of every other window on the employee's screen.",
     "assets/svc-desktop-alerts.jpg", "Desktop alerts",
     "A desktop alert that <em>stays until it is read</em>.",
     "When an IT outage notice, an emergency instruction or a compliance deadline cannot wait for someone to open their email, send it to their computers as a pop-up that sits on top of every open window.",
     [["On top of everything", "High-priority alerts are displayed over all open windows, so the message is seen when it is sent."],
      ["Acknowledgment on request", "The alert stays on screen until the employee clicks Acknowledge to confirm they have read it."],
      ["Many channels, one send", "Send one pop-up through the channels you select: desktop, mobile app, SMS, Text-to-Call, email and Microsoft Teams."],
      ["Targeted, not broadcast", "Send to users and groups synchronized from Active Directory, Microsoft Entra ID or Google Workspace."]],
     ["Rich content: images, video, links and interactive elements", "Scheduling and recurring messages", "Configurable priority, with full-screen as an option", "Pre-designed message templates", "Role-based access for the people who create alerts", "Multi-language messages and a multi-language console"],
     [["What does an employee see?", "An alert that opens as a window on their screen. An emergency alert appears on top of everything and, when acknowledgment is requested, stays until it is confirmed."],
      ["Can we tell routine news from an emergency?", "Yes. Use tickers or screensavers for routine news and keep full-screen pop-ups for emergencies, which is how DeskAlerts suggests preventing alert fatigue."],
      ["Which operating systems does it support?", "Windows, Mac, Android and iOS devices. Thin client and VDI support is available for Windows-based environments."]]],
    ["ticker", "Desktop Scrolling Ticker", "scrolling ticker",
     "A customizable ticker that scrolls clickable headlines across the employee's screen.",
     "assets/svc-ticker.jpg", "Desktop scrolling ticker",
     "Critical messages that <em>scroll past without stopping the work</em>.",
     "A customizable desktop ticker displays messages across employee screens in real time and without interrupting their work. It runs quietly using less than 4 percent of screen space.",
     [["Stays on screen", "The ticker stays on screen on every connected desktop, which is how DeskAlerts describes near-100 percent visibility."],
      ["Non-intrusive", "Busy colleagues keep working while the headline moves across the top or bottom of the screen."],
      ["Quick to send", "Create and send instant internal updates from the same web console as every other alert."]],
     ["Placement across the top or bottom of the screen", "Clickable headlines", "Scheduling and recurrence", "Targeting by department, group or user"],
     [["When should we use a ticker instead of a pop-up?", "Tickers suit routine news. Full-screen pop-ups are for emergencies. Keeping the two apart is how DeskAlerts suggests preventing alert fatigue."],
      ["Can people click a headline?", "Yes. The ticker scrolls clickable headlines."]]],
    ["panic-button", "Panic Button", "panic button",
     "A pre-built emergency alert that goes to the targeted devices in one click.",
     "assets/svc-panic-button.jpg", "Panic button",
     "One click starts a <em>prepared emergency alert</em>.",
     "A virtual panic button sends a pre-built alert to the targeted employees' devices the moment an emergency happens. Active recipients receive it within seconds.",
     [["Prepared in advance", "Shortcuts are created beforehand and placed on the phone or desktop of employees with emergency management responsibilities."],
      ["Desktops, phones and screens", "Clicking the shortcut sends the alert to desktops, laptops, mobiles or digital screens on the company's premises."],
      ["The fastest trigger", "The panic button is the fastest trigger in DeskAlerts: one click starts a pre-configured alert."],
      ["Employees can raise it too", "Employees in distress or witnessing an emergency can trigger instant emergency alerts."]],
     ["Pre-configured emergency alerts with pre-created digital buttons", "Shortcuts on mobile and desktop", "Targeting by group", "A delivery log for every alert"],
     [["Who gets the panic button?", "Employees with emergency management responsibilities, through a shortcut on their phone or desktop."],
      ["Is it a replacement for calling emergency services?", "No. It alerts your own employees; public warning systems are a separate layer."]]],
    ["corporate-screensaver", "Corporate Screensaver", "corporate screensaver",
     "A branded screensaver that turns idle screens into a communication channel.",
     "assets/svc-screensaver.jpg", "Corporate screensaver",
     "Idle screens that <em>carry the message</em>.",
     "DeskAlerts' corporate screensaver software replaces the default screensaver on employees' computers with company content: a passive channel that informs without interrupting.",
     [["Compliance updates where they will be seen", "Display compliance updates and other important messages on idle screens rather than in another email."],
      ["Image, video, HTML and GIF", "Use any of four formats for the content."],
      ["Easy for non-IT staff", "Create content in the same web console, without help from IT."]],
     ["Branded screensaver content", "Image, video, HTML and GIF formats", "Targeting by group", "Scheduling"],
     [["Does a screensaver interrupt anyone's work?", "No. It appears when the screen is idle and does not interrupt."],
      ["What can it show?", "Images, video, HTML and GIFs."]]],
    ["corporate-wallpaper", "Corporate Wallpaper", "corporate wallpaper",
     "Branded desktop wallpaper that promotes company values and events.",
     "assets/svc-wallpaper.jpg", "Corporate wallpaper",
     "A message on the desktop <em>at the start and end of every session</em>.",
     "Promote company values and initiatives and highlight important events and news through desktop wallpapers. Nothing interrupts the employee's work.",
     [["Seen at login and logoff", "Your message is on screen at the start and end of every work session."],
      ["Does not interrupt", "The wallpaper informs without a pop-up."],
      ["Visual", "An entertaining and visually impressive format for values, events and news."]],
     ["Branded wallpaper set from the web console", "Targeting by group", "Scheduling", "Available in the free trial"],
     [["Does the wallpaper interrupt anyone?", "No. It appears on the desktop and does not interrupt the work."]]],
    ["corporate-lockscreen", "Corporate Lockscreen", "corporate lockscreen",
     "A message on the Windows lock screen, before the desktop and before email.",
     "assets/svc-lockscreen.jpg", "Corporate lockscreen",
     "The message is there <em>before the desktop is</em>.",
     "Lock screen messages reach employees at every sign-in and every unlock, before the desktop and before email, and they are visible even when computers are not in use.",
     [["Every sign-in and unlock", "Employees see the message each time they unlock a PC."],
      ["No IT department involvement", "Easy to use without a ticket to IT."],
      ["Powerful visual format", "Use the lock screen when people are not occupied with anything else."]],
     ["Lock screen messages on Windows PCs", "Targeting by group", "Scheduling", "Available in the free trial"],
     [["Which computers does the lock screen work on?", "Windows PCs. The pricing page marks the lockscreen as a Windows feature."]]],
    ["sms-notification", "SMS Notification", "SMS notifications",
     "SMS alerts from the same console as desktop pop-ups and mobile notifications.",
     "assets/svc-sms.jpg", "SMS notification",
     "A text alert for the employee <em>who is not at a screen</em>.",
     "Send SMS text alerts to employees from the same console as desktop pop-ups and mobile notifications, targeted by Active Directory group and delivered through your SMS gateway.",
     [["No network or app required", "SMS reaches employees with no corporate network, desktop client or smartphone app."],
      ["Redundancy in an outage", "Add SMS to the channel mix for situations where employees are not connected to corporate devices."],
      ["One console", "SMS is an optional channel of the same alert that appears as a desktop pop-up."],
      ["Text to Call", "Plain text can be sent as a voice alert in a call, through a supported SMS gateway."]],
     ["SMS and SMPP delivery through your gateway", "Targeting by Active Directory group", "Text to Call", "A delivery log"],
     [["Does DeskAlerts send the text messages itself?", "SMS and Text to Call require an account with a supported SMS gateway, such as Twilio. DeskAlerts helps configure it."],
      ["Where do the phone numbers come from?", "From Active Directory: the phone number is the one stored in the employee's directory record."]]],
    ["emergency-alerts", "Emergency Alerts", "emergency alerts",
     "A prepared emergency alert sent to the affected computers, the mobile app, SMS and voice.",
     "assets/svc-emergency.jpg", "Emergency alerts",
     "Emergency alerts that <em>reach your own people by name</em>.",
     "DeskAlerts is emergency notification software for business: a prepared alert goes to the affected computers and the mobile app, with SMS and Text-to-Call for employees away from their screens.",
     [["Private layer, your own people", "Public warning systems alert whoever is in an area. DeskAlerts addresses the people in your company directory."],
      ["Answers the post-incident questions", "Who was warned, in what words, and who confirmed: every alert is logged."],
      ["Same words to every shift", "Send the same instruction, word for word, to all shifts and sites."],
      ["Confirm safety", "Get feedback from employees to confirm they are safe."]],
     ["One-click prepared alerts and a panic button", "Full-screen takeover on desktops", "Mobile app, SMS and Text-to-Call", "Acknowledgment and per-person reports", "Colour codes to standardize emergency signals", "Targeting by site, department or group"],
     [["Does DeskAlerts replace public alerts?", "No. Public warning reaches whoever is in an area. DeskAlerts is the private layer you run yourself, on the devices IT manages."],
      ["Can alerts reach people during an infrastructure failure?", "DeskAlerts sends emergency notifications through multiple channels, including SMS, so a message can reach people when one channel is down."]]],
    ["digital-signage", "Digital Signage", "digital signage",
     "Alerts and campaigns on LCD, LED and projection displays.",
     "assets/svc-signage.jpg", "Digital signage",
     "Extend the alert <em>to the screens on the walls</em>.",
     "Use digital signage as an additional channel within the DeskAlerts multi-channel alerting platform, on LCD, LED and projection displays across your sites.",
     [["Up to four content pieces at once", "Show several pieces of content on the same screen."],
      ["Change, schedule and rotate", "Update the content from the web console on a schedule."],
      ["For campaigns and emergencies", "Promote campaigns, recognize people, and switch to an emergency alert when it matters."]],
     ["LCD, LED and projection displays", "Rotating and scheduled content", "Emergency takeover", "One console with every other channel"],
     [["Is digital signage a separate product?", "No. It is a delivery channel in the same web console as pop-ups, tickers and mobile alerts."]]],
    ["email-notification", "Email Notification", "email notifications",
     "Email alerts sent at the same moment as the desktop pop-up.",
     "assets/svc-email.jpg", "Email notification",
     "Email as one channel, <em>not the only one</em>.",
     "Send email alerts at the same time as other types of alert, to thousands of employees in one to two seconds and in one click. Email is one channel of the employee notification system.",
     [["Reaches people away from the desk", "Employees without the mobile app still see the message in their mailbox."],
      ["Kept for later", "The message stays in the employee's mailbox."],
      ["One click", "Choose email as an additional channel when you create a pop-up alert."]],
     ["Email as an added channel on any alert", "Delivery logs", "Targeting by group", "Rich content"],
     [["How many channels does DeskAlerts use?", "DeskAlerts sends notifications through eight channels to desktops, laptops, mobiles and digital signage screens."]]],
    ["survey", "Survey", "surveys",
     "Questions delivered to the employee's screen, with results in real time.",
     "assets/svc-survey.jpg", "Survey",
     "Ask the question <em>on the screen they are looking at</em>.",
     "Deliver surveys directly to employees' screens on desktop and mobile, get feedback within minutes, and analyze the results. A survey is sent the way an alert is sent.",
     [["Automated reminders", "Set up reminders if employees have not filled the survey in."],
      ["Segment by response", "Segment your staff based on their responses."],
      ["Results in real time", "Send questions to screens and get results as they come in."]],
     ["Surveys, polls and quizzes", "Automated reminders", "Segmentation by response", "Charts and CSV export"],
     [["Do surveys need a separate tool?", "No. They use the same console and channels as alerts."]]],
    ["quiz", "Quiz", "quizzes",
     "Gamified quizzes that test understanding, delivered to employee screens.",
     "assets/svc-quiz.jpg", "Quiz",
     "Check that the training <em>stuck</em>.",
     "Enhance training with gamified quizzes. Reach all targeted employees, get responses within minutes rather than days, and set up with minimal time.",
     [["Responses in minutes", "Get answers within minutes, not days."],
      ["Test security knowledge", "Send quizzes to test employees' knowledge, including cybersecurity."],
      ["Quick to set up", "Minimum time to set up and send."]],
     ["Quizzes alongside surveys and polls", "Targeting by group", "Results by person", "Available in the free trial"],
     [["Can a quiz follow a policy alert?", "Yes. Use surveys and quizzes to assess how well employees understand the rules and policies."]]],
    ["extended-reports", "Extended Reports", "extended reports",
     "A full list of who received an alert, who acknowledged it and who answered.",
     "assets/svc-stats.jpg", "Extended reports",
     "Proof that the message <em>got through, person by person</em>.",
     "The extended reports module lists every user who received an alert, acknowledged it and answered any survey question. The default statistics module shows general numbers such as delivery data and open rates.",
     [["Find who did not acknowledge", "Identify employees who have not acknowledged an alert and contact them through another channel."],
      ["Charts and CSV", "Create charts or export the data to a CSV file."],
      ["An audit trail", "Compliance managers get proof of delivery and acknowledgment for the audit."]],
     ["Received, not received and acknowledged, by user", "Survey answers by user", "Charts", "CSV export"],
     [["How is it different from the default statistics?", "The default statistics module gives general numbers such as delivery data and open rates. Extended reports list the individual users."]]],
    ["rsvp-invitation", "RSVP Invitation", "RSVP invitations",
     "Pop-up invitations employees can answer without opening email.",
     "assets/svc-rsvp.jpg", "RSVP invitation",
     "Invite people <em>and hear back in the same window</em>.",
     "DeskAlerts invites employees to any kind of event and gets an instant response. Pop-up notifications appear on top of the screen, bypassing corporate email.",
     [["Instant responses", "Recipients confirm their attendance or response directly from the alert."],
      ["Tracked", "Track responses and follow up in one flow."],
      ["Beats the inbox", "The invitation appears on screen rather than waiting in email."]],
     ["RSVP alerts", "Response tracking", "Targeting by group", "Reports"],
     [["What events is it for?", "Any kind of event: DeskAlerts describes RSVP as a way to simplify the invitation process and maximize attendance."]]],
    ["video-alert", "Video Alert", "video alerts",
     "Desktop pop-ups that carry video.",
     "assets/svc-video.jpg", "Video alert",
     "Say it on video <em>when text is not enough</em>.",
     "Send video messages to capture attention and give greater context and engagement. Send pre-recorded videos, or video through YouTube and Vimeo with embeddable URLs.",
     [["Pre-recorded or webcam", "Send videos recorded directly on your desktop webcam, or pre-recorded ones."],
      ["YouTube and Vimeo", "Use embeddable URLs."],
      ["A message from leadership", "Give a CEO message or company news more weight than a line of text."]],
     ["Desktop pop-ups with video", "YouTube and Vimeo embeds", "Webcam recording", "Images and links"],
     [["What other media can an alert carry?", "Images in .jpg, .png, .gif and .bmp formats, and HTML links."]]],
    ["skin-editor", "Skin Editor", "skin editor",
     "Alert templates styled to match your brand.",
     "assets/svc-skin-editor.jpg", "Skin editor",
     "Alerts that <em>look like the company sent them</em>.",
     "The skin editor styles the alerts sent through DeskAlerts, with logo, colours and borders, to match your corporate brand and your internal communication guidelines.",
     [["Consistent", "Maintain brand consistency across every alert."],
      ["Reusable templates", "Design custom alert templates once."],
      ["Standardize urgency", "Colour codes standardize communication so emergencies are recognized at a glance."]],
     ["Custom alert templates", "Logo, colour and border control", "Skin services", "Colour codes"],
     [["Can alerts carry our logo?", "Yes. The skin editor styles alerts with your logo, colours and borders."]]],
    ["mobile-client-app", "Mobile Client App", "mobile client app",
     "Notifications on employees' Android and iOS devices.",
     "assets/svc-mobile-client.jpg", "Mobile client app",
     "Urgent alerts that reach people <em>beyond their desks</em>.",
     "The mobile app extends DeskAlerts to smartphones so that urgent notifications reach employees wherever they are, on Android and iOS.",
     [["Android and iOS", "Employees receive notifications straight to their own devices."],
      ["Easy to use and deploy", "The app is described by DeskAlerts as easy to use and deploy."],
      ["Same alert, more reach", "The alert that opens as a desktop pop-up can arrive as a push notification."]],
     ["Android and iOS apps", "Push notifications", "Targeting by group", "Acknowledgment"],
     [["Do employees need the app?", "No. SMS, email and desktop alerts reach employees who do not have it."]]],
]
SERVICE_INDEX = {s[0]: s for s in SERVICES}
INDUSTRIES = [  # slug, name, image, one-line, body, bullets, faq
    ["healthcare", "Healthcare", "assets/svc-it-outage.jpg",
     "Hospital notification for staff who need to know now.",
     "Clear, timely communication saves lives in hospitals. When staff are informed instantly, whether about emergencies, compliance updates or operational changes, they respond faster, reduce errors and keep patients safe. DeskAlerts customers include NHS organizations, whose staff use it for IT and emergency communication.",
     ["IT outage notices that spare the helpdesk", "Emergency alerts with acknowledgment", "Compliance and policy updates with proof of receipt", "A multi-language interface"],
     [["Who in healthcare uses it?", "NHS Foundation Trusts and hospitals, including Peterborough and Stamford Hospitals NHS Foundation Trust, Frimley Health and University Hospitals Birmingham NHS."]]],
    ["government", "Government", "assets/svc-emergency.jpg",
     "Internal communication for government and public sector employees.",
     "Government organizations can be large, complex and siloed. Everyone needs to understand current priorities, and in a crisis agencies need to keep functioning, which makes communication more critical.",
     ["Emergency and office-closure alerts", "System outage notices", "Policy updates with acknowledgment", "Targeting by department"],
     [["Does DeskAlerts publish government case studies?", "Yes. An 800-employee United States government office uses it for emergencies, office closures and system outages."]]],
    ["finance", "Finance", "assets/svc-desktop-alerts.jpg",
     "Secure communication for financial institutions.",
     "Well-informed employees give better customer service and improve the client experience. They make fewer mistakes and are more engaged with the company. Raiffeisen Bank is among the customers shown on the DeskAlerts home page.",
     ["Security and compliance notices", "Phishing and breach alerts when email may be compromised", "Policy acknowledgment", "SOC 2 Type II audit completed"],
     [["Can alerts reach staff if email is compromised?", "Yes. DeskAlerts alerts employees on multiple channels, even if email is compromised."]]],
    ["manufacturing", "Manufacturing", "assets/svc-signage.jpg",
     "Reaching the production floor as well as the office.",
     "Reaching production floor staff alongside office personnel can be challenging. Create a message in a web-based interface and send it through several channels at once, with one click.",
     ["Hazard, evacuation and PPE reminders for frontline and shift workers", "Screensavers, signage and mobile for people away from desks", "Safety alerts across sites", "Compliance updates with confirmation"],
     [["How do shift workers get alerts?", "Through screensavers, digital signage and mobile devices, as well as desktops, with delivery confirmed."]]],
    ["education", "Education", "assets/svc-ticker.jpg",
     "Communication across campuses, staff and students.",
     "With many students and employees, several campuses and staff working autonomously, it is easy to lose track of the latest news and important information. A school director can transmit pre-recorded messages (text, audio, video) to teachers' computers in the classroom.",
     ["Campus emergency alerts", "Helpdesk-reducing IT notices", "Announcements to classrooms", "Surveys and polls for staff"],
     [["Are there education case studies?", "Yes. DeskAlerts publishes case studies for higher education and schools, including a United Kingdom provider that stopped unnecessary calls to its helpdesk."]]],
    ["engineering", "Engineering", "assets/svc-quiz.jpg",
     "Real-time alerts for a fast-moving sector.",
     "Engineering is one of the largest global employment arenas, from emerging startups to multinational corporations across automotive, electronics, advanced technology and infrastructure. Effective communication keeps the workforce informed, engaged and ready to innovate.",
     ["IT and system status alerts", "Safety communication", "Surveys and quizzes", "Targeting by team"],
     [["Is DeskAlerts only for emergencies?", "No. It is used for emergency alerting, IT communication, compliance and day-to-day internal notifications."]]],
    ["oil-and-gas", "Oil and gas", "assets/svc-mobile-client.jpg",
     "Internal communication for large, dispersed energy workforces.",
     "With a large headcount, dispersed staff and ever-changing regulations, delivering information on time is critical for an energy enterprise. DeskAlerts has a published case study on workplace safety alerts in the energy sector.",
     ["Safety alerts across sites", "Regulatory and compliance announcements", "Mobile and SMS for staff in the field", "Delivery and acknowledgment logs"],
     [["Is there an energy case study?", "Yes. Ensuring workplace safety with instant alerts in the energy sector is published on alert-software.com."]]],
]
IND_INDEX = {i[0]: i for i in INDUSTRIES}

# ------------------------------------------------------------------ helpers (do not edit)
def desc(text, n=155):
    if len(text) <= n:
        return text
    cut = text[:n]
    return cut[:cut.rfind(" ")].rstrip(",;:") + "."


def brief(text, n=150):
    if len(text) <= n:
        return text
    cut = text[:n]
    i = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
    return cut[:i + 1] if i > 60 else cut[:cut.rfind(" ")].rstrip(",;:") + "."


def _flow(fid, eyebrow, heading, intro, steps, receive_label="What you receive"):
    return {"type": "flow", "id": fid, "alt": True, "eyebrow": eyebrow, "heading": heading, "intro": intro, "receive_label": receive_label,
            "steps": [{"label": a, "when": b, "summary": c, "title": d, "body": e, "receive": f} for a, b, c, d, e, f in steps]}


DEMO = {"label": "Book a demo", "href": "contact.html"}
TOUR = {"label": "See how an alert travels", "href": "how-it-works.html#flow"}
LEADFORM = {"type": "leadform", "alt": True, "id": "start", "heading": "Book a demo", "body": "Tell us how many people you need to reach and which alerts matter most. A person from DeskAlerts replies.", "submit": "Book a demo", "note": "A person replies, not an autoresponder."}
WHEEL_KEYS = ["desktop-alerts", "ticker", "panic-button", "sms-notification", "mobile-client-app", "email-notification", "digital-signage", "survey"]
WHEEL_ITEMS = [[SERVICE_INDEX[k][1], brief(SERVICE_INDEX[k][3], 140), f"services/{k}.html", SERVICE_INDEX[k][1]] for k in WHEEL_KEYS]

FLOW_ALERT = _flow("flow", "How an alert travels", "Six steps from the console to the delivery report",
                   "Click a step. This is the path every alert takes, from a template to the log.",
                   [["Create", "In the web console", "Write it or start from a template.", "Create the alert in the web console", "Publishers work in a browser-based console, from a template or from scratch.", ["A message with text, images, video or links"]],
                    ["Choose", "Format and channels", "Pop-up, ticker or lock screen, on any channel.", "Choose format and channels", "Pop-up, ticker or lock-screen alert; desktop, mobile, email, SMS, Teams and screens.", ["The channel mix for this message"]],
                    ["Schedule", "Now or later", "Send now, at a set time, or on a recurring schedule.", "Schedule", "Send now, at a set time or on a recurring schedule.", ["A send time, or a repeat"]],
                    ["Target", "From your directory", "Pick the audience from Active Directory or Entra ID.", "Target the audience", "The audience is synchronized from Active Directory or Microsoft Entra ID.", ["A named audience, not a mailing list"]],
                    ["Send", "One click", "With acknowledgment on, the alert holds the screen.", "Send", "Alerts with acknowledgment enabled stay on screen until the employee confirms them.", ["An alert on every targeted screen"]],
                    ["Report", "Per person", "Received, not received and acknowledged.", "Report", "Track received, not received and acknowledged statuses for each alert, by user. Export to CSV.", ["A delivery log you can show an auditor"]]])
BEFORE_AFTER = {"type": "beforeafter", "id": "ba", "eyebrow": "Before and after", "heading": "Drag to see what changes when the alert cannot be closed and forgotten",
                "before": {"eyebrow": "Email, chat, intranet", "title": "Easy to overlook in the moment that matters",
                           "body": "Traditional channels are too easy to overlook in critical moments. After an incident the questions are who was warned, in what words, and who confirmed.",
                           "items": ["A sent-items log", "A Teams channel nobody was required to open", "A supervisor's memory of the shift handover"]},
                "after": {"eyebrow": "With DeskAlerts", "title": "On the screen until someone confirms",
                          "body": "The alert opens on top of other windows. With acknowledgment enabled, it holds the screen until the employee confirms.",
                          "items": ["A log of who received it", "A log of who acknowledged it", "A second channel for anyone who did not"]}}
USES = {"type": "tabs", "id": "uses", "eyebrow": "Three jobs", "heading": "What teams use DeskAlerts for",
        "items": [
            {"label": "Emergency", "title": "Emergency and safety alerts", "body": "Send emergency notifications to everyone at once, on desktops, phones and shared screens, during fire, severe weather or security incidents. Send the same instruction, word for word, to all shifts and sites.", "bullets": ["One-click prepared alerts and a panic button", "Feedback to confirm employees are safe", "Multi-channel to raise visibility"], "image": "assets/svc-emergency.jpg", "image_alt": "An emergency alert shown on a desktop, a laptop, a tablet and a phone", "href": "services/emergency-alerts.html", "link_label": "Explore emergency alerts"},
            {"label": "IT outages", "title": "IT outage and maintenance notices", "body": "Keep employees informed about system downtime to avoid unnecessary helpdesk tickets. Send pop-up notices about outages or planned maintenance, and run campaigns on the most common IT challenges.", "bullets": ["Scheduled alerts for departments and time zones", "Quizzes that test cybersecurity knowledge", "Phishing and breach alerts when email is down"], "image": "assets/svc-it-outage.jpg", "image_alt": "A DeskAlerts pop-up announcing a system outage", "href": "solutions/it-outage.html", "link_label": "Explore IT alerting"},
            {"label": "Compliance and HR", "title": "Compliance, policy and HR announcements", "body": "Send new policies as hyperlinks and track acknowledgment to avoid compliance breaches. With acknowledgment on, the message holds the screen until the employee confirms it.", "bullets": ["Proof of delivery and acknowledgment, person by person", "Surveys and quizzes on the rules", "Screensavers, wallpaper and signage for company values"], "image": "assets/svc-survey.jpg", "image_alt": "An employee survey with rating faces and poll results", "href": "solutions/compliance-hr.html", "link_label": "Explore compliance and HR"}]}
SEAL = {"type": "seal", "id": "seal", "eyebrow": f"What every {SHORT} customer gets", "heading": "Not a slogan. A list you can check.", "intro": "Each line is published on alert-software.com.", "items": SEAL_ITEMS, "source": "alert-software.com pricing, how it works and FAQ pages, 2 December 2026"}


PACKAGE = {  # from the pricing page comparison table (Full, Essential, Lite)
    "all": "Included in Full, Essential and Lite.",
    "two": "Included in Full and Essential, optional in Lite.",
    "one": "Included in Full, optional in Essential and Lite.",
}
PACKAGE_OF = {"desktop-alerts": "all", "rsvp-invitation": "all", "ticker": "two", "panic-button": "two", "corporate-screensaver": "two", "emergency-alerts": "two", "email-notification": "two", "extended-reports": "two",
              "corporate-wallpaper": "one", "corporate-lockscreen": "one", "sms-notification": "one", "mobile-client-app": "one", "digital-signage": "one", "survey": "one", "quiz": "one", "video-alert": "one", "skin-editor": "one"}


def service_page(slug, navlabel, short, one, image, eyebrow, heading, subhead, benefits, included, faq):
    secs = [
        {"type": "hero", "layout": "split", "eyebrow": eyebrow, "heading": heading, "subhead": subhead, "primary": DEMO, "secondary": {"label": "All channels", "href": "product.html"},
         "image": image, "image_alt": f"{navlabel}, a DeskAlerts product image", "image_w": 1200, "image_h": 800},
        {"type": "cards", "alt": True, "eyebrow": "What changes", "heading": f"What changes with {SHORT} {short}", "items": benefits},
        {"type": "detail", "eyebrow": "What is included", "heading": "What you get", "body": "The list below is what the module does, as DeskAlerts publishes it.", "bullets": included, "image": image, "image_alt": navlabel, "flip": True},
        {"type": "testimonials", "alt": True, "heading": "What customers say", "items": [t[:3] for t in TESTIMONIALS[:3]]},
        {"type": "faq", "heading": f"Questions about {navlabel.lower()}", "items": list(faq) + [[f"Which package includes {short}?", PACKAGE[PACKAGE_OF[slug]] + " Packages are on the pricing page."]]},
        LEADFORM,
    ]
    return {"file": f"services/{slug}.html", "title": f"{navlabel} | {CLIENT}", "description": desc(f"{one} {subhead}".replace("<em>", "").replace("</em>", ""), 158),
            "crumbs": [["Home", "index.html"], ["Product", "product.html"], [navlabel, f"services/{slug}.html"]], "sections": secs}


def industry_page(slug, name, image, one, body, bullets, faq):
    return {"file": f"industries/{slug}.html", "title": f"Employee alerts for {name.lower()} | {CLIENT}", "description": desc(one + " " + body, 158),
            "crumbs": [["Home", "index.html"], ["Industries", "industries.html"], [name, f"industries/{slug}.html"]],
            "sections": [
                {"type": "hero", "layout": "split", "eyebrow": name, "heading": f"Alerts built around how <em>{name.lower()}</em> works.", "subhead": one, "primary": DEMO, "secondary": TOUR, "image": image, "image_alt": f"{name}: a DeskAlerts product image", "image_w": 1200, "image_h": 800},
                {"type": "detail", "alt": True, "eyebrow": "What we do here", "heading": f"How {SHORT} works in {name.lower()}", "body": body, "bullets": bullets},
                {"type": "services", "heading": "The channels that matter most here", "intro": "Each has its own page.", "items": [[SERVICE_INDEX[s][1], SERVICE_INDEX[s][3], f"services/{s}.html"] for s in ("desktop-alerts", "emergency-alerts", "sms-notification", "extended-reports")]},
                {"type": "testimonials", "alt": True, "heading": "What customers say", "items": [t[:3] for t in TESTIMONIALS[:3]]},
                {"type": "faq", "heading": f"Questions from {name.lower()}", "items": list(faq) + [["Where is DeskAlerts hosted?", "In the cloud or on-premises: you can obtain a full copy and host it within your corporate network or any other host."]]},
                LEADFORM]}


def solution_page(slug, title, eyebrow, heading, subhead, body, bullets, image, services, faq, desc_text):
    return {"file": f"solutions/{slug}.html", "title": f"{title} | {CLIENT}", "description": desc(desc_text, 158),
            "crumbs": [["Home", "index.html"], ["Solutions", "solutions.html"], [title, f"solutions/{slug}.html"]],
            "sections": [
                {"type": "hero", "layout": "split", "eyebrow": eyebrow, "heading": heading, "subhead": subhead, "primary": DEMO, "secondary": TOUR, "image": image, "image_alt": title, "image_w": 1200, "image_h": 800},
                {"type": "detail", "alt": True, "eyebrow": "The job", "heading": title, "body": body, "bullets": bullets},
                {"type": "services", "heading": "The channels this uses", "intro": "Each has its own page.", "items": [[SERVICE_INDEX[s][1], SERVICE_INDEX[s][3], f"services/{s}.html"] for s in services]},
                {"type": "testimonials", "alt": True, "heading": "What customers say", "items": [t[:3] for t in TESTIMONIALS[:3]]},
                {"type": "faq", "heading": f"Questions about {title.lower()}", "items": faq},
                LEADFORM]}


def build():
    brand = {
        "accent": "#0072C6", "ink_secondary": "#025D9E", "chrome": "light", "chrome_bg": "#FFFFFF",
        "logo": "assets/logo.svg", "logo_alt": CLIENT, "logo_w": 300, "logo_h": 100,
        "logo_note": "The SVG from alert-software.com: grey type with a green mark. The brief keeps the blue #0072C6 as the primary colour and drops the green, so ask for a blue or single-colour logo variant.",
        "phone": PHONE, "phone_href": PHONE_HREF, "email": EMAIL,
        "utility": [{"label": "Support", "href": "support.html"}, {"label": "Documentation", "href": "https://www.alert-software.com/tech-info/system-requirement"}, {"label": "Security", "href": "security.html"}],
        "cta": DEMO,
        "sticky": {"primary": "Book a demo", "primary_href": "contact.html", "secondary": f"Call {SHORT}", "secondary_href": PHONE_HREF},
        "launcher": {"label": "Already a customer?", "eyebrow": "The fast lane", "title": "What do you need today?",
                     "links": [["Contact support", "support.html"], ["System requirements", "https://www.alert-software.com/tech-info/system-requirement"], ["Frequently asked questions", "faq.html"], ["Report a security issue", "security.html"]],
                     "note": "Support is at support@deskalerts.com.", "phone": PHONE, "phone_href": PHONE_HREF},
        "social": {"linkedin": "https://www.linkedin.com/company/deskalerts", "facebook": "https://www.facebook.com/alertsoftware/", "instagram": "https://www.instagram.com/deskalerts", "x": "https://x.com/DeskAlerts", "youtube": "https://www.youtube.com/user/DeskAlerts"},
        "tagline": "Employee notification software. Critical alerts on desktops, phones and screens, acknowledged and logged. In the cloud or on-premises.",
        "footer_columns": [
            {"title": "Product", "links": [[s[1], f"services/{s[0]}.html"] for s in SERVICES[:6]] + [["All channels", "product.html"]]},
            {"title": "Solutions", "links": [["IT outage alerts", "solutions/it-outage.html"], ["Emergency alerts", "services/emergency-alerts.html"], ["Compliance and HR", "solutions/compliance-hr.html"], ["Healthcare", "industries/healthcare.html"], ["Government", "industries/government.html"], ["Finance", "industries/finance.html"], ["All industries", "industries.html"]]},
            {"title": "Resources", "links": [["How it works", "how-it-works.html"], ["Pricing", "pricing.html"], ["Customers", "customers.html"], ["Compare", "compare.html"], ["Blog", "blog.html"], ["FAQ", "faq.html"]]},
            {"title": "Company", "links": [["About", "about.html"], ["Security", "security.html"], ["Support", "support.html"], ["Contact", "contact.html"]]},
        ],
        "legal": [["Privacy policy", "https://www.alert-software.com/privacy"], ["License agreement", "https://www.alert-software.com/license-agreement"]],
    }
    schema = {"org_name": "ToolBarStudio Inc.", "org_url": "https://www.alert-software.com",
              "org_logo": "https://www.alert-software.com/hubfs/DeskAlerts_logo.svg",
              "org_description": "ToolBarStudio Inc. makes DeskAlerts, employee notification software that delivers desktop alerts, tickers, screensavers, lock screens, mobile, SMS, email, Microsoft Teams and digital signage notifications with acknowledgment and delivery logs, in the cloud or on-premises. Headquartered in Herndon, Virginia.",
              "sameAs": ["https://www.linkedin.com/company/deskalerts", "https://www.facebook.com/alertsoftware/", "https://www.instagram.com/deskalerts", "https://x.com/DeskAlerts", "https://www.youtube.com/user/DeskAlerts"],
              "telephone": "+1-703-881-3166"}
    schema.update({"short_name": "DeskAlerts", "title_city": "Herndon, VA",
                   "cities": ["Herndon", "Virginia", "VA", "USA", "United States", "UK", "EU", "Global"],
                   "area_served": [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "United Kingdom"}, {"@type": "Place", "name": "European Union"}],
                   "meta_tail": "DeskAlerts employee notification software: desktop alerts, acknowledgment and delivery logs. Cloud or on-premises.",
                   "local": [{"slug": "herndon", "name": "DeskAlerts, ToolBarStudio Inc.", "street": "205 Van Buren Street, Suite 120-039", "city": "Herndon", "region": "VA", "postal": "20170",
                              "telephone": "+1-703-881-3166", "lat": 38.9696, "lon": -77.3861}]})
    nav = [
        {"label": "Product", "href": "product.html", "mega": True,
         "groups": [{"title": "Alerts", "items": [[SERVICE_INDEX[s][1], f"services/{s}.html"] for s in ("desktop-alerts", "emergency-alerts", "panic-button", "video-alert", "skin-editor")]},
                    {"title": "On every screen", "items": [[SERVICE_INDEX[s][1], f"services/{s}.html"] for s in ("ticker", "corporate-screensaver", "corporate-wallpaper", "corporate-lockscreen", "digital-signage")]},
                    {"title": "Beyond the desktop", "items": [[SERVICE_INDEX[s][1], f"services/{s}.html"] for s in ("sms-notification", "mobile-client-app", "email-notification")]},
                    {"title": "Ask and measure", "items": [[SERVICE_INDEX[s][1], f"services/{s}.html"] for s in ("survey", "quiz", "rsvp-invitation", "extended-reports")]}],
         "featured": {"eyebrow": "See it", "title": "Book a demo", "body": "A person from DeskAlerts shows the alert, the acknowledgment and the log on your channels.", "href": "contact.html", "label": "Book a demo"}},
        {"label": "Solutions", "href": "solutions.html", "children": [["IT outage alerts", "solutions/it-outage.html"], ["Emergency alerts", "services/emergency-alerts.html"], ["Compliance and HR", "solutions/compliance-hr.html"], ["How it works", "how-it-works.html"]]},
        {"label": "Industries", "href": "industries.html", "children": [[i[1], f"industries/{i[0]}.html"] for i in INDUSTRIES] + [["All industries", "industries.html"]]},
        {"label": "Customers", "href": "customers.html", "children": [["Customers and case studies", "customers.html"], ["Compare", "compare.html"]]},
        {"label": "Pricing", "href": "pricing.html"},
        {"label": "Company", "href": "about.html", "children": [["About", "about.html"], ["Security", "security.html"], ["Support", "support.html"], ["FAQ", "faq.html"], ["Blog", "blog.html"], ["Contact", "contact.html"]]},
    ]

    FAQ_HOME = [
        ["Can DeskAlerts run on our own servers?", "Yes. You can obtain a full copy of DeskAlerts and host it within your corporate network or any other host, including the cloud."],
        ["How does an alert stay on screen until someone reads it?", "With acknowledgment enabled, the alert stays on screen until the employee clicks Acknowledge, so it cannot be closed and forgotten."],
        ["Can we target a department, a site or one person?", "Yes. Targeting uses users and groups synchronized from Active Directory, Microsoft Entra ID or Google Workspace."],
        ["What do we get as proof of delivery?", "A report of received, not received and acknowledged statuses for each alert, by user, with charts and CSV export."],
        ["Is DeskAlerts audited?", "DeskAlerts has completed a SOC 2 Type II audit, with the report available under NDA, and is GDPR compliant."],
        ["What does it cost?", "Pricing is based on the size of your team, starting with teams as small as 100 employees, in three packages: Full, Essential and Lite. Ask for a personalized quote."],
    ]
    pages = []
    pages.append({"file": "index.html", "title": f"{CLIENT} | Employee alert software with acknowledgment",
                  "compose": {
                      "showcase": ["hero", "partners", "uses", "wheel", "ba", "flow", "seal", "proof", "voices", "faq", "contact"],
                      "clean": ["hero", "partners", "seal", "uses", "is-this-you", "flow", "voices", "faq", "contact"],
                      "press": ["hero", "partners", "uses", "services", "seal", "voices", "flow", "faq", "contact"]},
                  "description": "DeskAlerts puts IT, emergency and compliance alerts on staff desktops, phones and screens, held until acknowledged and logged. SOC 2 Type II, cloud or on-prem.",
                  "sections": [
        {"type": "hero", "id": "hero", "layout": "split", "eyebrow": "Employee notification software",
         "stats": [["SOC 2 Type II", "Audit completed, GDPR compliant"], ["Cloud or on-prem", "Host it where you choose"], ["17 years", "In business, per the about page"], ["20+", "Partners and distributors"]],
         "ribbon": ["Deloitte, NHS and DHL among the customers", "Desktop, mobile, SMS, email, Teams and signage", "G2 and Capterra listed"],
         "variants": {"press": {"stats": None, "ribbon": ["Employee notification software", "SOC 2 Type II audit completed", "Cloud or on-premises"]}},
         "heading": "Critical alerts your employees <em>see, acknowledge and act on</em>.",
         "subhead": "Near-100% visibility: on computers, an urgent alert appears on top of other windows and can stay on screen until the employee confirms they have read it.",
         "primary": DEMO, "secondary": TOUR,
         "note": "Product images are DeskAlerts' own, from alert-software.com.",
         "image": "assets/hero-1200.jpg", "image_alt": "A DeskAlerts full-screen fire alert on a desktop monitor, a scrolling ticker above it and a severe weather alert on a phone", "image_w": 1200, "image_h": 800,
         "badge": {"value": "Acknowledged", "label": "The alert holds the screen until it is confirmed"}},
        {"type": "partners", "id": "partners", "caption": "Trusted by companies worldwide", "items": PARTNERS},
        SEAL,
        USES,
        {"type": "wheel", "id": "wheel", "eyebrow": "One console", "heading": "Eight ways to reach a person, one place to send from", "intro": "Hover a segment. The same alert can go to every channel at once.", "items": WHEEL_ITEMS, "hub": "DeskAlerts", "hub_sub": "one console", "ring": "EVERY CHANNEL, ONE WEB CONSOLE"},
        {"type": "checklist", "id": "is-this-you", "alt": True, "eyebrow": "Is this you?", "heading": "Six signs an urgent message depends on someone opening an email",
         "intro": "Check what sounds familiar. Nobody is watching.",
         "items": ["An outage notice goes out by email and the helpdesk phones ring anyway", "An evacuation instruction depends on a supervisor passing it on at shift handover", "A policy update goes out and nobody can show who read it", "Frontline and shift workers do not sit at a desk", "An incident review asks who was warned and the answer is a sent-items folder", "Email is the only channel, and it may be the one that is down"],
         "messages": ["Check what sounds familiar.", "One is normal.", "Two is a pattern.", "Three or more is a gap between sending a message and knowing it was read. A demo shows the other side of it."],
         "cta_label": "Book a demo", "cta_href": "contact.html"},
        {"type": "services", "id": "services", "heading": "Everything the alert can be, from one console", "intro": "Seventeen modules and channels, in the order DeskAlerts lists them. Each has its own page.",
         "items": [[s[1], brief(s[3], 120), f"services/{s[0]}.html"] for s in SERVICES[:8]]},
        FLOW_ALERT, BEFORE_AFTER,
        {"type": "proof", "id": "proof", "alt": True, "eyebrow": "Audited, not claimed", "value": "SOC 2", "text": "DeskAlerts has completed a SOC 2 Type II audit. The report is available under NDA, and DeskAlerts is GDPR compliant.", "source": "DeskAlerts pricing page and home page, alert-software.com, 2 December 2026"},
        {"type": "testimonials", "id": "voices", "alt": True, "layout": "feature", "eyebrow": "What customers say", "heading": "Customers, in their own words", "items": [t[:3] for t in TESTIMONIALS]},
        {"type": "faq", "id": "faq", "alt": True, "heading": "Questions a buyer asks first", "items": FAQ_HOME},
        {"type": "contact", "id": "contact", "heading": "Book a demo", "body": "Tell us how many people you need to reach and what the alerts are for. A person from DeskAlerts replies with a time.",
         "options": ["Emergency and safety alerts", "IT outage and maintenance notices", "Compliance and HR announcements", "Digital signage", "Pricing for my team size", "I am a customer and need support"], "submit": "Book a demo", "note": "A person replies, not an autoresponder."},
    ]})

    pages.append({"file": "product.html", "title": f"Product | {CLIENT} channels and modules", "description": "Seventeen DeskAlerts modules and channels: desktop alerts, tickers, screensavers, lock screens, SMS, mobile, email, signage, surveys and reports, one console.",
                  "crumbs": [["Home", "index.html"], ["Product", "product.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Product", "heading": "One console, <em>every channel an employee uses</em>.", "subhead": "Publishers create alerts in a browser-based web console. The platform delivers them to desktop agents, a mobile app, email, SMS, voice calls and Microsoft Teams.", "primary": DEMO, "secondary": TOUR,
         "image": "assets/svc-overview.jpg", "image_alt": "DeskAlerts alerts on a laptop, a desktop with a scrolling ticker, a tablet and a phone", "image_w": 1200, "image_h": 800},
        {"type": "services", "heading": "Seventeen modules and channels", "intro": "In the order DeskAlerts lists them. Each has its own page.", "items": [[s[1], brief(s[3], 120), f"services/{s[0]}.html"] for s in SERVICES]},
        SEAL, dict(LEADFORM)]})
    for s in SERVICES:
        pages.append(service_page(*s))

    pages.append({"file": "solutions.html", "title": f"Solutions | {CLIENT} alerts by job", "description": "Three jobs DeskAlerts does for IT, safety, HR and compliance teams: emergency alerts, IT outage notices, and compliance and HR announcements, with a log.",
                  "crumbs": [["Home", "index.html"], ["Solutions", "solutions.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Solutions", "heading": "Three jobs, <em>one way of doing them</em>.", "subhead": "IT teams prevent helpdesk overload, safety officers reach everyone at once, and compliance managers get proof that a message got through.", "primary": DEMO, "secondary": TOUR,
         "image": "assets/svc-overview.jpg", "image_alt": "DeskAlerts alerts across devices", "image_w": 1200, "image_h": 800},
        {"type": "services", "heading": "Pick the job", "intro": "Each page names the channels it uses.", "items": [["Emergency alerts", "Reach the office, the field and remote staff with one-click urgent alerts that stay on screen until acknowledged.", "services/emergency-alerts.html"], ["IT outage alerts", "Push status updates straight to screens so affected employees know before they call the helpdesk.", "solutions/it-outage.html"], ["Compliance and HR", "Get proof the message got through, person by person, and use surveys and quizzes to check understanding.", "solutions/compliance-hr.html"]]},
        dict(LEADFORM)]})
    pages.append(solution_page("it-outage", "IT outage alerts", "IT alerting", "Notify affected employees <em>before they call the helpdesk</em>.",
        "Minimize business downtime and accelerate issue resolution by notifying affected employees within seconds, before they contact the helpdesk.",
        "Keep employees informed about system downtime to avoid confusion and unnecessary tickets. Use scheduled alerts to notify different departments or time zones. When there is a phishing attack or a breach, alert employees on multiple channels, even if email is compromised.",
        ["Outage notices as pop-up alerts", "Planned maintenance alerts, scheduled", "Education campaigns on the most common IT challenges", "Quizzes that test cybersecurity knowledge"],
        "assets/svc-it-outage.jpg", ["desktop-alerts", "ticker", "sms-notification", "quiz"],
        [["Does it reduce helpdesk calls?", "Customers say so: Massanutten Resort and altaPACS both describe fewer helpdesk calls, and a United Kingdom education provider published a case study on stopping unnecessary calls."],
         ["Can we use it with Microsoft Teams?", "Yes. DeskAlerts integrates with Microsoft Teams, and a pop-up can be sent through Teams along with the other channels."]],
        "Notify affected employees about outages and planned maintenance within seconds, before they call the helpdesk. Pop-ups, tickers, SMS and Teams, with a delivery log."))
    pages.append(solution_page("compliance-hr", "Compliance and HR announcements", "Compliance and HR", "Know who read the policy, <em>person by person</em>.",
        "Get proof that a message got through, received and acknowledged, and bring the organization to readiness without chasing replies.",
        "Send new policies as hyperlinks to employees and track their acknowledgment to avoid compliance breaches and potential penalties. With acknowledgment enabled the message holds the screen until the employee confirms it. Use surveys and quizzes to assess how well employees understand the rules, and screensavers, wallpaper and signage to remind them of company values.",
        ["Acknowledgment that holds the screen", "Per-person reports with CSV export", "Surveys, polls and quizzes", "Screensavers, wallpaper and signage for company values"],
        "assets/svc-stats.jpg", ["extended-reports", "survey", "corporate-screensaver", "digital-signage"],
        [["What proof do I get for an audit?", "Received, not received and acknowledged statuses for each alert, by user, with charts and CSV export."],
         ["Can I check understanding as well as receipt?", "Yes. Surveys and quizzes are delivered the same way as alerts."]],
        "Send policies and announcements that hold the screen until acknowledged, and keep a per-person log of received and acknowledged for the audit. Surveys and quizzes included."))

    pages.append({"file": "industries.html", "title": f"Industries | {CLIENT} for seven sectors", "description": "How DeskAlerts is used in healthcare, government, finance, manufacturing, education, engineering and oil and gas, with published case studies for each.",
                  "crumbs": [["Home", "index.html"], ["Industries", "industries.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Industries", "heading": "Built for organizations where <em>a missed message costs something</em>.", "subhead": "Healthcare, government, finance, manufacturing, education, engineering and oil and gas, each with a page of its own.", "primary": DEMO, "secondary": TOUR,
         "image": "assets/svc-emergency.jpg", "image_alt": "An emergency alert on several devices", "image_w": 1200, "image_h": 800},
        {"type": "services", "heading": "Seven sectors", "intro": "Healthcare leads because most of the published case studies are from hospitals.", "items": [[i[1], i[3], f"industries/{i[0]}.html"] for i in INDUSTRIES]},
        dict(LEADFORM)]})
    for i in INDUSTRIES:
        pages.append(industry_page(*i))

    pages.append({"file": "how-it-works.html", "title": f"How it works | {CLIENT} alerts from console to log", "description": "How DeskAlerts works: publishers create alerts in a web console, target them from Active Directory, send to every channel and read a per-person delivery report.",
                  "crumbs": [["Home", "index.html"], ["How it works", "how-it-works.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "How it works", "heading": "From the first word of an alert <em>to the last name on the log</em>.", "subhead": "DeskAlerts is an alert and notification system. It can be deployed in the cloud or on-premises.", "primary": DEMO, "secondary": {"label": "Pricing", "href": "pricing.html"},
         "image": "assets/svc-overview.jpg", "image_alt": "A publisher broadcasts an alert to employees on their devices", "image_w": 1200, "image_h": 800},
        FLOW_ALERT, BEFORE_AFTER,
        {"type": "cards", "alt": True, "eyebrow": "Where it fits", "heading": "Who reaches for it", "items": [["IT teams", "Prevent helpdesk overload during outages by pushing status updates straight to screens."], ["Safety officers", "Send emergency notifications to all employees at once, on desktops, phones and shared screens."], ["Compliance managers", "Close audit gaps with proof of message delivery and acknowledgment."], ["HR and communications", "Reach people through screensavers, signage and mobile, and confirm delivery."]]},
        {"type": "detail", "eyebrow": "Integrations", "heading": "Plugs into the directory you already run", "body": "Targeting uses Active Directory, Microsoft Entra ID with single sign-on, or Google Workspace. A REST API lets other systems send alerts, and Microsoft Teams is a delivery channel.", "bullets": ["Active Directory synchronization", "Microsoft Entra ID and single sign-on", "REST API", "Microsoft Teams", "Thin client and VDI support for Windows"], "image": "assets/svc-teams.jpg", "image_alt": "DeskAlerts integration with Microsoft Teams", "flip": True},
        dict(LEADFORM)]})

    pages.append({"file": "pricing.html", "title": f"Pricing | {CLIENT} Full, Essential and Lite", "description": "DeskAlerts pricing is based on team size, from 100 employees, in three packages: Full, Essential and Lite. Compare what each includes and ask for a quote.",
                  "crumbs": [["Home", "index.html"], ["Pricing", "pricing.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Pricing", "heading": "Priced by <em>the size of your team</em>.", "subhead": "Pricing starts with teams as small as 100 employees. Choose from three packages: Full, Essential and Lite, or ask for a custom plan.", "primary": {"label": "Get a personalized quote", "href": "contact.html"}, "secondary": TOUR,
         "image": "assets/svc-overview.jpg", "image_alt": "DeskAlerts across devices", "image_w": 1200, "image_h": 800},
        {"type": "comparison", "heading": "Three packages", "intro": "From the DeskAlerts pricing page. Every package includes five publishers and one server license.",
         "columns": [{"label": "Full"}, {"label": "Essential"}, {"label": "Lite"}],
         "rows": [["Desktop alert (pop-up), RSVP alert, delivery acknowledgement", "Included", "Included", "Included"],
                  ["Active Directory sync, REST API, thin client and VDI support", "Included", "Included", "Included"],
                  ["Scrolling ticker, panic button, emergency alerts", "Included", "Included", "Optional"],
                  ["Corporate screensaver and email module", "Included", "Included", "Optional"],
                  ["Reports, and Microsoft Entra ID with single sign-on", "Included", "Included", "Optional"],
                  ["Optional editorial approval workflow", "Included", "Included", "Optional"],
                  ["Mobile client app and SMS", "Included", "Optional", "Optional"],
                  ["Wallpaper, lockscreen and digital signage", "Included", "Optional", "Optional"],
                  ["Surveys, quizzes, video alerts and the skin editor", "Included", "Optional", "Optional"],
                  ["Text to Call and integration with Microsoft Teams", "Included", "Optional", "Optional"],
                  ["SOC 2 Type II audit completed, GDPR compliance", "Included", "Included", "Included"]],
         "note": "Optional means available as an add-on. The figures are in the quote; none are published."},
        {"type": "faq", "alt": True, "heading": "Questions about pricing", "items": [["What is the smallest team DeskAlerts sells to?", "Pricing starts with teams as small as 100 employees."], ["Is there a free trial?", "Yes. Several module pages offer the tool during a free trial period."], ["Can I run it on my own servers?", "Yes. One server license is included, and DeskAlerts can be hosted in your network or in the cloud."]]},
        {"type": "contact", "id": "quote", "heading": "Get a personalized quote", "body": "Tell us how many employees you need to reach. A person from DeskAlerts replies with the quote.", "options": ["Under 100 employees", "100 to 500", "500 to 2,000", "More than 2,000"], "submit": "Get a quote", "note": "A person replies, not an autoresponder."}]})

    pages.append({"file": "customers.html", "title": f"Customers | {CLIENT} reviews and case studies", "description": "Customers of DeskAlerts in their own words: hospitals, government offices and retail labs. Published case studies on IT outages, emergencies and compliance.",
                  "crumbs": [["Home", "index.html"], ["Customers", "customers.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Customers", "heading": "Trusted by <em>hospitals, banks and governments</em>.", "subhead": "Deloitte, NHS organizations, Roche, KPMG, Raiffeisen Bank and DHL appear on the DeskAlerts site as customers. The words below are theirs.", "primary": DEMO, "secondary": TOUR,
         "image": "assets/svc-emergency.jpg", "image_alt": "DeskAlerts across devices", "image_w": 1200, "image_h": 800},
        {"type": "partners", "caption": "Trusted by companies worldwide", "items": PARTNERS},
        {"type": "testimonials", "alt": True, "heading": "In their own words", "items": [t[:3] for t in TESTIMONIALS]},
        {"type": "listing", "heading": "Case studies", "eyebrow": "Case studies", "items": [[c[0], c[1], c[2], c[3]] for c in CASE_STUDIES]},
        dict(LEADFORM)]})

    pages.append({"file": "compare.html", "title": f"Compare | {CLIENT} against six alternatives", "description": "Where DeskAlerts and six other notification tools overlap and differ: AlertMedia, SnapComms, Netpresenter, RedFlag, Regroup and Everbridge, side by side.",
                  "crumbs": [["Home", "index.html"], ["Compare", "compare.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Compare", "heading": "Choosing between tools? <em>Start with what each one is for</em>.", "subhead": "DeskAlerts is employee notification software. The tools below span emergency mass notification, employee communication and critical event management.", "primary": DEMO, "secondary": {"label": "Pricing", "href": "pricing.html"},
         "image": "assets/svc-overview.jpg", "image_alt": "DeskAlerts across devices", "image_w": 1200, "image_h": 800},
        {"type": "comparison", "heading": "At a glance", "intro": "Written by DeskAlerts from each vendor's public pages and last verified July 2026. Verify features with each vendor.",
         "columns": [{"label": "DeskAlerts", "recommended": False}, {"label": "AlertMedia"}, {"label": "SnapComms"}, {"label": "Everbridge"}],
         "rows": [["Primary focus", "Employee notification software", "Emergency mass notification with threat intelligence", "Internal communication platform", "Critical event management"],
                  ["Typical buyer", "IT, internal comms, HR, safety and compliance teams", "Security and business continuity teams", "Internal comms, HR and IT teams", "Enterprises building resilience programs"],
                  ["Delivery on the employee's screen", "Desktop pop-ups, tickers, lock screens", "See the vendor", "Desktop alerts", "See the vendor"]],
         "note": "The full pages for Regroup, Netpresenter and RedFlag, and the alternatives lists, are at alert-software.com/compare."},
        {"type": "band", "eyebrow": "Side by side", "heading": "The six comparison pages", "intro": "On alert-software.com, opened in a new tab.", "items": [["DeskAlerts vs AlertMedia", "Employee notification against emergency mass notification.", "https://www.alert-software.com/compare/deskalerts-vs-alertmedia"], ["DeskAlerts vs Everbridge", "Employee notification against critical event management.", "https://www.alert-software.com/compare/deskalerts-vs-everbridge"], ["DeskAlerts vs SnapComms", "Two desktop alert platforms.", "https://www.alert-software.com/compare/deskalerts-vs-snapcomms"], ["DeskAlerts vs Regroup", "Employee notification against mass notification.", "https://www.alert-software.com/compare/deskalerts-vs-regroup"]]},
        dict(LEADFORM)]})

    pages.append({"file": "security.html", "title": f"Security | {CLIENT} SOC 2 Type II and GDPR", "description": "DeskAlerts has completed a SOC 2 Type II audit, with the report available under NDA, and is GDPR compliant. Report a vulnerability to security@deskalerts.com.",
                  "crumbs": [["Home", "index.html"], ["Security", "security.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Security", "heading": "Audited, and <em>open to being told you are wrong</em>.", "subhead": "DeskAlerts has completed a SOC 2 Type II audit and is GDPR compliant. We welcome responsible disclosure from the security community.", "primary": {"label": "Request the report", "href": "contact.html"}, "secondary": {"label": "Contact support", "href": "support.html"},
         "image": "assets/svc-desktop-alerts.jpg", "image_alt": "A DeskAlerts alert on a desktop", "image_w": 1200, "image_h": 800},
        {"type": "cards", "alt": True, "eyebrow": "What is published", "heading": "Security at a glance", "items": [["SOC 2 Type II", "The audit is complete. The report is available under NDA."], ["GDPR", "DeskAlerts is GDPR compliant."], ["Hosting", "Cloud, or on-premises inside your own network."], ["Responsible disclosure", "Report a vulnerability to security@deskalerts.com."]]},
        dict(LEADFORM)]})

    pages.append({"file": "support.html", "title": f"Support | {CLIENT} help for customers", "description": "Support for DeskAlerts customers: email support@deskalerts.com, read the system requirements and FAQ, or call +1 703 881 3166. Support is a listed service.",
                  "crumbs": [["Home", "index.html"], ["Support", "support.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Support", "heading": "Already a customer? <em>The fast lane.</em>", "subhead": "Technical support, professional services and annual maintenance are the three services DeskAlerts lists.", "primary": {"label": "Call " + PHONE, "href": PHONE_HREF}, "secondary": {"label": "FAQ", "href": "faq.html"},
         "image": "assets/svc-skin-editor.jpg", "image_alt": "The DeskAlerts skin editor", "image_w": 1200, "image_h": 800},
        {"type": "cards", "alt": True, "eyebrow": "Three services", "heading": "What DeskAlerts offers after the sale", "items": [["Technical support", "Email support@deskalerts.com."], ["Professional services", "Onboarding, training, implementation, data control and infrastructure configuration, and third-party software integration."], ["Annual maintenance", "Listed under Services on alert-software.com."]]},
        {"type": "faq", "heading": "Common questions", "items": [["Where is DeskAlerts hosted?", "You can obtain a full copy and host it within your corporate network or any other host, including the cloud."], ["Does the server need to be dedicated?", "No. DeskAlerts can be installed on a server that shares resources with other applications."], ["What counts as an active user?", "A user with the desktop client installed who was online at least once in the past 24 hours, or who received an email from DeskAlerts in that time."]]},
        dict(LEADFORM)]})

    pages.append({"file": "faq.html", "title": f"FAQ | {CLIENT} buyer questions answered", "description": "Answers to the questions buyers ask DeskAlerts first: hosting, acknowledgment, targeting, proof of delivery, SOC 2 Type II, pricing and Active Directory.",
                  "crumbs": [["Home", "index.html"], ["FAQ", "faq.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "FAQ", "heading": "The questions a buyer asks <em>before the demo</em>.", "subhead": "Answers from the DeskAlerts site, on hosting, directories, proof of delivery and cost.", "primary": DEMO, "secondary": TOUR,
         "image": "assets/svc-desktop-alerts.jpg", "image_alt": "A DeskAlerts alert", "image_w": 1200, "image_h": 800},
        {"type": "faq", "alt": True, "heading": "Buying", "items": FAQ_HOME + [["Can I export users from Active Directory?", "Yes. DeskAlerts synchronizes with Active Directory continuously and supports multi-domain and complicated tree structures."], ["Can I send alerts from another application?", "Yes, through the API. Ask sales."]]},
        dict(LEADFORM)]})

    pages.append({"file": "blog.html", "title": f"Blog | {CLIENT} guides on alerts and communication", "description": "Guides from the DeskAlerts blog on IT outage message templates, emergency messages, confirming employees read a critical message and crisis communication plans.",
                  "crumbs": [["Home", "index.html"], ["Blog", "blog.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Blog", "heading": "Templates and guides <em>for the people who send the alert</em>.", "subhead": "A selection from the DeskAlerts blog, which carries 179 posts. They open on alert-software.com.", "primary": DEMO, "secondary": TOUR,
         "image": "assets/svc-it-outage.jpg", "image_alt": "A DeskAlerts outage pop-up", "image_w": 1200, "image_h": 800},
        {"type": "listing", "heading": "From the blog", "items": [
            ["Templates", "9 most useful IT outage message templates", "Wording for the alert when systems go down.", "https://www.alert-software.com/blog/9-most-useful-it-outage-message-templates"],
            ["Templates", "10 most useful message templates for your staff in an emergency", "Wording for the alert that matters most.", "https://www.alert-software.com/blog/10-most-useful-message-templates-for-your-staff-in-the-event-of-an-emergency"],
            ["Delivery", "Confirm employees read a critical message", "How acknowledgment closes the loop.", "https://www.alert-software.com/blog/confirm-employees-read-critical-message"],
            ["Planning", "Crisis communication plan template", "A starting structure for the plan.", "https://www.alert-software.com/blog/crisis-communication-plan-template"],
            ["Channels", "Alternatives to email for urgent employee notifications", "Where else a message can go.", "https://www.alert-software.com/blog/alternatives-to-email-for-urgent-employee-notifications"],
            ["Channels", "Creative uses for the scrolling ticker", "Beyond the outage notice.", "https://www.alert-software.com/blog/creative-uses-for-the-scrolling-ticker"]]},
        dict(LEADFORM)]})

    pages.append({"file": "about.html", "title": f"About | {CLIENT} by ToolBarStudio Inc.", "description": "ToolBarStudio Inc. makes DeskAlerts, employee notification software with 17 years behind it, used in healthcare, government and education, with 20 partners.",
                  "crumbs": [["Home", "index.html"], ["About", "about.html"]],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "About", "heading": "Emergency communication and employee notifications, <em>from Herndon, Virginia</em>.", "subhead": "ToolBarStudio Inc. provides DeskAlerts, software that delivers critical and operational messages in seconds, with near-100% visibility on employee screens, and closes the loop with acknowledgment.", "primary": DEMO, "secondary": {"label": "Become a partner", "href": "https://www.alert-software.com/become-a-partner"},
         "stats": [["17 years", "In business"], ["20+", "Partners and distributors"], ["30+", "Employees"], ["Herndon, VA", "Headquarters"]],
         "image": "assets/svc-overview.jpg", "image_alt": "DeskAlerts across devices", "image_w": 1200, "image_h": 800},
        {"type": "values", "alt": True, "eyebrow": "What it does", "heading": "How DeskAlerts makes a difference", "items": [["Inform", "Reach targeted employees on desktop and mobile with messages that stay on screen until acknowledged."], ["Engage", "Hear back from employees with surveys, polls and quizzes delivered to their screens."], ["Measure", "Get statistics and measure the impact of your communications."], ["Hold people accountable", "Send alerts that require the recipient's acknowledgment."], ["Keep employees safe", "Alert employees instantly through reliable channels in an emergency."]]},
        {"type": "detail", "eyebrow": "The company", "heading": "ToolBarStudio Inc.", "body": "205 Van Buren Street, Suite 120-039, Herndon, VA 20170, USA. The DeskAlerts trademark is registered under number 5,765,980, on 28 May 2019.", "bullets": ["Customers in healthcare, government, manufacturing, education and other regulated industries", "More than 20 partners and distributors worldwide", "A team of more than 30 employees"]},
        {"type": "faq", "alt": True, "heading": "About the company", "items": [["Where is DeskAlerts based?", "ToolBarStudio Inc. is at 205 Van Buren Street, Suite 120-039, Herndon, VA 20170, USA."], ["How do I become a partner?", "DeskAlerts works with more than 20 partners and distributors and lists them by country on alert-software.com."]]},
        dict(LEADFORM)]})

    pages.append({"file": "contact.html", "title": f"Contact | Book a {CLIENT} demo", "description": "Book a DeskAlerts demo or ask for a quote. Call +1 703 881 3166 or +44 203 514 2353, email sales@deskalerts.com, or write to ToolBarStudio Inc. in Herndon.",
                  "crumbs": [["Home", "index.html"], ["Contact", "contact.html"]],
                  "schema": [{"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact DeskAlerts", "url": "https://www.alert-software.com/company/contact-us"},
                             {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": "https://www.alert-software.com/#herndon", "name": "DeskAlerts, ToolBarStudio Inc.", "telephone": "+1-703-881-3166", "email": EMAIL, "url": "https://www.alert-software.com",
                              "address": {"@type": "PostalAddress", "streetAddress": "205 Van Buren Street, Suite 120-039", "addressLocality": "Herndon", "addressRegion": "VA", "postalCode": "20170", "addressCountry": "US"},
                              "geo": {"@type": "GeoCoordinates", "latitude": 38.9696, "longitude": -77.3861}}],
                  "sections": [
        {"type": "hero", "layout": "split", "eyebrow": "Contact", "heading": "Book a demo, <em>or ask for a quote</em>.", "subhead": "One form, one phone number in the United States and one in the United Kingdom. A person replies.", "primary": {"label": "Call " + PHONE, "href": PHONE_HREF}, "secondary": {"label": "Email sales", "href": "mailto:" + EMAIL},
         "image": "assets/svc-desktop-alerts.jpg", "image_alt": "A DeskAlerts alert", "image_w": 1200, "image_h": 800},
        {"type": "locations", "heading": "Find us", "intro": "Headquarters. Email sales@deskalerts.com, or call the United Kingdom line on +44 203 514 2353.", "items": [["DeskAlerts, ToolBarStudio Inc.", "205 Van Buren Street, Suite 120-039", "Herndon, VA 20170, USA", PHONE, PHONE_HREF]]},
        {"type": "contact", "id": "contact", "alt": True, "heading": "Book a demo", "body": "Tell us how many people you need to reach and what the alerts are for.", "options": ["Emergency and safety alerts", "IT outage and maintenance notices", "Compliance and HR announcements", "Pricing for my team size", "I am a customer and need support", "I want to become a partner"], "submit": "Book a demo", "note": "A person replies, not an autoresponder."}]})

    pitch = {
        "qbs_contact": {"name": "Justin Hilbert", "email": "justin@thequantumleap.business"},
        "prepared_for": "DeskAlerts",
        "heard_intro": "Everything here comes from alert-software.com, the Client Command brief and the search analysis run on 2 December 2026. Tell us where it is wrong; your words outrank ours.",
        "heard": ["The promise, verbatim: \"Critical alerts your employees see, acknowledge and act on.\" It is the headline of the home page in all three directions.",
                  "Keep the blue, #0072C6, as the primary colour. Use an alert amber or red sparingly, only where the design shows an alert. The green can be dropped. Light base with dark sections.",
                  "One primary call to action, book a demo, plus a product tour. A visible price anchor. A proof bar with SOC 2 Type II, the G2 rating, NHS, Deloitte and DHL, and the on-premises or cloud option. A buyer FAQ with FAQ markup. The compare pages linked from the home page.",
                  "Sites they like, as the brief suggests: alertmedia.com for an outcome-led hero with proof up front, staffbase.com for navigation built around use cases, linear.app and vercel.com for dark product-showcase sections.",
                  "What they dislike about the current site: a mega-menu with 40-plus links, a generic stock-photo hero, a logo carousel as the only proof, three competing calls to action, and alarmist crisis imagery. It should feel focused and calm.",
                  "The main uses are IT outage alerts, emergency and safety alerts, and compliance or HR announcements."],
        "found": ["alert-software.com earns about 2,915 organic visits a month on 4,821 keywords (Semrush, 2 December 2026). Fourteen of the fifteen biggest pages by traffic are blog posts, and only one money page, /it-alerting, ranks for a term a buyer uses.",
                  "The home page headline is \"Elevate Your Workplace Communications with DeskAlerts Software\", a slogan where the product category should be. Here the promise replaces it.",
                  "The site is not in the top ten for its own name with \"reviews\", and no page carries review markup. The home page shows the G2 and Capterra badges without a score, so no rating appears in this preview.",
                  "No money page carries Service schema; sixty-four FAQs are visible on the page and invisible to search engines. The pages here carry both.",
                  "The pricing page lists three packages and a team-size floor of 100 employees, with no figure. The price anchor the brief asks for needs a number from DeskAlerts.",
                  "The current navigation is a feature-led mega-menu of 40-plus links, which the brief names as a dislike. Here it is six top-level items and a Product menu in four groups.",
                  "The home page says the company has 17 years behind it; the same about page says both more than 700 companies and more than 300 end clients. The preview quotes the years and no customer count."],
        "choose_heading": "Three directions. Your call.",
        "choose_intro": "The words, the pages and the proof are identical in all three. What differs is the register: how plain, how modern, how established DeskAlerts reads. Open each one on your phone, click through the pages a buyer would, and tell us which one feels like DeskAlerts.",
        "choose_reasons": [["If product clarity is the argument", "Showcase: pale blue product frames, rounded cards and a contemporary sans. The alert is the hero, shown on the devices it appears on."],
                           ["If an enterprise procurement read is the argument", "Clean: white, a humanist sans, hairline cards. It reads as the most readable page in a category that is usually dense."],
                           ["If an established, calm voice is the argument", "Press: warm paper and a serif. Editorial and unhurried, which is the opposite of an alarm."]],
        "pick_reasons": [], "pick_change": "",
        "alternatives": [["Quantum Showcase", "The safe one: a contemporary sans, rounded cards, the product images in pale blue frames, the closest to the category's usual SaaS look."],
                         ["Quantum Clean", "The stretch: white ground, a humanist sans, hairline cards, the proof doing the talking with nothing decorative."],
                         ["Quantum Press", "The wildcard: warm paper and a serif. Nobody in alert software looks like this, which is the point for a company that wants to feel calm."]],
        "plan": [["Days 1 to 10", "Choose a direction. Confirm the items under To confirm, above all the price anchor and the product tour. Send the logo as a vector in a blue or single-colour variant. Publish llms.txt and set up the position tracking."],
                 ["Days 10 to 30", "Copy and imagery from DeskAlerts: the demo environment for the tour, the G2 and Capterra scores, the customer count that is right. Name the people who answer for the company on the about page."],
                 ["Days 30 to 45", "Build in HubSpot: theme, templates and every page here, forms routed to a named person, Service and FAQ schema on every money page, LocalBusiness markup for Herndon."],
                 ["Days 45 to 60", "Review rounds, redirects for every URL on the map, the comparison hub rebuilt around the shortlist names, QA on the same gate this preview passed."],
                 ["Days 60 to 75", "Launch with the baseline captured the day before. Reviews requested from users on G2 and Capterra, and the GetApp, Software Advice and SourceForge profiles completed."],
                 ["Days 75 to 90", "Read the results against the 2 December baseline: money pages in the top ten, answer-engine presence, review markup live. Decide the next three articles from what ranks."]],
        "search": {"heading": "Where DeskAlerts stands in search today, and what changes", "intro": "Measured before we touched anything, so the work can be judged against it.", "as_of": "Semrush US database and live HTML, 2 December 2026",
                   "today_stats": [["2,915", "Organic visits a month"], ["4,821", "Keywords ranking"], ["1 of 12", "Money pages in the top ten for a buyer term"], ["0", "Pages with review markup"]],
                   "today": ["Fourteen of the fifteen biggest pages by traffic are blog posts, led by a hospital emergency codes post at 18.69 percent of traffic.",
                             "Only /it-alerting ranks for a term a buyer would type, at position 4 for \"it alerting\".",
                             "No Service schema on the pages that sell, and no review markup anywhere on 354 pages.",
                             "Sixty-four FAQs are visible on the page but invisible to search engines.",
                             "Two of four answer engines barely name DeskAlerts, and none names it in the AlertMedia alternatives answer."],
                   "after": ["A home page that names the category in its headline and carries a five-question FAQ with markup.",
                             "Service schema and marked-up FAQ on all twelve money pages.",
                             "A comparison hub that names SnapComms, AlertMedia, Everbridge and Regroup.",
                             "Review evidence on G2 and Capterra with AggregateRating on the home page once real scores are shown.",
                             "A phone number and a postal address in the markup on every page."],
                   "keep": [["/", "/index.html", "Home: headline rewritten"], ["/pricing", "/pricing.html", "Structured, with a cost FAQ"], ["/compare", "/compare.html", "Rebuilt as a shortlist hub"], ["/it-alerting", "/solutions/it-outage.html", "The one money page that ranks today"], ["/desktop-alert", "/services/desktop-alerts.html", "Redirect"], ["/blog", "/blog.html", "Kept"]],
                   "note": "Every URL that exists today gets a permanent redirect, tested individually at launch. Rankings and traffic depend on the market; the 30, 60 and 90 day reads are against this baseline."},
        "confirm": ["The headquarters. The site footer, about page and contact page give ToolBarStudio Inc., 205 Van Buren Street, Suite 120-039, Herndon, VA 20170. The brief's search analysis says DeskAlerts is a New York company, and the brief lists the city as \"erndon\". The preview uses Herndon, Virginia. Which is right?",
                    "The price anchor. The brief asks for a visible \"from $X per year\". The pricing page gives three packages and a team-size floor of 100 employees, and no figure. None appears here until DeskAlerts supplies one.",
                    "The interactive product tour. alert-software.com has no tour. The preview offers a six-step walk-through of how an alert travels; a recorded or sandbox tour needs DeskAlerts footage or a demo tenant.",
                    "The G2 rating. The G2 and Capterra badges appear on the site without a score and the search analysis captured none. The preview shows the badges' names only. Send the current scores and the review counts.",
                    "SOC 2 Type II. The site says the audit is completed and the report is available under NDA. We have not seen the report or its date. Confirm the wording.",
                    "Customer counts. The about page says both more than 700 companies and more than 300 end clients. The preview quotes neither. Which is right, and what is it as of?",
                    "Customer logos. Deloitte, NHS, Roche, The Savola Group, KPMG, Raiffeisen Bank, DHL and Fujifilm are shown as the home page shows them. Confirm each may appear on the new site, and that the NHS mark is shown correctly.",
                    "The logo. The SVG on the site is grey type with a green mark. The brief keeps blue and drops green, so a blue or single-colour variant is needed. Ask for the vector and a dark-ground version.",
                    "Product imagery. Every product image is from alert-software.com and shows a green sample company mark. They can be redrawn in blue; tell us whether to.",
                    "Testimonials. Five are used verbatim from the home and testimonials pages. Confirm the named people and companies may appear on the new site.",
                    "Case studies. Six titles are listed and link to alert-software.com. The preview does not reproduce their metrics; none are quoted.",
                    "People. The site names no leadership or team. The about page here names none, so the entity check on people will not pass until two or three names, titles and LinkedIn addresses are supplied.",
                    "Hosting claim. The site says cloud or on-premises. We have not confirmed whether the cloud option is hosted by DeskAlerts or by the customer.",
                    "Languages. alert-software.com has German, Spanish and French pages. The preview is English only; the three other languages are a separate scope.",
                    "The dark sections the brief asks for. The preview keeps the product shots in pale frames, since the images supplied have transparent backgrounds with a light bias. A dark treatment needs the screenshots at a larger size."],
        "footer": "Prepared for DeskAlerts. Nothing here is live or indexed. Every product image is from alert-software.com; nothing is generated. Facts we could not source are listed under To confirm.",
    }
    return {"client": CLIENT, "slug": "deskalerts", "domain_hint": "alert-software.com", "brand": brand, "schema": schema, "nav": nav, "pages": pages, "pitch": pitch}


if __name__ == "__main__":
    data = build()
    with open(OUT, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"wrote {OUT}: {len(data['pages'])} pages")
