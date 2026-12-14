// Real screenshots of the client's own live pages, set in laptop and phone frames, saved as assets.
//   node scripts/capture_shots.mjs <slug> <domain>
// Writes brands/<slug>.assets/shots/{home,page2,page3}-{laptop,phone}.png and adds them to brands/<slug>.assets.json
// with role "screenshot". Used where the client has no product imagery and wherever a module wants "the product".
// It reads public pages only, never gets past a bot challenge, and skips a page that did not render real content.
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';

const [slug, domain] = process.argv.slice(2);
if (!slug || !domain) { console.error('usage: capture_shots.mjs <slug> <domain>'); process.exit(2); }
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const dir = path.join(root, 'brands', `${slug}.assets`, 'shots');
fs.mkdirSync(dir, { recursive: true });
const host = domain.replace(/^https?:\/\//, '').replace(/\/.*$/, '');

// home plus up to two pages that look like a product or service page
let urls = [`https://${host}/`];
const uf = path.join(root, 'brands', `${slug}.urls.txt`);
if (fs.existsSync(uf)) {
  const all = fs.readFileSync(uf, 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
  const pick = all.filter(u => /(product|service|solution|platform|software|how-it|features|industr)/i.test(u) && (u.match(/\//g) || []).length <= 5);
  const seen = new Set();
  for (const u of pick) { const k = new URL(u).pathname.split('/')[1]; if (!seen.has(k)) { seen.add(k); urls.push(u); } if (urls.length >= 3) break; }
}

const frame = (img, kind, label) => kind === 'laptop' ? `<!doctype html><meta charset=utf-8><body style="margin:0;background:transparent">
<div id=f style="display:inline-block;padding:0;border-radius:14px;background:#10131a;box-shadow:0 30px 60px -25px rgba(0,0,0,.45);overflow:hidden;width:1200px">
<div style="height:34px;background:#1b2029;display:flex;align-items:center;gap:7px;padding:0 14px"><i style="width:11px;height:11px;border-radius:50%;background:#ff5f57"></i><i style="width:11px;height:11px;border-radius:50%;background:#febc2e"></i><i style="width:11px;height:11px;border-radius:50%;background:#28c840"></i>
<span style="margin-left:14px;flex:1;max-width:520px;height:20px;border-radius:10px;background:#0d1016;color:#8a93a6;font:12px/20px system-ui;padding:0 12px;white-space:nowrap;overflow:hidden">${label}</span></div>
<img src="${img}" style="display:block;width:1200px;height:auto"></div>` :
`<!doctype html><meta charset=utf-8><body style="margin:0;background:transparent">
<div id=f style="display:inline-block;padding:10px;border-radius:44px;background:#10131a;box-shadow:0 30px 60px -25px rgba(0,0,0,.45)">
<div style="border-radius:34px;overflow:hidden;width:300px;height:620px;background:#fff"><img src="${img}" style="display:block;width:300px;height:auto"></div></div>`;

const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined, args: ['--no-sandbox'] });
const assets = [];
let n = 0;
for (const url of urls) {
  const tag = n === 0 ? 'home' : `page${n + 1}`; n++;
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36' });
  const p = await ctx.newPage();
  try {
    await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await p.waitForTimeout(2500);
    const info = await p.evaluate(() => ({ title: document.title, text: document.body ? document.body.innerText.length : 0 }));
    if (info.text < 400 || /just a moment|attention required|access denied|verify you are/i.test(info.title)) { console.log('skip (no real content or a challenge):', url); await ctx.close(); continue; }
    // cookie and chat overlays are not the product
    await p.addStyleTag({ content: '[id*=cookie i],[class*=cookie i],[id*=consent i],[class*=consent i],[class*=chat i],[id*=chat i],[class*=intercom i],[id*=hubspot-messages]{display:none!important}' });
    const desk = await p.screenshot({ clip: { x: 0, y: 0, width: 1440, height: 900 }, type: 'jpeg', quality: 84 });
    await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(900);
    const mob = await p.screenshot({ clip: { x: 0, y: 0, width: 390, height: 844 }, type: 'jpeg', quality: 84 });
    for (const [kind, buf] of [['laptop', desk], ['phone', mob]]) {
      const f = await ctx.newPage();
      await f.setViewportSize({ width: 1300, height: 900 });
      await f.setContent(frame('data:image/jpeg;base64,' + buf.toString('base64'), kind, host + new URL(url).pathname));
      await f.waitForTimeout(150);
      const el = await f.$('#f');
      const file = path.join(dir, `${tag}-${kind}.png`);
      await el.screenshot({ path: file, omitBackground: true, type: 'png' });
      const bb = await el.boundingBox();
      assets.push({ file: `assets/shots/${tag}-${kind}.png`, role: 'screenshot', width: Math.round(bb.width), height: Math.round(bb.height), bytes: fs.statSync(file).size,
        alt: `${info.title.replace(/\s+/g, ' ').slice(0, 90)} on ${host}, ${kind === 'phone' ? 'on a phone' : 'on a laptop'} (screenshot of the live page)`, source: url, page: url, kind });
      await f.close();
    }
    console.log('ok', url);
  } catch (e) { console.log('fail', url, String(e.message).slice(0, 100)); }
  await ctx.close();
}
await b.close();
const mp = path.join(root, 'brands', `${slug}.assets.json`);
const man = fs.existsSync(mp) ? JSON.parse(fs.readFileSync(mp, 'utf8')) : { domain: host, assets: [] };
man.assets = (man.assets || []).filter(a => a.role !== 'screenshot').concat(assets);
man.has_screenshots = assets.length > 0;
fs.writeFileSync(mp, JSON.stringify(man, null, 1));
console.log(`${assets.length} framed screenshots in brands/${slug}.assets/shots`);
