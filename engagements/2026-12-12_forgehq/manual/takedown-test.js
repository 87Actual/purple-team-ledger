// What happens to an installed (service-worker) copy of ForgeHQ when the site is taken down?
// 1) Visit so the worker installs. 2) Take the site down: every path, sw.js included, returns 404.
// 3) Visit again online, then offline. Does the old app keep running, and is the worker still registered?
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
  console.log('1. installed; worker registered:', await p.evaluate(async () => (await navigator.serviceWorker.getRegistrations()).length));

  fs.renameSync(dir, dir + '.offline');   // the whole site disappears: every request now 404s
  fs.mkdirSync(dir);
  try {
    const r = await p.goto(base + '/index.html');
    await p.evaluate(async () => { const reg = await navigator.serviceWorker.getRegistration(); if (reg) await reg.update().catch(() => {}); });
    await p.waitForTimeout(500);
    console.log('2. after takedown, online visit -> status', r.status(), '| title:', JSON.stringify(await p.title()),
      '| worker still registered:', await p.evaluate(async () => (await navigator.serviceWorker.getRegistrations()).length));
    await ctx.setOffline(true);
    await p.reload().catch(() => {});
    console.log('3. after takedown, offline visit -> title:', JSON.stringify(await p.title()));
  } finally {
    fs.rmSync(dir, { recursive: true });
    fs.renameSync(dir + '.offline', dir);
  }
  await b.close();
})();
