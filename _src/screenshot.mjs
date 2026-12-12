import { chromium } from 'playwright-core';

const base = 'file://' + (process.argv[4] || process.cwd()) + '/';
const out = process.argv[2];
const only = process.argv[3] ? process.argv[3].split(',') : null;
const browser = await chromium.launch({
  executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  chromiumSandbox: false,
  args: ['--no-sandbox', '--disable-gpu', '--hide-scrollbars'],
});
const pages = ['index.html', 'works/index.html', 'works/universe.html', 'works/chengfeng.html', 'works/honor.html', 'works/curating.html', 'about.html', '404.html'];
const sizes = { desktop: { width: 1280, height: 800 }, mobile: { width: 390, height: 844 } };

for (const p of pages) {
  if (only && !only.includes(p)) continue;
  for (const [name, vp] of Object.entries(sizes)) {
    const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1 });
    const pg = await ctx.newPage();
    const errs = [];
    pg.on('pageerror', (e) => errs.push(String(e)));
    pg.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
    await pg.goto(base + p, { waitUntil: 'load' });
    await pg.evaluate(async () => {
      document.documentElement.style.scrollBehavior = 'auto';
      const step = Math.floor(window.innerHeight * 0.7);
      for (let y = 0; y <= document.body.scrollHeight; y += step) {
        window.scrollTo(0, y);
        await new Promise((r) => setTimeout(r, 220));
      }
      window.scrollTo(0, 0);
      await new Promise((r) => setTimeout(r, 900));
    });
    await pg.waitForTimeout(800);
    const file = out + '/' + p.replace(/\//g, '_').replace('.html', '') + '-' + name + '.png';
    if (process.env.FULL === '1') await pg.screenshot({ path: file, fullPage: true });
    else await pg.screenshot({ path: file });
    const m = await pg.evaluate(() => ({
      sw: document.documentElement.scrollWidth,
      cw: document.documentElement.clientWidth,
      h: document.documentElement.scrollHeight,
    }));
    console.log(p, name, JSON.stringify(m), errs.length ? 'ERRORS: ' + errs.join(' | ') : 'no-errors');
    await ctx.close();
  }
}

if (process.env.DIALOG === '1') {
  const ctx = await browser.newContext({ viewport: sizes.desktop });
  const pg = await ctx.newPage();
  await pg.goto(base + 'index.html');
  await pg.waitForTimeout(1500);
  await pg.click('.star[data-id="honor"]');
  await pg.waitForTimeout(600);
  await pg.screenshot({ path: out + '/dialog-desktop.png' });
  console.log('dialog open:', await pg.evaluate(() => document.getElementById('starDialog').open));
  await ctx.close();
}
await browser.close();
