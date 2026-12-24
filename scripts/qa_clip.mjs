// Clipped-text and overflow check across window sizes. Usage: node scripts/qa_clip.mjs <out-dir>
// Exits 1 when any visible text is cut off or the page scrolls sideways at 390, 1440, 1920 or 2560 px.
import { chromium } from 'playwright';
import path from 'node:path';
import fs from 'node:fs';
const root = path.resolve(process.argv[2] || '.');
const dirs = ['showcase', 'clean', 'press'];
const sizes = [390, 1440, 1920, 2560];
const b = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, args: ['--no-sandbox'] });
let bad = 0;
const found = [];
for (const d of dirs) for (const w of sizes) {
  const p = await b.newPage({ viewport: { width: w, height: 1000 } });
  await p.goto('file://' + path.join(root, d, 'index.html'));
  await p.waitForTimeout(1200);
  const r = await p.evaluate(() => {
    const clipped = [];
    document.querySelectorAll('body *').forEach(e => {
      if (e.children.length || !e.textContent.trim() || e.clientWidth < 8) return;
      if (e.scrollWidth > e.clientWidth + 2) clipped.push(e.className + ': ' + e.textContent.trim().slice(0, 24));
    });
    return { clipped: clipped.slice(0, 6), side: document.documentElement.scrollWidth - document.documentElement.clientWidth };
  });
  if (r.clipped.length || r.side > 0) { bad++; found.push({ direction: d, width: w, ...r }); console.log(`FAIL ${d} @${w}`, JSON.stringify(r)); }
  await p.close();
}
await b.close();
fs.writeFileSync(path.join(root, 'qa-clip.json'), JSON.stringify({ failing: found }, null, 1));
console.log(bad ? `${bad} failing views` : 'no clipped text at 390/1440/1920/2560');
process.exit(bad ? 1 : 0);
