#!/usr/bin/env python3
"""Fetch a client's own logo and photographs from their live site, deterministically, so the first three options
use real imagery instead of stand-ins and no model time is spent running curl by hand.

    python3 scripts/fetch_assets.py <slug> [--domain example.com] [--max 24]

Reads brands/<slug>.urls.txt (written by newclient.py) to pick a few representative pages: the home page plus one each
of about, team, services, products, contact and a project or case-study page. Every <img>, srcset, og:image, icon and
inline-SVG logo on those pages is a candidate. Writes:

    brands/<slug>.assets/<role>-<n>.<ext>     the files (build.py copies this folder into <out>/assets)
    brands/<slug>.assets.json                 a manifest: file, source URL, width, height, role, alt text, page

Roles: logo (the client's own mark), partner (every other logo on the page), hero (the largest wide photograph),
photo, og (the share image), badge. Nothing is generated and nothing is invented: a candidate is kept only if it downloaded, decoded
and is large enough. Where a site has no usable photograph the manifest says so, and the build falls back to
library/ stand-ins, labelled generated, as before.
Respect for the site: one page set, one pass, a Mozilla user agent, 20 second timeouts. A bot challenge is not bypassed;
if the home page is not HTML, the script stops and says so.
"""
import argparse
import hashlib
import json
import os
import re
import struct
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
UA = "Mozilla/5.0 (compatible; QBS-design/1.0)"
EXT_OK = {".jpg", ".jpeg", ".png", ".webp", ".svg", ".gif", ".avif"}
SKIP_NAME = re.compile(r"(sprite|pixel|tracking|spacer|blank|loader|spinner|1x1|favicon-\d|apple-touch|facebook|twitter|linkedin|youtube|instagram|google-play|app-store|gravatar|captcha|badge-ssl|payment)", re.I)
PAGE_KEYS = ["about", "team", "service", "solution", "product", "contact", "case", "project", "portfolio", "work"]


def get(url, binary=False, timeout=20, maxbytes=12_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read(maxbytes + 1)
        if len(data) > maxbytes:
            raise ValueError("too large")
        ctype = r.headers.get("Content-Type", "")
    return data if binary else (data.decode("utf-8", "ignore"), ctype)[0]


def dims(data: bytes, ext: str):
    """Width and height from the file header; no imaging library needed."""
    try:
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", data[16:24])
        if data[:3] == b"GIF":
            return struct.unpack("<HH", data[6:10])
        if data[:2] == b"\xff\xd8":
            i = 2
            while i < len(data) - 9:
                if data[i] != 0xFF:
                    i += 1
                    continue
                m = data[i + 1]
                if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB):
                    h, w = struct.unpack(">HH", data[i + 5:i + 9])
                    return w, h
                i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
        if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
            if data[12:16] == b"VP8 ":
                w, h = struct.unpack("<HH", data[26:30])
                return w & 0x3FFF, h & 0x3FFF
            if data[12:16] == b"VP8L":
                b = struct.unpack("<I", data[21:25])[0]
                return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
            if data[12:16] == b"VP8X":
                return 1 + int.from_bytes(data[24:27], "little"), 1 + int.from_bytes(data[27:30], "little")
        if ext == ".svg" or data[:300].lstrip().startswith((b"<svg", b"<?xml")):
            t = data[:2000].decode("utf-8", "ignore")
            m = re.search(r'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', t)
            if m:
                return int(float(m.group(1))), int(float(m.group(2)))
            w = re.search(r'width="([\d.]+)', t)
            h = re.search(r'height="([\d.]+)', t)
            if w and h:
                return int(float(w.group(1))), int(float(h.group(1)))
            return 300, 100
    except Exception:  # noqa: BLE001
        return None
    return None


def pick_pages(domain, home_url, urls_file):
    pages = [home_url]
    cand = []
    if urls_file and os.path.exists(urls_file):
        cand = [u.strip() for u in open(urls_file, encoding="utf-8") if u.strip()]
    for key in PAGE_KEYS:
        hit = next((u for u in cand if key in urllib.parse.urlparse(u).path.lower() and u.rstrip("/") != home_url.rstrip("/") and u not in pages), None)
        if hit:
            pages.append(hit)
    return pages[:9]


def largest_from_srcset(srcset, base):
    best, bw = None, -1
    for part in srcset.split(","):
        bits = part.strip().split()
        if not bits:
            continue
        w = int(re.sub(r"\D", "", bits[1])) if len(bits) > 1 and re.sub(r"\D", "", bits[1]) else 0
        if w >= bw:
            best, bw = urllib.parse.urljoin(base, bits[0]), w
    return best


def candidates(html, base, page_url):
    out = []
    seen = set()

    def add(url, alt, role_hint, order):
        if not url or url.startswith("data:") or url in seen:
            return
        ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
        if ext not in EXT_OK or SKIP_NAME.search(url):
            return
        seen.add(url)
        out.append({"url": url, "alt": (alt or "").strip(), "hint": role_hint, "order": order, "page": page_url})

    for m in re.finditer(r'<meta[^>]+(?:property|name)=["\'](?:og:image|twitter:image)["\'][^>]*content=["\']([^"\']+)', html, re.I):
        add(urllib.parse.urljoin(base, m.group(1)), "", "og", 0)
    header = re.search(r"<header.*?</header>", html, re.S | re.I)
    hdr_html = header.group(0) if header else html[:6000]
    for m in re.finditer(r"<img\b[^>]*>", hdr_html, re.I):
        tag = m.group(0)
        s = re.search(r'src=["\']([^"\']+)', tag, re.I)
        a = re.search(r'alt=["\']([^"\']*)', tag, re.I)
        if s and re.search(r"logo|brand|site-?title", tag + s.group(1), re.I):
            add(urllib.parse.urljoin(base, s.group(1)), a.group(1) if a else "", "logo", 1)
    for n, m in enumerate(re.finditer(r"<img\b[^>]*>", html, re.I), start=2):
        tag = m.group(0)
        a = re.search(r'alt=["\']([^"\']*)', tag, re.I)
        alt = a.group(1) if a else ""
        for attr in ("data-src", "data-lazy-src", "data-original"):
            d = re.search(attr + r'=["\']([^"\']+)', tag, re.I)
            if d:
                add(urllib.parse.urljoin(base, d.group(1)), alt, "", n)
        ss = re.search(r'(?:data-)?srcset=["\']([^"\']+)', tag, re.I)
        if ss:
            add(largest_from_srcset(ss.group(1), base), alt, "", n)
        s = re.search(r'\ssrc=["\']([^"\']+)', tag, re.I)
        if s:
            add(urllib.parse.urljoin(base, s.group(1)), alt, "logo" if re.search(r"logo", tag, re.I) else "", n)
    for n, m in enumerate(re.finditer(r"background(?:-image)?\s*:\s*url\(['\"]?([^'\")]+)", html, re.I), start=500):
        add(urllib.parse.urljoin(base, m.group(1)), "", "", n)
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("slug")
    p.add_argument("--domain")
    p.add_argument("--max", type=int, default=24)
    a = p.parse_args(argv)
    brands = os.path.join(ROOT, "brands")
    domain = a.domain
    if not domain:
        for f in (f"{a.slug}.brief.json", f"{a.slug}.analysis.json"):
            fp = os.path.join(brands, f)
            if os.path.exists(fp):
                domain = json.load(open(fp, encoding="utf-8")).get("domain")
                if domain:
                    break
    if not domain:
        sys.exit("no domain: pass --domain or write brands/<slug>.brief.json")
    domain = re.sub(r"^https?://", "", domain).strip("/")
    home = f"https://{domain}/"
    try:
        first = get(home)
    except Exception as e:  # noqa: BLE001
        sys.exit(f"could not read {home}: {e}")
    if "<html" not in first[:3000].lower():
        sys.exit(f"{home} did not return a page (a bot challenge?). Not trying to get past it.")
    urls_file = os.path.join(brands, f"{a.slug}.urls.txt")
    pages = pick_pages(domain, home, urls_file)
    found, seen_urls = [], set()
    for u in pages:
        try:
            html = first if u == home else get(u)
        except Exception as e:  # noqa: BLE001
            print(f"  skipped {u}: {e}", file=sys.stderr)
            continue
        for c in candidates(html, u, u):
            if c["url"] not in seen_urls:
                seen_urls.add(c["url"])
                found.append(c)
    print(f"{len(found)} candidates on {len(pages)} pages", file=sys.stderr)

    outdir = os.path.join(brands, f"{a.slug}.assets")
    os.makedirs(outdir, exist_ok=True)
    kept, hashes, total = [], set(), 0
    counters = {}
    for c in found:
        if len(kept) >= a.max or total > 14_000_000:
            break
        ext = os.path.splitext(urllib.parse.urlparse(c["url"]).path)[1].lower()
        try:
            data = get(c["url"], binary=True)
        except Exception:  # noqa: BLE001
            continue
        d = dims(data, ext)
        if not d:
            continue
        w, h = d
        digest = hashlib.sha1(data).hexdigest()
        if digest in hashes:
            continue
        hashes.add(digest)
        if c["hint"] == "logo" and (ext == ".svg" or w >= 80):
            # the client's own mark is the logo in their header; every other logo on the page is a partner or customer
            own = c["order"] <= 1 or re.search(r"logo", os.path.basename(c["url"]), re.I) and re.search(re.escape(domain.split(".")[0][:6]), c["alt"] + c["url"], re.I)
            role = "logo" if own and not any(k["role"] == "logo" for k in kept) else "partner"
        elif ext == ".svg":
            role = "partner" if w < 2000 else "icon"
        elif c["hint"] == "og":
            role = "og"
        elif w >= 900 and h >= 400 and 0.4 < w / max(h, 1) < 4.5:
            role = "photo"
        elif w >= 500 and h >= 300:
            role = "photo"
        elif max(w, h) >= 120 and c["hint"] != "logo":
            role = "badge"
        else:
            continue
        counters[role] = counters.get(role, 0) + 1
        name = f"{role}-{counters[role]}{ext if ext != '.jpeg' else '.jpg'}"
        if role in ("photo", "og") and ext in (".jpg", ".jpeg") and len(data) > 350_000:
            try:  # recompress big photographs once, at the source: 1920 px wide, quality 80
                import io
                from PIL import Image
                im = Image.open(io.BytesIO(data)).convert("RGB")
                if im.width > 1920:
                    im = im.resize((1920, round(im.height * 1920 / im.width)))
                buf = io.BytesIO()
                im.save(buf, "JPEG", quality=80, optimize=True, progressive=True)
                if len(buf.getvalue()) < len(data):
                    data, w, h = buf.getvalue(), im.width, im.height
            except Exception:  # noqa: BLE001
                pass
        with open(os.path.join(outdir, name), "wb") as f:
            f.write(data)
        total += len(data)
        kept.append({"file": f"assets/{name}", "role": role, "width": w, "height": h, "bytes": len(data), "alt": c["alt"], "source": c["url"], "page": c["page"]})
    # the hero is the largest wide photograph (the share image is a fallback); renamed so build and authoring find it by role
    photos = [k for k in kept if k["role"] == "photo" and 1.3 <= k["width"] / max(k["height"], 1) <= 2.6] or [k for k in kept if k["role"] == "og"]
    if photos:
        best = max(photos, key=lambda k: k["width"] * k["height"])
        best["role"] = "hero"
    manifest = {"domain": domain, "pages_read": pages, "count": len(kept), "has_logo": any(k["role"] == "logo" for k in kept),
                "has_photography": any(k["role"] in ("hero", "photo") for k in kept), "assets": kept}
    json.dump(manifest, open(os.path.join(brands, f"{a.slug}.assets.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    tally = {}
    for k in kept:
        tally[k["role"]] = tally.get(k["role"], 0) + 1
    roles = ", ".join(f"{n} {r}" for r, n in sorted(tally.items())) or "nothing usable"
    print(f"kept {len(kept)} files in brands/{a.slug}.assets ({roles}); manifest brands/{a.slug}.assets.json")
    if not manifest["has_logo"]:
        print("WARNING: no logo found; set brand.logo by hand", file=sys.stderr)
    if not manifest["has_photography"]:
        print("NOTE: no usable photography found; the build will use labelled stand-ins", file=sys.stderr)


if __name__ == "__main__":
    main()
