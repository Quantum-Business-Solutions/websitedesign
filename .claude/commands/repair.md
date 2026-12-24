---
description: Headless. Repair a three-directions build that is not ready for a prospect, using the readiness blockers and the art director's weakest spots. One pass.
argument-hint: "<slug>"
allowed-tools: Read, Write, Edit, MultiEdit, Glob, Grep, Bash
---

`$ARGUMENTS` was built and reviewed but `brands/$ARGUMENTS.readiness.json` says it is not ready for a prospect. Nobody is watching.
Fix what is listed, then stop. **Edit the content file (`brands/$ARGUMENTS.content.py`) or, for a fault that would hit every company, the
template that causes it. Never edit the output folder.** Nothing here touches HubSpot, Vercel or Client Command.

1. Read `brands/$ARGUMENTS.readiness.json` (the blockers) and `brands/$ARGUMENTS.astra.json` (per direction: score, ten line marks, the
   weakest spots with the page slice and a fix). Work the blockers first, then the lowest line marks.
2. A blocker that a content change fixes (a broken image, a stock-looking photo, a repeated heading, a generic description, two
   directions opening on the same photo): change the content file, following `.claude/commands/directions.md`.
3. A blocker that is a layout or style fault (clipped text, sideways scroll, an underline touching a line, a label colliding): find the
   cause in `scripts/preview*.py`, fix it once there, and run `python3 scripts/regress.py` only if you touched a template (it takes
   about five minutes; run it in the background and read its last line).
4. `python3 brands/$ARGUMENTS.content.py && python3 scripts/build.py $ARGUMENTS --shots`, then `python3 scripts/directions_qa.py $ARGUMENTS`,
   `node scripts/qa_clip.mjs ../out-$ARGUMENTS` and `node scripts/qa_browser.mjs ../out-$ARGUMENTS`.
5. Write `brands/$ARGUMENTS.repair.json`: `{"fixed": ["one line each"], "left": ["one line each, what a person must look at"]}`.
   Be honest: `left` is where honesty lives. A blocker you could not fix goes there.

Rules that still apply: no em dashes or exclamation marks in client-facing copy; claims only as the client's own pages make them;
nothing generated is passed off as the client's people or premises; no recommended direction; no invented numbers.
