"""The chooser page for scripts/preview.py, in the shape Revolution's preview proved:
the three directions with their real specs, our pick with reasons tied to what the client
said, the alternatives, a side-by-side compare, every page, the plan, and a way to answer.
Kept in its own module so the markup can be edited without touching the page renderer."""
from __future__ import annotations

import html
import re

import reskin


def _count_words(n):
    """The confirm heading used to say Ten whatever the list held."""
    w = ["No things", "One thing", "Two things", "Three things", "Four things", "Five things", "Six things", "Seven things", "Eight things", "Nine things", "Ten things",
         "Eleven things", "Twelve things", "Thirteen things", "Fourteen things", "Fifteen things"]
    return w[n] if n < len(w) else f"{n} things"


def _e(s) -> str:
    s = "" if s is None else str(s)
    s = re.sub(r"\s*[—–]\s*", ", ", s)
    return html.escape(s, quote=True)


def _pname(pg: dict) -> str:
    return "Home" if pg["file"] == "index.html" else pg["title"].split("|")[0].strip()


def _slug(theme: str) -> str:
    return theme.replace("Quantum ", "").lower()


def _ground(bg: str) -> str:
    lum = reskin.relative_luminance(bg)
    if lum < 0.18:
        return "Dark"
    if lum < 0.93:
        return "Warm paper"
    return "White"


def _role(roles, t):
    """Role text without the leading direction name, so cards do not say the name twice."""
    import re as _re
    return _re.sub(r"^[A-Za-z ]+:\s*", "", roles[t] if t in roles else "")


def _today_vs_new(pitch):
    """The before and after: today's home page against the new one, with numbers we measured."""
    t = pitch.get("today_vs_new")
    if not t:
        return ""
    rows = "".join(
        f'<tr><th scope="row">{_e(r[0])}</th><td class="was">{_e(r[1])}</td><td class="now">{_e(r[2])}</td></tr>' for r in t["rows"])
    css = """<style>
.tvn{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:36px;align-items:start;margin-top:28px}
.tvn-stage{position:relative;border:1px solid var(--border);border-radius:12px;overflow:hidden;background:#0b1626;aspect-ratio:1440/900;--x:50%;touch-action:pan-y}
.tvn-stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.tvn-stage .nw{clip-path:inset(0 0 0 var(--x))}
.tvn-line{position:absolute;top:0;bottom:0;left:var(--x);width:3px;margin-left:-1.5px;background:#fff;box-shadow:0 0 0 1px rgba(0,0,0,.25);pointer-events:none}
.tvn-line::after{content:"\2194";position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;color:#14181d;font-size:20px;line-height:1;font-weight:700}
.tvn-stage input[type=range]{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.tvn-stage input[type=range]:focus-visible + .tvn-line::after{outline:3px solid var(--accent);outline-offset:2px}
.tvn-tag{position:absolute;top:12px;padding:6px 10px;border-radius:999px;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;background:rgba(10,18,32,.78);color:#fff;pointer-events:none}
.tvn-tag.l{left:12px}.tvn-tag.r{right:12px;background:var(--accent)}
.tvn-hint{font-size:13px;color:var(--muted);margin:10px 2px 0}
.tvn table{width:100%;border-collapse:collapse;font-size:14.5px}.tvn th,.tvn td{padding:11px 10px;border-bottom:1px solid var(--border);text-align:left;vertical-align:top}
.tvn thead th{font-size:12px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);border-bottom:2px solid var(--fg)}
.tvn tbody th{font-weight:600;color:var(--fg)}.tvn td.was{color:var(--muted)}.tvn td.now{color:var(--ink);font-weight:700}
.tvn-foot{font-size:13px;color:var(--muted);margin-top:12px;line-height:1.5}
.tvn-ph{display:flex;gap:18px;margin-top:26px;align-items:flex-start;flex-wrap:wrap}.tvn-ph figure{margin:0;flex:0 0 auto;width:min(190px,42vw)}
.tvn-ph img{width:100%;height:auto;border:1px solid var(--border);border-radius:18px;display:block}.tvn-ph figcaption{font-size:12.5px;color:var(--muted);margin-top:8px;text-align:center}
@media(max-width:900px){.tvn{grid-template-columns:1fr}}
</style>"""
    js = """<script>(function(){var s=document.querySelector('.tvn-stage');if(!s)return;var r=s.querySelector('input');function u(){s.style.setProperty('--x',r.value+'%')}r.addEventListener('input',u);u();
if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver' in window){var done=false;new IntersectionObserver(function(es,o){es.forEach(function(e){if(e.isIntersecting&&!done){done=true;o.disconnect();var v=50,dir=-1,n=0,t=setInterval(function(){v+=dir*2.2;if(v<18){dir=1}if(v>=50&&dir===1){v=50;clearInterval(t)}r.value=v;u()},16)}})},{threshold:.6}).observe(s)}})();</script>"""
    return (f'<section id="today"><div class="wrap"><p class="eyebrow">{_e(t.get("eyebrow", "Today and new"))}</p><h2>{_e(t["heading"])}</h2><p class="lead">{_e(t["lead"])}</p>{css}'
            f'<div class="tvn"><div><div class="tvn-stage"><img src="{_e(t["today_img"])}" alt="{_e(t.get("today_alt", "The current home page"))}" width="1440" height="900" loading="lazy">'
            f'<img class="nw" src="{_e(t["new_img"])}" alt="{_e(t.get("new_alt", "The new home page"))}" width="1440" height="900" loading="lazy">'
            f'<input type="range" min="2" max="98" value="50" aria-label="Drag to compare today\'s home page with the new one"><span class="tvn-line"></span>'
            f'<span class="tvn-tag l">Today</span><span class="tvn-tag r">New</span></div><p class="tvn-hint">Drag the handle, or use the arrow keys.</p>'
            f'<div class="tvn-ph"><figure><img src="{_e(t["today_m"])}" alt="The current home page on a phone" width="390" height="844" loading="lazy"><figcaption>Today, on a phone</figcaption></figure>'
            f'<figure><img src="{_e(t["new_m"])}" alt="The new home page on a phone" width="390" height="844" loading="lazy"><figcaption>New, on a phone</figcaption></figure></div></div>'
            f'<div><table><thead><tr><th scope="col"></th><th scope="col">Today</th><th scope="col">New</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="tvn-foot">{_e(t.get("measured", ""))}</p></div></div>{js}</div></section>')


def hub(content, themes, recommend, base, roles, standard, client_tokens, out_dir=None, seo=None):
    import os
    ds_link = '<a href="design-system.html">Design system</a>' if out_dir and os.path.exists(os.path.join(out_dir, "design-system.html")) else ""
    b = content["brand"]
    pitch = content.get("pitch", {})
    btn_fg = "#ffffff" if reskin.relative_luminance(b["accent"]) < 0.3 else "#000545"
    ink = reskin.darken_until(b["accent"], "#f6f7f6")
    n = len(themes)

    specs = []
    for i, t in enumerate(themes, 1):
        css, tok = client_tokens(t, b)
        nat = reskin.parse_native(css)
        short = t.replace("Quantum ", "")
        face = (nat.get("--q-serif") or "").split(",")[0].strip("'\"")
        rec = '<span class="rec">our recommendation</span>' if t == recommend else ""
        thumb = f"screenshots/{_slug(t)}-home-1440.jpg"
        has_thumb = bool(out_dir) and os.path.exists(os.path.join(out_dir, thumb))
        thumb_html = (f'<a class="thumb" href="{_slug(t)}/index.html" target="_blank" rel="noopener"><img src="{thumb}" alt="{_e(short)} home page at desktop width" width="720" height="450" loading="lazy"></a>'
                      if has_thumb else "")
        specs.append(
            '<article class="dir">' + thumb_html + '<div class="dir-h">'
            f'<span class="n">{i} / {n}</span><h2 class="h3">{_e(short)}</h2>{rec}<p>{_e(_role(roles, t))}</p></div>'
            '<details class="specd"><summary>Design specifics</summary><dl class="spec">'
            f'<div><dt>Headings</dt><dd>{_e(face)}</dd></div>'
            f'<div><dt>Ground</dt><dd>{_e(_ground(nat["--bg"]))}</dd></div>'
            f'<div><dt>Page width</dt><dd>{_e(nat.get("--maxw", "1240px"))}</dd></div>'
            f'<div><dt>Corners</dt><dd>{_e(nat.get("--radius", "8px"))}</dd></div></dl></details>'
            f'<a class="btn" href="{_slug(t)}/index.html" target="_blank" rel="noopener">Open {_e(short)}</a></article>')

    pick = recommend or themes[0]
    pick_short, pick_slug = pick.replace("Quantum ", ""), _slug(pick)
    reasons = "".join(f'<div class="why"><h3 class="h4">{_e(h)}</h3><p>{_e(t)}</p></div>' for h, t in pitch.get("pick_reasons", []))
    alts = "".join(
        f'<a class="alt" href="{_slug(t)}/index.html" target="_blank" rel="noopener"><h3 class="h4">{_e(t.replace("Quantum ", ""))}</h3>'
        f'<p>{_e(why)}</p><span>Open {_e(t.replace("Quantum ", ""))}</span></a>'
        for t, why in pitch.get("alternatives", []))
    choice_intro = pitch.get("choice_intro", "All three are built to the same standard, with the same words, the same pages and the same proof. The difference is temperament. Open each one, live with it for a day, and tell us which feels like you.")
    if recommend:
        three_head = f'<p class="eyebrow">The three</p><h2>Three ways to design it</h2><p class="lead">{_e(choice_intro)}</p>'
        pick_html = (f'<div id="pick" class="pickbox"><p class="eyebrow">Our recommendation</p><h3 class="h3">We would build {_e(pick_short)}</h3><p class="lead" style="margin-bottom:14px">{_e(_role(roles, pick))}</p>'
                     f'<div class="whys">{reasons}</div><div class="change"><strong>The one thing we would change:</strong> {_e(pitch.get("pick_change", ""))}</div>'
                     f'<p style="margin-top:22px"><a class="btn" href="{pick_slug}/index.html" target="_blank" rel="noopener">Open {_e(pick_short)}</a></p></div>')
    else:
        choice_intro = pitch.get("choose_intro", choice_intro)
        three_head = f'<p class="eyebrow">Your call</p><h2>{_e(pitch.get("choose_heading", "Three ways to design it. You choose."))}</h2><p class="lead">{_e(choice_intro)}</p>'
        creasons = "".join(f'<div class="why"><h3 class="h4">{_e(h)}</h3><p>{_e(t)}</p></div>' for h, t in pitch.get("choose_reasons", []))
        pick_html = f'<div class="pickbox"><p class="eyebrow">How to choose</p><div class="whys">{creasons}</div></div>' if creasons else ""
    sr = pitch.get("search")
    search_html = ""
    if sr:
        tiles = "".join(f'<div class="stile"><b>{_e(v)}</b><span>{_e(l)}</span></div>' for v, l in sr.get("today_stats", []))
        today = "".join(f"<li>{_e(x)}</li>" for x in sr.get("today", []))
        after = "".join(f"<li>{_e(x)}</li>" for x in sr.get("after", []))
        keep = "".join(f"<tr><td><code>{_e(o)}</code></td><td><code>{_e(n)}</code></td><td>{_e(w)}</td></tr>" for o, n, w in sr.get("keep", []))
        keep_tbl = (f'<div class="tblwrap" tabindex="0"><table class="seo"><thead><tr><th scope="col">Today</th><th scope="col">After launch (301)</th><th scope="col">What it ranks for now</th></tr></thead><tbody>{keep}</tbody></table></div>' if keep else "")
        search_html = f'''<section id="search"><div class="wrap"><p class="eyebrow">Search and AI answers</p><h2>{_e(sr.get("heading", "Where you stand today, and what changes"))}</h2><p class="lead">{_e(sr.get("intro", ""))}</p>
<div class="stiles">{tiles}</div>
<div class="two" style="margin-top:34px"><div><h3 class="h3">Today <span class="asof">{_e(sr.get("as_of", ""))}</span></h3><ul>{today}</ul></div><div><h3 class="h3">After launch</h3><ul>{after}</ul></div></div>
{('<h3 class="h3" style="margin-top:34px">' + _e(sr.get("keep_heading", "Every page that earns a visitor today keeps earning it")) + '</h3>') if keep else ""}{keep_tbl}
<div class="change" style="margin-top:22px"><strong>What we do not promise:</strong> {_e(sr.get("note", "Rankings or traffic. Those depend on the market and the content you publish after launch. We promise the inputs, and we measure the result against this baseline at 30, 60 and 90 days."))}</div></div></section>'''
    if seo:
        search_html = seo["search"] + "\n" + seo["audit"]
    heard = "".join(f"<li>{_e(x)}</li>" for x in pitch.get("heard", []))
    confirm = "".join(f"<li>{_e(x)}</li>" for x in pitch.get("confirm", []))
    heard_intro = pitch.get("heard_intro", "Tell us if any of this is wrong. It outranks our house defaults.")
    found = "".join(f"<li>{_e(x)}</li>" for x in pitch.get("found", []))
    plan = "".join(f'<div class="step"><div class="when">{_e(w)}</div><p>{_e(what)}</p></div>' for w, what in pitch.get("plan", []))
    pages = content["pages"]
    page_opts = "".join(f'<option value="{_e(pg["file"])}">{_e(_pname(pg))}</option>' for pg in pages)
    frames = "".join(
        f'<figure><figcaption>{_e(t.replace("Quantum ", ""))}</figcaption><div class="scale">'
        f'<iframe title="{_e(t.replace("Quantum ", ""))} preview" loading="lazy" src="{_slug(t)}/index.html" data-dir="{_slug(t)}" width="1440" height="1000"></iframe></div>'
        f'<a class="open" href="{_slug(t)}/index.html" target="_blank" rel="noopener" data-dir="{_slug(t)}">Open full size</a></figure>'
        for t in themes)
    every = "".join(
        f'<div class="row"><span class="pn">{_e(_pname(pg))}</span><span class="links">' + "".join(
            f'<a href="{_slug(t)}/{pg["file"]}" target="_blank" rel="noopener">{_e(t.replace("Quantum ", ""))}</a>' for t in themes) + "</span></div>"
        for pg in pages)
    qc = pitch.get("qbs_contact", {})
    std = ('<a class="alt" href="standard.html" target="_blank" rel="noopener"><h3 class="h4">The Quantum Website Standard</h3>'
           '<p>The ten things every site we build is guaranteed to have at launch, and the evidence you receive for each.</p><span>Open</span></a>') if standard else ""
    phone_href = re.sub(r"[^0-9+]", "", qc.get("phone", ""))

    css = f"""
:root{{--bg:#ffffff;--bg-alt:#f6f7f6;--fg:#1e2420;--muted:#546358;--border:#e2e6e3;--accent:{b["accent"]};--ink:{ink};--chrome:{b.get("chrome_bg", "#111")}}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#0e1412;--bg-alt:#141b18;--fg:#e6ebe7;--muted:#9cab9f;--border:#243328;--ink:{b["accent"]}}}}}
:root[data-theme="dark"]{{--bg:#0e1412;--bg-alt:#141b18;--fg:#e6ebe7;--muted:#9cab9f;--border:#243328;--ink:{b["accent"]}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
a{{color:var(--ink)}}
.skip{{position:absolute;top:-200px;left:8px;background:var(--accent);color:#000;padding:10px 16px;border-radius:6px}}.skip:focus{{top:8px}}
html{{scroll-padding-top:80px}}
.top{{background:var(--chrome);position:sticky;top:0;z-index:20}}
@media(max-width:900px){{.top{{position:static}}html{{scroll-padding-top:12px}}}}.top .wrap{{display:flex;align-items:center;justify-content:space-between;gap:14px;min-height:64px}}.top img{{height:36px}}
.top nav{{display:flex;gap:4px;flex-wrap:wrap}}.top nav a{{color:rgba(255,255,255,.82);text-decoration:none;font-size:13.5px;padding:10px 10px;border-radius:8px;min-height:44px;display:inline-flex;align-items:center}}.top nav a:hover{{color:#fff;background:rgba(255,255,255,.08)}}
.wrap{{max-width:1040px;margin:0 auto;padding:0 24px}}
section{{padding:64px 0;border-bottom:1px solid var(--border)}}
.eyebrow{{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink);font-weight:600;margin:0 0 14px}}
h1{{font-size:clamp(32px,5vw,52px);line-height:1.04;letter-spacing:-.02em;margin:0 0 16px;text-wrap:balance;max-width:20ch}}
h2{{font-size:clamp(24px,3vw,34px);line-height:1.1;letter-spacing:-.02em;margin:0 0 12px;text-wrap:balance}}
h3,.h3{{font-size:22px;margin:0 0 6px;letter-spacing:-.01em}}h4,.h4{{font-size:16px;margin:0 0 6px}}.dir h2.h3{{font-size:22px;line-height:1.2}}
.confirm li{{margin:10px 0}}
.lead{{color:var(--muted);max-width:62ch;margin:0 0 28px;font-size:17px}}
.dirs{{display:grid;grid-template-columns:repeat({n},1fr);gap:18px}}
.dir{{border:1px solid var(--border);border-radius:14px;padding:24px;background:var(--bg-alt);display:flex;flex-direction:column;gap:18px}}
.dir .n{{font-size:13px;color:var(--muted);letter-spacing:.08em}}.dir p{{margin:6px 0 0;color:var(--muted);font-size:14.5px}}
.rec{{display:inline-block;margin:6px 0 0;font-size:13px;font-weight:600;letter-spacing:.04em;color:var(--ink);border:1px solid var(--accent);border-radius:999px;padding:2px 10px;vertical-align:middle}}
.spec{{display:grid;grid-template-columns:1fr 1fr;gap:10px 16px;margin:0}}.spec dt{{font-size:13px;color:var(--muted);letter-spacing:.06em;text-transform:uppercase}}.spec dd{{margin:2px 0 0;font-weight:600;font-size:14.5px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 18px;background:var(--accent);color:{btn_fg};border-radius:8px;text-decoration:none;font-weight:600;margin-top:auto}}
.btn:hover{{filter:brightness(.95)}}
.pick{{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:start}}
.why{{padding:16px 0;border-top:1px solid var(--border)}}.why:last-of-type{{border-bottom:1px solid var(--border)}}.why p{{margin:4px 0 0;color:var(--muted);font-size:15px}}
.change{{background:var(--bg-alt);border:1px solid var(--border);border-radius:12px;padding:20px 22px;margin-top:22px;font-size:15px}}
.alts{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.alts.single{{grid-template-columns:1fr;max-width:560px}}.alt{{display:block;border:1px solid var(--border);border-radius:12px;padding:20px 22px;text-decoration:none;color:inherit;background:var(--bg-alt)}}.alt:hover{{border-color:var(--accent)}}.alt p{{color:var(--muted);font-size:14.5px;margin:0 0 10px}}.alt span{{font-weight:600;color:var(--ink);font-size:14px}}
.cmp-bar{{display:flex;gap:14px;align-items:center;margin:0 0 18px;flex-wrap:wrap}}select{{font:inherit;font-size:16px;padding:10px 12px;border:1px solid var(--border);border-radius:8px;background:var(--bg);color:var(--fg);min-height:44px}}
.frames{{display:grid;grid-template-columns:repeat({n},1fr);gap:14px}}.frames figure{{margin:0}}.frames figcaption{{font-size:13px;color:var(--muted);margin:0 0 8px;font-weight:600}}
.frames .scale{{width:100%;aspect-ratio:1440/1000;overflow:hidden;border:1px solid var(--border);border-radius:12px;background:#fff;position:relative}}
.frames iframe{{width:1440px;height:1000px;border:0;transform-origin:0 0;position:absolute;left:0;top:0;pointer-events:none}}
.frames .open{{display:inline-flex;align-items:center;min-height:44px;font-size:14px;font-weight:600;text-decoration:none;color:var(--ink)}}
.cmp-note{{display:none;color:var(--muted);font-size:14.5px}}
.thumb{{display:block;border-radius:10px;overflow:hidden;border:1px solid var(--border);aspect-ratio:16/10;background:#fff}}.thumb img{{width:100%;height:100%;object-fit:cover;object-position:top;display:block}}
.specd summary{{cursor:pointer;font-size:13.5px;color:var(--muted);min-height:44px;display:flex;align-items:center;list-style:none}}.specd summary::-webkit-details-marker{{display:none}}.specd summary::before{{content:"+";margin-right:8px;color:var(--ink);font-weight:700}}.specd[open] summary::before{{content:"\2212"}}
.specd .spec{{margin-top:8px}}
.every{{display:grid;grid-template-columns:1fr 1fr;gap:0 32px}}.every .row{{display:flex;align-items:center;justify-content:space-between;gap:14px;min-height:44px;border-top:1px solid var(--border);font-size:15px}}.every .pn{{color:var(--fg)}}.every .links{{display:flex;gap:4px;flex-shrink:0}}.every .links a{{display:inline-flex;align-items:center;min-height:36px;padding:0 10px;border-radius:8px;text-decoration:none;color:var(--ink);font-size:13px;font-weight:600}}.every .links a:hover{{background:var(--bg-alt)}}
.pickbox{{margin-top:28px;padding:26px 28px;border:1px solid var(--border);border-radius:16px;background:var(--bg-alt)}}.pickbox .whys{{display:grid;grid-template-columns:repeat(3,1fr);gap:0 24px}}.pickbox .why{{border-top:1px solid var(--border);border-bottom:0}}.pickbox .change{{background:var(--bg)}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:40px}}
.stiles{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:26px}}.stile{{border:1px solid var(--border);border-radius:12px;padding:18px 20px;background:var(--bg-alt)}}.stile b{{display:block;font-size:34px;line-height:1;letter-spacing:-.02em;color:var(--ink)}}.stile span{{display:block;margin-top:8px;font-size:13.5px;color:var(--muted)}}
.asof{{font-size:13px;color:var(--muted);font-weight:400;margin-left:8px}}
.tblwrap{{overflow-x:auto;margin-top:14px}}table.seo{{width:100%;border-collapse:collapse;font-size:14.5px}}table.seo th,table.seo td{{text-align:left;padding:10px 12px;border-bottom:1px solid var(--border);vertical-align:top}}table.seo th{{font-size:12.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}}table.seo code{{font-size:13px;background:var(--bg-alt);padding:2px 6px;border-radius:6px}}
@media(max-width:767px){{.stiles{{grid-template-columns:1fr 1fr}}}}
ul{{margin:0;padding-left:18px}}li{{margin:8px 0;color:var(--fg)}}li::marker{{color:var(--accent)}}
.plan{{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}}.step{{border-top:2px solid var(--accent);padding-top:12px}}.when{{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink);font-weight:700}}.step p{{margin:8px 0 0;font-size:14.5px;color:var(--muted)}}
.turn{{background:var(--bg-alt);border:1px solid var(--border);border-radius:14px;padding:28px}}.turn a.btn{{margin:0 12px 12px 0}}
footer{{padding:36px 0 80px;color:var(--muted);font-size:13.5px;max-width:66ch}}
select{{max-width:100%}}
@media(max-width:900px){{.dirs,.every,.plan,.pickbox .whys{{grid-template-columns:1fr}}.pick,.alts,.two{{grid-template-columns:1fr}}.frames,.cmp-bar{{display:none}}.cmp-note{{display:block}}}}
"""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_e(content["client"])}, three website directions</title>
<meta name="description" content="Three complete website directions for {_e(content["client"])}, prepared by Quantum Business Solutions.">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{_e(base)}/">
<meta property="og:title" content="{_e(content["client"])}, three website directions">
<meta property="og:image" content="{_e(base)}/assets/hero-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">
<style>{css}{seo["css"] if seo else ""}</style></head><body data-first-dir="{_e(seo["first_dir"]) if seo else ""}">
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><img src="{_e(b["logo"])}" alt="{_e(content["client"])}" height="36" width="99"><nav aria-label="Sections"><a href="#three">The three</a>{'<a href="#pick">Our pick</a>' if recommend else ''}{'<a href="#today">Today vs new</a>' if pitch.get("today_vs_new") else ""}<a href="#compare">Compare</a><a href="#search">Search</a>{seo["nav"] if seo else ""}<a href="#heard">Fixed</a><a href="#confirm">To confirm</a><a href="#every">Every page</a><a href="#plan">The plan</a><a href="#turn">Your turn</a>{ds_link}</nav></div></header>
<main id="main">
<section><div class="wrap"><p class="eyebrow">Quantum Business Solutions for {_e(content["client"])}</p><h1>Same site. Three ways to design it.</h1>
<p class="lead">Each one is the whole site, not a home page and two mockups: every page is built and live in all three. The words are the same in all three and the composition is not, so the decision in front of you is about direction, not copy. Open any one, then use the switcher pinned to the bottom of the page to flip between all three without losing your place.</p></div></section>
<section id="three"><div class="wrap">{three_head}<div class="dirs">{"".join(specs)}</div>{pick_html}</div></section>
{_today_vs_new(pitch)}
<section id="compare"><div class="wrap"><p class="eyebrow">Side by side</p><h2>The same page, all three at once</h2><div class="cmp-bar"><label for="cmp">Pick a page</label><select id="cmp">{page_opts}</select></div><p class="cmp-note">Side by side needs a wider screen. On a phone, open each direction from the cards above.</p><div class="frames">{frames}</div></div></section>
{search_html}
<section id="heard"><div class="wrap"><div class="two"><div><p class="eyebrow">What we are treating as fixed</p><h2>What your site and brand profile already say</h2><p class="lead" style="margin-bottom:12px">{_e(heard_intro)}</p><ul>{heard}</ul></div><div><p class="eyebrow">What we found</p><h2>And what we would do about it</h2><ul>{found}</ul></div></div></div></section>
<section id="confirm"><div class="wrap"><p class="eyebrow">To confirm with you</p><h2>{_count_words(len(pitch.get("confirm") or []))} we wrote as a draft, not a fact</h2><p class="lead">Each of these appears on the pages. None is built until you confirm or correct it.</p><ul class="confirm">{confirm}</ul></div></section>
<section id="every"><div class="wrap"><p class="eyebrow">Every page</p><h2>{len(pages)} pages, built and live in all three</h2><p class="lead">One row per page; the three links open it in each direction.</p><div class="every">{every}</div></div></section>
<section id="plan"><div class="wrap"><p class="eyebrow">The plan</p><h2>From a choice to a live site</h2><div class="plan">{plan}</div>{('<div class="alts single" style="margin-top:28px">' + std + '</div>') if std else ""}</div></section>
<section id="turn"><div class="wrap"><div class="turn"><p class="eyebrow">Your turn</p><h2>Tell us which one, and what you would change</h2><p class="lead" style="margin-bottom:18px">Reply with the direction and anything on any page you would change. Nothing is locked until you say so.</p><a class="btn" href="mailto:{_e(qc.get("email", ""))}?subject={_e(content["client"])}%20website%20direction">Email {_e(qc.get("name", "us"))}</a><a class="btn" style="background:transparent;border:1px solid var(--accent);color:var(--ink)" href="tel:{_e(phone_href)}">Call {_e(qc.get("phone", ""))}</a></div></div></section>
</main>
<footer class="wrap">{_e(pitch.get("footer", "Prepared for " + pitch.get("prepared_for", content["client"]) + ". Nothing here is live or indexed."))}</footer>
<script>
(function () {{
  function fit() {{ document.querySelectorAll('.frames .scale').forEach(function (s) {{ var f = s.querySelector('iframe'); if (f) f.style.transform = 'scale(' + (s.clientWidth / 1440) + ')'; }}); }}
  fit(); window.addEventListener('resize', fit);
  document.getElementById('cmp').addEventListener('change', function (e) {{
    document.querySelectorAll('.frames iframe').forEach(function (f) {{ f.src = f.dataset.dir + '/' + e.target.value; }});
    document.querySelectorAll('.frames .open').forEach(function (a) {{ a.href = a.dataset.dir + '/' + e.target.value; }});
  }});
}})();
</script>
</body></html>
"""
