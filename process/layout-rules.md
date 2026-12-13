# Layout rules that were fixed by hand on every build

Each rule below was corrected manually on more than one client. They are now applied by the generator and
measured by the gate (`scripts/directions_qa.py`), so a build that breaks one fails before anyone sees it.
Add a rule here the second time you fix the same thing by hand, and add its check to the gate the same day.

| Rule | Applied by | Measured by |
|---|---|---|
| A card grid never ends in a left-hand orphan row. Six is three and three, eight is four and four, nine is three rows of three. A count that cannot split evenly (five, seven) has its last row centred. | `BALANCE_JS` in `scripts/preview_house.py` | `balance-<direction>` |
| A big number or short stat never runs into its neighbour. It wraps inside its own cell. | `HOUSE_LAYOUT_CSS` | `overlap-<direction>` |
| Text never prints over other text. A deliberate overlay (before and after slider) is marked `.pv-ba` or `data-overlay`. | `HOUSE_LAYOUT_CSS` | `overlap-<direction>` |
| The footer and its links never push the phone wider than the screen. | `HOUSE_LAYOUT_CSS` | `overflow-<direction>` |
| Rows of badges, dots, buttons and stats sit on the same axis as the text around them. | `design/guardrails.md` | `scripts/qa_alignment.mjs` |
| Headline emphasis is never drawn in the same colour as its own highlight stroke. | `brand_shape_css` | `emphasis-<direction>` |
| No whimsical display face (Bricolage Grotesque, Fraunces, Instrument Serif) in the first three options. | house type map | `font-<direction>` |

## Still found by eye, and not yet measured

- A stat number in the wrong colour for the ground (DeskAlerts asked for alert yellow on dark; the build used the blue accent).
- Client images missing from a fresh build because they live in the client repo (`brands/<slug>.assets/` is the convention that fixes it).
- A section that is correct but dull. That is a judgment call, not a rule.

## Signature kit

| Rule | Applied by | Checked by |
|---|---|---|
| A gradient hairline sits where one section meets the next | `preview_signature.css` | seen in `qa/contact-sheet.jpg`; `overlap` fails if it ever prints over text |
| Showcase and the dark directions get a curved, softly glowing divider; Clean gets the hairline only; Press and Journal get neither | `preview_signature.DEFAULTS` | contact sheet |
| One italic accent word per key headline, written `{{like this}}`, drawn in the house face's italic and corrected to 3:1 on its ground | `convert_markers`, `script()` | `signature-accent`, `signature-markup`, `contrast-floor` |
| A colour the brief names for the numbers is used for the numbers | `apply_brief`, `css()` | `stat-colour` |
| A generator change cannot make a shipped client worse | `scripts/regress.py` | its baseline, `qa/regression-baseline.json` |
