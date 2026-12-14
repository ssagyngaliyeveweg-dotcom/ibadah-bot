const {chromium}=require('playwright');const fs=require('fs');
const apps=JSON.parse(fs.readFileSync('apps12p.json'));const DF='done12p.json';
const done=fs.existsSync(DF)?JSON.parse(fs.readFileSync(DF)):{};
(async()=>{const b=await chromium.launch();
for(const a of apps){ if(done[a.id]&&!String(done[a.id]).startsWith('ERR')) continue;
 const p=await b.newPage();
 try{
  await p.goto(a.url,{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(3000);
  for (const t of ['Přijmout vše','Souhlasím']) { const c=p.getByRole('button',{name:t}); if(await c.count()){await c.first().click().catch(()=>{});break;} }
  await p.fill('input[name=firstName]','Shynggys');
  await p.fill('input[name=surname]','Sagyngaliyev');
  await p.fill('input[name=email]','ssagyngaliyev.eweg@gmail.com');
  await p.fill('input[name=phone]','+420777541941');
  await p.setInputFiles('#custom-cv-input',a.file);
  await p.waitForTimeout(2500);
  const fname=a.file.split('/').pop();
  const body=await p.innerText('form');
  if(!body.includes(fname.slice(0,25))){ done[a.id]='ERR NO_CV_ATTACHED'; fs.writeFileSync(DF,JSON.stringify(done,null,1)); console.log(a.id,'NO_CV'); await p.close(); continue; }
  const ta=await p.$('textarea'); if(ta) await ta.fill(a.msg);
  await p.check('input[name=hasCompanyGdprConsentGranted]',{force:true}).catch(()=>{});
  await p.getByRole('button',{name:/Odeslat odpověď/}).first().click();
  await p.waitForTimeout(6000);
  const u=p.url(); const txt=(await p.innerText('body')).slice(0,400).replace(/\s+/g,' ');
  console.log(a.id,u,txt);
  if(!u.includes('odpovedni-formular')||/odeslán|Děkujeme|úspěšně/i.test(txt)) done[a.id]=u+' | '+txt.slice(0,120);
  else { await p.screenshot({path:'prace_'+a.id+'.png'}); done[a.id]='ERR '+txt.slice(0,200);}
 }catch(e){done[a.id]='ERR '+e.message.slice(0,150);console.log(a.id,e.message.slice(0,150));}
 fs.writeFileSync(DF,JSON.stringify(done,null,1)); await p.close();}
await b.close();})();
