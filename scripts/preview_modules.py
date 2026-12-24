"""Signature modules for the preview generator: the pieces that make a buyer stop scrolling.

Each renderer is self-contained (markup, and inline JS where the module is interactive). All motion
is gated on prefers-reduced-motion and, where it uses the pointer, on (pointer:fine). Every module
degrades to readable, static HTML with no JS.

Registered into preview.py as RENDER_EXTRA2 / EXTRA_CSS2, next to preview_sections.
"""
from __future__ import annotations

import json
import math
import re

EXTRA_CSS2 = r"""

/* layered hero, photo variant: the client's own work, crossfading (keyframes are emitted per slide count) */
.pv-lh .bg.slides img{position:absolute;inset:0;opacity:0}
.pv-lh-art .bg img,.pv-lh-art .bg video{opacity:1;object-position:70% center;animation:none;transform:none}
.pv-lh-art .bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,color-mix(in srgb,var(--stage,#06122e) 92%,transparent) 0%,color-mix(in srgb,var(--stage,#06122e) 55%,transparent) 36%,transparent 68%),linear-gradient(180deg,transparent 70%,var(--stage,#06122e) 100%)}
.pv-lh-art{min-height:min(74vh,660px)}
.pv-lh-art .stack{display:none}.pv-lh.pv-lh-art .q-container{grid-template-columns:minmax(0,680px);padding-top:72px;padding-bottom:80px}
.pv-lh-photo .bg::after{background:linear-gradient(90deg,color-mix(in srgb,var(--stage) 90%,transparent) 0%,color-mix(in srgb,var(--stage) 62%,transparent) 48%,color-mix(in srgb,var(--stage) 18%,transparent) 100%),linear-gradient(180deg,transparent 62%,var(--stage) 100%)}
.pv-lh-cap{position:absolute;right:28px;bottom:22px;z-index:2;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:rgba(255,255,255,.75);height:1.4em}
.pv-lh-cap span{position:absolute;right:0;bottom:0;white-space:nowrap;opacity:0}
@media(prefers-reduced-motion:reduce){.pv-lh .bg.slides img,.pv-lh-cap span{animation:none!important}.pv-lh .bg.slides img:first-child{opacity:.6}.pv-lh-cap span:first-child{opacity:1}}
@media(max-width:767px){.pv-lh-cap{display:none}}
/* ===== layered hero (dark, floating cards, pointer glow) ===== */
.pv-lh{position:relative;overflow:hidden;background:var(--lh-bg,#0c0d0f);color:#fff;isolation:isolate}
.pv-lh .bg{position:absolute;inset:0;z-index:0}
.pv-lh .bg img,.pv-lh .bg video{width:100%;height:100%;object-fit:cover;display:block;opacity:.55;transform:scale(1.04);animation:pv-kb 38s ease-in-out infinite alternate}
.pv-lh .bg video{opacity:.62;animation:none;transform:none}
@keyframes pv-kb{from{transform:scale(1.04) translate(0,0)}to{transform:scale(1.14) translate(-1.5%,1%)}}
.pv-lh .bg.hv img.hv-poster{opacity:.7;animation:none;transform:none}
.pv-lh .bg.hv video{position:absolute;inset:0;opacity:0;transition:opacity 1.2s ease}
.pv-lh .bg.hv video.on{opacity:1}
.pv-lh.hv-still *{animation-play-state:paused!important}
.pv-lh .hv-pp{position:absolute;right:20px;top:20px;z-index:6;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:99px;border:1px solid rgba(255,255,255,.45);background:rgba(8,10,14,.7);color:#fff;font:700 14px/1 inherit;font-family:inherit;cursor:pointer}.pv-lh .hv-pp:hover{background:rgba(8,10,14,.9);border-color:#fff}.pv-lh .hv-pp:focus-visible{outline:3px solid #fff;outline-offset:2px;box-shadow:0 0 0 5px #000}
.pv-lh:has(.bg.hv) .net{display:none}
.pv-lh .bg.hv::after{background:linear-gradient(90deg,color-mix(in srgb,var(--lh-bg,#0c0d0f) 80%,transparent) 0%,color-mix(in srgb,var(--lh-bg,#0c0d0f) 50%,transparent) 48%,color-mix(in srgb,var(--lh-bg,#0c0d0f) 8%,transparent) 100%),linear-gradient(180deg,color-mix(in srgb,var(--lh-bg,#0c0d0f) 30%,transparent) 0%,transparent 30%,transparent 55%,var(--lh-bg,#0c0d0f) 100%)}
@media (max-width:767px){.pv-lh .bg.hv img.hv-poster{opacity:.55}.pv-lh .bg.hv::after{background:linear-gradient(180deg,color-mix(in srgb,var(--lh-bg,#0c0d0f) 88%,transparent),color-mix(in srgb,var(--lh-bg,#0c0d0f) 80%,transparent))}}
.pv-lh .net{position:absolute;inset:0;z-index:0;width:100%;height:100%;pointer-events:none;opacity:.9}
.pv-lh .hero3d{position:relative;height:580px;margin-left:12%;animation:pv-float 8s ease-in-out infinite}
@keyframes pv-float{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
.pv-lh .hero3d model-viewer{width:100%;height:100%;display:block;--poster-color:transparent}
.pv-lh .hero3d .fallback{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 40px 60px rgba(0,0,0,.5))}
.pv-lh .hero3d model-viewer:defined + .fallback{display:none}
.pv-lh .hero3d .disc{position:absolute;left:10%;right:10%;bottom:26px;height:60px;border-radius:50%;background:radial-gradient(ellipse at center,color-mix(in srgb,var(--q-gold) 45%,transparent),transparent 70%);filter:blur(6px);z-index:-1}
.pv-lh .stack.has3d .fcard.a{right:auto;left:-32px;top:auto;bottom:-16px;width:min(310px,100%);z-index:3;padding:22px 22px 20px}
.pv-lh .lane{margin-top:26px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.pv-lh .lane .k{font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:rgba(255,255,255,.7);margin-right:6px}
.pv-lh .lane a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid rgba(255,255,255,.28);color:#fff;text-decoration:none;font-size:14px;font-weight:600;background:rgba(255,255,255,.06)}
.pv-lh .lane a:hover{border-color:var(--q-gold);color:var(--q-gold)}
.pv-lh .bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,color-mix(in srgb,var(--lh-bg,#0c0d0f) 84%,transparent) 0%,color-mix(in srgb,var(--lh-bg,#0c0d0f) 56%,transparent) 45%,color-mix(in srgb,var(--lh-bg,#0c0d0f) 16%,transparent) 100%),linear-gradient(180deg,transparent 78%,var(--lh-bg,#0c0d0f) 100%)}
.pv-lh .glow{position:absolute;inset:-20%;z-index:0;pointer-events:none;background:radial-gradient(600px circle at var(--mx,70%) var(--my,40%),color-mix(in srgb,var(--q-gold) 26%,transparent),transparent 60%);transition:opacity .4s;opacity:.9}
.pv-lh .q-container{position:relative;z-index:1;display:grid;grid-template-columns:1.1fr .9fr;gap:56px;align-items:center;padding-top:104px;padding-bottom:120px}
.pv-lh .q-eyebrow{color:var(--stage-accent,var(--q-gold))}.pv-lh .q-eyebrow::before{background:var(--stage-accent,var(--q-gold))}
.pv-lh .q-h1{color:#fff;margin-top:22px}.pv-lh .q-h1 em{color:var(--stage-accent,var(--q-gold));font-style:normal}
.pv-lh .q-lead{color:rgba(255,255,255,.82);max-width:560px;margin-top:24px}
.pv-lh .pv-btns .q-btn{background:var(--q-gold);color:var(--cta-fg);border-color:var(--q-gold)}
.pv-lh .pv-btns .q-btn-ghost{color:#fff;border-color:rgba(255,255,255,.35)}
.pv-lh .pv-hero-stats{border-top-color:rgba(255,255,255,.18)}.pv-lh .pv-hero-stats > div{border-left-color:rgba(255,255,255,.18)}
.pv-lh .pv-hero-stats b{color:#fff}.pv-lh .pv-hero-stats span{color:rgba(255,255,255,.7)}
.pv-lh .stack{position:relative;min-height:640px;perspective:1200px}
.pv-lh .fcard{position:absolute;width:min(350px,100%);background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-radius:calc(var(--radius) + 8px);padding:26px 26px 22px;color:#fff;box-shadow:0 30px 80px rgba(0,0,0,.45);transform-style:preserve-3d;transition:transform .35s ease,box-shadow .35s ease;will-change:transform}
.pv-lh .fcard.a{right:0;top:0;z-index:2}.pv-lh .fcard.b{left:0;top:340px;z-index:1;background:rgba(255,255,255,.96);color:var(--fg,#111);border-color:rgba(255,255,255,.9)}
.pv-lh .fcard .k{font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--stage-accent,var(--q-gold));margin-bottom:10px}
.pv-lh .fcard.b .k{color:var(--accent-ink)}
.pv-lh .fcard .t{margin:0 0 8px;font-size:21px;line-height:1.2;font-weight:700;letter-spacing:-.01em}
.pv-lh .fcard p{margin:0;font-size:14.5px;line-height:1.55;color:rgba(255,255,255,.78)}.pv-lh .fcard.b p{color:var(--fg-muted,#555)}
.pv-lh .fcard ul{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px}
.pv-lh .fcard li{display:flex;gap:10px;align-items:flex-start;font-size:14px;line-height:1.45}
.pv-lh .fcard li::before{content:"";flex:none;width:16px;height:16px;border-radius:50%;background:var(--q-gold);margin-top:2px;box-shadow:inset 0 0 0 4px color-mix(in srgb,var(--q-gold) 35%,#000)}
.pv-lh .fcard.b li::before{box-shadow:inset 0 0 0 4px #fff}
.pv-lh .fcard .go{display:inline-flex;align-items:center;gap:8px;margin-top:18px;min-height:44px;padding:0 18px;border-radius:999px;background:var(--q-gold);color:var(--cta-fg);font-weight:700;text-decoration:none;font-size:14.5px}
.pv-lh .fcard.b .links{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:16px}
.pv-lh .fcard.b .links a{display:flex;align-items:center;min-height:44px;padding:0 12px;border:1px solid var(--border,#ddd);border-radius:10px;text-decoration:none;color:var(--fg,#111);font-weight:600;font-size:14px;background:#fff}
.pv-lh .fcard.b .links a:hover{border-color:var(--accent-ink);color:var(--accent-ink)}
.pv-lh .note{margin-top:22px;font-size:13.5px;color:rgba(255,255,255,.62)}
@media(max-width:1024px){.pv-lh .q-container{grid-template-columns:1fr;gap:40px;padding-top:72px;padding-bottom:88px}.pv-lh .stack{min-height:0;display:grid;gap:16px;perspective:none}.pv-lh .fcard{position:static;width:100%;transform:none!important}.pv-lh .hero3d{height:380px;margin-left:0;animation:none}.pv-lh .stack.has3d .fcard.a{position:static;width:100%}}
@media(prefers-reduced-motion:reduce){.pv-lh .glow{display:none}.pv-lh .fcard{transition:none}.pv-lh .bg img,.pv-lh .bg video,.pv-lh .hero3d{animation:none}.pv-lh .net{display:none}}

/* ===== services wheel ===== */
.pv-wheel{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.pv-wheel svg{width:100%;max-width:580px;height:auto;display:block;margin:0 auto;overflow:visible}
.pv-wheel .segg{transition:transform .35s cubic-bezier(.2,.7,.2,1);transform-box:view-box}
.pv-wheel .seg{fill:url(#pvw-seg);stroke:var(--bg);stroke-width:3;cursor:pointer;transition:fill .25s}
.pv-wheel .pv-wpp{margin-top:14px;min-height:44px;padding:0 20px;border-radius:99px;border:1px solid var(--border);background:var(--card);color:var(--fg);font:700 14px/1 inherit;font-family:inherit;cursor:pointer}.pv-wheel .pv-wpp:focus-visible{outline:3px solid var(--accent-ink,#111);outline-offset:3px}
.pv-wheel .segg.on,.pv-wheel a:hover .segg,.pv-wheel a:focus-visible .segg{transform:translate(var(--dx),var(--dy))}
.pv-wheel .segg.on .seg,.pv-wheel a:hover .seg,.pv-wheel a:focus-visible .seg{fill:url(#pvw-on);filter:url(#pvw-shadow)}
.pv-wheel .lab{font:600 13px/1.2 var(--q-sans);fill:var(--fg);pointer-events:none;transition:fill .25s}
.pv-wheel .num{font:800 13px/1 var(--q-sans);fill:var(--fg-muted);pointer-events:none;letter-spacing:.06em;transition:fill .25s}
.pv-wheel .segg.on .lab,.pv-wheel a:hover .lab,.pv-wheel .segg.on .num,.pv-wheel a:hover .num{fill:var(--cta-fg)}
.pv-wheel .orbit{fill:none;stroke:var(--q-gold);stroke-opacity:.45;stroke-width:1.2;stroke-dasharray:3 9;transform-box:view-box;transform-origin:center;animation:pv-orbit 90s linear infinite}
.pv-wheel .orbit2{fill:none;stroke:var(--border);stroke-width:1}
.pv-wheel .ticks{stroke:var(--border);stroke-width:1.5}
@keyframes pv-orbit{to{transform:rotate(360deg)}}
.pv-wheel .hub{fill:url(#pvw-hub);filter:url(#pvw-shadow)}
.pv-wheel .hubring{fill:none;stroke:var(--q-gold);stroke-width:2;stroke-opacity:.9}
.pv-wheel .pulse{fill:none;stroke:var(--q-gold);stroke-width:2;transform-box:fill-box;transform-origin:center;animation:pv-pulse 3.2s ease-out infinite;opacity:0}
@keyframes pv-pulse{0%{transform:scale(.9);opacity:.7}100%{transform:scale(1.35);opacity:0}}
.pv-wheel .hubt{font:800 22px/1 var(--q-serif);fill:#fff;text-anchor:middle;letter-spacing:-.02em}.pv-wheel .hubs{font:600 13px/1 var(--q-sans);fill:rgba(255,255,255,.88);text-anchor:middle;letter-spacing:.12em;text-transform:uppercase}
.pv-wheel .ring{font:700 13px/1 var(--q-sans);fill:var(--fg-muted);letter-spacing:.22em}
.pv-wheel .panel{position:relative}
.pv-wheel .panel .bignum{position:absolute;right:0;top:-18px;font:800 120px/1 var(--q-serif);letter-spacing:-.05em;color:var(--q-gold);opacity:.12;pointer-events:none;user-select:none}
.pv-wheel .panel .bar{height:3px;background:var(--border);border-radius:2px;margin:18px 0 6px;overflow:hidden}
.pv-wheel .panel .bar i{display:block;height:100%;width:100%;background:var(--q-gold);transform-origin:left;animation:pv-wbar 3.2s linear forwards}
@keyframes pv-wbar{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.held .pv-wheel .panel .bar{display:none}
@media(prefers-reduced-motion:reduce){.pv-wheel .orbit,.pv-wheel .pulse{animation:none}.pv-wheel .panel .bar{display:none}.pv-wheel .segg{transition:none}}
.pv-wheel .panel{min-height:220px}
.pv-wheel .panel .q-eyebrow{margin-bottom:12px}
.pv-wheel .panel h3{margin:0 0 12px;font-size:28px;line-height:1.15;letter-spacing:-.02em}
.pv-wheel .panel p{margin:0;color:var(--fg-muted);font-size:16px;line-height:1.6}
.pv-wheel .panel .go{display:inline-flex;align-items:center;min-height:44px;margin-top:18px;font-weight:700;color:var(--accent-ink);text-decoration:none}
.pv-wheel .panel .go::after{content:"";width:22px;height:1px;background:currentColor;margin-left:10px}
.pv-wheel ol{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px 18px}.pv-wheel ol li:last-child:nth-child(odd){grid-column:1/-1}
.pv-wheel ol a{display:flex;align-items:center;gap:10px;min-height:44px;text-decoration:none;color:var(--fg);font-size:14.5px;font-weight:600;border-bottom:1px solid var(--border)}
.pv-wheel ol a:hover,.pv-wheel ol a.on{color:var(--accent-ink)}
.pv-wheel ol a i{width:8px;height:8px;border-radius:50%;background:var(--q-gold);flex:none}
@media(max-width:1024px){.pv-wheel{grid-template-columns:1fr;gap:28px}.pv-wheel ol{grid-template-columns:1fr}}

/* ===== process flow (the chart) ===== */
.pv-flow{position:relative}
.pv-flow .track{position:relative;display:grid;grid-template-columns:repeat(var(--n,5),1fr);gap:18px;margin-top:56px}
.pv-flow .line{position:absolute;left:calc(100% / var(--n) / 2);right:calc(100% / var(--n) / 2);top:26px;height:2px;background:var(--border);z-index:0}
.pv-flow .line i{position:absolute;inset:0;background:var(--q-gold);transform-origin:left;transform:scaleX(0);transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.pv-flow.in .line i{transform:scaleX(1)}
.pv-flow .node{position:relative;z-index:1;text-align:center}
.pv-flow .dot{width:54px;height:54px;border-radius:50%;background:var(--bg);border:2px solid var(--border);display:grid;place-items:center;margin:0 auto;font:800 18px/1 var(--q-serif);color:var(--fg-muted);transition:background .3s,border-color .3s,color .3s,transform .3s}
.pv-flow.in .node .dot{border-color:var(--q-gold);color:var(--fg)}
.pv-flow .node[aria-expanded="true"] .dot,.pv-flow .node:hover .dot{background:var(--q-gold);color:var(--cta-fg);border-color:var(--q-gold);transform:scale(1.08)}
.pv-flow .node button{all:unset;cursor:pointer;display:block;width:100%}
.pv-flow .node h3{margin:16px 0 6px;font-size:17px;line-height:1.25;font-weight:700}
.pv-flow .node .when{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent-ink);font-weight:700}
.pv-flow .node p{margin:8px 0 0;font-size:14px;line-height:1.5;color:var(--fg-muted)}
.pv-flow .detail{margin-top:34px;border:1px solid var(--border);border-radius:calc(var(--radius) + 6px);background:var(--card);padding:28px 30px;display:grid;grid-template-columns:1.2fr 1fr;gap:32px;align-items:start}
.pv-flow .detail .k{font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--accent-ink);margin-bottom:8px}
.pv-flow .detail h4{margin:0 0 8px;font-size:22px;line-height:1.2}
.pv-flow .detail p{margin:0;color:var(--fg-muted);line-height:1.6}
.pv-flow .detail ul{margin:0;padding-left:0;list-style:none;display:grid;gap:8px}
.pv-flow .detail li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.5}.pv-flow .detail li::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--q-gold);flex:none;margin-top:8px}
@media(max-width:767px){.pv-flow .track{grid-template-columns:1fr;gap:0;margin-top:34px}.pv-flow .line{left:26px;right:auto;top:0;bottom:0;width:2px;height:auto}.pv-flow .line i{transform-origin:top;transform:scaleY(0)}.pv-flow.in .line i{transform:scaleY(1)}.pv-flow .node{text-align:left;padding:14px 0}.pv-flow .node button{display:grid;grid-template-columns:54px minmax(0,1fr);column-gap:16px;align-items:start}.pv-flow .node .dot{margin:0;grid-row:1/4}.pv-flow .node h3{margin-top:14px;grid-column:2}.pv-flow .node .when,.pv-flow .node p{grid-column:2}.pv-flow .detail{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.pv-flow .line i{transition:none;transform:none}}

/* ===== fleet showcase ===== */
.pv-fleet{margin-top:44px;position:relative}
.pv-fleet .rail{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(260px,1fr);gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 26px;scrollbar-width:thin}
.pv-fleet .rail::-webkit-scrollbar{height:6px}.pv-fleet .rail::-webkit-scrollbar-thumb{background:var(--border);border-radius:6px}
.pv-fleet .dev{scroll-snap-align:start;background:var(--card);border:1px solid var(--border);border-radius:calc(var(--radius) + 8px);padding:22px 22px 20px;text-decoration:none;color:var(--fg);display:flex;flex-direction:column;transform-style:preserve-3d;transition:transform .25s,box-shadow .25s}
.pv-fleet .dev:hover{box-shadow:0 24px 50px rgba(0,0,0,.12)}
.pv-fleet .dev .img{aspect-ratio:1;display:grid;place-items:center;position:relative}
.pv-fleet .dev .img::after{content:"";position:absolute;left:14%;right:14%;bottom:8%;height:14px;border-radius:50%;background:radial-gradient(ellipse at center,rgba(0,0,0,.18),transparent 70%)}
.pv-fleet .dev img{width:86%;height:86%;object-fit:contain;display:block;position:relative;z-index:1;filter:drop-shadow(0 18px 24px rgba(0,0,0,.14));transform:translateZ(30px)}
.pv-fleet .dev .band{font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--accent-ink);margin-top:10px}
.pv-fleet .dev h3{margin:6px 0 4px;font-size:19px;line-height:1.25;font-weight:700}
.pv-fleet .dev .brands{font-size:13.5px;color:var(--fg-muted)}
.pv-fleet .dev ul{margin:12px 0 0;padding:0;list-style:none;display:grid;gap:6px;font-size:14px;color:var(--fg)}
.pv-fleet .dev li{display:flex;gap:8px}.pv-fleet .dev li::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--q-gold);flex:none;margin-top:8px}
.pv-fleet .dev .go{margin-top:auto;padding-top:16px;font-weight:700;color:var(--accent-ink);font-size:14.5px}
.pv-fleet .arrows{position:absolute;right:0;top:-58px;display:flex;gap:8px}
.pv-fleet .arrows button{width:44px;height:44px;border-radius:50%;border:1px solid var(--border);background:var(--bg);color:var(--fg);cursor:pointer;font-size:18px;display:grid;place-items:center}
.pv-fleet .arrows button:hover{border-color:var(--accent-ink);color:var(--accent-ink)}
@media(max-width:767px){.pv-fleet .arrows{display:none}.pv-fleet .rail{grid-auto-columns:82%}}

/* ===== commitments seal ===== */
.pv-seal{display:grid;grid-template-columns:repeat(var(--cols,4),1fr);gap:18px;margin-top:44px}
.pv-seal .item{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:start;padding:22px;border:1px solid var(--border);border-radius:calc(var(--radius) + 6px);background:var(--card)}
.pv-seal .badge{width:64px;height:64px;border-radius:50%;background:conic-gradient(var(--q-gold) 0 75%,color-mix(in srgb,var(--q-gold) 30%,transparent) 75% 100%);display:grid;place-items:center;position:relative}
.pv-seal .badge::before{content:"";position:absolute;inset:6px;border-radius:50%;background:var(--card)}
.pv-seal .badge b{position:relative;font:800 15px/1 var(--q-serif);color:var(--fg);letter-spacing:-.02em;text-align:center}
.pv-seal h3{margin:0 0 6px;font-size:16.5px;line-height:1.3;font-weight:700}
.pv-seal p{margin:0;font-size:14px;line-height:1.5;color:var(--fg-muted)}
.pv-seal .src{grid-column:1/-1;font-size:13px;color:var(--fg-muted);margin-top:4px}
@media(max-width:1024px){.pv-seal{grid-template-columns:repeat(2,1fr)}}
@media(max-width:480px){.pv-seal{grid-template-columns:1fr}}

/* ===== before / after slider ===== */
.pv-ba{margin-top:44px;position:relative;display:grid;border-radius:calc(var(--radius) + 8px);overflow:hidden;border:1px solid var(--border);background:var(--card);--pos:50%}.pv-ba .before,.pv-ba .after{grid-area:1/1}
.pv-ba .pane{padding:40px 44px 56px;min-height:400px;box-sizing:border-box}.pv-ba .before .pane{max-width:50%;padding-right:64px}.pv-ba .after .pane{padding-left:calc(50% + 44px)}
.pv-ba .after{position:relative;background:var(--stage);color:#fff;clip-path:inset(0 0 0 var(--pos));transition:clip-path .05s linear}
.pv-ba .after .pane{height:100%}
.pv-ba .k{font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--accent-ink);margin-bottom:12px}.pv-ba .after .k{color:var(--stage-accent,var(--q-gold))}
.pv-ba h3{margin:0 0 14px;font-size:clamp(22px,2.2vw,30px);line-height:1.12;letter-spacing:-.02em;overflow-wrap:anywhere}
.pv-ba ul{list-style:none;margin:0;padding:0;display:grid;gap:10px;max-width:46ch}
.pv-ba li{display:flex;gap:10px;font-size:15.5px;line-height:1.5}.pv-ba .before li::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--fg-muted);flex:none;margin-top:8px;opacity:.5}
.pv-ba .after li::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--stage-accent,var(--q-gold));flex:none;margin-top:8px}
.pv-ba .after p,.pv-ba .before p{margin:0 0 14px;color:inherit;opacity:.8}
.pv-ba .handle{position:absolute;top:0;bottom:0;left:var(--pos);width:2px;background:var(--q-gold);transform:translateX(-1px);z-index:3;pointer-events:none}
.pv-ba .handle::after{content:"\2194";position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:48px;height:48px;border-radius:50%;background:var(--q-gold);color:var(--cta-fg);display:grid;place-items:center;font-size:20px;font-weight:700;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.pv-ba input[type=range]{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:ew-resize;z-index:4}
.pv-ba .hint{position:absolute;bottom:14px;left:50%;transform:translateX(-50%);font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--fg-muted);z-index:2;pointer-events:none}
@media(max-width:767px){.pv-ba{display:block}.pv-ba .pane{padding:26px 22px;min-height:0}.pv-ba .before .pane{max-width:none;padding-right:22px}.pv-ba .after{position:static;clip-path:none}.pv-ba .after .pane{height:auto;padding-left:22px}.pv-ba .handle,.pv-ba input,.pv-ba .hint{display:none}.pv-ba h3{font-size:24px}.pv-ba li{font-size:14.5px}}

/* ===== office hotspots ===== */
.pv-hot{position:relative;margin-top:44px;border-radius:calc(var(--radius) + 8px);overflow:hidden;border:1px solid var(--border);background:var(--bg-alt)}
.pv-hot img{width:100%;height:auto;display:block}
.pv-hot .spot{position:absolute;transform:translate(-50%,-50%);width:36px;height:36px;border-radius:50%;border:0;background:var(--q-gold);color:var(--cta-fg);font:800 15px/1 var(--q-sans);cursor:pointer;box-shadow:0 0 0 6px color-mix(in srgb,var(--q-gold) 35%,transparent),0 10px 24px rgba(0,0,0,.3);display:grid;place-items:center;transition:transform .2s}
.pv-hot .spot:hover,.pv-hot .spot[aria-expanded="true"]{transform:translate(-50%,-50%) scale(1.12)}
.pv-hot .spot::after{content:"";position:absolute;inset:-6px;border-radius:50%;border:2px solid var(--q-gold);animation:pv-pulse 2.2s ease-out infinite;opacity:0}
@keyframes pv-pulse{0%{transform:scale(.8);opacity:.9}100%{transform:scale(1.9);opacity:0}}
.pv-hot .pop{position:absolute;z-index:5;width:min(300px,80vw);background:var(--bg);color:var(--fg);border:1px solid var(--border);border-radius:14px;padding:18px 18px 16px;box-shadow:0 24px 60px rgba(0,0,0,.25);transform:translate(-50%,12px)}
.pv-hot .pop[hidden]{display:none}
.pv-hot .pop .k{font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--accent-ink)}
.pv-hot .pop h3{margin:6px 0 6px;font-size:17px;line-height:1.25}
.pv-hot .pop p{margin:0;font-size:14px;line-height:1.5;color:var(--fg-muted)}
.pv-hot .pop a{display:inline-flex;align-items:center;min-height:36px;margin-top:8px;font-weight:700;color:var(--accent-ink);text-decoration:none;font-size:14px}
.pv-hot-list{display:grid;grid-template-columns:repeat(4,1fr);gap:12px 24px;margin-top:22px;padding:0;list-style:none}
.pv-hot-list a{display:flex;align-items:center;gap:10px;min-height:44px;text-decoration:none;color:var(--fg);font-size:14.5px;font-weight:600;border-bottom:1px solid var(--border)}
.pv-hot-list a b{width:26px;height:26px;border-radius:50%;background:var(--q-gold);color:var(--cta-fg);display:grid;place-items:center;font-size:13px;flex:none}
@media(max-width:1024px){.pv-hot-list{grid-template-columns:repeat(2,1fr)}.pv-hot-list li:last-child:nth-child(odd){grid-column:1/-1}}
@media(max-width:767px){.pv-hot .spot{width:30px;height:30px;font-size:13px}.pv-hot .pop{transform:translate(-50%,10px)}.pv-hot-list{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.pv-hot .spot::after{animation:none}}

/* ===== support launcher (desktop) ===== */
.pv-sl{position:fixed;left:18px;bottom:18px;z-index:88;display:none;opacity:0;transform:translateY(10px);transition:opacity .3s,transform .3s;pointer-events:none}.pv-sl.on{opacity:1;transform:none;pointer-events:auto}
@media(min-width:768px){.pv-sl{display:block}}
.pv-sl > button{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 18px 0 14px;border-radius:999px;border:0;background:var(--stage);color:#fff;font:600 14.5px/1 var(--q-sans);cursor:pointer;box-shadow:0 14px 34px rgba(0,0,0,.28)}
.pv-sl > button i{width:10px;height:10px;border-radius:50%;background:var(--q-gold);box-shadow:0 0 0 4px color-mix(in srgb,var(--q-gold) 30%,transparent)}
.pv-sl .drawer{position:absolute;left:0;bottom:60px;width:340px;background:var(--bg);color:var(--fg);border:1px solid var(--border);border-radius:16px;box-shadow:0 30px 80px rgba(0,0,0,.3);padding:20px 20px 16px}
.pv-sl .drawer[hidden]{display:none}
.pv-sl .drawer .k{font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--accent-ink)}
.pv-sl .drawer h3{margin:6px 0 12px;font-size:19px;line-height:1.2}
.pv-sl .drawer .grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.pv-sl .drawer a{display:flex;align-items:center;min-height:46px;padding:0 12px;border:1px solid var(--border);border-radius:10px;text-decoration:none;color:var(--fg);font-weight:600;font-size:14px;background:var(--card)}
.pv-sl .drawer a:hover{border-color:var(--accent-ink);color:var(--accent-ink)}
.pv-sl .drawer .call{grid-column:1/-1;background:var(--q-gold);color:var(--cta-fg);border-color:var(--q-gold);justify-content:center}
.pv-sl .drawer p{margin:12px 0 0;font-size:13px;color:var(--fg-muted)}
.menu-open .pv-sl{display:none}

/* ===== 3D model ===== */
.pv-3d{margin-top:44px;border-radius:calc(var(--radius) + 8px);overflow:hidden;border:1px solid var(--border);background:radial-gradient(ellipse at 50% 80%,color-mix(in srgb,var(--q-gold) 14%,transparent),transparent 60%),var(--bg-alt);position:relative}
.pv-3d model-viewer{width:100%;height:520px;display:block;--poster-color:transparent}
.pv-3d .hint{position:absolute;left:18px;bottom:14px;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--fg-muted);pointer-events:none}
.pv-3d img{width:100%;height:520px;object-fit:contain;display:block}.pv-3d .fallback{position:absolute;inset:0;height:100%;padding:24px;box-sizing:border-box}.pv-3d model-viewer:defined + .fallback{display:none}.pv-3d model-viewer:not(:defined){height:520px}
@media(max-width:767px){.pv-3d model-viewer,.pv-3d img,.pv-3d model-viewer:not(:defined){height:360px}.pv-3d .fallback{height:100%}}
"""


def _btns(s, ctx):
    E = ctx["E"]
    out = ""
    if s.get("primary"):
        out += f'<a class="q-btn" href="{E(ctx["L"](s["primary"]["href"]))}">{E(s["primary"]["label"])}</a>'
    if s.get("secondary"):
        out += f'<a class="q-btn-ghost" href="{E(ctx["L"](s["secondary"]["href"]))}">{E(s["secondary"]["label"])}<span style="width:22px;height:1px;background:currentColor;display:inline-block"></span></a>'
    return f'<div class="pv-btns">{out}</div>' if out else ""


def _poster_srcset(path, rel):
    """srcset for a hero poster when a -800 sibling exists (x-poster.jpg -> x-poster-800.jpg): phones fetch ~40 KB instead of ~200 KB."""
    import glob, os
    base, ext = os.path.splitext(path)
    small = f"{base}-800{ext}"
    hits = glob.glob(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "brands", "*.assets", os.path.basename(small)))
    if not hits:
        return ""
    try:
        from PIL import Image
        w = Image.open(hits[0].replace("-800" + ext, ext)).width
    except Exception:  # noqa: BLE001
        w = 1600
    return f' srcset="{rel(small)} 800w, {rel(path)} {w}w" sizes="100vw"'


def _hero_layered(s, ctx):
    """Dark hero: background plate, pointer glow, headline, proof strip, two floating cards with depth."""
    E, RAW, L = ctx["E"], ctx["RAW"], ctx["L"]
    hid = s.get("id", "hero")
    hv = s.get("hv")
    if hv and hv.get("src"):
        pimg = hv.get("poster") or s.get("image")
        pimg_html = (f'<img class="hv-poster" src="{E(ctx["rel"](pimg))}"{_poster_srcset(pimg, ctx["rel"])} alt="" width="1600" height="900" fetchpriority="high" decoding="async">') if pimg else ""
        wb = f' data-webm="{E(ctx["rel"](hv["webm"]))}"' if hv.get("webm") else ""
        bg = (f'<div class="bg hv" data-mp4="{E(ctx["rel"](hv["src"]))}"{wb} data-poster="{E(ctx["rel"](pimg)) if pimg else ""}">{pimg_html}</div>')
    elif s.get("video"):
        poster = f' poster="{E(ctx["rel"](s["image"]))}"' if s.get("image") else ""
        bg = f'<div class="bg"><video autoplay muted loop playsinline preload="metadata"{poster} aria-hidden="true" width="{s.get("image_w", 2100)}" height="{s.get("image_h", 900)}"><source src="{E(ctx["rel"](s["video"]))}" type="video/mp4"></video></div>'
    elif s.get("slides"):
        # a crossfading set of the client's own photographs; the first is the LCP image, the rest load lazily
        n = len(s["slides"])
        imgs = "".join(f'<img src="{E(ctx["rel"](im))}" alt="" width="{s.get("image_w", 1920)}" height="{s.get("image_h", 1080)}" style="--k:{i}"'
                       + (' fetchpriority="high"' if i == 0 else ' loading="lazy"') + ' decoding="async">' for i, im in enumerate(s["slides"]))
        T, f = n * 7, 1.4  # seconds per cycle, seconds of fade
        on, fd = 100 / n, f / (n * 7) * 100
        kf = (f'<style>@keyframes pv-xf{n}{{0%{{opacity:0;transform:scale(1.03)}}{fd:.2f}%{{opacity:.9}}{on:.2f}%{{opacity:.9}}'
              f'{min(on + fd, 99):.2f}%{{opacity:0;transform:scale(1.1)}}100%{{opacity:0}}}}'
              f'@keyframes pv-cf{n}{{0%{{opacity:0}}{fd:.2f}%{{opacity:1}}{on - fd / 2:.2f}%{{opacity:1}}{on:.2f}%{{opacity:0}}100%{{opacity:0}}}}'
              f'#{E(hid)} .bg.slides img{{animation:pv-xf{n} {T}s linear infinite;animation-delay:calc(var(--k)*7s)}}'
              f'#{E(hid)} .pv-lh-cap span{{animation:pv-cf{n} {T}s linear infinite;animation-delay:calc(var(--k)*7s)}}</style>')
        bg = f'{kf}<div class="bg slides" style="--n:{n}">{imgs}</div>'
    else:
        bg = f'<div class="bg"><img src="{E(ctx["rel"](s["image"]))}" alt="" width="{s.get("image_w", 2100)}" height="{s.get("image_h", 900)}" fetchpriority="high" decoding="async"></div>' if s.get("image") else '<div class="bg"></div>'
    stats = ""
    if s.get("stats"):
        cells = "".join(f'<div><b data-static>{E(v)}</b><span>{E(l)}</span></div>' for v, l in s["stats"])
        stats = f'<div class="pv-hero-stats">{cells}</div>'
    a = s.get("card_a", {})
    b = s.get("card_b", {})
    la = "".join(f"<li>{E(x)}</li>" for x in a.get("items", []))
    ca = (f'<div class="fcard a pv-depth" data-depth="1"><div class="k">{E(a.get("eyebrow", ""))}</div><p class="t">{E(a.get("title", ""))}</p><p>{E(a.get("body", ""))}</p><ul>{la}</ul>'
          f'<a class="go" href="{E(L(a.get("href", "contact.html")))}">{E(a.get("label", "Start"))}</a></div>') if a else ""
    lb = "".join(f'<a href="{E(L(h))}">{E(t)}</a>' for t, h in b.get("links", []))
    cb = (f'<div class="fcard b pv-depth" data-depth="2"><div class="k">{E(b.get("eyebrow", ""))}</div><p class="t">{E(b.get("title", ""))}</p><p>{E(b.get("body", ""))}</p><div class="links">{lb}</div></div>') if b else ""
    lane = ""
    three = ""
    if s.get("float") and not s.get("model"):
        # a flat product photo floats where the 3D device would sit; the customer links become the lane under the copy
        lane = (f'<div class="lane"><span class="k">{E(b.get("eyebrow", "Jump to"))}</span>{lb}</div>') if b else ""
        cb = ""
        three = (f'<div class="hero3d lf-float pv-depth" data-depth="1"><div class="disc" aria-hidden="true"></div>'
                 f'<img class="fallback" src="{E(ctx["rel"](s["float"]))}" alt="{E(s.get("float_alt", ""))}" width="1200" height="900" decoding="async"></div>')
    if s.get("model"):
        # the device takes the stack; the customer links move under the copy as a strip
        lane = (f'<div class="lane"><span class="k">{E(b.get("eyebrow", "Already a customer?"))}</span>{lb}</div>') if b else ""
        cb = ""
        three = (f'<div class="hero3d pv-depth" data-depth="1"><div class="disc" aria-hidden="true"></div>'
                 f'<model-viewer src="{E(ctx["rel"](s["model"]))}" poster="{E(ctx["rel"](s["poster"]))}" alt="{E(s.get("model_alt", "A rotatable multifunction device"))}" camera-controls disable-zoom auto-rotate rotation-per-second="14deg" shadow-intensity="0" exposure="1.1" interaction-prompt="none" camera-orbit="35deg 78deg auto" loading="eager" reveal="auto"></model-viewer>'
                 f'<img class="fallback" src="{E(ctx["rel"](s["poster"]))}" alt="" width="1200" height="1200" decoding="async">'
                 f'<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.5.0/model-viewer.min.js"></script></div>')
    note = f'<div class="note">{E(s["note"])}</div>' if s.get("note") else ""
    js = f"""<script>(function(){{var h=document.getElementById("{hid}");if(!h)return;var rm=matchMedia('(prefers-reduced-motion: reduce)').matches,fine=matchMedia('(pointer:fine) and (min-width:1025px)').matches;
if(!rm&&fine){{var g=h.querySelector('.glow');h.addEventListener('pointermove',function(e){{var r=h.getBoundingClientRect();h.style.setProperty('--mx',((e.clientX-r.left)/r.width*100).toFixed(1)+'%');h.style.setProperty('--my',((e.clientY-r.top)/r.height*100).toFixed(1)+'%');
h.querySelectorAll('.pv-depth').forEach(function(c){{var d=+c.getAttribute('data-depth')||1,x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform='translate3d('+(-x*10*d).toFixed(1)+'px,'+(-y*10*d).toFixed(1)+'px,0) rotateX('+(y*-4).toFixed(2)+'deg) rotateY('+(x*5).toFixed(2)+'deg)'}})}});
h.addEventListener('pointerleave',function(){{h.querySelectorAll('.pv-depth').forEach(function(c){{c.style.transform=''}})}})}}
var hb=h.querySelector('.bg.hv');if(hb){{var mqW=matchMedia('(min-width:768px)'),mqR=matchMedia('(prefers-reduced-motion: reduce)'),vd=null,vio=null;
function hvSlow(){{var c=navigator.connection||navigator.mozConnection||navigator.webkitConnection;return !!(c&&(c.saveData||/^(slow-2g|2g|3g)$/.test(c.effectiveType||'')))}}
var hvQ=false,hvSeen=true,hvUser=false,hvBtn=null;
function hvOn(){{if(vd||hvQ||!mqW.matches||mqR.matches||hvSlow())return;hvQ=true;var go=function(){{hvQ=false;hvStart()}};var idle=function(){{(window.requestIdleCallback||function(f){{setTimeout(f,300)}})(go,{{timeout:3000}})}};document.readyState==='complete'?idle():addEventListener('load',idle,{{once:true}})}}
function hvStart(){{if(vd||!mqW.matches||mqR.matches||hvSlow())return;vd=document.createElement('video');vd.muted=true;vd.loop=true;vd.playsInline=true;vd.autoplay=true;vd.preload='metadata';vd.setAttribute('aria-hidden','true');vd.setAttribute('muted','');vd.setAttribute('playsinline','');vd.disablePictureInPicture=true;
if(hb.dataset.poster)vd.poster=hb.dataset.poster;
if(hb.dataset.webm&&vd.canPlayType('video/webm; codecs="vp9"')){{var w=document.createElement('source');w.src=hb.dataset.webm;w.type='video/webm; codecs="vp9"';vd.appendChild(w)}}
var m=document.createElement('source');m.src=hb.dataset.mp4;m.type='video/mp4';vd.appendChild(m);
vd.addEventListener('playing',function(){{vd.classList.add('on')}});hb.appendChild(vd);hvBtn=document.createElement('button');hvBtn.type='button';hvBtn.className='hv-pp';hvBtn.setAttribute('aria-label','Pause background video');hvBtn.innerHTML='<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M5 4h3.5v12H5zM11.5 4H15v12h-3.5z" fill="currentColor"/></svg><span>Pause video</span>';
hvBtn.addEventListener('click',function(){{hvUser=!hvUser;h.classList.toggle('hv-still',hvUser);if(hvUser)vd.pause();else{{var q2=vd.play();if(q2&&q2.catch)q2.catch(function(){{}})}}hvBtn.setAttribute('aria-label',hvUser?'Play background video':'Pause background video');hvBtn.querySelector('span').textContent=hvUser?'Play video':'Pause video';hvBtn.querySelector('svg').innerHTML=hvUser?'<path d="M6 4l10 6-10 6z" fill="currentColor"/>':'<path d="M5 4h3.5v12H5zM11.5 4H15v12h-3.5z" fill="currentColor"/>'}});h.appendChild(hvBtn);var pr=vd.play();if(pr&&pr.catch)pr.catch(function(){{}});
if('IntersectionObserver' in window){{vio=new IntersectionObserver(function(es){{es.forEach(function(e){{if(!vd)return;hvSeen=e.isIntersecting;if(e.isIntersecting&&!document.hidden&&!hvUser){{var q=vd.play();if(q&&q.catch)q.catch(function(){{}})}}else vd.pause()}})}});vio.observe(h)}}}}
document.addEventListener('visibilitychange',function(){{if(!vd)return;if(document.hidden)vd.pause();else if(hvSeen&&!hvUser){{var q=vd.play();if(q&&q.catch)q.catch(function(){{}})}}}});
function hvOff(){{if(!vd)return;if(vio){{vio.disconnect();vio=null}}vd.pause();vd.remove();vd=null;if(hvBtn){{hvBtn.remove();hvBtn=null}};hvUser=false}}
function hvSync(){{(mqW.matches&&!mqR.matches)?hvOn():hvOff()}}
hvSync();[mqW,mqR].forEach(function(m){{m.addEventListener?m.addEventListener('change',hvSync):m.addListener(hvSync)}})}}
var cv=h.querySelector('canvas.net');if(cv&&!rm&&cv.getContext){{var cx=cv.getContext('2d'),W,H,P=[],run=false,raf=0,col=getComputedStyle(h).getPropertyValue('--q-gold').trim()||'#65bc7b';
function size(){{var r=h.getBoundingClientRect();W=cv.width=Math.floor(r.width);H=cv.height=Math.floor(r.height);var n=W<768?22:W<1200?40:56;P=[];for(var i=0;i<n;i++)P.push({{x:Math.random()*W,y:Math.random()*H,vx:(Math.random()-.5)*.22,vy:(Math.random()-.5)*.22,r:1.2+Math.random()*1.8}})}}
function tick(){{if(!run)return;cx.clearRect(0,0,W,H);var i,j,a,b,d;for(i=0;i<P.length;i++){{a=P[i];a.x+=a.vx;a.y+=a.vy;if(a.x<0||a.x>W)a.vx*=-1;if(a.y<0||a.y>H)a.vy*=-1}}
cx.lineWidth=1;for(i=0;i<P.length;i++){{a=P[i];for(j=i+1;j<P.length;j++){{b=P[j];d=Math.hypot(a.x-b.x,a.y-b.y);if(d<150){{cx.globalAlpha=(1-d/150)*.28;cx.strokeStyle=col;cx.beginPath();cx.moveTo(a.x,a.y);cx.lineTo(b.x,b.y);cx.stroke()}}}}}}
for(i=0;i<P.length;i++){{a=P[i];cx.globalAlpha=.75;cx.fillStyle=col;cx.beginPath();cx.arc(a.x,a.y,a.r,0,6.283);cx.fill()}}cx.globalAlpha=1;raf=requestAnimationFrame(tick)}}
size();addEventListener('resize',size,{{passive:true}});
if('IntersectionObserver' in window){{new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting&&!run){{run=true;tick()}}else if(!e.isIntersecting){{run=false;cancelAnimationFrame(raf)}}}})}}).observe(h)}}else{{run=true;tick()}}}}}})();</script>"""
    net = '<canvas class="net" aria-hidden="true"></canvas>' if s.get("network", True) else ""
    cap = f'<div class="pv-lh-cap" aria-hidden="true">{"".join(f"<span style=--k:{i}>{E(c)}</span>" for i, c in enumerate(s.get("captions", [])))}</div>' if s.get("captions") else ""
    return f'''<section class="q-section pv-lh{" lf-tight" if s.get("float") else ""}{" pv-lh-photo" if s.get("slides") else ""}{" pv-lh-art" if s.get("art") else ""}" id="{E(hid)}">{bg}{net}{cap}<div class="glow" aria-hidden="true"></div><div class="q-container"><div>{f'<div class="q-eyebrow">{E(s["eyebrow"])}</div>' if s.get("eyebrow") else ""}
<h1 class="q-h1">{RAW(s["heading"])}</h1><div class="q-lead">{E(s.get("subhead", ""))}</div>{_btns(s, ctx)}{lane}{note}{stats}</div>
<div class="stack{" has3d" if three else ""}">{three}{ca}{cb}</div></div>{js}</section>'''


def _wheel_short(title):
    """A wheel segment holds a service name, not a sentence. Past 22 characters the label keeps the part before its last
    "and" ("Output Management and Integrated Solutions" becomes "Output Management"); a one-word head keeps the noun it
    shares with the tail ("Production and Wide-Format Print" becomes "Production Print")."""
    t = re.sub(r"\s+", " ", str(title)).strip()
    if len(t) > 22 and " and " in t:
        head, tail = [x.strip(" ,") for x in t.rsplit(" and ", 1)]
        if len(head.split()) == 1 and len(tail.split()) >= 2:
            head = f"{head} {tail.split()[-1]}"
        if len(head) >= 8:
            t = head
    if len(t) > 26:
        t = re.sub(r"\s+(Services|Solutions)$", "", t)
    return t


def _wheel_lines(label, width=16):
    """Wrap a segment label to short lines (three at most) so two neighbours at the foot of the wheel never run together."""
    lines, cur = [], ""
    for w in str(label).split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    if len(lines) > 3:
        lines = lines[:2] + [" ".join(lines[2:])]
    return lines


def _wheel(s, ctx):
    """Services wheel: N segments, each a link; hover or focus swaps the panel beside it. Segments lift toward the pointer."""
    E, L = ctx["E"], ctx["L"]
    wid = s.get("id", "wheel")
    items = s["items"]  # [title, blurb, href, short]
    n = len(items)
    cx = cy = 280
    r_out, r_in = 246, 120
    segs = []
    labels = []
    ticks = []
    for i, it in enumerate(items):
        a0 = -math.pi / 2 + i * 2 * math.pi / n + 0.014
        a1 = -math.pi / 2 + (i + 1) * 2 * math.pi / n - 0.014
        def pt(r, a):
            return f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}"
        large = 1 if (a1 - a0) > math.pi else 0
        d = f"M{pt(r_out, a0)} A{r_out},{r_out} 0 {large} 1 {pt(r_out, a1)} L{pt(r_in, a1)} A{r_in},{r_in} 0 {large} 0 {pt(r_in, a0)} Z"
        am = (a0 + a1) / 2
        # on the left and right segments the label runs along the same line as the number, so the label sits nearer the hub and the number nearer the rim
        _h = abs(math.cos(am))
        _lr = (r_in + r_out) / 2 - 16 * _h
        lx, ly = cx + _lr * math.cos(am), cy + _lr * math.sin(am)
        _nr = r_out - 18 + 7 * _h
        nx, ny = cx + _nr * math.cos(am), cy + _nr * math.sin(am)
        dx, dy = 9 * math.cos(am), 9 * math.sin(am)
        short = _wheel_short(it[3] if len(it) > 3 and it[3] else it[0])
        lines = _wheel_lines(short, 14 if n >= 7 else 16)
        tspans = "".join(f'<tspan x="{lx:.1f}" dy="{"0" if k == 0 else "1.2em"}">{E(t)}</tspan>' for k, t in enumerate(lines) if t)
        segs.append(f'<a href="{E(L(it[2]))}" data-i="{i}" aria-label="{E(it[0])}"><g class="segg" style="--dx:{dx:.1f}px;--dy:{dy:.1f}px"><path class="seg" d="{d}"/>'
                    f'<text class="num" x="{nx:.1f}" y="{ny + 4:.1f}" text-anchor="middle">{i + 1:02d}</text>'
                    f'<text class="lab" x="{lx:.1f}" y="{ly + 4 - 7.5 * (len(lines) - 1):.1f}" text-anchor="middle">{tspans}</text></g></a>')
        labels.append(f'<li><a href="{E(L(it[2]))}" data-i="{i}"><i></i>{E(it[0])}</a></li>')
        ticks.append(f'<line x1="{cx + (r_in - 14) * math.cos(am):.1f}" y1="{cy + (r_in - 14) * math.sin(am):.1f}" x2="{cx + (r_in - 6) * math.cos(am):.1f}" y2="{cy + (r_in - 6) * math.sin(am):.1f}"/>')
    hub_t = E(s.get("hub", ctx.get("client_short", "One")))
    hub_s = E(s.get("hub_sub", "one partner"))
    ring_id = f"{wid}-ring"
    defs = ('<defs><radialGradient id="pvw-seg" cx="50%" cy="50%" r="50%"><stop offset="55%" style="stop-color:var(--card)"/><stop offset="100%" style="stop-color:var(--bg-alt)"/></radialGradient>'
            '<linearGradient id="pvw-on" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--q-gold-bright)"/><stop offset="1" style="stop-color:var(--q-gold)"/></linearGradient>'
            '<radialGradient id="pvw-hub" cx="35%" cy="30%" r="80%"><stop offset="0" style="stop-color:var(--stage);stop-opacity:.75"/><stop offset="1" style="stop-color:var(--stage)"/></radialGradient>'
            '<filter id="pvw-shadow" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000" flood-opacity=".22"/></filter>'
            f'<path id="{ring_id}" d="M{cx},{cy} m-{r_out + 22},0 a{r_out + 22},{r_out + 22} 0 1,1 {2 * (r_out + 22)},0"/></defs>')
    svg = (f'<svg viewBox="-16 -16 592 592" role="group" aria-labelledby="{wid}-t"><title id="{wid}-t">{E(s.get("alt", "The eight product lines as a wheel"))}</title>{defs}'
           f'<circle class="orbit" cx="{cx}" cy="{cy}" r="{r_out + 12}"/><circle class="orbit2" cx="{cx}" cy="{cy}" r="{r_in - 4}"/><g class="ticks">{"".join(ticks)}</g>'
           f'{"".join(segs)}<circle class="pulse" cx="{cx}" cy="{cy}" r="{r_in - 12}"/><circle class="hub" cx="{cx}" cy="{cy}" r="{r_in - 12}"/><circle class="hubring" cx="{cx}" cy="{cy}" r="{r_in - 20}"/>'
           f'<text class="hubt" x="{cx}" y="{cy + 2}">{hub_t}</text><text class="hubs" x="{cx}" y="{cy + 24}">{hub_s}</text>'
           f'<text class="ring"><textPath href="#{ring_id}" startOffset="50%" text-anchor="middle">{E(s.get("ring", ""))}</textPath></text></svg>')
    first = items[0]
    panel = (f'<div class="panel" data-panel><div class="bignum" data-n data-ghost="01" aria-hidden="true"></div><div class="q-eyebrow">{E(s.get("panel_eyebrow", "Hover a segment"))}</div><h3 data-t>{E(first[0])}</h3><p data-b>{E(first[1])}</p>'
             f'<a class="go" data-l href="{E(L(first[2]))}">{E(s.get("link_label", "See the service"))}</a><div class="bar" aria-hidden="true"><i></i></div><ol>{"".join(labels)}</ol></div>')
    data = json.dumps([[it[0], it[1], L(it[2])] for it in items], ensure_ascii=False)
    js = f"""<script>(function(){{var w=document.getElementById("{wid}-w");if(!w)return;var D={data},t=w.querySelector('[data-t]'),b=w.querySelector('[data-b]'),l=w.querySelector('[data-l]'),cur=0;
var nn=w.querySelector('[data-n]'),bar=w.querySelector('.bar i');function show(i){{cur=i;t.textContent=D[i][0];b.textContent=D[i][1];l.setAttribute('href',D[i][2]);if(nn)nn.setAttribute('data-ghost',(i+1<10?'0':'')+(i+1));w.querySelectorAll('.segg').forEach(function(p,j){{p.classList.toggle('on',j===i)}});w.querySelectorAll('ol a').forEach(function(a,j){{a.classList.toggle('on',j===i)}});if(bar){{bar.style.animation='none';void bar.offsetWidth;bar.style.animation=''}}}}
w.querySelectorAll('svg a, ol a').forEach(function(a){{var i=+a.getAttribute('data-i');a.addEventListener('mouseenter',function(){{show(i)}});a.addEventListener('focus',function(){{show(i)}})}});show(0);
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){{var tm=0,pb=document.createElement('button'),pn=w.querySelector('.panel');pb.type='button';pb.className='pv-wpp';
function run(){{tm=setInterval(function(){{if(w.matches(':hover'))return;show((cur+1)%D.length)}},3200);pb.textContent='Pause';pb.setAttribute('aria-label','Pause automatic cycling')}}
function halt(){{clearInterval(tm);tm=0;w.classList.add('held');pb.textContent='Play';pb.setAttribute('aria-label','Resume automatic cycling')}}
pb.addEventListener('click',function(){{if(tm)halt();else{{w.classList.remove('held');run()}}}});if(pn)pn.appendChild(pb);run();
w.addEventListener('pointerenter',function(){{if(tm)halt()}},{{once:true}});w.addEventListener('focusin',function(e){{if(tm&&e.target!==pb)halt()}})}}}})();</script>"""
    head = f'<div class="pv-center" style="margin-bottom:40px"><div class="q-eyebrow">{E(s.get("eyebrow", ""))}</div><h2 class="q-h2" style="margin-top:22px;max-width:760px">{E(s["heading"])}</h2>{f"<p class=q-lead style=max-width:640px;margin:16px_auto_0>{E(s[chr(105)+chr(110)+chr(116)+chr(114)+chr(111)])}</p>".replace("_", " ") if s.get("intro") else ""}</div>'
    return f'{ctx["sec_open"](s)} <div class="q-container" id="{E(wid)}-w">{head}<div class="pv-wheel">{svg}{panel}</div></div>{js}</section>'


def _result_html(s, E):
    """The walk-through's strongest result as a figure above the steps (found in the client's own sentences by preview_recipe)."""
    r = s.get("result")
    if not isinstance(r, dict) or not r.get("figure"):
        return ""
    lab = str(r.get("label") or "")
    return (f'<p class="rx-result"><b>{E(r["figure"])}</b><span><i>{E(r.get("kicker") or "The result")}</i>{E(lab)}</span></p>')


def _flow(s, ctx):
    """Process chart: numbered nodes on a line that draws on scroll; each node opens a detail panel."""
    E = ctx["E"]
    fid = s.get("id", "flow")
    steps = s["steps"]  # {label, when, summary, title, body, receive:[...]}
    n = len(steps)
    nodes = "".join(
        f'<div class="node" role="presentation"><button type="button" data-i="{i}" aria-expanded="{"true" if i == 0 else "false"}" aria-controls="{fid}-d"><div class="dot">{i + 1}</div><h3>{E(st["label"])}</h3>'
        + (f'<div class="when">{E(st["when"])}</div>' if st.get("when") else "") + (f'<p>{E(st["summary"])}</p>' if st.get("summary") else "") + '</button></div>'
        for i, st in enumerate(steps))
    first = steps[0]
    rec = "".join(f"<li>{E(x)}</li>" for x in first.get("receive", []))
    # two layers of copy at most: when no step has a list of its own, the panel is the paragraph alone
    has_rec = any(st.get("receive") for st in steps)
    detail = (f'<div class="detail{"" if has_rec else " solo"}" id="{fid}-d" role="region" aria-live="polite"><div><div class="k" data-k>{E(s.get("detail_eyebrow", "What happens"))}</div><h4 data-t>{E(first.get("title", first["label"]))}</h4><p data-b>{E(first.get("body", ""))}</p></div>'
              + (f'<div><div class="k">{E(s.get("receive_label", "What you receive"))}</div><ul data-r>{rec}</ul></div>' if has_rec else "") + '</div>')
    data = json.dumps([[st.get("title", st["label"]), st.get("body", ""), st.get("receive", [])] for st in steps], ensure_ascii=False)
    js = f"""<script>(function(){{var f=document.getElementById("{fid}");if(!f)return;var D={data},t=f.querySelector('[data-t]'),b=f.querySelector('[data-b]'),r=f.querySelector('[data-r]'),bs=f.querySelectorAll('.node button');
bs.forEach(function(x){{x.addEventListener('click',function(){{var i=+x.getAttribute('data-i');bs.forEach(function(y,j){{y.setAttribute('aria-expanded',j===i?'true':'false')}});t.textContent=D[i][0];b.textContent=D[i][1];if(r)r.innerHTML=D[i][2].map(function(z){{var li=document.createElement('li');li.textContent=z;return li.outerHTML}}).join('')}})}});
if('IntersectionObserver' in window){{new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{f.classList.add('in')}}}})}},{{threshold:.3}}).observe(f)}}else{{f.classList.add('in')}}}})();</script>"""
    head = f'<div class="pv-center"><div class="q-eyebrow">{E(s.get("eyebrow", ""))}</div><h2 class="q-h2" style="margin-top:22px;max-width:760px">{E(s["heading"])}</h2>{f"<p class=q-lead style=max-width:640px;margin:16px_auto_0>{E(s[chr(105)+chr(110)+chr(116)+chr(114)+chr(111)])}</p>".replace("_", " ") if s.get("intro") else ""}</div>'
    head += _result_html(s, E)
    return f'{ctx["sec_open"](s)} <div class="q-container pv-flow" id="{E(fid)}" style="--n:{n}">{head}<div class="track"><div class="line" aria-hidden="true"><i></i></div>{nodes}</div>{detail}</div>{js}</section>'


def _fleet(s, ctx):
    """Device showcase: a scroll-snap rail of cutout product cards."""
    E, L = ctx["E"], ctx["L"]
    fid = s.get("id", "fleet")
    cards = []
    for it in s["items"]:  # {title, band, brands, image, bullets, href}
        bl = "".join(f"<li>{E(x)}</li>" for x in it.get("bullets", []))
        cards.append(f'<a class="dev pv-tilt" href="{E(L(it["href"]))}"><div class="img"><img src="{E(ctx["rel"](it["image"]))}" alt="{E(it.get("alt", it["title"]))}" width="600" height="600" loading="lazy" decoding="async"></div><div class="band">{E(it.get("band", ""))}</div><h3>{E(it["title"])}</h3><div class="brands">{E(it.get("brands", ""))}</div><ul>{bl}</ul><span class="go">{E(it.get("label", "See the product"))}</span></a>')
    js = f"""<script>(function(){{var f=document.getElementById("{fid}");if(!f)return;var r=f.querySelector('.rail');f.querySelectorAll('.arrows button').forEach(function(b){{b.addEventListener('click',function(){{r.scrollBy({{left:(b.getAttribute('data-d')==='l'?-1:1)*(r.clientWidth*.8),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}})}})}})}})();</script>"""
    head = f'<div class="pv-split"><h2 class="q-h2">{E(s["heading"])}</h2><p>{E(s.get("intro", ""))}</p></div>'
    return f'{ctx["sec_open"](s)} <div class="q-container" id="{E(fid)}">{head}<div class="pv-fleet"><div class="arrows" aria-hidden="true"><button type="button" data-d="l" tabindex="-1">&#8592;</button><button type="button" data-d="r" tabindex="-1">&#8594;</button></div><div class="rail">{"".join(cards)}</div></div></div>{js}</section>'


def _seal(s, ctx):
    """Commitments strip: badge marks with the things every customer gets. Sourced lines only."""
    E = ctx["E"]
    # more than four awards from repeating issuers read as a credentials inventory: four lead as cards (one per issuer first), the rest sit in one ledger line
    lead, rest = list(s["items"]), []
    marks = [str(it[0]) for it in lead]
    repeated = len(set(marks)) < len(marks) and all(len(str(it[2])) <= 64 for it in lead)   # issuers repeat: an awards wall, not a strip of figures
    if len(lead) > 4 and repeated and not s.get("all"):
        seen, first, later = set(), [], []
        for it in lead:
            (later if it[0] in seen else first).append(it)
            seen.add(it[0])
        order = first + later
        lead, rest = order[:4], order[4:]
    items = "".join(f'<div class="item"><div class="badge" aria-hidden="true"><b>{E(m)}</b></div><div><h3>{E(t)}</h3><p>{E(d)}</p></div></div>' for m, t, d in lead)
    if rest:
        items += '<ul class="more" aria-label="More distinctions">' + "".join(f'<li><b>{E(m)}</b> {E(t)}<span>{E(str(d).rstrip("."))}</span></li>' for m, t, d in rest) + '</ul>'
    src = f'<p class="src">{E(s["source"])}</p>' if s.get("source") else ""
    head = f'<div class="pv-center"><div class="q-eyebrow">{E(s.get("eyebrow", ""))}</div><h2 class="q-h2" style="margin-top:22px;max-width:760px">{E(s["heading"])}</h2>{f"<p class=q-lead style=max-width:640px;margin:16px_auto_0>{E(s[chr(105)+chr(110)+chr(116)+chr(114)+chr(111)])}</p>".replace("_", " ") if s.get("intro") else ""}</div>'
    n = len(lead)
    cols = 3 if n % 3 == 0 and n % 4 else 4  # never an orphan row (design/guardrails.md, the card-grid rule)
    return f'{ctx["sec_open"](s)} <div class="q-container">{head}<div class="pv-seal" style="--cols:{cols}">{items}{src}</div></div></section>'


def _beforeafter(s, ctx):
    """Draggable comparison of two states, driven by a range input for keyboard and touch."""
    E = ctx["E"]
    bid = s.get("id", "ba")
    b, a = s["before"], s["after"]
    lb = "".join(f"<li>{E(x)}</li>" for x in b.get("items", []))
    la = "".join(f"<li>{E(x)}</li>" for x in a.get("items", []))
    js = f"""<script>(function(){{var w=document.getElementById("{bid}");if(!w)return;var r=w.querySelector('input');r.addEventListener('input',function(){{w.style.setProperty('--pos',r.value+'%')}})}})();</script>"""
    head = f'<div class="pv-center"><div class="q-eyebrow">{E(s.get("eyebrow", ""))}</div><h2 class="q-h2" style="margin-top:22px;max-width:760px">{E(s["heading"])}</h2></div>'
    return (f'{ctx["sec_open"](s)} <div class="q-container">{head}<div class="pv-ba" id="{E(bid)}">'
            f'<div class="pane before"><div class="k">{E(b.get("eyebrow", "Before"))}</div><h3>{E(b["title"])}</h3><p>{E(b.get("body", ""))}</p><ul>{lb}</ul></div>'
            f'<div class="after"><div class="pane"><div class="k">{E(a.get("eyebrow", "After"))}</div><h3>{E(a["title"])}</h3><p>{E(a.get("body", ""))}</p><ul>{la}</ul></div></div>'
            f'<div class="handle" aria-hidden="true"></div><div class="hint">{E(s.get("hint", "Drag to compare"))}</div>'
            f'<input type="range" min="8" max="92" value="50" aria-label="{E(s.get("range_label", "Compare before and after"))}"></div></div>{js}</section>')


def _hotspots(s, ctx):
    """One image, N numbered hotspots, each opening a popover. A list of the same links below for touch and AT."""
    E, L = ctx["E"], ctx["L"]
    hid = s.get("id", "hot")
    spots, pops, lst = [], [], []
    for i, it in enumerate(s["items"], 1):  # {x, y, title, body, href, k}
        spots.append(f'<button type="button" class="spot" style="left:{it["x"]}%;top:{it["y"]}%" aria-expanded="false" aria-controls="{hid}-p{i}" aria-label="{E(it["title"])}">{i}</button>')
        pops.append(f'<div class="pop" id="{hid}-p{i}" hidden style="left:{it["x"]}%;top:{it["y"]}%"><div class="k">{E(it.get("k", ""))}</div><h3>{E(it["title"])}</h3><p>{E(it["body"])}</p><a href="{E(L(it["href"]))}">{E(it.get("label", "See it"))}</a></div>')
        lst.append(f'<li><a href="{E(L(it["href"]))}"><b>{i}</b>{E(it["title"])}</a></li>')
    js = f"""<script>(function(){{var h=document.getElementById("{hid}");if(!h)return;var bs=h.querySelectorAll('.spot');function closeAll(){{bs.forEach(function(b){{b.setAttribute('aria-expanded','false');document.getElementById(b.getAttribute('aria-controls')).hidden=true}})}}
bs.forEach(function(b){{b.addEventListener('click',function(e){{e.stopPropagation();var open=b.getAttribute('aria-expanded')==='true';closeAll();if(!open){{b.setAttribute('aria-expanded','true');var p=document.getElementById(b.getAttribute('aria-controls'));p.hidden=false;var r=h.getBoundingClientRect(),pr=p.getBoundingClientRect();if(pr.right>r.right-8)p.style.transform='translate(-100%,12px)';if(pr.left<r.left+8)p.style.transform='translate(0,12px)'}}}})}});
document.addEventListener('click',closeAll);document.addEventListener('keydown',function(e){{if(e.key==='Escape')closeAll()}})}})();</script>"""
    head = f'<div class="pv-center"><div class="q-eyebrow">{E(s.get("eyebrow", ""))}</div><h2 class="q-h2" style="margin-top:22px;max-width:760px">{E(s["heading"])}</h2>{f"<p class=q-lead style=max-width:640px;margin:16px_auto_0>{E(s[chr(105)+chr(110)+chr(116)+chr(114)+chr(111)])}</p>".replace("_", " ") if s.get("intro") else ""}</div>'
    return (f'{ctx["sec_open"](s)} <div class="q-container">{head}<div class="pv-hot" id="{E(hid)}"><img src="{E(ctx["rel"](s["image"]))}" alt="{E(s.get("alt", ""))}" width="{s.get("image_w", 1600)}" height="{s.get("image_h", 900)}" loading="lazy" decoding="async">{"".join(spots)}{"".join(pops)}</div>'
            f'<ol class="pv-hot-list">{"".join(lst)}</ol></div>{js}</section>')


def _launcher(s, ctx):
    """Floating 'already a customer' launcher with the fast-lane links. Desktop only; the sticky bar covers phones."""
    E, L = ctx["E"], ctx["L"]
    links = "".join(f'<a href="{E(L(h))}">{E(t)}</a>' for t, h in s.get("links", []))
    call = f'<a class="call" href="{E(ctx["brand"].get("phone_href", "#"))}">Call {E(ctx["brand"].get("phone", ""))}</a>' if ctx["brand"].get("phone") else ""
    js = """<script>(function(){var l=document.querySelector('.pv-sl');if(!l)return;var b=l.querySelector('button'),d=l.querySelector('.drawer');var sc=function(){l.classList.toggle('on',scrollY>560)};addEventListener('scroll',sc,{passive:true});sc();b.addEventListener('click',function(){var o=!d.hidden;d.hidden=o;b.setAttribute('aria-expanded',o?'false':'true')});document.addEventListener('keydown',function(e){if(e.key==='Escape'){d.hidden=true;b.setAttribute('aria-expanded','false')}})})();</script>"""
    return (f'<div class="pv-sl"><button type="button" aria-expanded="false" aria-controls="pv-sl-d"><i aria-hidden="true"></i>{E(s.get("label", "Already a customer?"))}</button>'
            f'<div class="drawer" id="pv-sl-d" hidden><div class="k">{E(s.get("eyebrow", "The fast lane"))}</div><h3>{E(s.get("title", "What do you need?"))}</h3><div class="grid">{links}{call}</div><p>{E(s.get("note", ""))}</p></div></div>{js}')


def _model3d(s, ctx):
    """Interactive 3D model via model-viewer, with a poster image fallback when the GLB is absent."""
    E = ctx["E"]
    head = f'<div class="pv-split"><h2 class="q-h2">{E(s["heading"])}</h2><p>{E(s.get("intro", ""))}</p></div>'
    if s.get("model"):
        mv = (f'<model-viewer src="{E(ctx["rel"](s["model"]))}" poster="{E(ctx["rel"](s["poster"]))}" alt="{E(s.get("alt", "3D model"))}" camera-controls auto-rotate rotation-per-second="18deg" shadow-intensity="1" exposure="1.05" interaction-prompt="none" loading="lazy" reveal="auto"></model-viewer>'
              f'<img class="fallback" src="{E(ctx["rel"](s["poster"]))}" alt="" width="1200" height="1200" loading="lazy">'
              f'<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.5.0/model-viewer.min.js"></script>')
    else:
        mv = f'<img src="{E(ctx["rel"](s["poster"]))}" alt="{E(s.get("alt", ""))}" width="1200" height="1200" loading="lazy">'
    return f'{ctx["sec_open"](s)} <div class="q-container">{head}<div class="pv-3d">{mv}<div class="hint">{E(s.get("hint", "Drag to rotate"))}</div></div></div></section>'


RENDER_EXTRA2 = {
    "hero-layered": _hero_layered, "wheel": _wheel, "flow": _flow, "fleet": _fleet, "seal": _seal,
    "beforeafter": _beforeafter, "hotspots": _hotspots, "model3d": _model3d,
}


# ===== depth layer: reveals, specular tilt, stage floor, fleet float, glass header, hero choreography, 3D story =====
DEPTH_CSS = r"""
/* ===== depth layer ===== */
html.pv-js .pv-rv{opacity:0;transform:translateY(22px)}
html.pv-js .pv-rv.in{opacity:1;transform:none;transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1);transition-delay:calc(var(--i,0)*70ms)}
.pv-tilt{position:relative}
.pv-tilt::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:0;transition:opacity .3s;background:radial-gradient(420px circle at var(--px,50%) var(--py,50%),rgba(255,255,255,.26),transparent 60%);mix-blend-mode:soft-light;z-index:2}
.pv-tilt:hover::after{opacity:1}
[data-dir="showcase"] .pv-grid .q-card:hover,[data-dir="showcase"] .pv-loc .q-card:hover{box-shadow:0 30px 60px rgb(var(--shade,0 5 69) / .16)}
[data-dir="showcase"] main .q-bg-alt{box-shadow:inset 0 30px 50px -40px rgb(var(--shade,0 5 69) / .35)}
.q-header.is-scrolled{backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);background:color-mix(in srgb,var(--chrome-bg) 86%,transparent)}
/* stage: perspective floor and a spotlight that follows the pointer */
.pv-stage{position:relative;overflow:hidden;isolation:isolate}
.pv-stage > .q-container{position:relative;z-index:2}
.pv-stage::before{content:"";position:absolute;left:-20%;right:-20%;bottom:-2px;height:62%;z-index:0;background:repeating-linear-gradient(90deg,color-mix(in srgb,var(--q-gold) 55%,transparent) 0 1px,transparent 1px 90px),repeating-linear-gradient(0deg,color-mix(in srgb,var(--q-gold) 55%,transparent) 0 1px,transparent 1px 90px);transform:perspective(700px) rotateX(62deg);transform-origin:50% 100%;mask-image:linear-gradient(to top,rgba(0,0,0,.85),transparent 90%);-webkit-mask-image:linear-gradient(to top,rgba(0,0,0,.85),transparent 90%);animation:pv-floor 12s linear infinite;opacity:.75}
@keyframes pv-floor{to{background-position:0 90px,0 90px}}
.pv-stage::after{content:"";position:absolute;inset:-10%;z-index:1;pointer-events:none;background:radial-gradient(560px circle at var(--mx,50%) var(--my,30%),color-mix(in srgb,var(--q-gold) 20%,transparent),transparent 62%)}
/* fleet: devices float over a floor shadow */
.pv-fleet .dev .img{position:relative}
.pv-fleet .dev .img::after{content:"";position:absolute;left:16%;right:16%;bottom:4px;height:24px;border-radius:50%;background:radial-gradient(ellipse at center,rgb(var(--shade,0 5 69) / .30),transparent 70%);filter:blur(4px);z-index:0}
.pv-fleet .dev .img img{position:relative;z-index:1;animation:pv-float 7s ease-in-out infinite}
.pv-fleet .dev:nth-child(2) .img img{animation-delay:-1.1s}.pv-fleet .dev:nth-child(3) .img img{animation-delay:-2.3s}.pv-fleet .dev:nth-child(4) .img img{animation-delay:-3.4s}.pv-fleet .dev:nth-child(5) .img img{animation-delay:-4.6s}.pv-fleet .dev:nth-child(6) .img img{animation-delay:-5.7s}
/* hero choreography, Showcase only, JS on */
html.pv-js [data-dir="showcase"] .pv-lh .q-container > div:first-child > *{animation:pv-up .7s cubic-bezier(.2,.7,.2,1) both}
html.pv-js [data-dir="showcase"] .pv-lh .q-container > div:first-child > :nth-child(2){animation-delay:.06s}
html.pv-js [data-dir="showcase"] .pv-lh .q-container > div:first-child > :nth-child(3){animation-delay:.14s}
html.pv-js [data-dir="showcase"] .pv-lh .q-container > div:first-child > :nth-child(4){animation-delay:.22s}
html.pv-js [data-dir="showcase"] .pv-lh .q-container > div:first-child > :nth-child(5){animation-delay:.3s}
html.pv-js [data-dir="showcase"] .pv-lh .q-container > div:first-child > :nth-child(6){animation-delay:.38s}
html.pv-js [data-dir="showcase"] .pv-lh .q-container > div:first-child > :nth-child(7){animation-delay:.46s}
html.pv-js [data-dir="showcase"] .pv-lh .hero3d{animation:pv-in3d 1s cubic-bezier(.2,.7,.2,1) both,pv-float 8s ease-in-out 1s infinite}
html.pv-js [data-dir="showcase"] .pv-lh .fcard.a{animation:pv-up .8s cubic-bezier(.2,.7,.2,1) .5s both}
@keyframes pv-up{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes pv-in3d{from{opacity:0;transform:translateY(30px) scale(.94)}to{opacity:1;transform:none}}
/* 3D story: the device stays put while the steps scroll */
.pv-story{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start;margin-top:44px}
.pv-story .stage{position:sticky;top:96px;height:min(70vh,640px);border-radius:calc(var(--radius) + 8px);background:radial-gradient(ellipse at 50% 85%,color-mix(in srgb,var(--q-gold) 16%,transparent),transparent 60%),var(--bg-alt);border:1px solid var(--border);overflow:hidden}
.pv-story .stage model-viewer{width:100%;height:100%;display:block;--poster-color:transparent}
.pv-story .stage .fallback{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:28px;box-sizing:border-box}
.pv-story .stage model-viewer:defined + .fallback{display:none}
.pv-story .stage .tag{position:absolute;left:18px;top:16px;z-index:2;font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--accent-ink);background:var(--card);border:1px solid var(--border);border-radius:999px;padding:8px 12px}
.pv-story .stage .hint{position:absolute;right:18px;bottom:14px;z-index:2;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--fg-muted);pointer-events:none}
.pv-story .steps{display:grid;gap:10vh;padding:8vh 0 10vh}
.pv-story .step{transition:color .4s,border-color .4s;padding:8px 0 8px 26px;border-left:2px solid var(--border);color:var(--fg-muted)}
.pv-story .step h3{color:inherit}.pv-story .step:not(.on) li::before{background:var(--border)}
.pv-story .step.on{color:var(--fg);border-left-color:var(--q-gold)}
.pv-story .step .k{font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--accent-ink)}
.pv-story .step h3{margin:8px 0 10px;font-size:26px;line-height:1.15;letter-spacing:-.01em}
.pv-story .step p{margin:0;color:var(--fg-muted);line-height:1.6;max-width:46ch}
.pv-story .step ul{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px}
.pv-story .step li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.5}.pv-story .step li::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--q-gold);flex:none;margin-top:8px}
@media(max-width:900px){.pv-story{grid-template-columns:1fr;gap:18px}.pv-story .stage{top:64px;height:42vh;z-index:3}.pv-story .steps{gap:36px;padding:8px 0}.pv-story .step{color:var(--fg)}}
@media print{html.pv-js .pv-rv{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){html.pv-js .pv-rv{opacity:1;transform:none}.pv-stage::before{animation:none}.pv-fleet .dev .img img{animation:none}html.pv-js [data-dir="showcase"] .pv-lh .q-container > div:first-child > *,html.pv-js [data-dir="showcase"] .pv-lh .hero3d,html.pv-js [data-dir="showcase"] .pv-lh .fcard.a{animation:none}.pv-story .step{color:var(--fg)}}
"""
EXTRA_CSS2 = EXTRA_CSS2 + DEPTH_CSS

TIMELINE_CSS = r"""
/* ===== history stage (timeline): fixed dark navy like the explorer, in every theme ===== */
.pv-tl-stage{--tl-ground:#0b1220;--tl-ground2:#121c30;--tl-fg:#f4f6fb;--tl-mut:#b7c0d3;--tl-hi:color-mix(in srgb,var(--q-gold) 52%,#fff);--tl-gold:color-mix(in srgb,var(--q-gold) 78%,#fff);position:relative;overflow:hidden;overflow:clip;isolation:isolate;color:var(--tl-fg);background:radial-gradient(1100px 420px at 50% -8%,color-mix(in srgb,var(--q-gold) 20%,transparent),transparent 70%),radial-gradient(900px 500px at 100% 100%,rgba(70,110,190,.16),transparent 70%),linear-gradient(180deg,var(--tl-ground),var(--tl-ground2) 55%,var(--tl-ground));padding-block:clamp(72px,8vw,120px)}
.pv-tl-stage::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 1px,transparent 1px 96px);-webkit-mask-image:linear-gradient(180deg,transparent,#000 30%,#000 70%,transparent);mask-image:linear-gradient(180deg,transparent,#000 30%,#000 70%,transparent)}
.pv-tl-stage .tl-wrap{max-width:min(1400px,100%)}
.pv-tl-stage .q-eyebrow{color:var(--tl-hi)}
.pv-tl-stage .q-h2{color:#fff}
.pv-tl-stage .q-lead{color:var(--tl-mut);max-width:640px;margin:16px auto 0}
.tl-span{display:inline-flex;align-items:center;gap:14px;margin-top:26px;padding:9px 20px;border:1px solid rgba(255,255,255,.16);border-radius:999px;background:rgba(255,255,255,.04);font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--tl-mut)}
.tl-span b{color:#fff;font-weight:700;letter-spacing:.08em}.tl-span i{display:block;width:56px;height:1px;background:linear-gradient(90deg,var(--tl-hi),transparent)}.tl-span span{color:var(--tl-hi);font-weight:700}
.pv-tl2{position:relative;margin-top:clamp(40px,5vw,72px);--gap:22px;--tlsec:2.4s;perspective:1400px}
.pv-tl2 + .pv-tl2{margin-top:56px}
.pv-tl2 .line{position:absolute;left:0;right:0;top:78px;height:2px;background:rgba(255,255,255,.14);z-index:0;border-radius:2px}
.pv-tl2 .line i{position:absolute;left:0;top:-1px;bottom:-1px;width:100%;border-radius:2px;background:linear-gradient(90deg,color-mix(in srgb,var(--q-gold) 60%,transparent),var(--tl-hi));box-shadow:0 0 14px color-mix(in srgb,var(--q-gold) 70%,transparent);transition:width var(--tlsec) linear}
.pv-tl2 .line i::after{content:"";position:absolute;right:-6px;top:50%;width:14px;height:14px;margin-top:-7px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px color-mix(in srgb,var(--q-gold) 35%,transparent),0 0 22px 8px var(--tl-hi);opacity:0;transition:opacity .4s calc(var(--tlsec) - .2s)}
.pv-tl2 ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n,6),minmax(0,1fr));gap:0 var(--gap);position:relative;z-index:1;transform-style:preserve-3d}
.pv-tl2 li{position:relative;padding-top:112px;transform-style:preserve-3d;transition:opacity .45s,filter .45s}
.pv-tl2 li .y{position:absolute;left:0;top:0;font:800 clamp(40px,4vw,60px)/1 var(--q-serif);letter-spacing:-.04em;color:#fff;-webkit-text-stroke:1.5px transparent;transition:color .9s,-webkit-text-stroke-color .9s;white-space:nowrap}
.pv-tl2 li .dot{position:absolute;left:0;top:70px;width:18px;height:18px;border-radius:50%;background:var(--tl-hi);border:3px solid #fff;box-shadow:0 0 0 7px color-mix(in srgb,var(--q-gold) 26%,transparent),0 0 20px 3px color-mix(in srgb,var(--q-gold) 80%,transparent);z-index:2;transition:transform .5s,box-shadow .5s}
.pv-tl2 li .card{position:relative;height:100%;border-radius:calc(var(--radius) + 6px);background:linear-gradient(180deg,rgba(255,255,255,.085),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.12);box-shadow:0 24px 40px -24px rgba(0,0,0,.7);overflow:hidden;transform:rotateY(var(--ry,0deg));transform-origin:50% 60%;transition:transform .6s cubic-bezier(.2,.7,.2,1),box-shadow .6s,border-color .4s}
.pv-tl2 li:nth-child(odd) .card{--ry:7deg}.pv-tl2 li:nth-child(even) .card{--ry:-7deg}
.pv-tl2 li .card::after{content:"";position:absolute;inset:0;pointer-events:none;border-radius:inherit;background:linear-gradient(115deg,transparent 38%,rgba(255,255,255,.2) 50%,transparent 62%);transform:translateX(-120%);z-index:3}
.pv-tl2 li .img{position:relative;aspect-ratio:var(--ar,4/5);overflow:hidden;background:#0a1020}
.pv-tl2 li .img::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,color-mix(in srgb,#0b1220 30%,transparent) 0%,transparent 35%,rgba(11,18,32,.88) 100%),linear-gradient(135deg,color-mix(in srgb,var(--q-gold) 26%,transparent),rgba(40,80,170,.28));mix-blend-mode:normal;transition:opacity .7s}
.pv-tl2 li .img img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(.7) contrast(1.05);transform:scale(1.02);transition:transform 7s cubic-bezier(.2,.6,.2,1),filter .7s}
.pv-tl2 li .img.ph{background:radial-gradient(circle at 50% 46%,color-mix(in srgb,var(--q-gold) 22%,transparent),transparent 62%),linear-gradient(160deg,#16233d,#0b1220)}
.pv-tl2 li .img.ph::after{background:repeating-radial-gradient(circle at 50% 46%,transparent 0 22px,rgba(255,255,255,.08) 22px 23px);-webkit-mask-image:radial-gradient(circle at 50% 46%,#000,transparent 72%);mask-image:radial-gradient(circle at 50% 46%,#000,transparent 72%)}
.pv-tl2 li .img.ph b{position:absolute;left:50%;top:46%;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;background:var(--tl-hi);box-shadow:0 0 0 8px color-mix(in srgb,var(--q-gold) 24%,transparent),0 0 26px 6px var(--tl-hi);z-index:2}
.pv-tl2 li h3{margin:0;padding:18px 16px 8px;font-size:clamp(15.5px,1vw + 4px,18.5px);line-height:1.22;color:#fff;letter-spacing:-.005em}
.pv-tl2 li p{margin:0;padding:0 16px 18px;color:var(--tl-mut);font-size:clamp(13.5px,.8vw + 3.5px,15.5px);line-height:1.55}
.pv-tl2:not(.has-img) li .card{padding-top:4px}
.pv-tl2:not(.has-img) li:nth-child(odd) .card{--ry:2.5deg}.pv-tl2:not(.has-img) li:nth-child(even) .card{--ry:-2.5deg}
.pv-tl2:not(.has-img) li h3{padding-top:16px}
/* hover / focus: the card lifts and squares up, the rest recede */
.pv-tl2 ol:has(li:hover) li:not(:hover),.pv-tl2 ol:has(li:focus-within) li:not(:focus-within){opacity:.5;filter:saturate(.7)}
.pv-tl2 li:hover .card,.pv-tl2 li:focus-within .card{transform:translateY(-12px) rotateY(0) scale(1.035);border-color:var(--tl-hi);box-shadow:0 34px 50px -20px rgba(0,0,0,.85),0 0 0 1px color-mix(in srgb,var(--q-gold) 60%,transparent),0 0 34px -4px color-mix(in srgb,var(--q-gold) 55%,transparent);z-index:5}
.pv-tl2 li:hover .card::after{transform:translateX(120%);transition:transform 1.1s cubic-bezier(.2,.7,.2,1)}
.pv-tl2 li:hover .img img{transform:scale(1.16);filter:saturate(1) contrast(1.05)}
.pv-tl2 li:hover .img::after{opacity:.55}
.pv-tl2 li:hover .dot{transform:scale(1.3)}
.pv-tl2 li:hover .y{color:var(--tl-hi)}
/* scroll reveal: hidden only while scripted and not yet in view; with no script or reduced motion the final state shows */
@media(prefers-reduced-motion:no-preference){
html.pv-js .pv-tl2:not(.in) .line i{width:0}
html.pv-js .pv-tl2:not(.in) li{opacity:0}
html.pv-js .pv-tl2:not(.in) li .card{transform:translateY(34px) rotateY(var(--ry,0deg))}
html.pv-js .pv-tl2:not(.in) li .dot{transform:scale(.2);box-shadow:none;background:#3a4560}
html.pv-js .pv-tl2.in li{transition:opacity .8s calc(var(--i)*var(--tlsec)/var(--n)),filter .45s}
html.pv-js .pv-tl2.in li .card{transition:transform 1s cubic-bezier(.2,.7,.2,1) calc(var(--i)*var(--tlsec)/var(--n) + .15s),box-shadow .6s,border-color .4s}
html.pv-js .pv-tl2.in li .dot{transition:transform .6s cubic-bezier(.3,1.6,.5,1) calc(var(--i)*var(--tlsec)/var(--n)),box-shadow .6s,background .4s}
html.pv-js .pv-tl2.in li .y{transition:color 1s calc(var(--i)*var(--tlsec)/var(--n)),-webkit-text-stroke-color 1s calc(var(--i)*var(--tlsec)/var(--n))}
html.pv-js .pv-tl2.in li .card::after{animation:tlsheen 1.3s calc(var(--i)*var(--tlsec)/var(--n) + .5s) both}
html.pv-js .pv-tl2:not(.in) li .y{color:transparent;-webkit-text-stroke-color:rgba(255,255,255,.55)}
}
@keyframes tlsheen{from{transform:translateX(-120%)}to{transform:translateX(120%)}}
.pv-tl2 li:hover .y{color:var(--tl-hi)}
/* long labels (dates, phrases) wrap and shrink instead of pushing the row wide */
.pv-tl2 li.long .y{white-space:normal;font-size:clamp(22px,2vw,30px)!important;line-height:1.06;max-width:100%;letter-spacing:-.02em;overflow-wrap:anywhere}
/* density by item count */
.pv-tl2[data-n="1"],.pv-tl2[data-n="2"],.pv-tl2[data-n="3"]{--ar:3/2}
.pv-tl2[data-n="4"],.pv-tl2[data-n="5"]{--ar:4/3.6}
.pv-tl2[data-n="3"] ol,.pv-tl2[data-n="2"] ol,.pv-tl2[data-n="1"] ol{gap:0 clamp(24px,3vw,44px)}
.pv-tl2[data-n="7"]{--gap:16px}
.pv-tl2[data-n="7"] li h3{font-size:clamp(14.5px,.7vw + 5px,16.5px);padding:14px 12px 6px}
.pv-tl2[data-n="7"] li p{font-size:clamp(13px,.6vw + 4.5px,14.5px);padding:0 12px 14px}
.pv-tl2[data-n="7"] li .y{font-size:clamp(32px,3.2vw,48px)}
.pv-tl2[data-n="7"] .img{--ar:1/1}
.pv-tl2[data-n="3"] li h3,.pv-tl2[data-n="4"] li h3{font-size:clamp(17px,1.3vw + 4px,21px)}
.pv-tl2[data-n="3"] li p,.pv-tl2[data-n="4"] li p{font-size:clamp(15px,.5vw + 9px,16.5px)}
@media(min-width:1024px) and (max-width:1199px){.pv-tl2{--gap:14px}.pv-tl2 li h3{padding:14px 12px 6px}.pv-tl2 li p{padding:0 12px 14px}.pv-tl2 li{padding-top:104px}.pv-tl2 li .y{font-size:clamp(34px,3.6vw,46px)}}
/* tablet: three columns that wrap, each with its own connecting segment */
@media(min-width:768px) and (max-width:1023px){
.pv-tl2 .line{display:none}
.pv-tl2 ol{grid-template-columns:repeat(3,minmax(0,1fr));gap:56px 22px}
.pv-tl2 li::before{content:"";position:absolute;left:0;right:-22px;top:78px;height:2px;background:linear-gradient(90deg,var(--tl-hi),color-mix(in srgb,var(--q-gold) 40%,transparent));opacity:.7;box-shadow:0 0 10px color-mix(in srgb,var(--q-gold) 60%,transparent)}
.pv-tl2 li:nth-child(3n)::before{right:0}
.pv-tl2 li .card{--ry:0deg!important}
.pv-tl2 .img{--ar:4/3.4!important}
.pv-tl2 li h3{font-size:18px!important;padding:16px 16px 8px!important}.pv-tl2 li p{font-size:15px!important;padding:0 16px 16px!important}
.pv-tl2 li .y{font-size:clamp(40px,6vw,54px)!important}
}
/* phones: a vertical list down a glowing rail */
@media(max-width:767px){
.pv-tl-stage{padding-block:64px}
.pv-tl2{margin-top:36px;perspective:none}.pv-tl2 + .pv-tl2{margin-top:36px}
.pv-tl2 .line{left:8px;right:auto;top:6px;bottom:6px;width:2px;height:auto}
.pv-tl2 .line i{left:-1px;right:-1px;top:0;bottom:auto;width:auto;height:100%;transition:height var(--tlsec) linear;background:linear-gradient(180deg,color-mix(in srgb,var(--q-gold) 60%,transparent),var(--tl-hi))}
.pv-tl2 .line i::after{display:none}
html.pv-js .pv-tl2:not(.in) .line i{height:0;width:auto}
.pv-tl2 ol{grid-template-columns:1fr!important;gap:36px;padding-left:40px}
.pv-tl2 li{padding-top:0}
.pv-tl2 li .dot{left:-40px;top:10px}
.pv-tl2 li .y{position:static;display:block;font-size:44px;margin-bottom:12px}
.pv-tl2 li .card{--ry:0deg!important}
.pv-tl2 .img{--ar:16/10!important}
.pv-tl2 li h3{font-size:19px!important}.pv-tl2 li p{font-size:16px!important}
.pv-tl2 li:hover .card{transform:none}
.tl-span{font-size:13px;gap:8px;padding:8px 12px}.tl-span i{width:30px}
}
@media(hover:none){.pv-tl2 ol:has(li:hover) li:not(:hover){opacity:1;filter:none}.pv-tl2 li:hover .card{transform:rotateY(var(--ry,0deg));box-shadow:0 24px 40px -24px rgba(0,0,0,.7);border-color:rgba(255,255,255,.12)}}
@media(prefers-reduced-motion:reduce){.pv-tl2 *,.pv-tl2 li .card,.pv-tl2 li .card::after{transition:none!important;animation:none!important}.pv-tl2 li .img img{transform:none}}

"""
EXTRA_CSS2 = EXTRA_CSS2 + TIMELINE_CSS

DEPTH_JS = r"""(function(){var d=document.documentElement;d.classList.add('pv-js');var rm=matchMedia('(prefers-reduced-motion: reduce)').matches,fine=matchMedia('(pointer:fine) and (min-width:1025px)').matches,dir=d.getAttribute('data-dir')||'';
/* reveal below the first section, staggered per parent */
if(!rm&&'IntersectionObserver' in window){var first=document.querySelector('main > section');
var sel='main .q-card,main .pv-stat,main .pv-svc a,main .pv-seal .item,main .pv-flow .node,main .pv-fleet .dev,main .pv-hot-list li,main .pv-wheel,main .pv-ba,main .pv-3d,main .pv-cmp,main .pv-story .stage,main .pv-map-svg,main .pv-tl2 li,main .pv-work .w,main .pv-awards .a,main .pv-post,main .pv-quote,main .pv-cs,main .pv-metric,main section .q-h2,main section .q-lead,main .pv-proof b';
var els=[].slice.call(document.querySelectorAll(sel)).filter(function(e){return !(first&&first.contains(e))&&!e.closest('.pv-lh')});
els.forEach(function(e){var p=e.parentElement;p.__pvN=p.__pvN||0;e.style.setProperty('--i',Math.min(p.__pvN,8));p.__pvN++;e.classList.add('pv-rv')});
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting||x.boundingClientRect.top<0){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:0,rootMargin:'0px 0px 35% 0px'});
/* safety: nothing stays hidden. A fast scroll, a hash jump or a print reveals everything at or above the fold */
addEventListener('scroll',function(){var h=innerHeight*1.4;els.forEach(function(e){if(!e.classList.contains('in')&&e.getBoundingClientRect().top<h)e.classList.add('in')})},{passive:true});
setTimeout(function(){els.forEach(function(e){if(e.getBoundingClientRect().top<innerHeight*1.4)e.classList.add('in')})},1200);
addEventListener('hashchange',function(){els.forEach(function(e){if(e.getBoundingClientRect().top<innerHeight)e.classList.add('in')})});
els.forEach(function(e){io.observe(e)});setTimeout(function(){els.forEach(function(e){var r=e.getBoundingClientRect();if(r.top<innerHeight)e.classList.add('in')})},900)}
/* specular highlight follows the pointer on tilting cards */
function tilt(c){c.style.transformStyle='preserve-3d';c.style.transition='transform .25s ease, box-shadow .25s ease';
c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;c.style.setProperty('--px',(x*100).toFixed(1)+'%');c.style.setProperty('--py',(y*100).toFixed(1)+'%');c.style.transform='perspective(900px) rotateX('+((y-.5)*-6).toFixed(2)+'deg) rotateY('+((x-.5)*6).toFixed(2)+'deg) translateY(-3px)'});
c.addEventListener('pointerleave',function(){c.style.transform=''})}
if(!rm&&fine){document.querySelectorAll('.pv-tilt').forEach(function(c){c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect();c.style.setProperty('--px',((e.clientX-r.left)/r.width*100).toFixed(1)+'%');c.style.setProperty('--py',((e.clientY-r.top)/r.height*100).toFixed(1)+'%')})});
if(dir==='showcase'){document.querySelectorAll('main .pv-grid .q-card,main .pv-loc .q-card,main .pv-seal .item').forEach(function(c){if(!c.classList.contains('pv-tilt')){c.classList.add('pv-tilt');tilt(c)}})}}
/* stage floor and spotlight on the proof band, Showcase */
if(dir==='showcase'){var st=document.getElementById('proof');if(st){st.classList.add('pv-stage');if(!rm&&fine){st.addEventListener('pointermove',function(e){var r=st.getBoundingClientRect();st.style.setProperty('--mx',((e.clientX-r.left)/r.width*100).toFixed(1)+'%');st.style.setProperty('--my',((e.clientY-r.top)/r.height*100).toFixed(1)+'%')})}}}
})();"""


def _story3d(s, ctx):
    """Scroll story: the device holds still in a sticky stage and turns to a new camera orbit for each step."""
    E, L = ctx["E"], ctx["L"]
    sid = s.get("id", "story")
    steps = s["steps"]  # {k, title, body, points[], orbit}
    poster = ctx["rel"](s["poster"])
    if s.get("model"):
        stage = (f'<model-viewer src="{E(ctx["rel"](s["model"]))}" poster="{E(poster)}" alt="{E(s.get("alt", "A rotatable device"))}" camera-controls disable-zoom interaction-prompt="none" interpolation-decay="260" camera-orbit="{E(steps[0].get("orbit", "35deg 78deg auto"))}" shadow-intensity="0" exposure="1.05" loading="lazy" reveal="auto"></model-viewer>'
                 f'<img class="fallback" src="{E(poster)}" alt="" width="1200" height="1200" loading="lazy">'
                 f'<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.5.0/model-viewer.min.js"></script>')
    else:
        stage = f'<img src="{E(poster)}" alt="{E(s.get("alt", ""))}" width="1200" height="1200" loading="lazy" style="width:100%;height:100%;object-fit:contain;padding:28px;box-sizing:border-box">'
    items = "".join(
        f'<div class="step{" on" if i == 0 else ""}" data-orbit="{E(st.get("orbit", ""))}" data-k="{E(st.get("k", ""))}"><div class="k">{E(st.get("k", ""))}</div><h3>{E(st["title"])}</h3><p>{E(st.get("body", ""))}</p>'
        + (f'<ul>{"".join(f"<li>{E(x)}</li>" for x in st["points"])}</ul>' if st.get("points") else "") + '</div>'
        for i, st in enumerate(steps))
    cta = f'<div style="margin-top:28px"><a class="q-btn" href="{E(L(s["cta"]["href"]))}">{E(s["cta"]["label"])}</a></div>' if s.get("cta") else ""
    head = f'<div class="pv-center"><div class="q-eyebrow">{E(s.get("eyebrow", ""))}</div><h2 class="q-h2" style="margin-top:22px;max-width:760px">{E(s["heading"])}</h2>{f"<p class=q-lead style=max-width:640px;margin:16px_auto_0>{E(s[chr(105)+chr(110)+chr(116)+chr(114)+chr(111)])}</p>".replace("_", " ") if s.get("intro") else ""}</div>'
    js = f"""<script>(function(){{var w=document.getElementById("{sid}");if(!w)return;var mv=w.querySelector('model-viewer'),tag=w.querySelector('.tag'),steps=w.querySelectorAll('.step');
function on(el){{steps.forEach(function(x){{x.classList.toggle('on',x===el)}});if(tag)tag.textContent=el.getAttribute('data-k')||'';var o=el.getAttribute('data-orbit');if(mv&&o){{mv.setAttribute('camera-orbit',o)}}}}
if('IntersectionObserver' in window){{new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting)on(e.target)}})}},{{rootMargin:'-42% 0px -42% 0px',threshold:0}}).observe;var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting)on(e.target)}})}},{{rootMargin:'-42% 0px -42% 0px',threshold:0}});steps.forEach(function(x){{io.observe(x)}})}}}})();</script>"""
    return (f'{ctx["sec_open"](s)} <div class="q-container">{head}<div class="pv-story" id="{E(sid)}">'
            f'<div class="stage"><span class="tag">{E(steps[0].get("k", ""))}</span>{stage}<span class="hint">{E(s.get("hint", "Drag to turn"))}</span></div>'
            f'<div class="steps">{items}{cta}</div></div></div>{js}</section>')


RENDER_EXTRA2["story3d"] = _story3d


# ===== the work: real projects as an editorial mosaic, and the awards wall =====
WORK_CSS = r"""
.pv-work-sec{background:var(--stage);color:#fff}
.pv-work-sec .q-h2{color:#fff}.pv-work-sec .q-lead{color:rgba(255,255,255,.78)}.pv-work-sec .q-eyebrow{color:var(--stage-accent,var(--q-gold))}
.pv-work-sec .q-eyebrow::before{background:var(--stage-accent,var(--q-gold))}
.pv-work-head{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;margin-bottom:44px;flex-wrap:wrap}
.pv-work-head .q-lead{max-width:520px;margin:0}
.pv-work{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:clamp(190px,17vw,250px);gap:14px}
.pv-work .w{position:relative;display:block;overflow:hidden;border-radius:calc(var(--radius) + 6px);background:#000;color:#fff;text-decoration:none;grid-column:span 2;isolation:isolate}
.pv-work .w:first-child{grid-column:span 4;grid-row:span 2}
.pv-work.n5 .w:nth-child(n+4),.pv-work.n7 .w:nth-child(n+4){grid-column:span 3}
.pv-work .w img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1),opacity .4s;opacity:.92}
.pv-work .w::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 35%,rgba(0,0,0,.82) 100%);z-index:1}
.pv-work .w:hover img,.pv-work .w:focus-visible img{transform:scale(1.06);opacity:1}
.pv-work .cap{position:absolute;left:0;right:0;bottom:0;padding:20px 22px;z-index:2}
.pv-work .w:first-child .cap{padding:30px 32px}
.pv-work .chip{display:inline-block;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;padding:6px 10px;border-radius:999px;background:var(--q-gold);color:var(--cta-fg);margin-bottom:10px}
.pv-work h3{margin:0;font-size:18px;line-height:1.2;letter-spacing:-.01em;color:#fff}
.pv-work .w:first-child h3{font-size:clamp(24px,2.4vw,34px)}
.pv-work .cap p{margin:6px 0 0;font-size:14px;line-height:1.45;color:rgba(255,255,255,.8);max-width:52ch}
.pv-work .w:not(:first-child) .cap p{display:none}
.pv-work-foot{margin-top:28px;font-size:13.5px;color:rgba(255,255,255,.6)}
@media(max-width:900px){.pv-work{grid-template-columns:1fr 1fr;grid-auto-rows:220px}.pv-work .w,.pv-work .w:first-child,.pv-work.n5 .w:nth-child(n),.pv-work.n7 .w:nth-child(n){grid-column:span 1;grid-row:span 1}.pv-work .w:first-child{grid-column:span 2;grid-row:span 1;min-height:300px}}
@media(max-width:560px){.pv-work{grid-template-columns:1fr;grid-auto-rows:auto}.pv-work .w,.pv-work .w:first-child{grid-column:span 1;min-height:0;aspect-ratio:4/3}.pv-work .w:not(:first-child) .cap p{display:block}.pv-work .cap,.pv-work .w:first-child .cap{padding:18px}.pv-work .w:first-child h3{font-size:22px}}
@media(prefers-reduced-motion:reduce){.pv-work .w img{transition:none}}
.pv-awards{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:8px}
@media(max-width:820px){.pv-awards{grid-template-columns:repeat(2,1fr)}}
.pv-awards .a{background:var(--card);border:1px solid var(--border);border-radius:calc(var(--radius) + 4px);padding:18px 16px 16px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:12px}
.pv-awards .a img{width:100%;max-width:150px;height:110px;object-fit:contain}
.pv-awards .a b{font-size:14px;line-height:1.3}
.pv-awards .a span{font-size:12.5px;line-height:1.4;color:var(--fg-muted)}
"""


def _work(s, ctx):
    """Real projects as a mosaic: the first is the feature, each card names the project and the award it won."""
    E, L = ctx["E"], ctx["L"]
    items = s["items"]  # {"title","line","image","chip","href","alt"}
    cards = []
    for i, it in enumerate(items):
        chip = f'<span class="chip">{E(it["chip"])}</span>' if it.get("chip") else ""
        tag = "a" if it.get("href") else "div"
        href = f' href="{E(L(it["href"]))}"' if it.get("href") else ""
        cards.append(f'<{tag} class="w"{href}><img src="{E(ctx["rel"](it["image"]))}" alt="{E(it.get("alt", it["title"]))}" width="1600" height="1000" loading="{"eager" if i < 3 else "lazy"}" decoding="async">'
                     f'<div class="cap">{chip}<h3>{E(it["title"])}</h3><p>{E(it.get("line", ""))}</p></div></{tag}>')
    eyebrow = f'<div class="q-eyebrow">{E(s["eyebrow"])}</div>' if s.get("eyebrow") else ""
    intro = f'<p class="q-lead">{E(s["intro"])}</p>' if s.get("intro") else ""
    foot = f'<div class="pv-work-foot">{E(s["foot"])}</div>' if s.get("foot") else ""
    sid = f' id="{E(s["id"])}"' if s.get("id") else ""
    return (f'<section class="q-section pv-work-sec"{sid}><div class="q-container"><div class="pv-work-head"><div>{eyebrow}'
            f'<h2 class="q-h2" style="margin-top:22px;max-width:720px">{E(s["heading"])}</h2></div>{intro}</div>'
            f'<div class="pv-work n{len(items)}">{"".join(cards)}</div>{foot}</div></section>')


def _awards(s, ctx):
    """The awards wall: the badges the client publishes, each with who gave it and when."""
    E = ctx["E"]
    cells = "".join(f'<div class="a"><img src="{E(ctx["rel"](im))}" alt="{E(t)}" width="300" height="220" loading="lazy" decoding="async"><b>{E(t)}</b><span>{E(d)}</span></div>'
                    for im, t, d in s["items"])
    eyebrow = f'<div class="q-eyebrow">{E(s["eyebrow"])}</div>' if s.get("eyebrow") else ""
    intro = f'<p class="q-lead" style="max-width:640px;margin:16px auto 0">{E(s["intro"])}</p>' if s.get("intro") else ""
    return (f'{ctx["sec_open"](s)} <div class="q-container"><div class="pv-center" style="margin-bottom:40px">{eyebrow}'
            f'<h2 class="q-h2" style="margin-top:22px;max-width:760px">{E(s["heading"])}</h2>{intro}</div><div class="pv-awards">{cells}</div></div></section>')


RENDER_EXTRA2["work"] = _work
RENDER_EXTRA2["awards"] = _awards
EXTRA_CSS2 = EXTRA_CSS2 + WORK_CSS
