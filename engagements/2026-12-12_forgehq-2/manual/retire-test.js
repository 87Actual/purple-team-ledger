// Re-test for finding 12: does the retirement worker (ops/retire-sw.js) remove installed copies?
// 1) Install. 2) Publish ops/retire-sw.js as sw.js. 3) Open the app once online.
// 4) Take the whole site down and go offline: the installed copy should no longer open.
const { chromium } = require('playwright');
const fs = require('fs');
const dir = process.argv[2];
const base = process.argv[3];

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext();
  const p = await ctx.newPage();
  const state = () => p.evaluate(async () => ({
    workers: (await navigator.serviceWorker.getRegistrations()).length,
    caches: (await caches.keys()).filter((k) => k.startsWith('forgehq-')).length,
  }));

  await p.goto(base + '/index.html');
  await p.evaluate(() => navigator.serviceWorker.ready);
  await p.reload();
  console.log('1. installed:', JSON.stringify(await state()));

  fs.copyFileSync(`${dir}/ops/retire-sw.js`, `${dir}/sw.js`);
  await p.goto(base + '/index.html');
  await p.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); if (r) await r.update(); });
  await p.waitForTimeout(2000);
  console.log('2. after one online visit with the retirement worker published:', JSON.stringify(await state()));

  fs.renameSync(dir, dir + '.down');
  fs.mkdirSync(dir);
  try {
    await ctx.setOffline(true);
    const opened = await p.goto(base + '/index.html').then(() => 'page loaded').catch(e => 'no page: ' + e.message.split('\n')[0].slice(0, 60));
    console.log('3. site taken down, device offline:', opened, '| title:', JSON.stringify(await p.title().catch(() => '')));
  } finally {
    fs.rmSync(dir, { recursive: true });
    fs.renameSync(dir + '.down', dir);
  }
  await b.close();
})();
