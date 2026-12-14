const { chromium } = require('playwright');
const apps = require('./apps_cv.json');
const only = process.argv.slice(2);
const fs=require('fs');const DF='done_cv.json';const done=fs.existsSync(DF)?JSON.parse(fs.readFileSync(DF)):{};
(async () => {
  const b = await chromium.launch();
  const res = [];
  for (const a of apps) {
    if (only.length && !only.includes(a.n)) continue;
    if (done[a.id]) { res.push([a.n,a.co,'ALREADY_SENT']); continue; }
    const p = await b.newPage({ locale: 'cs-CZ' });
    try {
      await p.goto(`https://www.jobs.cz/jof/${a.id}/`, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await p.waitForTimeout(2000);
      for (const t of ['Přijmout vše','Souhlasím']) { const c = p.getByRole('button', { name: t }); if (await c.count()) { await c.first().click().catch(()=>{}); break; } }
      if (!(await p.$('#jobad_application_firstName'))) { res.push([a.n, a.co, 'NO_FORM', p.url()]); await p.screenshot({path:`res_${a.n}.png`}); await p.close(); continue; }
      await p.fill('#jobad_application_firstName', 'Shynggys');
      await p.fill('#jobad_application_surname', 'Sagyngaliyev');
      await p.fill('#jobad_application_email', 'ssagyngaliyev.eweg@gmail.com');
      await p.fill('#jobad_application_phone', '+420777541941');
      await p.fill('#jobad_application_coverLetter', a.msg);
      await p.setInputFiles('#customCvs', a.file);
      const fn=require('path').basename(a.file); let up=false;
      for(let k=0;k<15&&!up;k++){ await p.waitForTimeout(1000); up=(await p.innerText('form')).includes(fn); }
      if(!up){ res.push([a.n,a.co,'NO_CV_ATTACHED']); await p.close(); continue; }
      await p.check('#jobad_application_acceptTerms', { force: true });
      await p.getByRole('button', { name: /Odeslat odpověď/ }).first().click();
      await p.waitForTimeout(6000);
      const body = (await p.innerText('body')).replace(/\s+/g,' ');
      const ok = /odesl[aá]n|Děkujeme|úspěšně|odpověď jsme předali|Hotovo/i.test(body) && !(await p.$('#jobad_application_firstName:visible'));
      const err = (await p.$$eval('.Form__error, .Alert--danger, [class*=error]', es => es.map(e=>e.innerText.trim()).filter(Boolean))).join(' / ').slice(0,200);
      res.push([a.n, a.co, ok ? 'SENT' : 'CHECK', p.url(), err, body.slice(0,200)]);
      if (ok || /odpoved-odeslana/.test(p.url())) { done[a.id]=p.url(); fs.writeFileSync(DF, JSON.stringify(done,null,1)); }
      await p.screenshot({ path: `res_${a.n}.png`, fullPage: false });
    } catch (e) { res.push([a.n, a.co, 'ERROR', String(e).slice(0,200)]); }
    await p.close();
  }
  console.log(JSON.stringify(res, null, 1));
  await b.close();
})();
