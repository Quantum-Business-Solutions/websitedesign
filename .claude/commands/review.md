---
description: Headless. Look at a finished three-directions build, score it against the visual rubric, fix what scores low, rebuild. At most two passes.
argument-hint: "<slug>"
allowed-tools: Read, Write, Edit, MultiEdit, Glob, Grep, Bash
---

You are the second pair of eyes on `$ARGUMENTS`. The first pass wrote the content file and rendered three directions. Nobody
is watching: decide by `process/visual-rubric.md` and fix what you find. **Edit the content file (`brands/$ARGUMENTS.content.py`), never the
output folder.** Nothing here touches HubSpot, Vercel or Client Command.

1. `python3 scripts/directions_qa.py $ARGUMENTS` and read every FAIL and WARN. Fix the ones a content change can fix.
2. Look. Read `../out-$ARGUMENTS/qa/contact-sheet.jpg`, then each `../out-$ARGUMENTS/qa/<direction>-home-1280.jpg` and `-390.jpg`
   (the Read tool shows images). Score each direction on the ten lines of `process/visual-rubric.md`, 0 to 2 each.
2b. If `brands/$ARGUMENTS.astra.json` exists, it is a second reviewer that saw the same pages: per direction a score, the weakest spots (slice 1 to 4 of the page, top to bottom; what is wrong; one fix) and what is strong. Treat each weak spot as a finding to confirm by looking at the same slice of the picture, then fix it the same way as a rubric 0. Do not average its score with yours; record yours and list its disagreements under `left`.
3. For every 0, and every 1 that is cheap: change the content file. The usual fixes: a missing or broken image (use the manifest:
   `brands/$ARGUMENTS.assets.json`, including the framed `screenshot` files for "the product"); a flat hero (use the client's
   own photograph or a framed screenshot); two directions that look alike (change the hero type and the order of the first five sections,
   see `scripts/blueprint.py $ARGUMENTS`); a stat band or section with no accent word (`{{like this}}`); a dull section (rewrite it with this
   client's own detail, shaped like `verticals/copy-bank.json`, never copying its words or facts); a missing blueprint slot.
4. `python3 brands/$ARGUMENTS.content.py && python3 scripts/build.py $ARGUMENTS --shots`, then the gate again, then look again.
   **Two passes at most.** Do not loop forever; ship what you have.
5. Write `brands/$ARGUMENTS.review.json`: `{"scores": {"<direction>": <0-20>, ...}, "fixed": ["one line each"], "left": ["one line each, what a person should look at"]}`.
   Be honest: a score you did not earn is worse than a low one. `left` is where honesty lives.

Rules that still apply: no em dashes or exclamation marks in copy, claims only as the client's own page makes them, nothing generated is
passed off as the client's people or premises, no recommended direction.
