"""Visual detail pass (final CSS layer and the last markup pass). Loads last. No em or en dashes."""
import hashlib
import html as _html
import json
import os
import re


VIS_CSS = r"""
/* ===== visual detail pass (preview_vis.py): loads last ===== */
p,li,dd,blockquote,figcaption{text-wrap:pretty}
h1,h2,h3,h4,.q-h1,.q-h2,.q-h3{text-wrap:balance}
"""
VIS_CSS += r"""
/* Cutout images in aspect-ratio boxes: percent max-height never resolved, so tall products overflowed and were clipped.
   Absolute + auto margins centres them and makes the percentages resolve against the box. */
.lf-wk-img:not(.cover) img,.pp-nc-m:not(.cover) img,.pp-r-i img,.pp-cn-i img,.mo-fc-img img{position:absolute;inset:0;margin:auto}
.lf-wk-img:not(.cover) img{width:auto;height:auto;max-width:76%;max-height:80%;object-fit:contain}
.pp-nc-m:not(.cover) img{max-width:80%;max-height:84%}
.pp-nc.big .pp-nc-m:not(.cover) img{max-height:86%}
.pp-cn-i{position:relative}
.mo-fc-img{position:relative}
.mo-fc-img img{width:auto;height:auto;max-width:100%;max-height:100%;object-fit:contain}
"""
VIS_CSS += r"""
/* Mega menu panel: same edges as the header content (logo to search), not a fixed 1180 */
.q-header .dw-mega{width:min(1240px,calc(100vw - 80px))}
"""
VIS_CSS += r"""
/* Product hero buttons: ghost buttons were 6px-radius rectangles beside pill primaries; one height, full-width stack on phones */
.lf-ps .pv-btns .q-btn-ghost{border-radius:999px;min-height:52px;padding:0 24px;display:inline-flex;align-items:center;justify-content:center}
@media(max-width:520px){.lf-ps .pv-btns{flex-direction:column;align-items:stretch}.lf-ps .pv-btns > a{width:100%;justify-content:center;text-align:center}}
/* footer legal links share the copyright's left edge */
@media(max-width:480px){.q-footer.dw2-foot .dw2-fl a:first-child{padding-left:0}}
"""
VIS_CSS += r"""
/* condensed header: 84% let hero text show through the logo row */
.q-header.dw-cond::before{background:color-mix(in srgb,var(--chrome-bg) 95%,transparent)}
"""
VIS_CSS += r"""
/* Leadership cards: monogram was absolute, so a long name or title rode up over the initials. Now it is a normal block. */
.p2-lp{justify-content:flex-start}
.p2-lp{min-height:0;justify-content:flex-start;gap:6px}
.p2-lmono{position:static;margin:0 0 12px;width:52px;height:52px;flex:none;border:0;border-radius:50%}
.p2-lmono em{font-size:20px;letter-spacing:0}
@media(max-width:768px){.p2-lmono{margin-bottom:8px}}
/* Timeline entries with no photo: a short band, not a full-height empty card, on phones */
@media(max-width:767px){.pv-tl2 li .img.ph{aspect-ratio:auto;height:64px}}
@media(max-width:768px){.p2-lgrid > li:last-child:nth-child(odd){grid-column:1/-1}}
"""
VIS_CSS += r"""
/* FAQ and section header icon badges sit on the heading's axis (they were hugging the left edge above centred headings) */
.dw2-hbw.c{display:flex;justify-content:center}
/* fast-lane card: an odd last link spans the row instead of leaving a hole */
.pv-lh .fcard.b .links a:last-child:nth-child(odd){grid-column:1/-1}
/* phone footer: link lists in two columns instead of one 2000px column */
@media(max-width:480px){.q-footer.dw2-foot .dw2-fgrid{grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 18px}.q-footer.dw2-foot .dw2-fbrand{grid-column:1/-1}.q-footer.dw2-foot .dw2-fc:nth-of-type(odd){}.q-footer.dw2-foot .q-footer-head{font-size:12.5px}}
"""
VIS_CSS += r"""
/* Tablet 768 to 1024: the systems explorer rail became five tall empty cards beside a squeezed panel. Pill row above a full-width panel instead. */
@media(min-width:768px) and (max-width:1024px){
.ex-grid{grid-template-columns:minmax(0,1fr);gap:16px}.ex-rail li{flex:none;display:block}.ex-rail li .ex-tab{flex:none}
.ex-rail ol{flex-direction:row;flex-wrap:wrap;gap:8px}
.ex-tab{grid-template-columns:auto auto;min-height:44px;padding:6px 16px 6px 8px;gap:8px;font-size:15px;border-radius:99px}
.ex-tab:hover{transform:none}.ex-tab::before,.ex-num{display:none}
.ex-ico{width:36px;height:36px}.ex-ico .ex-ic{width:19px;height:19px}
}
/* Three-up card grids are 215px wide at 768 and broke words; two across until 900, an odd last card spans */
@media(min-width:768px) and (max-width:900px){
.pv-grid-3,.pv-res,.pv-values{grid-template-columns:repeat(2,minmax(0,1fr))}
.pv-grid-3 > :last-child:nth-child(odd),.pv-res > :last-child:nth-child(odd),.pv-values > :last-child:nth-child(odd){grid-column:1/-1}
}
"""
VIS_CSS += r"""
/* phone: the cookie notice sat 18px under the compare tray; lift it above the tray when the tray is open */
@media(max-width:767px){body:has(.p2-tray:not([hidden])) .pp3-cc{bottom:160px;max-height:calc(100vh - 240px)}}
"""
VIS_CSS += r"""
/* phone tap targets: contact email links were 24px tall; chip links get an invisible 44px hit area */
.cd-mail{display:inline-flex;align-items:center;min-height:44px}
.pv-chip-a{position:relative}.pv-chip-a::after{content:"";position:absolute;inset:-12px -8px}
"""
VIS_CSS += r"""
/* decorative glow and mesh layers may extend past the viewport: clip (not hidden, so sticky keeps working) */
body{overflow-x:clip}
"""
VIS_CSS += r"""
/* phones: the fixed Directions pill and sticky bar must never cover the last footer links, and the pill text must hold AA contrast */
@media(max-width:640px){body:has(.pv-switch-m) .q-footer{padding-bottom:calc(140px + env(safe-area-inset-bottom,0px))}
.pv-switch-m summary{color:#fff}}
"""

VIS_CSS += r"""
/* Leadership with no portraits: one even grid of compact cards (monogram chip, name, title). No oversized lead card, no wall of initials. */
.pv-dark .pv-lead{grid-template-columns:repeat(3,minmax(0,1fr))}
.pv-dark .pv-lead .q-card,.pv-dark .pv-lead .q-card:first-child{grid-column:auto;flex-direction:row;align-items:center;gap:16px;min-height:0;padding:18px 20px}
.pv-dark .pv-lead .av,.pv-dark .pv-lead .q-card:first-child .av{width:52px;height:52px;border-radius:50%;font-size:19px;letter-spacing:0;flex:none}
.pv-dark .pv-lead .q-card:first-child h3,.pv-dark .pv-lead .q-card h3{font-size:19px}
.pv-dark .pv-lead .q-card:last-child:nth-child(4n){grid-column:auto}
@media(max-width:900px){.pv-dark .pv-lead{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.pv-dark .pv-lead{grid-template-columns:1fr}}
"""
VIS_CSS += r"""
/* the same compact monogram on the light grounds (Clean, Press) */
.pv-lead .q-card .av{width:56px;height:56px;font-size:20px;flex:none}
.pv-lead[style*="--cols:2"] .q-card{grid-template-columns:56px 1fr;padding:18px 20px}
.pv-lead[style*="--cols:3"] .q-card{grid-template-columns:56px 1fr}
"""
VIS_CSS += r"""
/* a tile whose photograph already appeared on the page: a tight crop of another part of it */
"""
VIS_CSS += r"""
.pp-num{padding-right:.1em}
"""
VIS_CSS += r"""
/* zoomed service-area map: pins and type keep their on-screen size, a faint graticule and the main road give it geography */
.pv-map-svg[style*="--mk"] text{font-size:calc(11px*var(--mk,1));stroke:var(--bg,#fff);stroke-width:calc(3px*var(--mk,1));paint-order:stroke}
.pv-map-svg[style*="--mk"] .pin{r:calc(5.5px*var(--mk,1));stroke-width:calc(1.5px*var(--mk,1))}
.pv-map-svg .grat{stroke:var(--border,rgba(0,0,0,.1));stroke-width:.6;vector-effect:non-scaling-stroke;opacity:.7}
.pv-map-svg .road{fill:none;stroke:var(--fg-muted,#777);stroke-width:2.2;stroke-dasharray:6 4;vector-effect:non-scaling-stroke;opacity:.65}
.pv-map-svg text.roadl{font-weight:700;letter-spacing:.06em;fill:var(--fg-muted,#777)}
"""
VIS_CSS += r"""
/* accent-coloured italic words on dark bands use the lifted stage accent, never the dark ink that vanishes on navy */
.lf-dark .q-h1 em.q-acc,.lf-dark .q-h2 em.q-acc,.lf-dark h3 em.q-acc,.pv-dark .q-h2 em.q-acc,.pv-dark .q-h1 em.q-acc,.pv-lh .q-h1 em.q-acc,.pv-lh .q-h2 em.q-acc,.pp-proof .q-h2 em.q-acc,.mo-stats .q-h2 em.q-acc,.pv-hero-video .q-h1 em.q-acc,.q-section[class*="dark"] .q-h2 em.q-acc{color:var(--stage-accent,var(--q-gold))}
.lf-dark .q-h1 em,.lf-dark .q-h2 em,.pv-dark .q-h2 em{color:var(--stage-accent,var(--q-gold))}

/* hero ends right under its button: no dead band above or below the copy (reviewer: empty navy area) */
@media (min-width:768px){.q-section.pv-lh.pv-lh-art{min-height:0;padding-top:24px;padding-bottom:0}.pv-lh.pv-lh-art .q-container{padding-top:56px;padding-bottom:64px}}

.cd-no{color:#fff!important;opacity:.85}
.q-form textarea{width:100%;min-height:104px;font:inherit;padding:12px 14px;border:1px solid var(--bord,rgba(0,0,0,.2));border-radius:var(--radius);background:inherit;color:inherit;resize:vertical}
/* labelled photo placeholder: a mock-up slot for a client photograph, not a repeated picture */
.ph-photo{position:absolute;inset:0;z-index:-2;display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-start;gap:5px;padding:20px 22px;color:rgba(255,255,255,.8);background:radial-gradient(120% 90% at 85% 10%,color-mix(in srgb,var(--stage-accent,var(--q-gold)) 34%,transparent),transparent 60%),repeating-linear-gradient(135deg,rgba(255,255,255,.045) 0 2px,transparent 2px 14px),linear-gradient(160deg,color-mix(in srgb,var(--hero-bg,#0b1220) 78%,#fff 6%),var(--hero-bg,#0b1220))}
.ph-photo svg{position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-34px 0 0 -22px;opacity:.5}
.ph-photo small{font:700 13px/1 var(--q-sans);letter-spacing:.12em;text-transform:uppercase;color:var(--stage-accent,var(--q-gold))}
.ph-photo em{font:500 13px/1.3 var(--q-sans);font-style:normal;max-width:30ch;opacity:.9}
.pv-tl2 li .img .ph-photo{z-index:0;padding:14px}

/* empty 3D stack no longer stretches the hero; accent words on dark bands are lifted toward white so they stay readable */
.pv-lh .stack:not(:has(*)){display:none}.pv-lh .stack:not(:has(*))~*{display:none}
.pv-lh:has(.stack:not(:has(*))) .q-container{grid-template-columns:minmax(0,720px)}
.lf-dark .q-h1 em.q-acc,.lf-dark .q-h2 em.q-acc,.lf-dark h3 em.q-acc,.pv-dark .q-h2 em.q-acc,.pv-lh .q-h1 em.q-acc,.pv-lh .q-h2 em.q-acc,.pp-proof .q-h2 em.q-acc,.mo-stats .q-h2 em.q-acc,.q-section[class*="dark"] .q-h2 em.q-acc,.pv-contact em.q-acc,.pv-tl2 em.q-acc,.pv-tl2 .q-h2 em,.pv-tl2 h2 em{color:color-mix(in srgb,var(--stage-accent,var(--q-gold)) 55%,#fff)}
.pv-lh .bg img,.pv-lh .bg video{opacity:.86}

/* service rows beyond the first three: compact pairs, one arrow each */
.pv-svc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 16px}.pv-svc a{margin-bottom:0}.pv-svc a:not(.pv-svc-min){grid-column:1/-1}
.pv-svc a.pv-svc-min{padding:18px 20px;grid-template-columns:1fr 34px}.pv-svc a.pv-svc-min p{font-size:14.5px;margin-top:4px}.pv-svc a.pv-svc-min .more{font-size:22px;align-self:center;text-align:right}
@media(max-width:767px){.pv-svc{grid-template-columns:1fr}}

/* accent words on the Press timeline band (tl-wrap) and any dark section head: lifted so they read on navy */
.tl-wrap em.q-acc,.tl-head em.q-acc,.tl-wrap .q-h2 em{color:color-mix(in srgb,var(--stage-accent,var(--q-gold)) 55%,#fff)!important}

/* the marker under accent words: thinner everywhere, and never on dark bands where the lifted word and the marker are both light */
em.q-acc{padding-bottom:.1em;-webkit-box-decoration-break:clone;box-decoration-break:clone;background-image:linear-gradient(transparent 93%,var(--q-gold,currentColor) 93%)!important;background-image:linear-gradient(transparent 93%,color-mix(in srgb,var(--stage-accent,var(--q-gold)) 80%,transparent) 93%)!important}
.lf-dark em.q-acc,.pv-dark em.q-acc,.pv-lh em.q-acc,.pp-proof em.q-acc,.mo-stats em.q-acc,.q-section[class*="dark"] em.q-acc,.pv-contact em.q-acc,.pv-tl2 em.q-acc,.tl-wrap em.q-acc,.tl-head em.q-acc{background-image:none!important}

/* a feature quote with no other quotes beside it centres instead of leaving the right half empty */
.pv-tst-feature:has(.pv-tst-letters:empty){grid-template-columns:minmax(0,860px)!important;justify-content:center}.pv-tst-feature .pv-tst-letters:empty{display:none}

/* statistic figures size from their own column, not the window, so wide monitors never clip them */
.pp-pr{container-type:inline-size;min-width:0}
@supports (font-size:1cqw){.pp-num.t{font-size:clamp(36px,22cqw,126px)}.pp-num:not(.t){font-size:clamp(56px,34cqw,224px)}}
@media(max-width:760px){@supports (font-size:1cqw){.pp-num.t{font-size:clamp(60px,19vw,100px)}.pp-num:not(.t){font-size:clamp(96px,32vw,150px)}}}

"""

VIS_CSS += r"""
/* ===== finish pass: what every review asked for, held for every client ===== */
/* statistics: a qualifier sits above the figure, captions wrap in even lines, no word alone on a line */
.pp-pr b,.pp-pr .s,.pv-seal h3,.cd-tile h3{text-wrap:balance}
.pp-q{display:block;font:700 13px/1 var(--q-sans);letter-spacing:.2em;text-transform:uppercase;color:inherit;opacity:.74;min-height:13px;margin-bottom:-2px}
/* awards: four cards lead, the others read as one ledger line under a hairline */
.pv-seal .more{grid-column:1/-1;list-style:none;margin:8px 0 0;padding:18px 0 0;border-top:1px solid var(--border);display:flex;flex-wrap:wrap;justify-content:center;gap:8px 30px;font-size:14.5px;line-height:1.5;color:var(--fg)}
.pv-seal .more li{margin:0;padding:0}.pv-seal .more b{font-weight:700;margin-right:3px}.pv-seal .more span{color:var(--fg-muted)}.pv-seal .more span::before{content:", "}
/* services wheel: labels one size down so three short lines fit a segment; phones use the list as the selector */
.pv-wheel .lab{font-size:12.5px}
@media(max-width:640px){.pv-wheel > svg{display:none}.pv-wheel{grid-template-columns:minmax(0,1fr)}}
/* closing panel: the office directory fills the column beside the form */
.pv-offices{margin-top:34px;padding-top:24px;border-top:1px solid color-mix(in srgb,currentColor 20%,transparent)}
.pv-offices .k{margin:0;font:700 13px/1 var(--q-sans);letter-spacing:.18em;text-transform:uppercase;color:var(--stage-accent,var(--accent))!important}
.pv-offices ul{list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 28px}
.pv-offices ul[data-n="1"]{grid-template-columns:minmax(0,1fr)}
.pv-offices a{display:block;padding:8px 0;min-height:44px;color:inherit;text-decoration:none}
.pv-offices b{display:block;font-size:15.5px;line-height:1.3;font-weight:700}
.pv-offices a span{display:block;margin-top:2px;font-size:13.5px;line-height:1.4;opacity:.74}
.pv-offices a:hover b,.pv-offices a:focus-visible b{text-decoration:underline;text-underline-offset:3px}
@media(max-width:520px){.pv-offices ul{grid-template-columns:minmax(0,1fr)}}
@media(min-width:1025px){.pv-contact > div:first-child{position:sticky;top:120px}}
/* a labelled placeholder that stands in for a photograph keeps the frame it was given */
img[data-ph]{object-position:50% 50%!important;filter:none!important;opacity:1!important}

/* ===== one signature move per direction on the first screen ===== */
/* Showcase: the photograph ends on a wide accent arc that opens onto the page below, and the headline is set a size up */
[data-dir="showcase"] main > .pv-lh:first-child:has(+ section:not(.lf-dark):not(.pv-dark):not(.pp-proof):not(.q-bg-alt):not(.pv-lh))::after{content:"";position:absolute;z-index:2;left:-8%;right:-8%;bottom:-1px;height:clamp(30px,4.6vw,76px);background:var(--bg,#fff);border-radius:50% 50% 0 0/100% 100% 0 0;box-shadow:0 -3px 0 0 var(--stage-accent,var(--accent)),0 -22px 60px -18px color-mix(in srgb,var(--stage-accent,var(--accent)) 70%,transparent);pointer-events:none}
@media(min-width:1025px){[data-dir="showcase"] main > .pv-lh:first-child .q-container{grid-template-columns:minmax(0,900px);padding-bottom:calc(64px + clamp(30px,4.6vw,76px))}
[data-dir="showcase"] main > .pv-lh:first-child .q-h1{font-size:clamp(52px,5.2vw,88px);line-height:1;letter-spacing:-.03em;max-width:18ch}
[data-dir="showcase"] main > .pv-lh:first-child .q-h1.is-long{font-size:clamp(46px,4.7vw,80px);max-width:20ch}
[data-dir="showcase"] main > .pv-lh:first-child .q-h1.is-xlong{font-size:clamp(40px,3.7vw,62px);max-width:24ch}
[data-dir="showcase"] main > .pv-lh:first-child .q-lead{font-size:clamp(18px,1.35vw,22px);max-width:54ch}}
@media(max-width:1024px){[data-dir="showcase"] main > .pv-lh:first-child .q-container{padding-bottom:calc(72px + clamp(30px,4.6vw,76px))}}
/* Clean: a larger photograph set on an offset accent block, copy sized to carry the other half */
@media(min-width:1025px){
[data-dir="clean"] .pv-hero-grid{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(48px,5vw,88px)}
[data-dir="clean"] .pv-hero-grid .pv-hero-img{aspect-ratio:5/4;margin:0 26px 26px 0;width:auto;border:0;box-shadow:26px 26px 0 0 color-mix(in srgb,var(--accent) 20%,var(--bg,#fff)),0 44px 90px -40px rgb(var(--shade,0 5 69) / .38)}
[data-dir="clean"] .pv-hero-grid > div:first-child{padding-left:clamp(20px,2vw,32px);border-left:3px solid var(--accent);container-type:inline-size;min-width:0}
[data-dir="clean"] .pv-hero-grid .q-h1{line-height:1;letter-spacing:-.03em;max-width:none}
@supports (font-size:1cqw){[data-dir="clean"] .pv-hero-grid .q-h1{font-size:clamp(44px,14cqw,84px)}
[data-dir="clean"] .pv-hero-grid .q-h1.is-long{font-size:clamp(40px,11.5cqw,68px)}
[data-dir="clean"] .pv-hero-grid .q-h1.is-xlong{font-size:clamp(36px,9.5cqw,56px)}}
}
/* Press: a double masthead rule, a wide framed photograph and its caption set as an editorial credit */
[data-dir="press"] main > .q-section:first-child:has(.pv-hero-c){padding-top:clamp(24px,2.4vw,36px)}
[data-dir="press"] main > .q-section:first-child > .q-container:has(> .pv-hero-c){border-top:4px double var(--fg);padding-top:clamp(28px,3vw,44px)}
[data-dir="press"] .pv-hero-c{max-width:980px!important}
[data-dir="press"] .pv-hero-c .q-h1{font-size:clamp(42px,5vw,82px);line-height:1.02;max-width:19ch}
[data-dir="press"] .pv-hero-c .q-h1.is-long{font-size:clamp(40px,4.3vw,70px);max-width:22ch}
[data-dir="press"] .pv-hero-c .q-h1.is-xlong{font-size:clamp(36px,3.5vw,56px);max-width:26ch}
[data-dir="press"] .pv-hero-wide{max-width:1120px;aspect-ratio:var(--hero-ar,21/9);margin-top:32px}
.pv-hero-wide img{object-position:var(--hero-pos,50% 30%)}
[data-dir="press"] .pv-hero-c .q-lead{margin-top:18px!important}[data-dir="press"] .pv-hero-c .pv-btns{margin-top:22px}
.pv-hero-cap{max-width:1120px;margin:12px auto 0;padding-top:10px;display:flex;gap:14px;align-items:baseline;font:italic 400 15px/1.5 var(--q-serif);color:var(--fg-muted);text-align:left}
.pv-hero-cap::before{content:"";flex:0 0 36px;height:1px;background:var(--fg);transform:translateY(-4px)}
@media(max-width:767px){[data-dir="press"] .pv-hero-wide{aspect-ratio:3/2}.pv-hero-cap{font-size:14px}}
"""
VIS_CSS += r"""
/* ===== the house recipe (preview_recipe.py) ===== */
/* The accent word's marker is drawn by the text decoration, inside the line box: a background strip under the glyph box reached
   into the next line of a tight headline. Offset and thickness are in em, so it holds at every size and on phones. */
em.q-acc{padding-bottom:0!important;background-image:none!important;text-decoration:underline;text-decoration-thickness:.055em;text-underline-offset:.13em;text-decoration-skip-ink:auto;
  text-decoration-color:var(--q-gold,currentColor);text-decoration-color:color-mix(in srgb,var(--stage-accent,var(--q-gold)) 85%,transparent)}
.lf-dark em.q-acc,.pv-dark em.q-acc,.pv-lh em.q-acc,.pp-proof em.q-acc,.mo-stats em.q-acc,.q-section[class*="dark"] em.q-acc,.pv-contact em.q-acc,.pv-tl2 em.q-acc,.tl-wrap em.q-acc,.tl-head em.q-acc,.rx-panel em.q-acc{text-decoration:none}
[data-dir="press"] .pv-hero-c .q-h1,[data-dir="press"] .lf-hp-head .q-h1{line-height:1.1}
@media(max-width:767px){[data-dir="press"] .pv-hero-c .q-h1,[data-dir="press"] .lf-hp-head .q-h1{line-height:1.12}}
/* newspaper hero: the lead photograph is held where the faces are */
.lf-hp-lead .ph img{object-position:var(--hero-pos,50% 30%)}
/* service rows: the link names its page and stays on one line */
@media(min-width:768px){.pv-svc .more{white-space:nowrap}}
/* utility bar: the number once, labelled */
.pv-phone-k{font-weight:500;opacity:.8;margin-right:.35em}
@media(max-width:1023px){.pv-phone-k{display:none}}
/* services wheel: on a desktop the wheel names the services and the panel describes the one in hand; the list that repeated
   all the names is the selector only where the wheel is not drawn (phones) */
@media(min-width:641px){.pv-wheel .panel > ol{display:none}.pv-wheel .panel{min-height:0;max-width:520px}.pv-wheel .panel h3{font-size:clamp(28px,2.6vw,38px)}.pv-wheel .panel p{font-size:18px;line-height:1.6}
  .pv-wheel .panel .bignum{top:-56px}.pv-wheel .panel .go{margin-top:22px;min-height:48px;padding:0 22px;border-radius:var(--btn-radius,999px);background:var(--accent);color:var(--cta-fg,#fff)}.pv-wheel .panel .go::after{background:currentColor}}
.pv-wheel .lab{font-size:13.5px}
/* walk-throughs: the strongest result is a figure above the steps */
.rx-result{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 28px;align-items:center;max-width:860px;margin:34px auto 0;padding:22px 28px;border-top:1px solid var(--border);border-bottom:1px solid var(--border);text-align:left}
.rx-result b{font:700 clamp(30px,3.4vw,50px)/1.05 var(--q-serif);letter-spacing:-.02em;color:var(--accent-ink,var(--accent));max-width:14ch}
.rx-result span{font-size:17px;line-height:1.55;color:var(--fg-muted)}
.rx-result i{display:block;font-style:normal;font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--fg-muted);margin-bottom:6px}
.mo-jy .rx-result{margin-bottom:8px}
@media(max-width:767px){.rx-result{grid-template-columns:minmax(0,1fr);padding:18px 0;margin-top:26px}.rx-result b{max-width:none}}
.pv-flow .detail.solo{grid-template-columns:minmax(0,1fr);max-width:820px;margin-left:auto;margin-right:auto}
/* contact: one link back to the map and its directory, not the addresses a second time */
.pv-offices-link{margin-top:26px;padding-top:22px;border-top:1px solid color-mix(in srgb,currentColor 18%,transparent)}
.pv-offices-link a{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:700;font-size:17px;color:inherit;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px;text-decoration-color:var(--stage-accent,var(--accent))}
.pv-offices-link p{margin:6px 0 0;font-size:14.5px;opacity:.78}
/* stat band: the source line may carry links to the pages the figures come from */
.pp-pr-foot a{color:inherit;text-decoration:underline;text-underline-offset:3px}
/* three photo features in a row: the middle one is a panel on the stage colour, so the run is light, dark, light */
.q-section.rx-panel{padding-top:clamp(28px,3vw,44px);padding-bottom:clamp(28px,3vw,44px)}
.q-section.rx-panel > .q-container.pv-detail{background:var(--stage,#0f172a);color:#fff;border-radius:calc(var(--radius,8px) + 12px);padding:clamp(28px,4.2vw,64px);max-width:min(1240px,calc(100% - 40px));box-shadow:0 30px 60px -34px rgba(8,12,24,.55)}
.q-section.rx-panel .q-h2,.q-section.rx-panel .q-lead,.q-section.rx-panel li{color:#fff}
.q-section.rx-panel .q-lead,.q-section.rx-panel li{color:rgba(255,255,255,.86)}
.q-section.rx-panel .q-eyebrow{color:color-mix(in srgb,var(--stage-accent,var(--accent)) 60%,#fff)}
.q-section.rx-panel em.q-acc{color:color-mix(in srgb,var(--stage-accent,var(--accent)) 60%,#fff)!important}
.q-section.rx-panel .pv-detail-img{border-color:rgba(255,255,255,.22);background:transparent}
.q-section.rx-panel ul li::marker{color:var(--stage-accent,var(--accent))}
@media(max-width:767px){.q-section.rx-panel > .q-container.pv-detail{max-width:calc(100% - 24px);padding:26px 20px}}
"""

# ---------------------------------------------------------------------------------------------------------------------
# The last markup pass. Every rule here answers a fault the scored reviews found on more than one client.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# A photograph whose file name, alt text or source address says "smiling person at a desk": the stock look every review marks down.
STOCK_PEOPLE = re.compile(
    r"head[\s_-]?sets?\b|call[\s_-]?cent(?:er|re)|laugh|smil(?:e|es|ing)\b|\bhugs?\b|hugging|selfie|thumbs?[\s_-]?up|high[\s_-]?five|hand[\s_-]?shake|shaking hands"
    r"|culture[-_]\d|stock[\s_-]?(?:photo|image)|shutterstock|istock|getty|adobe[\s_-]?stock|unsplash|pexels|depositphotos|dreamstime"
    r"|happy[\s_-](?:team|staff|employees?|customers?|people|group|office|colleagues?)|cheering"
    r"|at (?:a |an |his |her |their |the )?(?:office |work )?(?:desks?|monitors?|computers?|laptops?)\b"
    r"|(?:gathered |huddled |standing |sitting )?around (?:a |the )(?:desk|laptop|monitor|computer|document|table)"
    r"|support[\s_-](?:agent|rep|operator)|customer[\s_-]service[\s_-](?:agent|rep)|business[\s_-]?(?:wo)?m[ae]n\b|business[\s_-]people|office[\s_-]workers?|co-?workers",
    re.I)
_STOP = {"a", "an", "the", "of", "and", "or", "to", "in", "on", "for", "we", "our", "your", "you", "is", "are", "it", "by", "at", "with", "that", "this", "as", "be", "can"}
_MANIFEST = {}
_BAND = {}


def _manifest(slug):
    """file -> "alt source-file-name" from the fetched-asset manifest, so a renamed photo-12.webp still says where it came from."""
    if slug not in _MANIFEST:
        out = {}
        try:
            for it in json.load(open(os.path.join(ROOT, "brands", f"{slug}.assets.json"))).get("assets", []):
                src = re.sub(r"[?#].*$", "", str(it.get("source") or "")).rsplit("/", 1)[-1]
                out[str(it.get("file"))] = f'{it.get("alt") or ""} {src}'
        except (OSError, ValueError, AttributeError):
            pass
        _MANIFEST[slug] = out
    return _MANIFEST[slug]


def stock_people(src, alt="", extra=""):
    """True when a photograph's name, alt text or origin says generic people (headset, smiling at a desk, stock library)."""
    name = re.sub(r"\.[a-z0-9]+$", "", os.path.basename(src or ""), flags=re.I)
    return bool(STOCK_PEOPLE.search(f"{name} | {_html.unescape(alt or '')} | {extra or ''}"))


def caption_band(path):
    """Height in pixels to keep when a photograph carries a caption baked into its foot (a flat strip with rows of small type), else 0.
    Such a strip is cropped by any frame that is not the picture's own shape, so the names in it end up cut off at both edges."""
    try:
        st = os.stat(path)
    except OSError:
        return 0
    key = (path, st.st_mtime_ns, st.st_size)
    if key in _BAND:
        return _BAND[key]
    keep = 0
    try:
        from PIL import Image
        im = Image.open(path)
        w0, h0 = im.size
        g = im.convert("L").resize((400, max(40, round(400 * h0 / w0))))
        W, H = g.size
        px = g.load()
        text, flat = [], []
        for y in range(H):
            row = [px[x, y] for x in range(W)]
            tr = sum(1 for x in range(1, W) if abs(row[x] - row[x - 1]) > 60)
            srt = sorted(row)
            spread = srt[int(W * .9)] - srt[W // 2]
            text.append(tr >= W * .15)
            flat.append(tr <= 1 and spread < 30)
        ys = [y for y in range(H) if text[y]]
        if ys and ys[0] >= H * .68 and ys[-1] >= H * .86 and len(ys) >= max(3, H * .02):
            band = range(ys[0], H)
            if sum(1 for y in band if text[y] or flat[y]) >= len(band) * .7:
                top = ys[0]
                while top > 0 and flat[top - 1]:
                    top -= 1
                if (H - top) <= H * .32 and any(flat[y] for y in range(top, H)):
                    keep = max(1, int(top / H * h0) - 2)
    except Exception:
        keep = 0
    _BAND[key] = keep
    return keep


_CROP = {}


def safe_crop_y(path, frame_ar):
    """Where to hold a photograph in a wider frame, as a vertical object-position percentage. A wide frame cuts the top and
    the foot of a picture; people's heads are near the top, so the crop starts at 30% and moves up until the highest
    skin-toned band (a face, most of the time) has room above it. No detector is installed, so this errs toward showing the top."""
    try:
        st = os.stat(path)
    except OSError:
        return 30
    key = (path, st.st_mtime_ns, round(frame_ar, 3))
    if key in _CROP:
        return _CROP[key]
    y = 30
    try:
        from PIL import Image
        im = Image.open(path).convert("YCbCr")
        w0, h0 = im.size
        lost = 1 - (w0 / h0) / frame_ar          # the share of the picture's height the frame cannot show
        if lost > 0.02:
            g = im.resize((64, max(24, round(64 * h0 / w0))))
            W, H = g.size
            px = g.load()
            top = None
            for yy in range(H):
                skin = 0
                for xx in range(W):
                    Y, cb, cr = px[xx, yy]
                    if Y > 70 and 80 <= cb <= 125 and 136 <= cr <= 172:
                        skin += 1
                if skin >= W * .05:
                    top = yy / H
                    break
            if top is not None:
                room = max(0.0, top - 0.07)         # keep this much of the picture above the first face
                y = max(0, min(30, round(100 * room / lost)))
        else:
            y = 50
    except Exception:
        y = 30
    _CROP[key] = y
    return y


def _ph_svg(cap, stage, accent):
    """The labelled placeholder as a picture file, so it drops into any frame a photograph had (tile, card, feature, tab)."""
    words, lines, cur = cap.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > 24:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    lines = lines[:3]
    y0 = 456 - 24 * (len(lines) - 1)
    t = "".join(f'<text x="600" y="{y0 + i * 50}" text-anchor="middle" font-size="40" fill="#fff" fill-opacity=".92">{_html.escape(l)}</text>' for i, l in enumerate(lines))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" preserveAspectRatio="xMidYMid slice" font-family="Helvetica,Arial,sans-serif">'
            f'<defs><radialGradient id="g" cx="82%" cy="8%" r="80%"><stop offset="0" stop-color="{accent}" stop-opacity=".42"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>'
            f'<pattern id="p" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><line x1="0" y1="0" x2="0" y2="26" stroke="#fff" stroke-opacity=".06" stroke-width="2"/></pattern></defs>'
            f'<rect width="1200" height="800" fill="{stage}"/><rect width="1200" height="800" fill="url(#p)"/><rect width="1200" height="800" fill="url(#g)"/>'
            f'<g fill="none" stroke="{accent}" stroke-width="3"><path d="M300 262v-44h44M900 262v-44h-44M300 538v44h44M900 538v44h-44"/></g>'
            f'<g fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="3" transform="translate(568 262)"><rect x="0" y="10" width="64" height="44" rx="7"/><circle cx="32" cy="32" r="11"/><path d="M20 10l5-9h14l5 9"/></g>'
            f'<text x="600" y="382" text-anchor="middle" font-size="24" font-weight="700" letter-spacing="6" fill="{accent}">PHOTO PLACEHOLDER</text>{t}</svg>')


def _near_title(body, a, b):
    """The heading a picture belongs to, inside its own section: the first one after it, else the last one before it."""
    lo = max(body.rfind("<section", 0, a), a - 2400, 0)
    hi = body.find("</section>", b)
    hi = min(hi if hi != -1 else b + 1400, b + 1400)
    after = re.search(r"<(h[2-4]|b|strong)\b[^>]*>(.*?)</\1>", body[b:hi], flags=re.S)
    before = None
    for before in re.finditer(r"<(h[2-4])\b[^>]*>(.*?)</\1>", body[lo:a], flags=re.S):
        pass
    # a card or tile names its picture after it; a feature names it before
    li = body.rfind("<li", lo, a)
    in_card = li != -1 and body.find("</li>", li, a) == -1
    for m in ((after, before) if in_card or not before else (before, after)):
        if m:
            t = re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))).strip(" .")
            if 3 <= len(t) <= 70:
                return t
    return ""


def _one_accent(m):
    """One italic accent word per heading, never a phrase: the longest word of a marked phrase keeps the italic, a second marked word loses it."""
    tag, attrs, inner = m.group(1), m.group(2), m.group(3)
    state = {"n": 0}

    def em(x):
        state["n"] += 1
        txt = x.group(1)
        if state["n"] > 1 or "<" in txt:
            return txt if state["n"] > 1 else x.group(0)
        words = txt.split()
        if len(words) < 2:
            return x.group(0)

        def rank(i):
            w = re.sub(r"[^\w']", "", words[i])
            return (w.lower() not in _STOP and not w.isdigit(), len(w), i)
        k = max(range(len(words)), key=rank)
        core = re.match(r"^(\W*)(.*?)(\W*)$", words[k], flags=re.S)
        words[k] = f'{core.group(1)}<em class="q-acc">{core.group(2)}</em>{core.group(3)}'
        return " ".join(words)
    inner = re.sub(r'<em class="q-acc">(.*?)</em>', em, inner, flags=re.S)
    return f"<{tag}{attrs}>{_bind_last(inner, 11 if tag == 'h1' else 19)}</{tag}>"


def _bind_last(inner, limit):
    """The last two words of a heading travel together, so a line never holds one word on its own."""
    if "<br" in inner or "&nbsp;" in inner:
        return inner
    plain = re.sub(r"<[^>]+>", "", inner)
    if len(plain.split()) < 4:
        return inner
    parts = re.split(r"(<[^>]+>)", inner)
    tail = ""
    for i in range(len(parts) - 1, -1, -1):
        p = parts[i]
        if p.startswith("<"):
            continue
        body = p.rstrip() if not tail else p
        m = None
        for m in re.finditer(r"\s+", body):
            pass
        if m and (body[m.end():] or tail):
            last = _html.unescape(body[m.end():] + tail)
            prev = re.sub(r"<[^>]+>", "", "".join(parts[:i]) + body[:m.start()]).split()
            prev = _html.unescape(prev[-1]) if prev else ""
            if prev and len(last) <= 12 and len(prev) + 1 + len(last) <= limit:
                parts[i] = p[:m.start()] + "&nbsp;" + p[m.end():]
            return "".join(parts)
        tail = re.sub(r"\s+$", "", p) + tail if not tail else p + tail
    return inner


def finish(body, dslug="", out_dir="", up="../", slug="", tok=None, home=False):
    """The last pass over a page's sections: one accent word per heading, no stranded last word, no stock faces, no cut-off baked caption."""
    tok = tok or {}
    body = re.sub(r"<(h[1-3])\b([^>]*)>(.*?)</\1>", _one_accent, body, flags=re.S)
    man = _manifest(slug) if slug else {}
    stage, accent = tok.get("--stage") or "#0f172a", tok.get("--stage-accent") or tok.get("--accent") or "#c4a44a"
    first_end = body.find("</section>")

    def need(m):
        title = _html.unescape(m.group(1))
        svg = _ph_svg(title or "Client photograph to come", stage, accent)
        name = "assets/ph/ph-" + hashlib.sha1(svg.encode()).hexdigest()[:10] + ".svg"
        if out_dir:
            os.makedirs(os.path.join(out_dir, "assets", "ph"), exist_ok=True)
            with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
                fh.write(svg)
        return f'<img src="{up}{name}" data-ph="1" alt="Photo placeholder: {_html.escape(title, quote=True)}, client photograph to come"'
    body = re.sub(r'<img data-ph-title="([^"]*)" alt=""', need, body)
    out, pos = [], 0
    for m in re.finditer(r"<img\b[^>]*>", body):
        tag = m.group(0)
        sm = re.search(r'\bsrc="([^"]+)"', tag)
        if not sm or "assets/" not in sm.group(1):
            continue
        rel = sm.group(1)[sm.group(1).index("assets/"):]
        if rel.lower().endswith(".svg") or re.search(r"assets/(partners|shots|ph)/|/logo|/badge|/gen-", rel):
            continue
        alt = re.search(r'\balt="([^"]*)"', tag)
        alt = alt.group(1) if alt else ""
        new = tag
        if m.start() > first_end and stock_people(rel, alt, man.get(rel, "")):
            title = _near_title(body, m.start(), m.end())
            cap = (f"{title}: client photograph to come" if title else "Client photograph to come")
            svg = _ph_svg(title or "Client photograph to come", stage, accent)
            name = "assets/ph/ph-" + hashlib.sha1(svg.encode()).hexdigest()[:10] + ".svg"
            if out_dir:
                os.makedirs(os.path.join(out_dir, "assets", "ph"), exist_ok=True)
                with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
                    fh.write(svg)
            new = re.sub(r'\s(?:srcset|sizes)="[^"]*"', "", new)
            new = new.replace(sm.group(0), f'src="{up}{name}" data-ph="1"')
            new = re.sub(r'\balt="[^"]*"', f'alt="Photo placeholder: {_html.escape(cap, quote=True)}"', new) if "alt=" in new else new.replace("<img", f'<img alt="Photo placeholder: {_html.escape(cap, quote=True)}"', 1)
        elif out_dir and re.search(r"\.(jpe?g|png|webp)$", rel, re.I):
            full = os.path.join(out_dir, rel)
            keep = caption_band(full)
            if keep:
                crop = re.sub(r"\.(\w+)$", r"-nocap.jpg", rel)
                try:
                    from PIL import Image
                    if not os.path.exists(os.path.join(out_dir, crop)):
                        im = Image.open(full).convert("RGB")
                        im.crop((0, 0, im.width, keep)).save(os.path.join(out_dir, crop), "JPEG", quality=88, optimize=True)
                    new = re.sub(r'\s(?:srcset|sizes)="[^"]*"', "", new).replace(sm.group(0), f'src="{up}{crop}"')
                except Exception:
                    new = tag
        if new != tag:
            out.append(body[pos:m.start()])
            out.append(new)
            pos = m.end()
    out.append(body[pos:])
    body = "".join(out)
    if dslug == "press":
        def cap(m):
            a = re.search(r'\balt="([^"]+)"', m.group(1))
            if not a or a.group(1).startswith(("Photo placeholder", "Generated illustration")):
                return m.group(0)
            return m.group(0) + f'<p class="pv-hero-cap">{a.group(1).rstrip(".")}.</p>'
        body = re.sub(r'<div class="pv-hero-wide">(<img\b[^>]*>)</div>', cap, body, count=1)
    return body
