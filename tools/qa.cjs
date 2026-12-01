// QA: BASE=https://host/broker-ready-al/ node tools/qa.cjs   (default: local subpath server on :8812)
// Phone run uses an iPhone Safari user agent (Chrome engine; WebKit is not installed on this box).
const { chromium } = require('/workspace/broker-ready-qa/node_modules/playwright-core');
const BASE = (process.env.BASE || 'http://127.0.0.1:8812/broker-ready-al/').replace(/\/?$/, '/');
const OUT = process.env.OUT || '/workspace/broker-ready-shots';
const IPHONE_UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1';
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  let fail = 0; const bad = (m) => { console.log('FAIL:', m); fail++; };
  for (const [w, h, tag] of [[390, 844, 'phone'], [1440, 900, 'desktop']]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: tag === 'phone' ? 2 : 1, isMobile: tag === 'phone', hasTouch: tag === 'phone', userAgent: tag === 'phone' ? IPHONE_UA : undefined });
    const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    p.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
    p.on('requestfailed', r => { if (!/favicon/.test(r.url())) errs.push('reqfail: ' + r.url()); });
    p.on('response', r => { if (r.status() >= 400 && !/favicon/.test(r.url())) errs.push('http ' + r.status() + ': ' + r.url()); });
    const shot = async (route, name, act) => {
      await p.goto(BASE + '#' + route); await p.waitForSelector('main#app > *:not(.loading)'); await p.waitForTimeout(250);
      if (act) await act();
      const ov = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      await p.screenshot({ path: `${OUT}/${name}-${tag}.png` });
      console.log(tag, route.padEnd(22), 'overflow', ov); if (ov > 0) bad('overflow ' + route);
    };
    await p.goto(BASE); await p.waitForSelector('main#app > *:not(.loading)');
    const card = await p.locator('.ioscard').count();
    if (tag === 'phone') {
      if (card !== 1) bad('install card missing on iPhone Safari UA');
      await p.screenshot({ path: `${OUT}/install-card-${tag}.png` });
      const txt = await p.textContent('.ioscard');
      if (!/Share/.test(txt) || !/Add to Home Screen/.test(txt) || !/Add\./.test(txt)) bad('card steps text');
      console.log('phone install card shown, steps ok');
      await p.click('.foot a[href="#/install"]'); await p.waitForSelector('h1:has-text("How to install")');
      await p.screenshot({ path: `${OUT}/how-to-install-${tag}.png` });
      await p.goto(BASE + '#/'); await p.click('#ios-x'); await p.waitForTimeout(200);
      if (await p.locator('.ioscard').count()) bad('card not dismissed');
      await p.reload(); await p.waitForSelector('main#app > *:not(.loading)');
      if (await p.locator('.ioscard').count()) bad('dismissal not persisted');
      console.log('phone install card dismiss + persist ok');
    } else if (card) bad('install card should be iPhone-only');
    await shot('/', 'home');
    await shot('/cheats', 'cheats'); await shot('/cheats/foreclosure', 'cheat-foreclosure');
    await shot('/law', 'law'); await shot('/bank', 'bank'); await shot('/bank/S10', 'bank-violations'); await shot('/install', 'install-page');
    await shot('/cards', 'flashcards-front');
    await shot('/cards', 'flashcards-back', async () => {
      await p.click('[data-topic="2025 changes"]'); await p.waitForSelector('.flip');
      const n0 = await p.locator('.chipb.on').textContent(); if (!/2025 changes \(3\)/.test(n0)) bad('topic filter count ' + n0);
      await p.click('#flip'); await p.waitForTimeout(600);
      if (!(await p.locator('.flip.back').count())) bad('card did not flip');
      await p.click('[data-topic="Agency and RECAD"]'); await p.waitForSelector('.flip');
      // find the abolished dual agent card and flip it
      for (let i = 0; i < 20; i++) { const t = await p.textContent('.face.front .t'); if (/ABOLISHED/.test(t)) break; await p.click('#next'); }
      await p.click('#flip'); await p.waitForTimeout(600);
      const back = await p.textContent('.face.back'); if (!/Act 2025-380/.test(back) || !/Changed in 2025/.test(back)) bad('abolished card back text');
    });
    console.log(tag, 'flashcards: filter, flip, changed-in-2025 label ok');
    await shot('/quiz', 'quiz-pick');
    await shot('/quiz', 'quiz-wrong', async () => {
      await p.selectOption('#scope', 'S9'); await p.click('#go'); await p.waitForSelector('.choice');
      await p.click('.choice >> nth=0'); await p.waitForSelector('.result');
    });
    await p.click('#next'); await p.waitForSelector('.choice:not([disabled])');
    const stem = (await p.textContent('h2')).trim();
    const qs = await p.evaluate(() => fetch('data/questions.json').then(r => r.json()));
    const q = qs.find(x => x.stem === stem);
    await p.click(`.choice[data-i="${q.answer}"]`); await p.waitForSelector('.result.ok');
    await p.screenshot({ path: `${OUT}/quiz-right-${tag}.png` });
    console.log(tag, 'quiz right-answer flow ok');
    // every bank topic page renders every question once
    const tops = await p.evaluate(() => fetch('data/topics.json').then(r => r.json()));
    for (const t of tops.filter(t => t.examItems > 0)) {
      await p.goto(BASE + '#/bank/' + t.id); await p.waitForSelector('.q');
      const n = await p.locator('.q').count(), want = qs.filter(x => x.topic === t.id).length;
      if (n !== want) bad(`bank ${t.id} shows ${n} want ${want}`);
    }
    console.log(tag, 'all bank topic pages render');
    console.log(tag, 'errors', errs.length ? errs : 0); if (errs.length) fail++;
    if (tag === 'phone') {
      await p.goto(BASE); await p.evaluate(() => navigator.serviceWorker.ready); await p.waitForTimeout(800);
      await p.reload(); await p.evaluate(() => navigator.serviceWorker.ready);
      const sc = await p.evaluate(() => navigator.serviceWorker.getRegistration().then(r => r && r.scope));
      console.log('sw scope', sc); if (sc !== BASE) bad('sw scope ' + sc + ' != ' + BASE);
      await ctx.setOffline(true);
      await p.goto(BASE + '#/cheats/trust'); await p.waitForSelector('.facts li');
      const n = await p.locator('.facts li').count();
      await p.goto(BASE + '#/bank/S8'); await p.waitForSelector('.q');
      await p.screenshot({ path: `${OUT}/offline-bank-${tag}.png` });
      const offBank = await p.locator('.q').count();
      await p.goto(BASE + '#/cards'); await p.waitForSelector('.flip'); await p.click('#flip'); const offCards = await p.locator('.face.back .src').count(); if (!offCards) bad('offline flashcards'); await p.goto(BASE + '#/quiz'); await p.waitForSelector('#scope');
      console.log('offline: cheat items', n, 'bank cards', offBank); if (!n || !offBank) bad('offline');
      await ctx.setOffline(false);
      const m = await p.evaluate(async () => { const r = await fetch('manifest.webmanifest'); return { ct: r.headers.get('content-type'), j: await r.json() }; });
      const j = m.j, ic = j.icons || [];
      const okm = j.name && j.short_name && j.display === 'standalone' && j.start_url === './' && j.scope === './' && ic.some(i => i.sizes === '192x192') && ic.some(i => i.sizes === '512x512');
      console.log('manifest', m.ct, j.name, j.display, 'start_url', j.start_url, 'scope', j.scope, okm ? 'valid' : 'INVALID'); if (!okm) bad('manifest');
      for (const i of ic) { const r = await p.evaluate(u => fetch(u).then(r => r.status + ' ' + r.headers.get('content-type')), i.src); console.log('  icon', i.src, r); if (!/^200 image\/(png|svg)/.test(r)) bad('icon ' + i.src); }
      const meta = await p.evaluate(() => ({ cap: document.querySelector('meta[name="apple-mobile-web-app-capable"]')?.content, title: document.querySelector('meta[name="apple-mobile-web-app-title"]')?.content, touch: document.querySelector('link[rel="apple-touch-icon"]')?.href, robots: document.querySelector('meta[name="robots"]')?.content }));
      console.log('meta', JSON.stringify(meta)); if (meta.cap !== 'yes' || !meta.title || !meta.touch || !/noindex/.test(meta.robots)) bad('meta');
      const rob = await p.evaluate(() => fetch('robots.txt').then(r => r.text()));
      console.log('robots.txt', JSON.stringify(rob)); if (!/Disallow: \//.test(rob)) bad('robots');
    } else {
      // standalone: card must not show
      const c2 = await b.newContext({ viewport: { width: 390, height: 844 }, userAgent: IPHONE_UA });
      await c2.addInitScript(() => { Object.defineProperty(navigator, 'standalone', { value: true }); });
      const p2 = await c2.newPage(); await p2.goto(BASE); await p2.waitForSelector('main#app > *:not(.loading)');
      console.log('standalone card count', await p2.locator('.ioscard').count()); if (await p2.locator('.ioscard').count()) bad('card shown in standalone');
      await c2.close();
    }
    await ctx.close();
  }
  await b.close(); console.log(fail ? 'FAIL ' + fail : 'ALL OK'); process.exit(fail ? 1 : 0);
})();
