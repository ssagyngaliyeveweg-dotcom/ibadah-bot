const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto(process.argv[2],{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(4000);
console.log(p.url());
const r=await p.$$eval('input,textarea,button,select',es=>es.map(e=>[e.tagName,e.type,e.name,e.id,(e.innerText||e.placeholder||'').slice(0,40)]));
console.log(JSON.stringify(r));await b.close();})();
