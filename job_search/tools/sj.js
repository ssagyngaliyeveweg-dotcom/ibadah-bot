const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const out={};
for (const u of ['https://www.startupjobs.cz/nabidky/praha','https://www.startupjobs.cz/nabidky/praha?page=2','https://www.startupjobs.cz/nabidky/praha?page=3']){
 try{await p.goto(u,{waitUntil:'networkidle',timeout:60000});}catch(e){}
 await p.waitForTimeout(2500);
 const r=await p.$$eval('a[href*="/nabidka/"]',as=>as.map(a=>[a.href,a.innerText.replace(/\s+/g,' ').trim()]));
 for(const [h,t] of r) if(!out[h]||out[h].length<t.length) out[h]=t;
}
require('fs').writeFileSync(process.argv[2],JSON.stringify(out,null,1));console.log(Object.keys(out).length);await b.close();})();
