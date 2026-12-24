"""The house recipe, enforced on the section list before a page is drawn. No em or en dashes.

The author step writes the content; this pass holds the rules every scored review asked for, whoever the client is:

  first screens   no two directions open on the same photograph (a spare ranked photograph, else a labelled placeholder)
  hero            the supporting line never restates the headline
  proof           the strongest named customer sits within three sections of the hero, under a heading that names them
  walk-throughs   two layers of copy at most, and the strongest result set as a figure above the steps
  stat bands      a source line that names the pages, never "Figures as stated on the X website"
  contact         one link back to the map when the map and its directory are already on the page
  rhythm          no three plain light sections in a row
  copy            no sentence that explains how to use the page ("Click a step.")
"""
import html as _html
import json
import os
import re

import rank_photos

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = ("showcase", "clean", "press")
_STOP = set("the a an and or of to in on for with at by from is are was were be been it its this that your our their you we they as can "
            "will not no so then than into over out up one all each every who what when how why which has have had do does".split())
_SENT = re.compile(r"(?<=[.?])\s+(?=[\"'A-Z0-9])")
# a sentence about operating the page, not about the client
NAV_TALK = re.compile(r"\b(click (a|an|any|each|on|the)\b|open any\b|pick (a|an|one|the)\b|tap (a|an|any|the)\b|hover (a|over)\b|select (a|an) (step|stage|tab|segment)|"
                      r"choose (a|an) (step|stage|tab|segment)|each (has|with) its own (page|front door)|scroll (down|to)\b|doors in\b)", re.I)
GENERIC_PROOF = re.compile(r"\bwhat\b.*\bsa(y|ys|id)\b|in their own words|testimonial|hear from|customer (stories|reviews|voices)|^reviews?$|kind words", re.I)
GENERIC_FOOT = re.compile(r"^\s*(figures|numbers|statistics|stats|all figures)\b.*\b(as stated|as published|as listed|taken|from|on)\b", re.I)
_UNIT = r"(?:weeks?|days?|months?|hours?|minutes?|years?)"
_NUMW = r"(?:\d[\d,.]*|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|sixty|ninety)"
RESULT = [re.compile(rf"\b({_NUMW} {_UNIT} (?:instead of|rather than|down from|to) {_NUMW}(?: {_UNIT})?)\b", re.I),
          re.compile(rf"\b({_NUMW} (?:instead of|rather than|down from) {_NUMW} {_UNIT})\b", re.I),
          re.compile(r"(\d[\d,.]*\s?(?:%|percent)(?: (?:fewer|less|more|faster|lower|higher|shorter)(?: [a-z-]+){0,2})?)", re.I)]
_HERO = ("hero", "hero-layered", "hero-press", "hero-video", "hero-grid", "rxhero")
_PROOF = ("casestudy", "testimonials")
_PLAIN = ("detail", "services", "faq", "seal", "tabs", "timeline", "leadership", "map", "partners", "flow", "work", "cards", "team", "listing")


def _toks(s):
    out = set()
    for w in re.findall(r"[a-z0-9]+", _html.unescape(re.sub(r"[{}]", "", str(s or ""))).lower()):
        if w in _STOP or len(w) < 3:
            continue
        w = re.sub(r"(ing|ed|es|s)$", "", w) if len(w) > 4 else w
        out.add(w[:5])
    return out


def _sentences(s):
    return [x.strip() for x in _SENT.split(str(s or "").strip()) if x.strip()]


def _restates(a, b, floor=.6, least=3):
    """True when sentence a says again what b already said (most of a's content words are in b)."""
    ta, tb = _toks(a), _toks(b)
    return bool(ta) and len(ta & tb) >= least and len(ta & tb) / len(ta) >= floor


# --------------------------------------------------------------------------------------------------- copy
def _tidy(text):
    """Drop sentences that describe the page instead of the client, and a doubled full stop."""
    if not isinstance(text, str) or not text:
        return text
    t = re.sub(r"(?<!\.)\.\.(?!\.)", ".", text)
    if NAV_TALK.search(t):
        keep = [x for x in _sentences(t) if not NAV_TALK.search(x)]
        t = " ".join(keep)
    return t


def _copy(sec):
    for k in ("intro", "body", "subhead", "lead", "sub"):
        if isinstance(sec.get(k), str):
            sec[k] = _tidy(sec[k])


def _hero_line(sec):
    """The line under a headline adds something; a sentence that says the headline again is cut when another one remains."""
    sub = sec.get("subhead")
    if not isinstance(sub, str) or not sec.get("heading"):
        return
    parts = _sentences(sub)
    keep = [x for x in parts if not _restates(x, sec["heading"])]
    if keep and len(keep) < len(parts):
        sec["subhead"] = " ".join(keep)


# --------------------------------------------------------------------------------------------------- first screens
def _first(page, dslug):
    """The opening section of a direction's home page, with that direction's variant applied (a copy)."""
    secs = page.get("sections") or []
    comp = (page.get("compose") or {}).get(dslug)
    sec = None
    if comp:
        sec = next((x for x in secs if x.get("id") == comp[0]), None)
    if sec is None:
        sec = next((x for x in secs if x.get("type") in _HERO), None)
    if sec is None:
        return None
    sec = dict(sec)
    sec.update((sec.get("variants") or {}).get(dslug) or {})
    return sec


def _hero_image(sec):
    if not sec:
        return ""
    if sec.get("type") == "hero-press":
        return (sec.get("lead") or {}).get("image") or ""
    if sec.get("type") == "hero-layered" and sec.get("art") and not sec.get("image"):
        return ""
    return sec.get("image") or ""


def _alt_for(content, file, pool):
    """The words already written for a photograph somewhere in the content, else the fetched manifest's."""
    found = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("image") == file:
                a = o.get("image_alt") or o.get("alt")
                if a:
                    found.append(a)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(content.get("pages") or [])
    if found:
        return max(found, key=len)
    return next((p.get("alt") or "" for p in pool if p["file"] == file), "")


_FS = {}


def first_screens(page, content, out_dir):
    """{direction: {"image", "alt", "w", "h"} or {"ph": caption}} for every direction whose opening photograph is already taken."""
    key = (content.get("slug"), id(page))
    if key in _FS:
        return _FS[key]
    slug = content.get("slug") or ""
    firsts = {d: _first(page, d) for d in DIRS}
    cur = {d: _hero_image(firsts[d]) for d in DIRS}
    swaps = {}
    if len({v for v in cur.values() if v}) < len([v for v in cur.values() if v]):
        blob = {d: json.dumps([x for x in (page.get("sections") or []) if not (page.get("compose") or {}).get(d) or x.get("id") in (page.get("compose") or {}).get(d)]) for d in DIRS}
        pool = rank_photos.pool(slug, os.path.join(out_dir, "assets") if out_dir else None)
        picks = rank_photos.first_screens(pool, cur, {d: {p["file"] for p in pool if blob[d].count(json.dumps(p["file"])) > 0} for d in DIRS})
        for d in DIRS:
            if picks.get(d) == cur[d]:
                continue
            if picks.get(d):
                p = next(x for x in pool if x["file"] == picks[d])
                swaps[d] = {"image": p["file"], "alt": _alt_for(content, p["file"], pool), "w": p["w"], "h": p["h"]}
            else:
                sec = firsts[d] or {}
                cap = sec.get("image_alt") or sec.get("alt") or (sec.get("lead") or {}).get("alt") or "Client photograph to come"
                swaps[d] = {"ph": re.sub(r"\s+", " ", cap).strip(" .")[:70]}
    _FS[key] = swaps
    return swaps


def _apply_first(sec, swap):
    tgt = sec
    if sec.get("type") == "hero-press":
        tgt = sec["lead"] = dict(sec.get("lead") or {})
    if swap.get("ph"):
        tgt["image_ph"] = swap["ph"]
        return
    tgt["image"] = swap["image"]
    if swap.get("alt"):
        tgt["alt" if sec.get("type") in ("hero-press", "hero-layered") else "image_alt"] = swap["alt"]
    if sec.get("type") != "hero-press":
        tgt["image_w"], tgt["image_h"] = swap["w"], swap["h"]


# --------------------------------------------------------------------------------------------------- proof
def _org(item):
    """The customer's name from a [quote, who, org] row: the organisation, unless that slot holds a description
    ("Event staging customer", "Google review"), and then the person or body in the first slot."""
    who, org = str(item[1] or "").strip(), str(item[2] or "").strip() if len(item) > 2 else ""
    if org and not re.search(r"\b(customers?|clients?|users?|members?|reviews?|reviewer|owner|manager|director|verified)\b", org, re.I):
        return org
    return who.split(",")[0].strip()


_PUNCH = re.compile(r"\b(never|nothing|best|favou?rite|rely|exceeded|always|real deal|highly|recommend|trust(ed)?|saved|on time|no other)\b", re.I)


def _own_words(quote):
    """A short clause of the customer's own words to stand in a heading, quoted as said (first letter capitalised).
    Empty when nothing short and pointed enough is there."""
    best = None
    for sent in _sentences(quote.strip().strip('"')):
        for cl in re.split(r",\s+| and (?=take|we|they|i\b)|; ", sent.rstrip(".!")):
            cl = cl.strip()
            n = len(cl.split())
            if not 3 <= n <= 8 or len(cl) > 48 or not re.match(r"[A-Za-z]", cl) or re.match(r"(and|but|so|that|which|because|if|when|from)\b", cl, re.I):
                continue
            score = (3 if re.search(r"\d", cl) else 0) + (2 if _PUNCH.search(cl) else 0) - n / 20
            if best is None or score > best[0]:
                best = (score, cl)
    return best[1][0].upper() + best[1][1:] if best and best[0] > 0 else ""


def _proof(secs, home):
    """One featured quote on the home page, a heading that names the customer, and the proof inside the first three sections."""
    for s in secs:
        if s.get("type") != "testimonials" or not s.get("items"):
            continue
        first = s["items"][0]
        org = _org(first)
        if home and s.get("layout") == "feature" and len(s["items"]) > 1 and not s.get("all"):
            s["items"] = [first]
        head = re.sub(r"[{}]", "", str(s.get("heading") or ""))
        named = org and any(w.lower() in head.lower() for w in org.split() if len(w) > 3)
        if org and not named and (GENERIC_PROOF.search(head) or not head):
            said = _own_words(str(first[0]))
            mark = org.rsplit(" ", 1)
            mark = (mark[0] + " {{" + mark[1] + "}}") if len(mark) == 2 else "{{" + org + "}}"
            s["heading"] = f"{mark}: \u201c{said}\u201d" if said else f"{mark}, in their own words"
        if GENERIC_PROOF.search(str(s.get("eyebrow") or "What customers say")):
            s["eyebrow"] = "Customer story" if org else s.get("eyebrow")
    if not home or not secs or secs[0].get("type") not in _HERO:
        return secs
    idx = next((i for i, s in enumerate(secs) if s.get("type") in _PROOF), None)
    if idx is not None and idx > 3:
        s = secs.pop(idx)
        at = 3
        while at > 1 and at < len(secs) and bool(s.get("dark")) and bool(secs[at - 1].get("dark")):
            at -= 1
        secs.insert(at, s)
    return secs


# --------------------------------------------------------------------------------------------------- walk-throughs
def _result(sec):
    """The strongest result a walk-through states, in its own words: {"figure", "label"} or None. Never computed, only found."""
    if isinstance(sec.get("result"), dict) and sec["result"].get("figure"):
        return sec["result"]
    if sec.get("result") is False:
        return None
    texts = []
    for st in sec.get("steps") or []:
        texts += _sentences(st.get("body"))
    for st in sec.get("steps") or []:
        texts += [st.get("title") or ""] + list(st.get("receive") or [])
    texts += _sentences(sec.get("intro"))
    for rx in RESULT:
        for t in texts:
            m = rx.search(str(t))
            if m:
                fig = m.group(1).strip()
                return {"figure": fig[0].upper() + fig[1:], "label": str(t).strip(), "_key": fig.lower()}
    return None


def _walk(sec):
    """A walk-through says each thing once: a result figure above the steps, then two layers of copy a step, never three."""
    steps = [dict(st) for st in sec.get("steps") or []]
    if not steps:
        return
    res = _result(sec)
    if res:
        sec["result"] = res
    new = old = 0
    for st in steps:
        if re.fullmatch(r"(step|stage|phase)\s*\d+", str(st.get("when") or "").strip(), re.I):
            st["when"] = ""
        said = " ".join(str(st.get(k) or "") for k in ("title", "body", "summary"))
        rec = []
        for b in st.get("receive") or []:
            if res and res.get("_key") and res["_key"] in str(b).lower():
                continue   # the headline figure already says it
            rec.append(b)
            if re.search(r"\d", str(b)) or not _restates(b, said, floor=.5, least=1):
                new += 1
            else:
                old += 1
        st["receive"] = rec
    if any(st.get("body") for st in steps):
        if new > old:
            for st in steps:     # the lists hold the facts: the one-line summaries under the rail go
                if st.get("body"):
                    st["summary"] = ""
        else:
            for st in steps:     # the lists restate the paragraphs: the lists go
                st["receive"] = []
    sec["steps"] = steps


# --------------------------------------------------------------------------------------------------- stat bands
def _host(url):
    m = re.match(r"https?://(?:www\.)?([^/]+)(/[^?#]*)?", str(url or ""))
    if not m:
        return ""
    path = (m.group(2) or "").rstrip("/")
    return m.group(1) + (path if len(path) <= 44 else "")


def _stat_foot(sec, content):
    """A source line that names the client's own pages. A generic "Figures as stated on the X website" is replaced."""
    foot = str(sec.get("foot") or "")
    if sec.get("sources") or (foot and not GENERIC_FOOT.search(foot)):
        return
    if not foot and not sec.get("items"):
        return
    short = content.get("short") or (content.get("brand") or {}).get("short") or str(content.get("client") or "").split(",")[0]
    claims = list(content.get("claims_ok") or [])
    try:
        claims += json.load(open(os.path.join(ROOT, "brands", f"{content.get('slug')}.claims.json"), encoding="utf-8")).get("claims_ok") or []
    except (OSError, ValueError, AttributeError):
        pass
    links, seen = [], set()
    for it in sec.get("items") or []:
        if not isinstance(it, dict):
            continue
        words = _toks(f"{it.get('label') or ''}")
        for c in claims:
            if not str(c.get("source") or "").startswith("http"):
                continue
            ct = _toks(c.get("text"))
            if len(words & ct) >= max(2, min(3, len(words))) and c["source"] not in seen:
                seen.add(c["source"])
                links.append({"label": _host(c["source"]), "href": c["source"], "for": str(it.get("label") or "")})
                break
    root = (content.get("schema") or {}).get("url") or next((c["source"] for c in claims if str(c.get("source") or "").startswith("http")), "")
    site = _host(root).split("/")[0]
    poss = short + ("'" if short.endswith("s") else "'s")
    deep = [x for x in links if "/" in x["label"]]
    if deep:
        sec["foot"] = f"From {poss} own pages:"
        sec["sources"] = deep[:3]
    elif site:
        sec["foot"] = f"From {poss} own pages:"
        sec["sources"] = [{"label": site, "href": "https://" + (("www." + site) if "//www." in root else site) + "/"}]
    else:
        sec["foot"] = f"From {poss} own pages."


# --------------------------------------------------------------------------------------------------- contact, rhythm
def _contact(secs, content):
    """With the map and its office directory already on the page, the closing panel links back to it instead of listing every address again."""
    mp = next((s for s in secs if s.get("type") in ("map", "dw2-map", "hqmap", "locations") and s.get("id")), None)
    for s in secs:
        if s.get("type") != "contact" or not mp or len(s.get("offices") or []) < 2 or s.get("offices_all"):
            continue
        short = content.get("short") or (content.get("brand") or {}).get("short") or ""
        n = len(s["offices"])
        s["offices_link"] = {"label": f"Find your nearest {short} office".replace("  ", " "), "href": "#" + mp["id"],
                             "note": f"{n} offices, each with its own address and page."}
        s["offices"] = []


def _is_light(s):
    return not s.get("dark", s.get("type") == "contact") and not s.get("stage") and s.get("type") not in ("proofband", "doors", "contact", "journey") and s.get("type") not in _HERO


def _rhythm(secs, dslug):
    """No three plain light sections in a row share one ground: the middle of a run takes the tinted ground, and of three
    photo features in a row the middle one is set as a panel."""
    i = 0
    while i < len(secs):
        j = i
        while j < len(secs) and _is_light(secs[j]) and secs[j].get("type") in _PLAIN:
            j += 1
        run = secs[i:j]
        for k in range(1, len(run) - 1):
            if bool(run[k - 1].get("alt")) == bool(run[k].get("alt")) == bool(run[k + 1].get("alt")):
                run[k]["alt"] = not run[k].get("alt")
        feats = [s for s in run if s.get("type") == "detail" and s.get("image")]
        if len(run) >= 3 and len(feats) >= 3:
            k = 0
            while k + 2 < len(run):
                if all(x.get("type") == "detail" and x.get("image") for x in run[k:k + 3]):
                    run[k + 1]["cls"] = (run[k + 1].get("cls", "") + " rx-panel").strip()
                    run[k + 1]["alt"] = False
                    k += 3
                else:
                    k += 1
        i = max(j, i + 1)


# --------------------------------------------------------------------------------------------------- the pass
def apply(secs, dslug, page, content, out_dir=""):
    home = page.get("file") == "index.html"
    secs = [dict(s) for s in secs]
    for s in secs:
        _copy(s)
        t = s.get("type")
        if t in _HERO:
            _hero_line(s)
        if t in ("flow", "journey"):
            _walk(s)
        if t in ("proofband", "stats3d", "p2-numbers"):
            _stat_foot(s, content)
    if home and secs and secs[0].get("type") in _HERO and dslug in DIRS:
        swap = first_screens(page, content, out_dir).get(dslug)
        if swap:
            _apply_first(secs[0], swap)
    secs = _proof(secs, home)
    _contact(secs, content)
    if home:
        _rhythm(secs, dslug)
    return secs
