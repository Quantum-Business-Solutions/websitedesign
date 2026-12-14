"""The signature kit: the finishing moves that made the best sites we studied (Spectrum, DMP, IMS, Van Ausdall) read as designed.

It is on by default for every build, so the first three options carry it without anyone asking.

  * a gradient hairline where one section meets the next (every direction)
  * a curved, softly glowing divider (Showcase and the dark directions only)
  * one italic accent word in a headline, written {{like this}} in the content file; it takes the brand accent,
    corrected by a small script so it always reads on the ground behind it
  * a stat colour taken from the brief ("the numbers in alert yellow"), same correction

Nothing here moves, nothing here prints over text (the gate's overlap check still applies), and every piece is
off under print and forced colours. Turn it down per client with brand.signature = "off" or
{"curve": false, "hairline": true, "accent_word": true}.
"""
import json
import re

# which pieces each direction gets by default
DEFAULTS = {
    "showcase": {"curve": True, "hairline": True, "accent_word": True},
    "signal": {"curve": True, "hairline": True, "accent_word": True},
    "flagship": {"curve": True, "hairline": True, "accent_word": True},
    "void": {"curve": True, "hairline": True, "accent_word": True},
    "clean": {"curve": False, "hairline": True, "accent_word": True},
    "press": {"curve": False, "hairline": False, "accent_word": True},
    "journal": {"curve": False, "hairline": False, "accent_word": True},
}
FALLBACK = {"curve": False, "hairline": True, "accent_word": True}

COLOURS = {
    "yellow": "#FFC21A", "amber": "#FFB000", "gold": "#E0A800", "orange": "#F26B1D", "red": "#E5322D",
    "green": "#1FA463", "teal": "#0FA3A3", "blue": "#2F6FEB", "purple": "#7A4FD6", "pink": "#E04F93",
    "white": "#FFFFFF", "black": "#111111",
}
_WORDS = "stat|stats|number|numbers|numeral|numerals|metric|metrics|figure|figures|counter|counters"
_HEX = r"#[0-9a-fA-F]{6}\b"


def settings_for(brand: dict, dslug: str) -> dict:
    s = brand.get("signature", "auto")
    if s in ("off", False, "none"):
        return {"curve": False, "hairline": False, "accent_word": False}
    base = dict(DEFAULTS.get(dslug, FALLBACK))
    if isinstance(s, dict):
        base.update({k: bool(v) for k, v in s.items() if k in base})
    return base


def stat_colour_from_brief(brief: dict) -> str:
    """A colour the brief asks for on the numbers: an explicit key, a branding highlight, or a sentence in the notes."""
    if not isinstance(brief, dict):
        return ""
    for k in ("stat_color", "stat_colour"):
        if brief.get(k):
            return _hex(brief[k])
    colors = (brief.get("branding") or {}).get("colors") or {}
    for k in ("stat", "stats", "highlight"):
        if colors.get(k):
            return _hex(colors[k])
    text = " . ".join(str(brief.get(k) or "") for k in ("notes", "likes", "dislikes", "promise", "feedback", "brand_notes"))
    text = text.replace("\n", " ")
    # "numbers in alert yellow (#FFC21A)", "stat numbers should be yellow", "yellow stats"
    m = re.search(rf"\b(?:{_WORDS})\b[^.;]{{0,80}}?({_HEX})", text, re.I)
    if m:
        return m.group(1).upper()
    m = re.search(rf"\b(?:{_WORDS})\b[^.;]{{0,80}}?\b({'|'.join(COLOURS)})\b", text, re.I)
    if m:
        return COLOURS[m.group(1).lower()]
    m = re.search(rf"\b({'|'.join(COLOURS)})\b\s+(?:{_WORDS})\b", text, re.I)
    if m:
        return COLOURS[m.group(1).lower()]
    return ""


def _hex(v) -> str:
    v = str(v).strip()
    if re.fullmatch(_HEX, v):
        return v.upper()
    return COLOURS.get(v.lower(), "")


def apply_brief(content: dict, brief: dict) -> None:
    """Fill brand settings the brief states and the content file left empty. A value in the content file always wins."""
    b = content.setdefault("brand", {})
    if not b.get("stat_color"):
        c = stat_colour_from_brief(brief)
        if c:
            b["stat_color"] = c


def convert_markers(html: str) -> str:
    """{{word}} inside a heading becomes the italic accent word; any other {{ }} left in the page loses its braces."""
    def head(m):
        inner = re.sub(r"\{\{(.+?)\}\}", r'<em class="q-acc">\1</em>', m.group(3), flags=re.S)
        return f"<{m.group(1)}{m.group(2)}>{inner}</{m.group(1)}>"
    html = re.sub(r"<(h[1-3])\b([^>]*)>(.*?)</\1>", head, html, flags=re.S)
    return re.sub(r"\{\{(.+?)\}\}", r"\1", html)


def strip_markers(text: str) -> str:
    return re.sub(r"\{\{(.+?)\}\}", r"\1", text or "")


def css(brand: dict, dslug: str) -> str:
    s = settings_for(brand, dslug)
    out = ["/* ===== signature kit (scripts/preview_signature.py) ===== */",
           "main > .q-section{position:relative}"]
    if s["hairline"]:
        out.append(
            "main > .q-section + .q-section::before{content:'';position:absolute;top:0;left:50%;transform:translateX(-50%);"
            "width:min(1120px,calc(100% - 48px));height:1px;pointer-events:none;"
            "background:linear-gradient(90deg,transparent,color-mix(in srgb,var(--accent,#2F6FEB) 55%,transparent) 50%,transparent)}"
        )
    if s["curve"]:
        out.append(
            "main > .q-section + .q-section::after{content:'';position:absolute;top:0;left:50%;transform:translateX(-50%);"
            "width:min(760px,64%);height:44px;pointer-events:none;border-radius:0 0 50% 50% / 0 0 100% 100%;"
            "border-bottom:1px solid color-mix(in srgb,var(--accent,#2F6FEB) 45%,transparent);"
            "box-shadow:0 12px 32px -14px color-mix(in srgb,var(--accent,#2F6FEB) 50%,transparent)}"
            "@media(max-width:767px){main > .q-section + .q-section::after{height:28px;width:78%}}"
        )
    if s["accent_word"]:
        out.append(
            ".q-h1 em.q-acc,.q-h2 em.q-acc,h3 em.q-acc{font-style:italic;font-weight:inherit;letter-spacing:inherit;"
            "color:var(--sig-acc,var(--accent-ink,var(--accent)))}"
        )
    sc = brand.get("stat_color")
    if sc and re.fullmatch(_HEX, str(sc)):
        out.append(
            "main .pv-stat b,main .pv-hero-stats b,main .rx-stats b,main .pv-proof b,main .pv-metric .v,main .p2-num b,main .pv-numbers b{color:" + sc + "!important}"
        )
    out.append(
        "@media print,(forced-colors:active){main > .q-section::before,main > .q-section::after{display:none}}"
    )
    return "\n".join(out)


def script(brand: dict) -> str:
    """Pick the accent (or the stat colour) variant that reads on the ground behind each word. Headings are large
    type, so the floor is 3:1. It mixes toward white on a dark ground and toward black on a light one."""
    cfg = {"stat": brand.get("stat_color") or ""}
    return "window.__SIG=" + json.dumps(cfg) + ";" + r"""(function(){
function rgb(s){var m=(s||'').match(/rgba?\(([^)]+)\)/);if(!m)return null;var p=m[1].split(',').map(parseFloat);return{r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}}
function lum(c){var f=function(v){v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b)}
function cr(a,b){var x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)}
function ground(el){for(var e=el;e&&e.nodeType===1;e=e.parentElement){var c=rgb(getComputedStyle(e).backgroundColor);if(c&&c.a>.5)return c}return{r:255,g:255,b:255,a:1}}
function mix(a,b,t){return{r:a.r+(b.r-a.r)*t,g:a.g+(b.g-a.g)*t,b:a.b+(b.b-a.b)*t}}
function fix(el){var s=getComputedStyle(el),c=rgb(s.color),g=ground(el);if(!c||!g)return;
  var dk=lum(g)<.4,fl=dk?4.5:3.1;if(cr(c,g)>=fl)return;var target=dk?{r:255,g:255,b:255}:{r:0,g:0,b:0};
  for(var t=.1;t<=1;t+=.1){var n=mix(c,target,t);if(cr(n,g)>=fl+.1){el.style.setProperty('color','rgb('+Math.round(n.r)+','+Math.round(n.g)+','+Math.round(n.b)+')','important');return}}}
function run(){document.querySelectorAll('em.q-acc').forEach(fix);
  if(window.__SIG&&window.__SIG.stat)document.querySelectorAll('.pv-stat b,.pv-hero-stats b,.rx-stats b,.pv-proof b,.pv-metric .v,.p2-num b,.pv-numbers b').forEach(fix)}
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(run);addEventListener('load',run);run()})();"""


# italic cuts of the house faces, so the accent word is drawn by the font and not slanted by the browser
FONT_LINK = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@1,600;1,700;1,800'
             '&family=Open+Sans:ital,wght@1,600;1,700&family=Playfair+Display:ital,wght@1,500;1,700&display=swap">')


def font_link(brand: dict, dslug: str) -> str:
    return FONT_LINK if settings_for(brand, dslug)["accent_word"] else ""
