import html, json
SIGN = "\n\nS pozdravem\nShynggys Sagyngaliyev\n+420 777 541 941\nssagyngaliyev.eweg@gmail.com"
INTRO = "Dobrý den,\n\n"
A = [
("01","Y&T Luxury Property","Realitní makléř/ka luxusních nemovitostí","2001303247","3.12.",
 "reaguji na Vaši nabídku na pozici realitního makléře. Mám zkušenost z realitní kanceláře Noblesse Homes (prohlídky, jednání s majiteli a klienty, podklady ke smlouvám) a obchodní praxi jako Sales Manager v Aluf Drive. Mluvím česky, rusky, kazašsky a anglicky, což u Vaší mezinárodní klientely považuji za výhodu. Rád bych u Vás v realitách rostl. V příloze posílám životopis a budu rád za možnost osobního setkání."),
("02","stálýNÁJEM.CZ","Obchodní konzultant – nájemní bydlení","2001555134","3.12.",
 "zaujala mě Vaše pozice obchodního konzultanta. V Noblesse Homes jsem jednal s majiteli i zájemci o pronájem a připravoval podklady ke smlouvám, v Aluf Drive jsem vedl B2C i B2B prodej v CRM. Baví mě jednat s lidmi, připravit nabídku a dotáhnout ji do podpisu. Model garantovaného nájmu mi dává smysl. Do Prahy jsem se přestěhoval v roce 2019, mám řidičský průkaz sk. B a mohu nastoupit ihned."),
("03","stálýNÁJEM.CZ","Koordinátor/-ka podnájmů","2001529125","2.12.",
 "posílám životopis na pozici koordinátora podnájmů. V realitní kanceláři Noblesse Homes jsem organizoval a vedl prohlídky, komunikoval s majiteli i zájemci a připravoval podklady ke smlouvám a předání bytů. Mám zkušenost s organizací a logistikou a umím připravit prezentaci bytu včetně fotek a krátkého videa. Domluvím se česky, rusky i anglicky. Mohu nastoupit ihned."),
("04","Salutem Group","Real Estate Sales Consultant","2001184747","končí ~10.12.",
 "reaguji na pozici Real Estate Sales Consultant. Mám praxi realitního konzultanta v Noblesse Homes a obchodní zkušenost jako Sales Manager v Aluf Drive (B2C i B2B). Vystudoval jsem Business Administration na ČZU se zaměřením na finanční řízení, takže výnos a návratnost investice umím klientovi srozumitelně vysvětlit. Obchod pro mě stojí na důvěře. Těším se na případné setkání."),
("05","Cushman & Wakefield","Junior Consultant – Industrial Leasing","2001555184","3.12.",
 "rád bych se přihlásil na pozici Junior Consultant v týmu Industrial. Jsem absolvent Business Administration na ČZU (prospěch 3,8/4,0), mám praxi realitního konzultanta v Noblesse Homes a B2B obchodní zkušenost z Aluf Drive. Telefonování ani navazování nových kontaktů se nebojím a chci začít kariéru v komerčních realitách v mezinárodní firmě. Mám řidičský průkaz sk. B a mohu nastoupit ihned."),
("06","EDUA Group (Top Vision)","Account Manager – B2B vzdělávání","2001356633","3.12.",
 "reaguji na pozici Account Managera v Top Vision. Vzdělávání je mi blízké – založil jsem projekt Zapad Education, kde jsem studentům navrhoval vzdělávací cestu na míru a spolupracoval s partnerskými institucemi. Obchodní praxi mám z Aluf Drive (B2B nabídky, smlouvy, CRM) a z realit. Umím zjistit, co klient potřebuje, a převést to do konkrétní nabídky. V příloze posílám životopis."),
("07","FLET (Fletstock)","Koordinátor/ka klientského servisu a správy nemovitostí","2001555346","3.12.",
 "posílám životopis na pozici koordinátora klientského servisu. V Noblesse Homes jsem byl v každodenním kontaktu s majiteli a nájemníky, na stáži v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 % a v Zapad Education jsem vedl evidenci klientů a plateb. Jsem pečlivý, vedu si záznamy a věci dotahuji. Cizince obsloužím anglicky i rusky."),
("08","CRESTYL","Sales Administrator","2001513873","končí ~10.12.",
 "reaguji na pozici Sales Administrator. V Noblesse Homes jsem připravoval podklady ke smlouvám a předávacím protokolům, v Aluf Drive jsem připravoval nabídky a smlouvy, denně pracoval v CRM a dělal reporty prodejů. Mám rád pořádek v dokumentech a hlídám termíny. Rád bych podpořil Váš obchodní tým. Mohu nastoupit ihned."),
("09","Wolt","Sales Manager / Business Development Manager","2001351946","4.12.",
 "rád bych se připojil k Vašemu obchodnímu týmu. Jako Sales Manager v Aluf Drive jsem vedl B2C i B2B prodej a smlouvy v CRM a ve vlastním projektu Zapad Education jsem si od nuly vybudoval síť klientů a partnerů. Rád chodím za lidmi osobně a umím vysvětlit výhody spolupráce i tomu, kdo s online prodejem nemá zkušenost. V Praze žiju od roku 2019 a znám ji dobře."),
("10","GTS ALIVE (ISIC)","Account Manager pro školy","2001529519","2.12.",
 "reaguji na pozici Account Managera pro školy. Mám zkušenost s B2B obchodem (Aluf Drive) a se vzdělávacím prostředím – založil jsem projekt Zapad Education a spolupracoval se vzdělávacími institucemi v Praze. Rozumím, že u škol rozhoduje trpělivost a dlouhodobý vztah. S daty a digitálními nástroji pracuji rád, při studiu na ČZU jsem se zaměřoval na marketingovou analytiku."),
("11","MultiSport Benefit","Account Manager","2001562215","30.11.",
 "posílám životopis na pozici Account Managera. Mám praxi v B2B i B2C prodeji (Aluf Drive – nabídky, smlouvy, CRM) a v péči o klienty – na stáži v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 %. Rád budu pečovat o stávající klienty a chodit na networkingové akce. Aktivní životní styl je mi blízký a mám řidičský průkaz sk. B."),
("12","Medlog Czech Republic","Sales Coordinator","2001510659","končí ~10.12.",
 "reaguji na pozici Sales Coordinator. Jsem absolvent Business Administration (ČZU), v Aluf Drive jsem připravoval nabídky a smlouvy v CRM a v Nomad Travel Community jsem zajišťoval logistiku zájezdů pro 1 000+ účastníků. Umím držet přehled o termínech a komunikovat se zákazníky i partnery. Logistika mě baví a mohu nastoupit ihned."),
("13","HiPP Czech","Sales & Trade Marketing Specialist","2001551573","1.12.",
 "zaujala mě pozice Sales & Trade Marketing Specialist. Jsem čerstvý absolvent Business Administration na ČZU se zaměřením na marketingovou analytiku. Mám praxi v prodeji (Aluf Drive), v reportingu v Excelu (stáž HVLD) i v marketingu – vedl jsem Instagram vlastního projektu a tvořím video obsah. Baví mě lidé i čísla a rád se učím. V příloze posílám životopis."),
("14","TUI Czech Republic","Specialista/ka zákaznického servisu","2001567291","2.12.",
 "reaguji na pozici v zákaznickém servisu. Na stáži v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 % a v Nomad Travel Community jsem organizoval zájezdy po ČR a Evropě pro 1 000+ účastníků. Komunikuji česky, anglicky a rusky po telefonu, e-mailem i v chatu a zůstávám klidný i v náročných situacích. Cestovní ruch je obor, ve kterém bych rád pracoval."),
("15","New Flag","Marketing Specialist – Influencer & Brand Marketing (junior)","2001541778","3.12.",
 "posílám životopis na pozici v influencer marketingu. Mám zkušenost jako model, natáčím a stříhám Reels a vedl jsem Instagram svého projektu Zapad Education, takže znám spolupráci s tvůrci obsahu z obou stran. Mám také zkušenost s organizací akcí a logistikou. Vystudoval jsem Business Administration na ČZU se zaměřením na marketingovou analytiku."),
("16","CoolPeople Technology","Junior Marketing Specialist","2001549630","2.12.",
 "reaguji na pozici Junior Marketing Specialist. Vedl jsem Instagram projektů Zapad Education a Nomad Travel Community (komunita 1 000+ členů), sám vymýšlím témata, natáčím a stříhám Reels v CapCut a píšu texty. Spoluorganizoval jsem akce pro tisíce lidí, takže vím, jak akci komunikovat. Rád ukážu ukázky své práce na pohovoru."),
("17","Daktela","Consultant (Customer care, Onboarding)","2001464840","2.12.",
 "rád bych se přihlásil na pozici konzultanta pro onboarding zákazníků. Mám zkušenost se zákaznickou komunikací (200+ klientů měsíčně, spokojenost 95 % na stáži v Mirnock), v Aluf Drive jsem denně pracoval v CRM a v Zapad Education jsem provázel klienty celým procesem. Chci se posunout do IT a nové systémy se učím rychle."),
("18","CentralWork","Obchodní zástupce / Business Development Specialist","2001412413","5.12.",
 "reaguji na pozici obchodního zástupce. Mám praxi v B2B i B2C prodeji (Aluf Drive – nabídky, smlouvy, CRM) a vlastní podnikatelskou zkušenost ze Zapad Education, kde jsem si od nuly získal klienty i partnery. Nebojím se oslovovat nové firmy osobně, telefonicky ani přes LinkedIn. Mám také širokou síť kontaktů v kazašské, kyrgyzské a ukrajinské komunitě v Praze."),
("19","Apptc.me","Junior Sales Representative v IT","2001541301","2.12.",
 "posílám životopis na pozici Junior Sales Representative. Jsem absolvent Business Administration (ČZU), v Aluf Drive jsem vedl obchodní případy v CRM a připravoval nabídky a na stáži v Mirnock jsem komunikoval s 200+ klienty měsíčně. Telefonování mi nevadí, umím domluvit schůzku a mít v agendě pořádek. IT mě zajímá a mohu nastoupit ihned."),
("20","Jobsyno Global","Operační asistent / Junior Operations specialista","2001568812","3.12.",
 "reaguji na pozici operačního asistenta. Jsem absolvent Business Administration na ČZU (finanční řízení, prospěch 3,8/4,0). V Noblesse Homes jsem připravoval podklady ke smlouvám a komunikoval s majiteli nemovitostí, na stáži v HVLD jsem dělal finanční reporty v Excelu. Administrativa mě neděsí – mám rád, když je vše správně a včas. V příloze posílám životopis."),
]
import glob,os
files = {os.path.basename(f)[16:18]: os.path.basename(f) for f in glob.glob("/tmp/claude-0/s/703186887634/scratchpad/out/pdf/*.pdf")}
cards=[]
for n,co,pos,id,date,body in A:
    msg = INTRO + body + SIGN
    cards.append(f'''<section class="card"><div class="top"><span class="n">{n}</span><div><h2>{html.escape(co)}</h2><p class="pos">{html.escape(pos)}</p></div><label class="done"><input type="checkbox" data-k="{n}"> отправлено</label></div>
<p class="meta">Опубликовано: {date} · Файл: <code>{files[n]}</code></p>
<a class="btn" href="https://www.jobs.cz/rpd/{id}/" target="_blank" rel="noopener">Открыть вакансию → «Odpovědět»</a>
<pre id="m{n}">{html.escape(msg)}</pre><button onclick="cp('{n}',this)">Копировать письмо</button></section>''')
page = f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Отклики — 20 вакансий</title>
<style>body{{font-family:system-ui,sans-serif;max-width:760px;margin:0 auto;padding:16px;background:#f5f7fa;color:#1d2733}}h1{{font-size:22px}}.card{{background:#fff;border-radius:10px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px #0001}}.top{{display:flex;gap:12px;align-items:flex-start}}.top>div{{flex:1}}.n{{background:#1F4E79;color:#fff;border-radius:6px;padding:2px 8px;font-weight:600}}h2{{margin:0;font-size:17px}}.pos{{margin:2px 0;color:#555}}.meta{{font-size:13px;color:#666}}code{{font-size:12px}}.btn{{display:inline-block;background:#1F4E79;color:#fff;padding:7px 12px;border-radius:6px;text-decoration:none;margin:4px 0}}pre{{white-space:pre-wrap;background:#f0f3f7;padding:10px;border-radius:6px;font:14px/1.45 system-ui,sans-serif}}button{{padding:6px 12px;border-radius:6px;border:1px solid #1F4E79;background:#fff;color:#1F4E79;cursor:pointer}}.done{{font-size:13px;white-space:nowrap}}ol{{padding-left:20px}}</style></head><body>
<h1>Отклики на 20 вакансий</h1>
<ol><li>Открой вакансию и нажми <b>«Odpovědět»</b>.</li><li>Заполни имя, телефон, email (ssagyngaliyev.eweg@gmail.com).</li><li>Прикрепи PDF с указанным номером.</li><li>Вставь письмо в поле «Zpráva / Průvodní dopis» и отправь. Отметь галочку.</li></ol>
<p><b>Сначала 04, 08, 12</b> — у них приём закрывается примерно 10.12.</p>
{''.join(cards)}
<script>function cp(n,b){{navigator.clipboard.writeText(document.getElementById('m'+n).innerText).then(()=>{{b.textContent='Скопировано ✓';setTimeout(()=>b.textContent='Копировать письмо',1500)}})}}
document.querySelectorAll('input[data-k]').forEach(c=>{{c.checked=localStorage.getItem('ap'+c.dataset.k)==='1';c.onchange=()=>localStorage.setItem('ap'+c.dataset.k,c.checked?'1':'0')}});</script></body></html>'''
open("/tmp/claude-0/s/703186887634/scratchpad/out/Otkliki_20_vakansiy.html","w").write(page)
print(len(files))
