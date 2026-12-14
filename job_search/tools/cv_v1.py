# Generates tailored Czech CVs (docx) for Shynggys Sagyngaliyev.
import os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/tmp/claude-0/s/703186887634/scratchpad/out/docx"
os.makedirs(OUT, exist_ok=True)
ACC = RGBColor(0x1F, 0x4E, 0x79)
GREY = RGBColor(0x55, 0x55, 0x55)

# ---------------- facts (only real data) ----------------
# Each job: header + bullets keyed by category; "*" = used for all categories
JOBS = [
 dict(id="zapad", title="Zakladatel, vzdělávací konzultant a koordinátor programů", org="Zapad Education", place="Praha", date="10/2025 – dosud",
  b={
   "*": ["Konzultuji studentům z Kazachstánu a Střední Asie studium v ČR: výběr školy a programu, podklady k přihlášce, příprava na příjezd.",
         "Spolupracuji s partnerskými vzdělávacími institucemi v Praze – komunikace, dohoda podmínek spolupráce, koordinace termínů a provizí."],
   "R": ["Pomáhám studentům i s bydlením po příjezdu – výběr bytu, prohlídky, komunikace s majiteli."],
   "RA": ["Vedu evidenci klientů, poptávek a plateb, hlídám termíny a úplnost dokumentů každého studenta."],
   "S": ["Provádím klienta celým procesem od prvního dotazu přes nabídku a smlouvu až po nástup do kurzu.",
         "Sám si hledám nové klienty i partnery – osobně, telefonicky, přes Instagram a doporučení."],
   "E": ["Provádím klienta celým procesem od prvního dotazu přes nabídku a smlouvu až po nástup do kurzu.",
         "Sám si hledám nové klienty i partnery – osobně, telefonicky, přes Instagram a doporučení."],
   "M": ["Vedu Instagram @zapad_education: plánuji obsah, natáčím a stříhám Reels (CapCut), píšu texty a odpovídám na zprávy.",
         "Vyhodnocuji, které příspěvky přinášejí poptávky, a podle toho upravuji obsah."],
   "C": ["Odpovídám na dotazy klientů a rodičů telefonicky, e-mailem i přes sociální sítě, řeším jejich požadavky až do konce.",
         "Vedu evidenci klientů, poptávek a plateb."],
  }),
 dict(id="aluf", title="Sales Manager – prodej elektrokoloběžek a elektrokol", org="Aluf Drive", place="Praha", date="06/2025 – 10/2025",
  b={
   "*": ["B2C prodej: zjištění potřeb zákazníka, doporučení vhodného modelu, předvedení a uzavření prodeje.",
         "B2B obchod s firemními zákazníky – příprava cenových nabídek, vyjednávání podmínek a smluv.",
         "Vedení zákazníků a obchodních případů v CRM, pravidelné reporty prodejů pro vedení."],
  }),
 dict(id="realtor", title="Realitní zprostředkovatel – pronájmy (na provizi, vedle studia a práce)", org="Samostatná činnost", place="Praha", date="2022 – dosud",
  b={
   "*": ["Pomáhám studentům z Kazachstánu, Kyrgyzstánu a Ukrajiny najít bydlení v Praze: výběr bytů, prohlídky, komunikace s majiteli a realitními kancelářemi.",
         "Vysvětluji klientům nájemní smlouvu a podmínky (rusky, česky, anglicky), pomáhám s předáním bytu.",
         "Většina klientů přichází na doporučení – v kazašské a středoasijské komunitě v Praze jsem známý jako „makléř pro studenty“."],
  }),
 dict(id="noblesse", title="Realitní konzultant", org="Noblesse Homes", place="Praha", date="04/2024 – 12/2024",
  b={
   "*": ["Práce s klienty při pronájmu a prodeji rezidenčních nemovitostí: zjištění požadavků, výběr nabídek, organizace a vedení prohlídek.",
         "Vyjednávání podmínek mezi majiteli a zájemci, příprava podkladů ke smlouvám a předávacím protokolům."],
   "R": ["Komunikace s mezinárodní klientelou česky, anglicky a rusky."],
   "RA": ["Komunikace s mezinárodní klientelou česky, anglicky a rusky."],
  }),
 dict(id="hvld", title="Finance Specialist – stáž", org="HVLD", place="Praha", date="12/2023 – 03/2024",
  b={"*": ["Příprava finančních přehledů a reportů v MS Excel, kontrola a třídění dat pro tým."]}),
 dict(id="mirnock", title="Junior konzultant – stáž", org="Mirnock s.r.o.", place="Praha", date="07/2022 – 10/2022",
  b={"*": ["Obsluha 200+ klientů měsíčně – konzultace, dotazy a řešení požadavků; spokojenost klientů 95 %.",
           "Podílel jsem se na růstu tržeb o 15 % za čtvrtletí."]}),
]

PROJECTS = {
 "nomad": ("Spoluzakladatel – Nomad Travel Community", "11/2022 – 06/2024",
   ["Organizace skupinových výletů a autobusových zájezdů po ČR a Evropě – celkem 1 000+ účastníků (cca 500+ ročně).",
    "Logistika (doprava, ubytování, harmonogram), komunikace s dopravci a ubytováním, vedení Instagramu a prodej míst.",
    "Komunita s 1 000+ členy, meziroční růst 40+ %."]),
 "nauryz": ("Organizátor akcí – kazašská diaspora v Praze", "2019 – dosud",
   ["Spoluorganizace každoročního festivalu Nauryz v parku na Pankráci pro 10–15 tisíc návštěvníků – organizace a koncertní program."]),
 "embassy": ("Dobrovolník – Velvyslanectví Republiky Kazachstán v ČR", "2019 – dosud",
   ["Pomoc na akcích velvyslanectví, prezentace kazašské kultury, vystoupení na dombru."]),
 "content": ("Model a tvůrce obsahu", "Praha",
   ["Focení pro značky, vlastní natáčení a střih krátkých videí (Reels) v CapCut."]),
 "wat": ("Work and Travel USA", "2023 (4 měsíce)",
   ["Práce a život v USA, každodenní angličtina v praxi."]),
}

EDU = [("Bakalář, Business Administration", "Česká zemědělská univerzita v Praze (ČZU)", "2020 – 02/2025",
        "Prospěch 3,8/4,0 · zaměření: finanční řízení, marketingová analytika, podniková strategie"),
       ("Přípravný jazykový kurz češtiny", "Oca Association, Praha", "2019 – 2020", "")]

LANGS = "kazaština – rodilý mluvčí · ruština – plynně (C2) · čeština – pokročilá (B2) · angličtina – pokročilá (B2)"

# ---------------- vacancy-specific ----------------
V = []
def vac(**k): V.append(k)

vac(file="01_YT_Luxury_Makler", company="Y&T Luxury Property", cat="R",
 title="Realitní makléř – rezidenční nemovitosti",
 profile="Realitní zprostředkovatel s více než čtyřmi lety praxe v pronájmech v Praze a zkušeností z realitní kanceláře Noblesse Homes. Mluvím česky, rusky, kazašsky a anglicky, takže se domluvím s klienty z různých zemí. Mám bakalářský titul z Business Administration (ČZU). Chci dál růst v rezidenčních realitách a postupně přejít k prodeji prémiových nemovitostí.",
 skills=["Prohlídky a jednání s klienty", "Vyjednávání podmínek a smluv", "Mezinárodní klientela (RU / CZ / EN)", "Práce s CRM", "Síť kontaktů v komunitě", "Instagram a video obsah (Reels)", "Znalost pražského trhu s nájmy", "Řidičský průkaz sk. B"],
 projects=["nomad","nauryz","content","embassy"])

vac(file="02_staly_najem_Obchodni_konzultant", company="stálýNÁJEM.CZ", cat="R",
 title="Obchodní konzultant – nájemní bydlení",
 profile="Obchodník se zkušenostmi z realit a prodeje. Více než čtyři roky pomáhám lidem s pronájmem bytů v Praze, pracoval jsem v realitní kanceláři Noblesse Homes a jako Sales Manager v Aluf Drive (B2C i B2B prodej, CRM). Umím jednat s majiteli i nájemníky, připravit nabídku a dotáhnout smlouvu. Model garantovaného nájmu mi dává smysl – majitelé, se kterými mluvím, nejčastěji řeší právě starosti a jistotu příjmu.",
 skills=["Jednání s majiteli nemovitostí", "Příprava a prezentace nabídek", "Vyjednávání a uzavírání smluv", "Práce s příchozími leady", "Onboarding nových nemovitostí", "Práce v CRM", "Komunikace CZ / RU / EN", "Řidičský průkaz sk. B"],
 projects=["nomad","nauryz","embassy"])

vac(file="03_staly_najem_Koordinator_podnajmu", company="stálýNÁJEM.CZ", cat="R",
 title="Koordinátor podnájmů – prezentace a obsazování bytů",
 profile="Více než čtyři roky obsazuji byty v Praze – hlavně pro studenty ze Střední Asie a Ukrajiny. Organizuji prohlídky, vybírám vhodné nájemníky, komunikuji s majiteli a zajišťuji předání bytu. Zkušenost mám i z realitní kanceláře Noblesse Homes. Umím připravit atraktivní prezentaci bytu včetně fotek a krátkého videa a jsem zvyklý mít víc případů rozjetých najednou.",
 skills=["Organizace a vedení prohlídek", "Výběr a prověření zájemců", "Komunikace s pronajímateli", "Rezervační smlouvy a předávání bytů", "Prezentace bytů (foto, video)", "Administrativa a evidence", "Komunikace CZ / RU / EN", "Řidičský průkaz sk. B"],
 projects=["nomad","content","nauryz"])

vac(file="04_Salutem_Real_Estate_Sales_Consultant", company="Salutem Group", cat="R",
 title="Real Estate Sales Consultant",
 profile="Obchodník s praxí v realitách (Noblesse Homes, vlastní zprostředkování pronájmů od roku 2022) a v přímém prodeji (Sales Manager v Aluf Drive – B2C i B2B). Vystudoval jsem Business Administration na ČZU se zaměřením na finanční řízení, takže mi pojmy jako výnos a návratnost investice nejsou cizí a umím je klientovi srozumitelně vysvětlit. Obchod stavím na důvěře a doporučeních – většina mých klientů přišla na doporučení.",
 skills=["Celý obchodní proces od leadu po podpis", "Osobní i online jednání", "Výnos a návratnost investice", "Práce s kvalifikovanými leady a CRM", "Networking a reprezentace firmy", "Investoři z RU / KZ komunity", "Samostatnost a vlastní organizace práce", "Řidičský průkaz sk. B"],
 projects=["nomad","nauryz","embassy"])

vac(file="05_Cushman_Wakefield_Junior_Consultant_Industrial", company="Cushman & Wakefield", cat="R",
 title="Junior Consultant – Industrial Leasing",
 profile="Absolvent Business Administration na ČZU (prospěch 3,8/4,0) s praxí v realitách – v kanceláři Noblesse Homes a v samostatném zprostředkování pronájmů od roku 2022. Ze sales pozice v Aluf Drive mám zkušenost s B2B nabídkami, vyjednáváním a CRM. Nebojím se telefonovat ani navazovat nové kontakty a chci začít kariéru v komerčních realitách v mezinárodní firmě, kde se mohu učit od nejlepších.",
 skills=["Akvizice a péče o klienty", "Vyjednávání nájemních podmínek", "B2B obchodní jednání", "Monitoring trhu a práce s daty (Excel)", "Podklady pro marketing projektů", "Angličtina v obchodní komunikaci", "Týmová spolupráce", "Řidičský průkaz sk. B (aktivní řidič)"],
 projects=["nomad","nauryz","wat"])

vac(file="06_EDUA_Group_Account_Manager_vzdelavani", company="EDUA Group (Top Vision)", cat="E",
 title="Account Manager – B2B vzdělávání",
 profile="Ve vzdělávání podnikám – založil jsem Zapad Education, kde studentům navrhuji vzdělávací cestu na míru a spolupracuji s partnerskými institucemi. Přes rok mám praxi v prodeji služeb a produktů, včetně B2B nabídek a smluv v Aluf Drive a jednání s klienty v realitách. Umím zjistit, co klient skutečně potřebuje, a převést to do konkrétní nabídky. Vystupuji reprezentativně a v náročných jednáních si udržím chladnou hlavu.",
 skills=["Prodej služeb B2B i B2C", "Analýza potřeb klienta", "Nabídky a řešení na míru", "Prezentace a osobní jednání", "Spolupráce s partnery ve vzdělávání", "Práce v CRM, reporty", "Práce pod tlakem", "Angličtina v komunikaci"],
 projects=["nomad","nauryz","embassy"])

vac(file="07_Fletstock_Koordinator_klientskeho_servisu", company="FLET (Fletstock)", cat="RA",
 title="Koordinátor klientského servisu a správy nemovitostí",
 profile="Mám praxi s pronájmy bytů v Praze – více než čtyři roky jsem v kontaktu s majiteli, nájemníky i realitními kancelářemi a řeším jejich každodenní požadavky. Pracoval jsem v realitní kanceláři Noblesse Homes a během stáže v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 %. Pečlivě si vedu evidenci a mám přehled, co je u kterého případu potřeba dotáhnout. Klienty ze zahraničí obsloužím anglicky i rusky.",
 skills=["Komunikace s majiteli a nájemníky", "Vyhodnocení a koordinace požadavků", "Pečlivá evidence a administrativa", "Práce se sdíleným e-mailem a telefonem", "Koordinace dodavatelů a termínů", "MS Office, CRM", "Komunikace CZ / EN / RU", "Klid a orientace na řešení"],
 projects=["nomad","nauryz","embassy"])

vac(file="08_CRESTYL_Sales_Administrator", company="CRESTYL", cat="RA",
 title="Sales Administrator – rezidenční projekty",
 profile="Mám zkušenosti s obchodem i administrativou kolem nemovitostí – z realitní kanceláře Noblesse Homes a z pronájmů, které zprostředkovávám od roku 2022. V Aluf Drive jsem připravoval nabídky a smlouvy, každý den pracoval v CRM a dělal reporty prodejů. Mám rád pořádek v dokumentech, hlídám termíny a úplnost údajů. Klienty umím příjemně obsloužit i zastoupit kolegu na předem domluvené schůzce.",
 skills=["Příprava smluv a dokumentů", "Každodenní práce v CRM", "Přehledy a reporty (Excel)", "Organizace schůzek a kalendářů", "Komunikace s klienty", "Podpora obchodního týmu", "Pečlivost a dotahování úkolů", "Komunikace CZ / EN / RU"],
 projects=["nomad","nauryz","embassy"])

vac(file="09_Wolt_Sales_Manager_BDM", company="Wolt", cat="S",
 title="Sales Manager / Business Development",
 profile="Obchodník, který si umí najít klienty sám. Jako Sales Manager v Aluf Drive jsem vedl B2C i B2B prodej, nabídky a smlouvy v CRM. Ve vlastním projektu Zapad Education jsem si od nuly vybudoval síť partnerů a klientů. Rád chodím za lidmi osobně, vysvětlím výhody spolupráce i člověku, který s online prodejem nemá zkušenost, a vyjednám podmínky, které dávají smysl oběma stranám. Prahu dobře znám – žiju tu od roku 2019.",
 skills=["Akvizice nových partnerů („lovec“)", "Oslovování v terénu, telefonicky, online", "Vyjednávání obchodních podmínek", "Budování portfolia od nuly", "Konzultativní prodej", "CRM a reporting", "Znalost Prahy", "Komunikace CZ / EN / RU"],
 projects=["nomad","nauryz","embassy"])

vac(file="10_ISIC_GTS_Account_Manager_skoly", company="GTS ALIVE (ISIC)", cat="E",
 title="Account Manager – školy",
 profile="Obchodník se vztahem ke vzdělávání: založil jsem Zapad Education a spolupracuji se vzdělávacími institucemi v Praze. Mám zkušenost s B2B obchodem (Aluf Drive – nabídky, smlouvy, CRM) i s péčí o klienty, kteří se vracejí a doporučují mě dál. Rozumím, že ve školství rozhoduje trpělivost a správný člověk ve správný čas. Data a digitální nástroje beru jako běžnou součást práce – při studiu na ČZU jsem se zaměřoval na marketingovou analytiku.",
 skills=["Konzultativní B2B obchod", "Péče o stávající portfolio", "Akvizice nových zákazníků", "Dlouhodobé vztahy se zákazníky", "Práce s daty, CRM a AI nástroji", "Znalost prostředí škol a studentů", "Samostatnost a priority", "Řidičský průkaz sk. B"],
 projects=["nomad","nauryz","embassy"])

vac(file="11_MultiSport_Account_Manager", company="MultiSport Benefit", cat="S",
 title="Account Manager – péče o B2B klienty",
 profile="Obchodník s praxí v B2B i B2C prodeji (Aluf Drive – nabídky, smlouvy, reporting v CRM) a v dlouhodobé péči o klienty – většina mých klientů v realitách i v Zapad Education přichází na doporučení. Umím naslouchat, udržovat vztahy a hledat, čím klientovi přinést další hodnotu. Rád chodím na networkingové akce a eventy, sám jsem spoluorganizoval akce pro tisíce lidí. Aktivní životní styl je mi blízký.",
 skills=["Péče o klientské portfolio", "Dlouhodobé vztahy s klienty", "Vyjednávání a prezentace", "Networking a eventy", "Reporting v CRM", "Samostatné plánování terén / kancelář", "Orientace na výsledek", "Řidičský průkaz sk. B (aktivní)"],
 projects=["nauryz","nomad","embassy"])

vac(file="12_Medlog_Sales_Coordinator", company="Medlog Czech Republic", cat="S",
 title="Sales Coordinator",
 profile="Absolvent Business Administration (ČZU) s praxí v obchodě a koordinaci. V Aluf Drive jsem připravoval nabídky a smlouvy a vedl obchodní případy v CRM. V Nomad Travel Community jsem zajišťoval logistiku zájezdů pro 1 000+ účastníků – dopravu, ubytování a harmonogram. Umím držet přehled o termínech, komunikovat se zákazníky i partnery a dotáhnout věci do konce. Logistika mě baví a chci se v ní dál rozvíjet.",
 skills=["Koordinace objednávek a termínů", "Komunikace se zákazníky", "Podpora obchodního týmu", "Logistika (doprava, plánování)", "Administrativa a CRM", "MS Excel, reporty", "Angličtina v komunikaci", "Spolehlivost a pečlivost"],
 projects=["nomad","nauryz","wat"])

vac(file="13_HiPP_Sales_Trade_Marketing_Specialist", company="HiPP Czech", cat="M",
 title="Sales & Trade Marketing Specialist",
 profile="Čerstvý absolvent Business Administration na ČZU (prospěch 3,8/4,0) se zaměřením na marketingovou analytiku a finanční řízení. Mám praxi v prodeji (Aluf Drive – B2C i B2B, CRM, reporty), v práci s daty a reporty v Excelu (stáž HVLD) i v marketingu – vedu Instagram vlastního projektu a tvořím video obsah. Baví mě komunikace s lidmi stejně jako analýza čísel. Rád převezmu odpovědnost a učím se rychle.",
 skills=["Podpora obchodního týmu", "Trade marketingové aktivity", "Práce s daty, analýzy, reporting", "MS Excel a PowerPoint", "Správa CRM a rozpočtu", "Jednání s dodavateli", "Organizace akcí", "Proaktivní přístup"],
 projects=["nomad","nauryz","content"])

vac(file="14_TUI_Specialista_zakaznickeho_servisu", company="TUI Czech Republic", cat="C",
 title="Specialista zákaznického servisu – cestovní ruch",
 profile="Zákaznický servis a cestování jsou moje dvě silné stránky. Během stáže v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 %. V Nomad Travel Community jsem organizoval zájezdy po ČR a Evropě pro 1 000+ účastníků a řešil jejich dotazy před cestou i během ní. Komunikuji česky, anglicky a rusky po telefonu, e-mailem i v chatu. Zůstávám klidný i u nepříjemných situací a hledám řešení.",
 skills=["Péče o klienty po telefonu, e-mailu, chatu", "Řešení dotazů a požadavků", "Zkušenost z cestovního ruchu", "Spokojenost klientů 95 %", "Komunikace CZ / EN / RU", "Základní technická podpora", "Týmová spolupráce", "Klid v náročných situacích"],
 projects=["nomad","wat","nauryz"])

vac(file="15_New_Flag_Influencer_Brand_Marketing", company="New Flag", cat="M",
 title="Marketing Specialist – Influencer & Brand Marketing (junior)",
 profile="Pohybuji se ve světě obsahu a sociálních sítí – pracuji jako model, natáčím a stříhám vlastní Reels a vedu Instagram svého projektu Zapad Education. Znám tvůrce obsahu z obou stran, vím, jak s nimi komunikovat a co od spolupráce čekají. Mám zkušenost s organizací akcí pro tisíce lidí i s logistikou. Vystudoval jsem Business Administration na ČZU se zaměřením na marketingovou analytiku, takže výsledky kampaní umím i vyhodnotit.",
 skills=["Komunikace s influencery a tvůrci", "Plánování a koordinace kampaní", "Produktový seeding a logistika", "Monitoring sociálních sítí a trendů", "Video obsah (Reels, CapCut)", "Reporty a vyhodnocení spoluprací", "Organizace akcí", "Angličtina v komunikaci"],
 projects=["content","nomad","nauryz"])

vac(file="16_CoolPeople_Junior_Marketing_Specialist", company="CoolPeople Technology", cat="M",
 title="Junior Marketing Specialist – sociální sítě a obsah",
 profile="Mám praktickou zkušenost s tvorbou obsahu: vedu Instagram svého projektu Zapad Education a dříve Nomad Travel Community (komunita 1 000+ členů, meziroční růst 40+ %). Sám vymýšlím témata, natáčím a stříhám Reels v CapCut, píšu texty a sleduji, co funguje. Spoluorganizoval jsem akce pro tisíce lidí, takže vím, jak akci komunikovat před i během ní. Hlídám termíny a umím si od lidí včas říct o podklady.",
 skills=["Správa sociálních sítí", "Vlastní nápady na témata a formáty", "Natáčení a střih videa (CapCut)", "Copywriting příspěvků", "Komunikace firemních akcí", "Koordinace s kolegy a dodavateli", "Sledování výsledků", "Organizace času a termínů"],
 projects=["content","nomad","nauryz"])

vac(file="17_Daktela_Consultant_Onboarding", company="Daktela", cat="C",
 title="Consultant – Customer Care & Onboarding",
 profile="Mám zkušenosti s komunikací se zákazníky a chci se posunout do IT. Během stáže v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 %, v Aluf Drive jsem každý den pracoval v CRM a vedl zákazníky od prvního kontaktu po nákup. Ve vlastním projektu provázím klienty celým procesem krok za krokem. Rychle se učím nové systémy, jsem organizovaný a dotahuji věci včas.",
 skills=["Zákaznická komunikace", "Zjištění potřeb a návrh řešení", "Vedení klienta procesem (onboarding)", "Práce v CRM", "Rychlé učení nových systémů", "Organizace a dodržení termínů", "Angličtina v komunikaci", "Zájem o SaaS a IT"],
 projects=["nomad","nauryz","wat"])

vac(file="18_CentralWork_Business_Development", company="CentralWork", cat="S",
 title="Obchodní zástupce / Business Development Specialist",
 profile="Obchodník s praxí v B2B i B2C prodeji (Aluf Drive – nabídky, smlouvy, CRM) a s vlastní podnikatelskou zkušeností – v Zapad Education jsem si od nuly získal klienty i partnery. Nebojím se oslovovat nové firmy osobně, telefonicky ani přes LinkedIn a dotáhnout obchod od prvního kontaktu po smlouvu. Mám velkou síť kontaktů v kazašské, kyrgyzské a ukrajinské komunitě v Praze, což se v personálních službách může hodit.",
 skills=["Aktivní akvizice B2B klientů", "Celý obchodní cyklus", "Jednání s rozhodovateli", "LinkedIn a další kanály", "Vyjednávání a smlouvy", "CRM a reporting", "Síť kontaktů v komunitách", "Komunikace CZ / EN / RU"],
 projects=["nomad","nauryz","embassy"])

vac(file="19_Apptc_Junior_Sales_Representative_IT", company="Apptc.me", cat="S",
 title="Junior Sales Representative – IT",
 profile="Absolvent Business Administration (ČZU) s praxí v obchodě a kanceláři. V Aluf Drive jsem vedl zákazníky a obchodní případy v CRM, připravoval nabídky a reporty. Během stáže v Mirnock jsem komunikoval s 200+ klienty měsíčně. Telefonování ani e-maily mi nevadí, umím domluvit schůzku a mít v agendě pořádek. IT mě zajímá a chci v něm v obchodě růst.",
 skills=["Telefonická a e-mailová komunikace", "Domlouvání a plánování schůzek", "Práce v CRM", "Podpora obchodního procesu", "Administrativa a pořádek v agendě", "MS Office", "Zájem o IT a kybernetickou bezpečnost", "Nástup ihned"],
 projects=["nomad","nauryz","wat"])

vac(file="20_Jobsyno_Junior_Operations_Specialist", company="Jobsyno Global (klient – financování zajištěné nemovitostmi)", cat="RA",
 title="Operační asistent / Junior Operations Specialist",
 profile="Absolvent Business Administration na ČZU (finanční řízení, prospěch 3,8/4,0) s praxí v realitách a v práci s dokumenty. Zprostředkovávám pronájmy a pracoval jsem v realitní kanceláři Noblesse Homes, takže znám smlouvy, katastr a komunikaci s majiteli. Na stáži v HVLD jsem připravoval finanční reporty v Excelu. Administrativa mě neděsí – mám rád, když je vše správně, včas a dohledatelné.",
 skills=["Kontrola a zpracování dokumentace", "Smlouvy, katastr nemovitostí", "Data, CRM a reporty (Excel)", "Komunikace s klienty a partnery", "Pečlivost a cit pro detail", "Návrhy zlepšení procesů", "Finanční základ (ČZU)", "Spolehlivost a preciznost"],
 projects=["nomad","nauryz","embassy"])

# ---------------- rendering ----------------
def set_cell_border_none(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{e}'); el.set(qn('w:val'),'nil'); b.append(el)
    tblPr.append(b)

def para(doc, text="", size=10, bold=False, color=None, after=2, before=0, italic=False, align=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format; pf.space_after = Pt(after); pf.space_before = Pt(before); pf.line_spacing = 1.12
    if align: p.alignment = align
    if text:
        r = p.add_run(text); r.font.size = Pt(size); r.bold = bold; r.italic = italic
        if color: r.font.color.rgb = color
    return p

def heading(doc, text):
    p = para(doc, text.upper(), size=11, bold=True, color=ACC, before=9, after=3)
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom')
    for k,v in (('w:val','single'),('w:sz','6'),('w:space','1'),('w:color','1F4E79')): bt.set(qn(k),v)
    bdr.append(bt); pPr.append(bdr)

def bullet(doc, text, size=10):
    p = para(doc, "", after=1.5)
    p.paragraph_format.left_indent = Cm(0.5); p.paragraph_format.first_line_indent = Cm(-0.35)
    r = p.add_run("•  "); r.font.size = Pt(size); r.font.color.rgb = ACC
    r = p.add_run(text); r.font.size = Pt(size)

def entry_head(doc, title, org, date, place=None):
    t = doc.add_table(rows=1, cols=2); set_cell_border_none(t); t.autofit = False
    t.columns[0].width = Cm(13.2); t.columns[1].width = Cm(4.2)
    c0, c1 = t.rows[0].cells; c0.width = Cm(13.2); c1.width = Cm(4.2)
    p = c0.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
    r = p.add_run(title); r.bold = True; r.font.size = Pt(10.5)
    p2 = c0.add_paragraph(); p2.paragraph_format.space_after = Pt(1)
    r = p2.add_run(org + (f" · {place}" if place else "")); r.font.size = Pt(10); r.font.color.rgb = GREY; r.italic = True
    q = c1.paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = q.add_run(date); r.font.size = Pt(9.5); r.font.color.rgb = GREY

def build(v):
    doc = Document()
    s = doc.sections[0]
    s.page_height = Cm(29.7); s.page_width = Cm(21)
    s.left_margin = s.right_margin = Cm(1.8); s.top_margin = Cm(1.5); s.bottom_margin = Cm(1.4)
    st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    # header
    para(doc, "Shynggys Sagyngaliyev", size=22, bold=True, color=ACC, after=0)
    para(doc, v["title"], size=12.5, bold=True, color=GREY, after=3)
    para(doc, "+420 777 541 941  ·  ssagyngaliyev.eweg@gmail.com  ·  Praha", size=10, after=0)
    para(doc, "V ČR od roku 2019  ·  Nástup: ihned  ·  Řidičský průkaz sk. B  ·  Instagram: @zapad_education", size=10, after=2)

    heading(doc, "Profil")
    para(doc, v["profile"], size=10.3, after=2)

    heading(doc, "Klíčové kompetence")
    sk = v["skills"]; half = (len(sk)+1)//2
    t = doc.add_table(rows=half, cols=2); set_cell_border_none(t)
    for i, item in enumerate(sk):
        c = t.cell(i % half, i // half); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1.5)
        r = p.add_run("▪ "); r.font.color.rgb = ACC; r.font.size = Pt(10)
        r = p.add_run(item); r.font.size = Pt(10)

    heading(doc, "Pracovní zkušenosti")
    cat = v["cat"]
    for j in JOBS:
        entry_head(doc, j["title"], j["org"], j["date"], j["place"])
        bl = list(j["b"].get("*", []))
        extra = j["b"].get(cat, [])
        if cat == "E" and not extra: extra = j["b"].get("S", [])
        bl += [x for x in extra if x not in bl]
        for b in bl: bullet(doc, b)

    heading(doc, "Projekty a dobrovolnictví")
    for key in v["projects"]:
        title, date, bl = PROJECTS[key]
        entry_head(doc, title, "", date) if False else None
        p = para(doc, "", after=1, before=2)
        r = p.add_run(title); r.bold = True; r.font.size = Pt(10.5)
        r = p.add_run("   " + date); r.font.size = Pt(9.5); r.font.color.rgb = GREY
        for b in bl: bullet(doc, b)

    heading(doc, "Vzdělání")
    for title, org, date, note in EDU:
        entry_head(doc, title, org, date)
        if note: bullet(doc, note)

    heading(doc, "Jazyky")
    para(doc, LANGS, size=10, after=2)

    heading(doc, "Dovednosti")
    para(doc, "MS Office (Excel, Word, PowerPoint, Outlook) · práce v CRM · Instagram a tvorba obsahu · střih videa (CapCut) · "
              "vyjednávání a prezentace · organizace akcí a logistika · řidičský průkaz sk. B", size=10, after=2)

    heading(doc, "O mně")
    para(doc, "Jsem komunikativní, rád pracuji s lidmi a dotahuji věci do konce. Ve volném čase hraji na dombru "
              "(absolvent hudební školy) a reprezentuji kazašskou kulturu v Praze. Reference rád poskytnu na vyžádání.", size=10, after=0)
    path = f"{OUT}/CV_Sagyngaliyev_{v['file']}.docx"
    doc.save(path); return path

if __name__ == "__main__":
    for v in V: print(build(v))
