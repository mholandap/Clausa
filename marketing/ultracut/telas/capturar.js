const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await p.goto('http://127.0.0.1:8765/app.html?exemplo', { waitUntil: 'networkidle' });
  await p.waitForTimeout(4000);
  const out = './';
  const info = await p.evaluate(() => {
    const els = [...document.querySelectorAll('*')].filter(e => e.scrollHeight > e.clientHeight + 50 && getComputedStyle(e).overflowY.match(/auto|scroll/));
    els.forEach((e,i)=>e.setAttribute('data-sc', i));
    return els.map(e => [e.tagName, e.id, e.className, e.scrollHeight, e.clientHeight]);
  });
  console.log(JSON.stringify(info));
  const sel = '[data-sc="0"]';
  const H = info[0][3];
  let i = 0;
  for (let y = 0; y < H; y += 600) { await p.evaluate(([s,y]) => document.querySelector(s).scrollTop = y, [sel, y]); await p.waitForTimeout(300); await p.screenshot({ path: out + 'a' + (i++) + '.png' }); }
  console.log(i);
  await b.close();
})();
