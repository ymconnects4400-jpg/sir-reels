// Photographs public pages of the live site at phone size, 3x sharp.  python ym.py capture-live [path ...]    e.g.  capture-live / /referrals
// Only opens public pages: no login, no forms, no clicks. Result: images/site-<name>-full.png and images/site-<name>.json (where headings and buttons are).
import fs from 'fs'; import { launch, wait, phone } from './chrome.mjs';
const paths = process.argv.slice(2); if (!paths.length) paths.push('/'); const br = await launch(); fs.mkdirSync('images', { recursive: true });
for (const q of paths) { const n = q.replace(/^\/|\/$/g, '').replace(/[^\w-]/g, '-') || 'home', p = await phone(br); await p.goto('https://www.ymconnects.com' + (q[0] === '/' ? q : '/' + q), { waitUntil: 'load', timeout: 45000 }); await wait(1500);
  await p.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 400) { scrollTo(0, y); await new Promise(r => setTimeout(r, 150)) } scrollTo(0, 0) }); await wait(700);
  const R = await p.evaluate(() => [...document.querySelectorAll('h1,h2,h3,h4,button,a')].filter(e => e.offsetWidth && e.innerText?.trim()).map(e => { const r = e.getBoundingClientRect(); return [e.innerText.trim().slice(0, 50), Math.round(r.x), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)] }));
  fs.writeFileSync(`images/site-${n}.json`, JSON.stringify(R)); await p.screenshot({ path: `images/site-${n}-full.png`, fullPage: true, captureBeyondViewport: true }); console.log(`site-${n}-full.png`, R.length, 'positions saved'); await p.close() }
await br.close();
