"""Visual detail pass (final CSS layer). Loads last. No em or en dashes."""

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
.ph-photo small{font:700 10.5px/1 var(--q-sans);letter-spacing:.16em;text-transform:uppercase;color:var(--stage-accent,var(--q-gold))}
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
em.q-acc{background-image:linear-gradient(transparent 90%,var(--q-gold,currentColor) 90%)!important;background-image:linear-gradient(transparent 90%,color-mix(in srgb,var(--stage-accent,var(--q-gold)) 80%,transparent) 90%)!important}
.lf-dark em.q-acc,.pv-dark em.q-acc,.pv-lh em.q-acc,.pp-proof em.q-acc,.mo-stats em.q-acc,.q-section[class*="dark"] em.q-acc,.pv-contact em.q-acc,.pv-tl2 em.q-acc,.tl-wrap em.q-acc,.tl-head em.q-acc{background-image:none!important}

/* a feature quote with no other quotes beside it centres instead of leaving the right half empty */
.pv-tst-feature:has(.pv-tst-letters:empty){grid-template-columns:minmax(0,860px)!important;justify-content:center}.pv-tst-feature .pv-tst-letters:empty{display:none}

/* statistic figures size from their own column, not the window, so wide monitors never clip them */
.pp-pr{container-type:inline-size;min-width:0}
@supports (font-size:1cqw){.pp-num.t{font-size:clamp(36px,22cqw,126px)}.pp-num:not(.t){font-size:clamp(56px,34cqw,224px)}}
@media(max-width:760px){@supports (font-size:1cqw){.pp-num.t{font-size:clamp(60px,19vw,100px)}.pp-num:not(.t){font-size:clamp(96px,32vw,150px)}}}

"""
