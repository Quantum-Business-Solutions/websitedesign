# Choice to HubSpot: the plan for 20 minutes instead of several hours

Goal: once a client picks a direction, the page set lands in their HubSpot as drag-and-drop modules, editable inline, with little hand work.

## Where we are

The previews are static HTML written by `scripts/preview*.py` (about 105 section types). The nine HubSpot themes (`themes/source/*`) ship about 60
modules each. `python3 scripts/hubspot_coverage.py --all` maps each home-page section type to the module that carries it. It is an estimate (a
"tabs" section mapped to `feature-split` still needs a person to check the fields), but it sizes the work:

| Build | Home types with a module | New modules needed |
|---|---|---|
| DeskAlerts, Astor, Tellabs | 100% | none |
| IMS | 93% | map |
| Image 2000, Nexus, Kelly | 84% | hotspots, story3d, map (Kelly also model3d) |
| Ramtech | 80% | explorer, routes, tracks |
| DMP | 75% | explorer, dwbuilding, showcase3d, portal |

So most of a first-pass directions page can already become modules. The gap is the showpiece modules (maps, hotspots, 3D) and the wiring.

## The slices, in order

1. **Coverage on every build (done).** The report above; run it before a client picks so the cost of each direction is known.
2. **Content to module fields.** For each mapped pair, a field map: content key to module field (heading to `headline`, items to repeater rows). One map file per module,
   written once, reused by every client. This is the main piece of work: roughly 60 small maps.
3. **A page writer.** Takes `content.json` plus the chosen direction and writes `layoutSections` through the CMS API with the modules in order
   (the `qbs-atlas-page-builder` skill already encodes the clone-and-mutate pattern, the `dnd_area` rule and the atomic publish). Uses the client's
   token (`CLIENT_HUBSPOT_TOKEN`), never the OAuth connector. Propose-then-confirm before any write.
4. **Brand fields.** Accent, ink, type and geometry as theme fields (`process/../themes/architecture.md`), so one theme serves the chosen direction.
5. **The showpiece modules.** Build the missing ones from the list above, a few at a time, starting with the ones that recur (map, hotspots, story3d).
6. **A parity check.** Screenshot the HubSpot page and the preview at 1280 and 390 and compare, as the gate already does for the preview.

## What this needs from you

- A decision on which client goes first. Kelly is already being built by hand in their own HubSpot; it is the best source of truth for the field maps.
- A client portal token for the first write (not the QBS portal), supplied as `CLIENT_HUBSPOT_TOKEN`.
