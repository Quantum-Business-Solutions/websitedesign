// Real-browser check of the three directions on the local output. Usage: node scripts/qa_browser.mjs <out-dir>
// Looks for console errors, failed requests, broken images, sideways scroll, a missing or buried h1 and no call to action above
// the fold, on a laptop and a phone. Writes <out-dir>/qa-browser.json and exits 1 on any problem.
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
const root = path.resolve(process.argv[2] || '.');
const dirs = ['showcase', 'clean', 'press'];
const views = [[1440, 900, 'laptop'], [390, 844, 'phone']];
const b = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, args: ['--no-sandbox'] });
const rows = [];
for (const d of dirs) for (const [w, h, tag] of views) {
  const p = await b.newPage({ viewport: { width: w, height: h } });
  const errors = [], failed = [];
  p.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0, 120)); });
  p.on('requestfailed', r => failed.push(r.url().split('/').slice(-2).join('/')));
  p.on('response', r => { if (r.status() >= 400) failed.push(r.status() + ' ' + r.url().split('/').slice(-2).join('/')); });
  await p.goto('file://' + path.join(root, d, 'index.html'), { waitUntil: 'load' }).catch(e => errors.push('LOAD ' + e.message));
  await p.waitForTimeout(1500);
  const r = await p.evaluate(() => {
    const broken = [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.src).map(i => i.src.split('/').slice(-2).join('/'));
    const h1 = document.querySelector('h1'); const hb = h1 && h1.getBoundingClientRect();
    const ctas = [...document.querySelectorAll('a,button')].filter(a => { const q = a.getBoundingClientRect(); return q.width > 0 && q.top >= 0 && q.top < innerHeight && /btn|button|cta|book/i.test(a.className); }).length;
    return { broken, side: document.documentElement.scrollWidth - document.documentElement.clientWidth, h1: !!h1, h1Bottom: hb ? Math.round(hb.bottom) : null, vh: innerHeight, ctas };
  });
  const problems = [];
  if (errors.length) problems.push('console errors: ' + errors.slice(0, 2).join(' | '));
  if (failed.length) problems.push('failed requests: ' + failed.slice(0, 3).join(', '));
  if (r.broken.length) problems.push('broken images: ' + r.broken.slice(0, 3).join(', '));
  if (r.side > 0) problems.push('sideways scroll of ' + r.side + 'px');
  if (!r.h1) problems.push('no h1');
  else if (r.h1Bottom > r.vh) problems.push('h1 ends below the first screen');
  if (r.ctas < 1) problems.push('no call to action above the fold');
  rows.push({ direction: d, view: tag, problems });
  await p.close();
}
await b.close();
const bad = rows.filter(x => x.problems.length);
fs.writeFileSync(path.join(root, 'qa-browser.json'), JSON.stringify({ rows }, null, 1));
for (const x of bad) console.log(`FAIL ${x.direction} ${x.view}: ${x.problems.join('; ')}`);
console.log(bad.length ? `${bad.length} failing views` : 'browser check clean on all six views');
process.exit(bad.length ? 1 : 0);
