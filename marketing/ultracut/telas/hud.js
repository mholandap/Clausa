const { chromium } = require('playwright');
const fs = require('fs');
const D = './';
const items = [['a0', 22], ['a1', -22], ['a2', 18], ['a6', -18]];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 700, height: 1200 }, deviceScaleFactor: 1 });
  for (const [n, ry] of items) {
    const img = 'data:image/png;base64,' + fs.readFileSync(D + n + '.png').toString('base64');
    await p.setContent(`<html><body style="margin:0;background:transparent;display:flex;align-items:center;justify-content:center;width:700px;height:1200px;perspective:1400px">
    <div style="position:relative;width:440px;height:952px;transform:rotateY(${ry}deg) rotateX(4deg);border-radius:48px;overflow:hidden;
      border:2px solid rgba(238,233,223,.55);box-shadow:0 0 18px rgba(201,177,131,.30),0 0 2px rgba(255,255,255,.8) inset;background:#0A1322">
      <img src="${img}" style="width:100%;height:100%;object-fit:cover;object-position:top;display:block;opacity:.96">
      <div style="position:absolute;inset:0;background:linear-gradient(125deg,rgba(255,255,255,.22) 0%,rgba(255,255,255,.04) 30%,rgba(255,255,255,0) 55%,rgba(201,177,131,.10) 100%)"></div>
    </div></body></html>`);
    await p.waitForTimeout(200);
    await p.screenshot({ path: D + 'hud-' + n + '.png', omitBackground: true });
  }
  await b.close();
})();
