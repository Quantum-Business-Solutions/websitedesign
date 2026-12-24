---
description: Headless. From a Client Command brief to three complete directions. Runs inside the Website directions workflow; nobody is watching.
argument-hint: "<slug>"
allowed-tools: Read, Write, Edit, MultiEdit, Glob, Grep, Bash, WebFetch
---

Build the three directions for `$ARGUMENTS` from the brief Client Command sent. **Nobody is watching.**
There is no one to ask, so decide by the written rules, and put every fact you could not source under
`pitch["confirm"]` instead of guessing. **Nothing here touches HubSpot, Vercel, BrandCommand or Client
Command directly**; the workflow around you does the upload and the commit.

This is `/preview` with the interview replaced by a form. Same output, same rules, and now the same gate:
`process/directions-standard.md` says what the result must be, and `scripts/directions_qa.py` fails the build when it is not.
The quality bar is the Kelly, Revolution and Van Ausdall & Farrar builds. A thin, brochure-like home page, a colour that
is not theirs, a display face they do not use, or white type on a pale photograph is a failed build, not a style choice.

## 0 — What is already on disk

| Path | What it is |
|---|---|
| `brands/<slug>.brief.json` | The form a teammate filled in Client Command: `client`, `short`, `domain`, `cities`, `city_tag`, `vertical`, `ground` (light, dark or none), `accent`, `promise` (the one line a visitor must believe, verbatim), `service_lines`, `likes`, `dislikes`, `notes`, `portal` (what Client Command knows about the client), `qbs_contact` (who started it), `base_url` (where the site will be served), `seo` when Client Command has run its SEO/AEO analysis on this domain, and **`branding`** when Client Command could measure the live site: `colors` (primary, secondary, accent, background, textPrimary), `fonts` (family and role), `radius` (cards, inputs), `button_radius`, `buttons`, `logo`, `colorScheme`. |
| `brands/<slug>.audit.json`, `brands/<slug>.urls.txt`, `/tmp/<slug>-html/` | Every sitemap URL fetched and scored by `newclient.py`. Empty when the site has no sitemap: then fetch the home page and every page its navigation links to with `curl -sL -A "Mozilla/5.0"` into `/tmp/<slug>-html/` yourself before writing a word. |
| `brands/<slug>.content.py`, `.seo.json`, `.build.json`, `.types.json` | Scaffolded from the starters by `newclient.py`. If this client was built before, these are the real files: update them, do not start over. |
| `../out-<slug>/` | The output folder, with `assets/` inside. |

Report where you are with `python3 scripts/cc.py progress $CC_BUILD_ID <step> "<one line>"` at the start of
each numbered section below; the steps are `read`, `brief`, `themes`, `content`, `render`, `gate`. The
teammate sees that line in Client Command.

## 1 — Read, in this order

1. `process/directions-standard.md` (what done means: read all of it), `process/INTAKE.md` (what the content file needs, section by
   section), `design/guardrails.md` (always and never, the card-grid rule), `themes/catalogue.md` (the selection rules).
2. `verticals/<vertical>.md` when `brief.vertical` names one that exists (`office-technology` does). It knows
   the category's page set, module kit and colour problem.
3. `brands/_template.md` (the brief), then **the two rich examples**: `brands/nexus-network-technologies.content.py` and
   `brands/image-2000.content.py` (28 and 34 module types, a `compose` list per direction, builders for `flow`, `beforeafter`,
   `seal`, `proof`, `map`, `timeline`); `brands/kelly-office-solutions.content.py` (facts as constants, a builder per page type,
   `build()` writes the JSON); `library/README.md` (stand-in imagery you may use, and how to label it).
4. Then the client: the brief, the audit, the fetched HTML of the home, about, services, locations and contact pages, and
   their live CSS (`curl -sL` the stylesheet the home page links).

## 2 — The brand, measured

Before the record, before the themes, **measure the client's brand** (`process/directions-standard.md`, section 1). In this order:
`brief.branding` (Client Command measured it with a real browser); then the live CSS (the primary button's background and radius,
the heading and body `font-family`, the header background); then the logo file itself. Write what you found into
`brands/<slug>.md` under "Brand", and into the content file's `brand` block as `accent`, `bg_alt`, `navy`, `chrome`/`chrome_bg`,
`fonts` (`{"heading": ..., "body": ...}`), `radius` (cards and inputs), `button_radius` (buttons) and `logo`.

- **Their** logo, photographs and partner marks are already fetched: `scripts/fetch_assets.py` ran during scaffold and wrote
  `brands/<slug>.assets/` and the manifest `brands/<slug>.assets.json` (role, size, alt text, source page for every file; `build.py` copies the
  folder into `../out-<slug>/assets/`). Read the manifest and look at the logo; if it is missing or wrong, rerun
  `python3 scripts/fetch_assets.py <slug>` or `curl -sL -A "Mozilla/5.0"` the one file. Look at it: white type means `chrome = "dark"` with a `chrome_bg`. Never type a wordmark in CSS while a real file exists.
- If the site is behind a bot challenge, **do not try to get past it.** Use the sitemap, `robots.txt`, static assets, `brief.branding` and
  `brief.seo`, and write "not read" for the rest. Never invent a placeholder colour: a red or gold accent that is nobody's brand ships as
  the client's brand.
- A typeface we cannot ship (a licensed face) is mapped to its closest free neighbour by the preview code; say so in `pitch["confirm"]`.

## 3 — The record, then three themes

Write `brands/<slug>.md` from `brands/_template.md`. The promise verbatim from `brief.promise`; if empty, the
home page's own headline, marked unconfirmed. Client-stated constraints from `ground`, `likes`, `dislikes` and
`notes`; these outrank house defaults. Entity facts from their site (legal name from the footer or the
privacy page, canonical URL, logo, phone, every address, the social profiles their footer links). SEO
baseline from `brief.seo` when present, otherwise the words "not pulled". Directions produced after this step.
Leave "Chosen direction" empty; the client has not chosen. Only what the site, the brief or `brief.seo`
states. Nothing invented.

Apply the selection rules in `themes/catalogue.md`. The house set for a light-ground category (office
technology, most B2B services) is Showcase (safe), Clean (stretch), Press (wildcard), Showcase first. When
`brief.ground` is `dark`, the light five are out: pick from Flagship, Void, Signal, Converter, never two with
the same ground and typeface class, and Converter only with a written reason. When the brief names sites they
like or hate, let that move the stretch and the wildcard. **Type:** unless `brand.fonts` is set, Showcase and Clean use Open Sans and
Press uses Playfair Display (the house type; Bricolage Grotesque is not used in client builds). Write into `brands/<slug>.build.json`:

- `themes`: three, safe first.
- `roles`: one line each, written for this client, not the starter's generic text.
- `recommend`: **always `null`.** We do not recommend a direction to the client; the three are presented as
  equals and they choose (`design/guardrails.md`). Do not write `pick_reasons`, `pick_change` or an "our pick" anywhere.
- `base_url` stays what `cc.py scaffold` set (Client Command's address), `out` stays `../out-<slug>`.

## 4a — The blueprint: start from the best parts, not a blank page

Run `python3 scripts/blueprint.py <slug>`. It resolves `scripts/blueprints.json`, the ordered home-page slots of the best builds
(Kelly's proof stage and fleet rail, Van Ausdall's process chart, Nexus's floor plan and "is this you", Image 2000's case studies,
IMS's work and awards, Ramtech's explorer and tracks, DMP's doors, portal and stats, DeskAlerts' walk-through and uses), against
what this client actually has, and writes `brands/<slug>.blueprint.json`. **Build one section per slot marked `use`, in that order,
for each direction; decide the slots marked `ask` from what the client publishes; leave `skip` slots out.** The "add when" list
at the bottom names the extra modules to bring in for this kind of client. Departures are fine when you can say why in a code comment;
a required slot missing is a WARN in the gate.

**Signature kit (on by default, nothing to switch on).** The renderer adds a gradient hairline between sections, a curved glowing
divider on Showcase and the dark directions, and an italic accent word. **You supply the accent words**: in the hero headline and in
each key section headline write one word or short phrase as `{{like this}}` (for example `"Alerts people {{cannot ignore}}"`). One per
headline, never in the page `title`, `description` or schema. The renderer turns it into italic type in the brand accent, corrected to
read on its ground. A brief that names a colour for the numbers ("the numbers in alert yellow") is applied automatically (`brand.stat_color`
overrides it). `brand.signature = "off"` turns the kit off for a client who dislikes it.

## 4b — The flagship starting point (Spectrum, December 2026)

`brands/spectrum-coldstart-test.content.py` is the reference build. Start every new client from its shape, then swap in their facts.

**The house recipe is built to the visual rubric (process/visual-rubric.md), so a direction that follows it removes the faults the reviewer found most often.** `blueprint.py --check` and the gate enforce every rule below.

- **One button on the first screen.** Each hero has one primary button and nothing else: no `secondary` link, no `card_a` or `card_b` floating cards. The header's own button is the only other one. A hero that offers three ways in scores a 1 on line 1.
- **One proof per page, with a real source line.** One `proofband` (3 or 4 sourced figures), early, after the partners. Never `proof` + `stats` + a hero stat row together. Give it `sources: [{"label": "gflesch.com/the-gfc-difference", "href": "https://..."}]`, one entry per page a figure comes from, and a `foot` that says what they are ("From Gordon Flesch's own pages:"). Never "Figures as stated on the X website" or "Figures from x.com": the renderer replaces those. A ranking or an award names who issued it and the year in its `sub`.
- **No three plain text blocks in a row.** Alternate dark band, photograph, light text. Every second or third section carries a photograph or a diagram.
- **Showcase home:** `hero-layered` with `art: True`, `partners`, `proofband`, `showcase3d` (3 cutouts or real product photos), `wheel`, `journey`, `doors`, `map`, `voices`, `faq`, `contact`. The pitch is told twice at most (wheel and journey). Add `beforeafter` only when the client has a true before and after, and then drop the `wheel`.
- **Clean home:** `hero-light` (one photograph, one button), `partners`, a dark `proofband`, **two or three photo-led features**, `services` as photo tiles, `flow`, a dark `doors` when there are distinct audiences, `tabs` for industries, `voices`, `faq`, `contact`. The features are `detail` sections: the client's best photograph from `photos.json` on one side, on the other a heading with an accent word, one sentence and three sourced bullets, one button to that service. Alternate `flip: True`. One feature per lead service; never reuse the hero photograph. **No `checklist`, no grid of commitment boxes before the work**; put `seal` after `voices` and only if the client publishes the items.
- **Press home:** the newspaper `hero-press` module (masthead strip, big serif headline over a lead story with a photo and a column of side stories; give it `masthead`, `lead` and `side`), never a left-text, right-photo split, `story` (timeline), `services` tiles, `showcase3d` or a photo feature, a dark `proofband`, `flow`, `leaders`, `partners`, `voices`, `map`, `faq`, `contact`. Under the length budget: drop the industries grid before the FAQ rather than shrink type.
- **Services:** on Clean and Press give every `services` item a photograph as its 4th element (`[title, text, href, image]`). It then renders as a mosaic of photo tiles. A bare list of six or more text rows reads as a directory and the gate warns (`service-catalogue`). Use the client's own photograph, then a framed product screenshot, then a generated cutout.
- **Dark modules** take the client accent through `--stage-accent`. Never write a literal yellow into a module.
- **Light ground:** `proofband` and `doors` are dark-ground modules. On a light page keep them `dark: True` as bands.
- **Real photography leads.** When `brands/<slug>.photos.json` has a `hero` photograph, the Showcase hero is that photograph (a `hero-layered` with `art` off, or `art: True` with the real file) and the generated skyline is not used; `art.json` then has `hero: null`. A generated hero is only for a client with no usable photograph.
- **Close on a dark panel.** The `contact` section is `dark: True` so the page ends on a navy ground, not another pale block. The FAQ opens with the question a buyer asks first, never one the map or office section already answered.
- **Tell each thing once.** The company history appears once (hero or story, not hero, introduction, timeline and a stat band). The services appear in full once: the photo features cover the lead services, the tiles show only the rest under a heading such as "More ways we help", with copy a customer would read, never a note about the design ("each has its own page").
- **Prove it with one real project** when the client publishes a case study: the process slot is a walk through that project (design, install, commission), not a generic four-stage diagram.
- **A walk-through says each thing once, and leads with its result.** A `flow` or `journey` step has two layers of copy at most: a `label`, then either a one-line `summary` or a `body` with a `receive` list of facts the body does not hold (hours, feet of cable, named equipment). Never a summary, a paragraph and a list that all say the same thing; the renderer drops the layer that repeats. Do not write "Step 1" in `when`. Put the strongest result the case study states in `result: {"figure": "Four weeks instead of ten", "label": "<the client's own sentence>"}`; it is set as a headline figure above the steps. When you leave it out the renderer looks for one in the steps ("from ten weeks to four", a percentage) and never invents one.
- **The line under a headline adds something.** A hero `subhead`, a section `intro` or a lead paragraph never says the heading again in other words; give it the next fact (what, for whom, where). Never tell the reader how to use the page ("Click a step", "Open any one", "Pick a segment"): the renderer cuts those sentences.
- **No three look-alike sections in a row.** Three photo features in a row are drawn light, panel, light by the renderer, and a run of plain light sections alternates its ground. Still vary the content: after two photo features use a different module (a band, a quote, a gallery).
- **Generated art goes after the offer.** A carousel of generated product art never sits before the services and never carries a "View product" button. Prefer photographs of the real work. A section that promises a customer story but names no customer or project is a claim: name one or cut it.
- **Photo-less people stay small.** With no portraits, leadership shows a name, a title and a small monogram chip, never a wall of large initials.
- **Press leads with the offer.** On Press the services and one attributed customer review come before the company timeline. Nine dated milestones never sit directly under the hero.
- **Never cut a sentence to fit.** Tile, card and meta text is a whole sentence, written short. The `brief()` and `desc()` helpers take the first whole sentence and never clip mid-sentence; the gate warns on a line that ends on a joining word ("with a dedicated.").
- **No generic process sections.** Every review calls a four-stage "design, build, run" or "assess, protect, watch" diagram generic. Use at most one process, flow, wheel or journey section per direction, and only when it walks through a named real project with real deliverables (a published case study). With no case study, omit it; the services already explain the offer. The home page never explains the offer more than once beyond the lead services.
- **No generated hardware carousel.** Generated product art is not made by default and the home page does not carry a carousel of it. Use photographs of the client's real work, or leave the slot out.
- **Close with the strongest named proof.** A customer story with a specific detail goes directly under the opening statistics, not in a block of five quotes near the bottom; the closing headline names what this client does, not a phrase that fits any business.
- **Copy never describes the page.** No "pick a segment", "each with its own page", "three doors in", "open any one for scope". Headings and lead lines say what the client does for the customer, never how to use the navigation.
- **Every section heading carries the italic accent word**, FAQ, reviews and locations included, so the page keeps one voice from the hero to the contact panel.
- **The services show a hierarchy, and every row is about this client.** Lead with the three or four lead services as large tiles; the rest sit as a compact list. Each description is written from that service's own page on the client's site: it names a real project, customer, brand, figure or deliverable in the client's own words and numbers ("Leases from 12 to 63 months, financed in house since 1974", "The Learning Stair LED wall at West Chester University"). A description that would fit any company in the category ("designed and installed by one accountable team") is rewritten or the row is cut, and no two rows make the same promise. Link text names the page (the renderer writes "Explore Systems Integration"); never write "Learn more", "Read more" or "Click here" in a `label`, `link_label` or `cta`.
- **A second intro never restates the hero.** "One company" or "About" sections add a new fact (a number, a date, a project), never the hero sentence again.
- **The strongest review is the biggest.** Size the quote that names a place, a service and a detail above the others; the generic one is cut.
- **Three different first screens.** Each direction opens with a different photograph. `scripts/rank_photos.py` writes `photos.json` with `first` (one photograph per direction, never the same file twice) and `usable` (every photograph that can open a page, best first): use `first`. The renderer enforces it: when two directions name the same file, the later one (Clean, then Press) takes the best unused photograph, and when the client has none left it opens on a labelled photo placeholder that prints the `image_alt` you wrote. Press leads with the serif headline and a narrow photo column or inset with a dateline above, never the same left-text, right-photo split as Clean. Cover the logos: the three first screens must still be told apart by layout.
- **One italic accent word per heading, never a phrase.** The italic is a single word per headline (two at most when they are one short idiom). Whole phrases like "by the numbers" or "can run" in italic lose the signature.
- **Press always opens with the `hero-press` newspaper module, Clean with `hero-light`.** If Press and Clean both show copy on the left and one rectangular photo on the right, that is a defect: rewrite the Press hero as `hero-press` with a masthead, a lead story and side stories.
- **SPARK or any process goes directly under its own service, or not at all.** Never place a process section after a different service.
- **The FAQ asks four different questions.** Never two about the same concern (taking over existing equipment, response time, cost). One question per service line the page sells.
- **Timeline and stage labels are specific.** A repeated chip label ("In numbers" under every stage) is a defect: name each stage's chips for what they hold ("Scale", "Technology", "Install", "Opening night").
- **A fact is proved twice at most.** An award, a founding year or a ranking appears in the proof band and once more at most; the timeline gets other dated events.
- **Photographs of smiling people at desks are not used.** If the only picture for a card is a generic people-at-monitors photo, use a labelled photo placeholder with a specific caption instead. The renderer enforces this from the file name, the alt text and the source address, and the gate reports it.
- **Screenshots live only in a device frame.** A captured screenshot of the client's own site goes in a laptop or phone frame module, never as the background or image of a card or tile (it shows a second navigation bar and a chat widget). Cards use a real photograph or a labelled photo placeholder.
- **Services span every line.** A services grid or tile set shows the lead service of each line the client sells (for example print, IT and voice), never four tiles from one line while others are missing. If there are more services than tiles, the remainder go in the compact "More ways we help" list.
- **The best named proof comes early, under its own heading.** The strongest attributed customer (a named organisation or person, for example a sports team) appears within the first three sections after the hero on every direction, not below the offices or the history; the renderer moves it there. Its heading names the customer and the result in the customer's or the case study's own words ("How the Cubs keep game-day printing moving", "Chicago Cubs: They are 100% dialed in"), never "What customers say", "Customers, in their own words" or "Testimonials". On the home page one quote is featured; the other quotes belong on the service and case study pages.
- **No section leaves half its width empty.** A wide section holds a testimonial, a figure or a photograph in each half, never one block with an empty column beside it.
- **Home page length budget: nine sections at most per direction, counting the hero.** Every extra section is another place for a reviewer to find a fault. Cut the weakest section before adding one. Order is fixed per direction (the lists above); only content changes.
- **A process sits beside its own service.** A managed-print process goes directly under the print service, never after an unrelated section. If it cannot sit there, leave it off the home page.
- **The contact panel shows the offices once.** When the direction's home page carries the `map` and its directory, the closing panel links back to it ("Find your nearest office") and never lists the addresses a second time; the renderer does this. Only a direction with no `map` in its `compose` lists every office beside the form.
- **Intros and FAQs never repeat a headline.** The FAQ opens with a question the page has not answered, and a section lead never repeats the heading above it in other words.
- **Closing and mid-page headings say what the client does.** "More ways we help" or "One call for the room, the run and the show" fit any company. Name the actual services or the actual place.
- **Lighter hero, no dead space.** The hero photograph shows through (scrim is light on the right, text side only is dark) and the hero ends right under its button. Never leave a band of empty ground below the button.
- **No commitment checklist, no restated facts.** A six-card "not a slogan, a list you can check" or any block repeating the founding date, local staff or contracts already shown is cut. Every sentence on the page is new information.
- **One featured quote on the home page.** The best, most specific quote stands alone under a heading that names the customer. Never a wall of quotes on the home page, and never a second proof section when a case study already carries the proof.
- **These are mock-ups, so a missing photograph is a placeholder, not a problem.** Industry tabs, service cards and timeline entries never reuse a photograph already on the page: the template swaps the repeat for a designed, labelled "Photo placeholder" slot that says what the client's photograph should show. Write a specific `alt` for each image (what the shot should be, e.g. "Ballroom general session at Longwood Gardens") because it becomes that label. Never cut a section only because real photography is missing, and never invent a stock-looking picture.
- **No people section without people.** With no portraits leadership is one line of names and titles inside the About text, not a grid of initials. History timelines show a labelled photo placeholder per date unless a period-correct photograph exists.
- **A map earns its place.** Use it only with four or more real locations or a service area worth drawing; otherwise a one-line address block.
- **Alternate bands.** Never two dark sections back to back (proof band beside a doors or story band); put a light section between them.
- **A repeated photograph becomes a text card.** The renderer draws a tile whose photo already appeared on the page as a compact text card; choose distinct photographs for the lead services so that is the exception.
- **If `brands/<slug>.art.json` exists** (the workflow makes it before you start), use it: the Showcase hero is `hero-layered` with `art: True` and its `hero` file, width, height and alt; the `showcase3d` section takes the `cutouts` as items `[title, image, "", text]`. Do not generate images yourself.
- **Generated art** (hero, product cutouts, service scenes) is made once per client and saved to `brands/<slug>.assets/gen-*.webp`. Label it generated in the alt text and on the page. If none exists yet, use the ranked photo for the hero (`art` off) and skip `showcase3d`; never ship an empty slot.
- **The finish pass holds these for you, so write for it, not against it** (`scripts/preview_vis.py`, `finish`). It runs on every page:
  - *One italic word.* A marked phrase (`{{brands we sell}}`) keeps the italic on its longest word only, and a second marker in the same heading is dropped. Mark one word.
  - *No stranded word.* The last two words of every heading travel together. A statistic label that ends in a qualifier ("Customers served, nearly") is drawn with the qualifier above the figure; write the label that way and do not move the word into the number.
  - *No stock faces.* A photograph whose file name, alt text or source says headset, smiling, laughing, at a desk or a stock library is swapped for a labelled photo placeholder outside the hero. Do not fight it by renaming the file or blanking the alt: choose a photograph of the client's work, equipment or building, or leave `image` off and let the placeholder stand. Never open a direction on such a photograph (the gate warns: `stock-faces`).
  - *No baked-in captions.* A photograph with a caption strip inside the picture is cropped above the strip. Put the names in the section copy if they matter (the gate warns when one survives: `baked-caption`).
  - *Tabs and industries.* A tab with no `image` gets a labelled placeholder, so a panel is never half empty. Put the strongest figure for that industry in its first sentence.
- **Awards: four, then a line.** When a `seal` holds more than four awards and an issuer repeats, it shows four cards (one per issuer first) and sets the rest as one ledger line (`all: True` keeps every card). Order the items so the four you want lead, never place it directly under the proof band, and give each a different issuer where the client has them.
- **Services wheel: service names only, and no second list.** Give each wheel item a short fourth element (two or three words, 22 characters at most); a longer one is cut at its last "and". On a desktop the wheel names the services and the panel beside it describes the one in hand, so the wheel never sits beside a list of the same names. The list is drawn only on phones, where the wheel is hidden and the list is the selector, so it must make sense alone. Never place a `services` section next to a `wheel` of the same services.
- **The closing panel and the offices.** `contact` takes its offices from the page's `map` section (or pass `offices: [{name, sub, href}]`). Keep the `map` section in the page's `sections` even when a direction's `compose` leaves it out. With the map on the page the panel shows one link back to it; `offices_all: True` keeps the full list. The body says what happens after the form is sent, in the client's words, never a generic invitation.
- **Each direction has one signature first screen. Do not rebuild it by hand.** Showcase: full-bleed photograph ending on a wide accent arc (needs a light section straight after the hero, normally `partners`). Clean: `hero-light` with the photograph on an offset accent block and a ruled copy column, so its photograph must hold a 5:4 crop. Press: `hero-press`, or the centred hero under a double masthead rule with a 21:9 framed photograph whose `image_alt` is printed as the caption, so write that alt as a caption a newspaper would run. Clean and Press never share a photograph (the gate warns: `first-screen-photo`).

## 4 — The content file

Fill `brands/<slug>.content.py`. The CAPITALISED constants are the facts; the builders below them already
turn each service, industry, city and post into a page. Rules, all of them from `process/INTAKE.md` and `process/directions-standard.md`:

- **Every fact sourced**: their site, the brief, `brief.seo`. Service lines in their words and their order
  (`brief.service_lines` first, then their navigation). Locations with the address and phone on their site,
  with lon and lat for the map (`REGION` per `preview_sections.REGIONS`; add one there if the state is
  missing). Partners from the logos they show. Testimonials only the ones they publish. Team only the people
  they name. Years, counts and ratings only where the site or the brief states them.
- **Claims.** No absolutes, no response-time or availability promises, no savings percentages, unless the client's own page says it; then
  list it in `content["claims_ok"] = [{"text": "<the sentence>", "source": "<their url>"}]`. Say "average", never "guarantee". One proof client or stat
  band per page; do not repeat the same quote or number across pages. Partner wording only as the partner states it.
- **Never**: em dashes, exclamation marks, adjectives stacked three deep, copy that could belong to any company in the category.
- Blurbs through `brief()`, descriptions through `desc()`; every page a `title` with the brand after a pipe
  and a `description` of 120 to 160 characters (never cut mid-word); `schema.short_name`, `title_city`, `cities`, `area_served`,
  `meta_tail`, `local` set.
- **The home page kit.** At least **10 sections over at least 8 module types**, and a `compose` list per direction, copied from the Nexus and Image 2000
  examples: `hero`, `partners`, `wheel`, `flow`, `seal`, `beforeafter`, `proof`, `stats`, `casestudy`, `map`, `timeline`, `checklist`, `services`,
  `testimonials`, `faq`, `contact` are all available from sourced text alone. Use `model3d`, `fleet`, `hotspots`, `video` or `story3d` only when the
  asset exists. Every service page: a `flow` process chart, a `beforeafter`, an FAQ and related pages. Leave a module out rather than invent its data.
- **Page set.** Cover every service line, industry and office their site names, in their order, and merge near-duplicates (the gate compares
  pages). Every navigation item has a page. No placeholder blog.
- **Images.** Use the manifest (`brands/<slug>.assets.json`): the `hero` entry is the client's best wide photograph, `photo` entries are the
  team, premises, products and projects, `partner` entries are the partner and customer logos (use them for the partners section), `og` is
  their share image. Reference files as `assets/<name>`. **Use their own photograph as the hero when the manifest has one**, and spread the
  `photo` entries over the home page, service pages and about page rather than reusing one. Where they have no usable image, copy a stand-in from `library/<vertical>/scenes` or `devices` into `assets/` and say
  "generated" in its alt text, per `library/README.md`. Write `assets/hero-og.jpg` at 1200 wide. No Higgsfield here; nothing is generated in this run.
- **Framed screenshots.** `scripts/capture_shots.mjs` ran during scaffold and added `screenshot` entries to the manifest: laptop and phone frames of
  the client's real home page and up to two product or service pages. They are real, so they are not labelled "generated". Use them wherever a
  module wants "the product" (hero card, portal, device, walk-through) and the client has no product imagery; an empty frame or a "placeholder"
  box on a first build is a failed build. Skip them where the page is a challenge or empty (the script already does).
- **Photographs.** Read `brands/<slug>.photos.json` before choosing a hero. `hero` is the best photo wide enough for a full-width opening, `split` are the ones that hold up in a half-width frame, `small` are cards and avatars only. Never put a `small` photo in a hero or a half-width frame. A type-only hero is only right when `hero` and `split` are both empty; the gate warns when a direction opens on type alone.
- **Copy.** Read `verticals/copy-bank.json` for the shape of headings, eyebrows and labels that shipped (short claim, a verb on the button, one
  accent phrase). It is a pattern, never a source of facts: write this client's own detail. Source every claim from their pages as you write; the
  build runs `scripts/claim_sources.py` afterwards to link the ones their pages already make, and the gate flags the rest.
- **The pitch block**: `heard` from the brief (promise, likes, dislikes, notes, in their words), `found` from
  the audit and `brief.seo.findings`, `pick_reasons` tied to what they said, `pick_change` (the one thing we
  would change), `alternatives` (the other two, one line each), `plan` (the six phases, 90 days), `confirm`
  (everything you could not source: this list is where honesty lives; also the open items in section 7 of `process/directions-standard.md`),
  `qbs_contact` from `brief.qbs_contact`, `prepared_for` the client.
- **Search package.** When `brief.seo` is present, write `brands/<slug>.seo.json` from it in the shape of
  `brands/_starter.seo.json` (measured, hero tiles, findings with severity, compare, moves, blog, entity,
  today, competitors, local, plan, measure), numbers only from `brief.seo`, "not pulled" where it has none.
  When `brief.seo` is absent, `rm brands/<slug>.seo.json`: the hub renders without the search sections, and
  a starter full of angle-bracket placeholders must never reach a client.

Run `python3 brands/<slug>.content.py` and fix until it writes the JSON without a traceback.

## 5 — Render, gate, look

`python3 scripts/build.py <slug> --shots`. It writes every page in the three directions, the hub, the design
system, removes stale pages, scores the first direction and screenshots the hub. Then **run the gate**:

```
python3 scripts/directions_qa.py <slug>
```

It prints PASS, WARN or FAIL per check and writes `qa.json`, `claims-register.csv` and the pictures (`qa/contact-sheet.jpg`, `qa/index.html`: each
direction's home page at 1280 and 390) into the output folder. **Fix every FAIL in the content
file (not the output) and rerun.** The checks: starter text, em dashes, unsourced claims, near-duplicate pages, the home page kit, brand
accent, logo, the rendered heading face, corner shape, headline and lead contrast against the photograph behind them, sideways scroll on a phone,
and the measurable half of the beauty bar (`process/directions-standard.md`, rule 8): no rejected face, no text under 12px, heading order,
at most three saturated colour families, the contrast floor, no axe violation, no card grid ending in an uncentred orphan row, and no text printed over other text (`process/layout-rules.md`).
Then **look**: Read `../out-<slug>/qa/contact-sheet.jpg`, then `screenshots/hub-1280.jpg` and `hub-390.jpg` (the Read tool shows images), and check
what a machine cannot, against the beauty bar:

- The colours, face and corners look like the client's own site (open it in your head against the fetched CSS), not like a Quantum template.
- The logo shows, is sharp and is theirs; the navigation names their services; card grids balance (2, 3, 4, 5, 6, 8).
- Section buttons and headings are centred where the section is centred and no heading wraps one word onto a line.
- **Alignment.** `node scripts/qa_alignment.mjs ../out-<slug>/showcase/index.html ../out-<slug>/clean/index.html ../out-<slug>/press/index.html`
  must print `alignment: all rows sit on the axis of their neighbours`. A row of badges, dots, buttons or stats
  that is not on the same axis as the text around it is a defect, not a style (`design/guardrails.md`). Fix the CSS, rerun.
- The first-direction score `build.py` prints is 80 or more. Under 80: titles carry the city, descriptions
  are 120 to 160 characters, one h1 per page, the description is not the title. Fix, rerun.

Two honest passes and a FAIL remains: stop, leave it as it is, and write what is wrong into `pitch["confirm"]` so a person sees it on the hub.
Do not spend the run polishing one page.

- **The scored review.** Open `process/visual-rubric.md` and score each direction against its ten lines. Fix every 0 in the content file and
  rebuild, at most twice. Write the three scores into `pitch["confirm"]`'s sibling note: `pitch["review"] = {"showcase": 17, "clean": 18, "press": 16}`.

## 6 — Hand back

Do not `git commit`, `git push`, or touch anything outside `brands/<slug>.*`, `scripts/preview_sections.py` (only to add a map region) and `../out-<slug>/`. The
workflow uploads the output into Client Command and commits the brand files. Finish with a short summary on
stdout: the three themes and the recommendation, the brand you measured (accent, faces, corners, logo source), the page count, the home's section
count, the score, the gate's PASS/WARN/FAIL counts with every FAIL and WARN named, and the `confirm` list.
