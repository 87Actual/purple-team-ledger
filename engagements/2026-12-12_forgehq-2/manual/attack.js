// ForgeHQ manual attack harness (engagement 2026-12-12).
// Loads a hostile spec into ForgeHQ the same way typed answers are stored,
// walks every screen checking for script execution, then generates and
// downloads the package for the generated-output tests.
const { chromium } = require('playwright');
const fs = require('fs');
const base = process.argv[2];
const out = process.argv[3];
const caseName = process.argv[4];

const X = `<img src=x onerror="window.__xss='img'">"><svg onload="window.__xss='svg'">'`;
const cases = {
  // A: script injection into ForgeHQ's own screens through every field
  xss: () => Object.fromEntries(Object.entries(baseSpec()).map(([sec, fields]) =>
    [sec, Object.fromEntries(Object.entries(fields).map(([k, v]) => [k, k === 'authRequired' ? v : `${v} ${X}`]))])),
  // B, C, D, F: hostile values that land in generated code
  inject: () => {
    const s = baseSpec();
    s.functionMap.requiredButtons = 'New Trip\nSave"); window.__pwned = "generated app runs injected JS"; ("';
    s.supabaseBackend.columns = 'trips: name text, note text); create table public.pwned_by_column_type(x int); --\nentries: trip_id uuid, body text';
    s.supabaseBackend.rls = 'users can only see their own rows; no public read\ncreate table public.pwned_by_rls_note(x int);\n--';
    s.supabaseBackend.storageBuckets = 'private-docs';
    return s;
  },
  // G (re-test): the explicit choice still works when a user really wants public read
  optin: () => {
    const s = baseSpec();
    s.supabaseBackend.publicRead = 'Yes';
    s.supabaseBackend.rls = 'Trips are a public directory.';
    return s;
  },
  // E: a careful user explicitly forbids public reads
  negation: () => {
    const s = baseSpec();
    s.supabaseBackend.rls = 'Never allow public read access. Users may only read their own rows.';
    s.supabaseBackend.storageBuckets = 'private-docs';
    return s;
  },
};

function baseSpec() {
  return {
    appIdentity: { appName: 'TrailMate', appTagline: 'Hiking log', purpose: 'Keeps trips and notes.', targetUser: 'Owner' },
    visualSystem: { layoutStyle: 'Card grid', colorScheme: 'Green', typography: 'Serif', brandPersonality: 'Calm', uiInspiration: '' },
    functionMap: { mainActions: 'Create a trip', coreFeatures: 'Trips', navSections: 'Home\nTrips', requiredButtons: 'New Trip\nSave', userFlow: 'Create trips.' },
    dataModel: { dataToSave: 'Trips', tablesNeeded: 'trips\nentries', exampleRecords: 'trips: Rainier', relationships: 'trip has many entries', authRequired: 'Yes' },
    supabaseBackend: { tables: 'trips\nentries', columns: 'trips: name text\nentries: trip_id uuid, body text', rls: 'users see their own rows', storageBuckets: '', authRules: 'email/password', seedData: '' },
    githubFrontend: { filesNeeded: '', frontendBehavior: 'List trips', pwaRequirements: 'installable', mobileLayout: 'one column', deploymentTarget: 'GitHub Pages' },
    qaTroubleshooting: { knownRisks: 'RLS', missingRequirements: 'none', thingsToTest: 'Database security', anvilPrompt: '', bellowsPrompt: '' },
  };
}

(async () => {
  const spec = cases[caseName]();
  const b = await chromium.launch();
  const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1280, height: 900 }, serviceWorkers: 'block' });
  const p = await ctx.newPage();
  const dialogs = [];
  p.on('dialog', d => { dialogs.push(d.message()); d.dismiss(); });
  await p.goto(base + '/index.html');
  await p.evaluate(s => localStorage.setItem('forgehq_v1_state', JSON.stringify({ ...s, __meta: { everEntered: true }, __qaChecks: {} })), spec);
  await p.reload();
  const visited = [];
  const check = async label => { visited.push(label); await p.waitForTimeout(150); return p.evaluate(() => window.__xss || null); };
  let hit = null;
  await p.click('#enter-btn').catch(() => {});
  hit = hit || await check('dashboard');
  for (const id of Object.keys(spec)) { await p.click(`[data-nav="${id}"]`); hit = hit || await check(id); }
  await p.click('#nav-review'); hit = hit || await check('review');
  await p.click('#review-generate'); hit = hit || await check('output');
  await p.screenshot({ path: out + '/' + caseName + '-after-generate.png' });
  const tabs = await p.$$eval('.tab-btn[data-tab]', bs => bs.map(b => b.dataset.tab));
  for (const tab of tabs) {
    await p.click(`.tab-btn[data-tab="${tab}"]`);
    hit = hit || await check('tab:' + tab);
  }
  await p.click('.tab-btn[data-tab="files"], .tab-btn[data-tab="package"]').catch(async () => {
    await p.click('.tab-btn:has-text("Package Files")');
  });
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#download-zip')]);
  await dl.saveAs(`${out}/${caseName}.zip`);
  console.log(JSON.stringify({ case: caseName, screensChecked: visited.length, scriptExecutedInForgeHQ: hit, dialogs, zip: `${caseName}.zip` }));
  await b.close();
})();
