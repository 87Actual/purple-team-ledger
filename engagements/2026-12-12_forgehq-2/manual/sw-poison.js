// Does ForgeHQ's service worker overwrite its saved copy of the app with an error page?
// 1) Visit normally so the worker saves the app. 2) The server starts answering 404
// (an outage, a bad deploy, a broken redirect). 3) Visit once while online.
// 4) Go offline and reload: is the app still there?
const { chromium } = require('playwright');
const fs = require('fs');
const dir = process.argv[2];
const base = process.argv[3];

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext();
  const p = await ctx.newPage();
  await p.goto(base + '/index.html');
  await p.evaluate(() => navigator.serviceWorker.ready);
  await p.reload();
  console.log('1. normal visit, app title:', await p.title());

  fs.renameSync(`${dir}/index.html`, `${dir}/index.html.bak`);
  try {
    const r = await p.goto(base + '/index.html');
    console.log('2. server now returns', r.status(), 'for the app page');
    await ctx.setOffline(true);
    await p.reload().catch(() => {});
    await p.waitForTimeout(500);
    const title = await p.title();
    const text = (await p.evaluate(() => document.body.innerText)).slice(0, 60).replace(/\s+/g, ' ');
    console.log('3. offline afterwards, title:', JSON.stringify(title), '| page text:', JSON.stringify(text));
  } finally {
    fs.renameSync(`${dir}/index.html.bak`, `${dir}/index.html`);
  }
  await b.close();
})();
