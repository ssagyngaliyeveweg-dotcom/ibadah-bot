# Generates tailored Czech CVs (docx) for Shynggys Sagyngaliyev.
import os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.environ.get("OUTDIR", "/tmp/claude-0/s/703186887634/scratchpad/out/docx")
os.makedirs(OUT, exist_ok=True)
ACC = RGBColor(0x1F, 0x4E, 0x79)
GREY = RGBColor(0x55, 0x55, 0x55)

# ---------------- facts (only real data) ----------------
# Each job: header + bullets keyed by category; "*" = used for all categories
JOBS = [
 dict(id="zapad", title="Zakladatel, vzdělávací konzultant a koordinátor programů", org="Zapad Education", place="Praha", date="10/2025 – 09/2026",
  b={
   "*": ["Konzultace pro studenty z Kazachstánu a Střední Asie, kteří chtěli studovat v ČR: výběr školy a programu, podklady k přihlášce, příprava na příjezd.",
         "Spolupráce s partnerskými vzdělávacími institucemi v Praze – komunikace, dohoda podmínek spolupráce, koordinace termínů a provizí."],
   "RA": ["Evidence klientů, poptávek a plateb, hlídání termínů a úplnosti dokumentů každého studenta."],
   "S": ["Vedení klienta celým procesem od prvního dotazu přes nabídku a smlouvu až po nástup do kurzu.",
         "Samostatné získávání nových klientů i partnerů – osobně, telefonicky, přes Instagram a doporučení."],
   "E": ["Vedení klienta celým procesem od prvního dotazu přes nabídku a smlouvu až po nástup do kurzu.",
         "Samostatné získávání nových klientů i partnerů – osobně, telefonicky, přes Instagram a doporučení."],
   "M": ["Vedení Instagramu @zapad_education: plánování obsahu, natáčení a střih Reels (CapCut), texty a odpovědi na zprávy.",
         "Vyhodnocování, které příspěvky přinášejí poptávky, a úpravy obsahu podle výsledků."],
   "C": ["Odpovědi na dotazy klientů a rodičů telefonicky, e-mailem i přes sociální sítě, řešení požadavků až do konce.",
         "Evidence klientů, poptávek a plateb."],
  }),
 dict(id="aluf", title="Sales Manager – prodej elektrokoloběžek a elektrokol", org="Aluf Drive", place="Praha", date="06/2025 – 10/2025",
  b={
   "*": ["Měsíční plán 20 kusů, reálně jsem prodával 30–35 kusů měsíčně – plnění plánu na 150–175 %.",
         "Jediný prodejce na prodejně: odpovědnost za celý prodej, měsíční obrat přes 1 mil. Kč (elektrokoloběžky cca 80 tis. Kč, elektrokola cca 40 tis. Kč).",
         "B2C prodej: zjištění potřeb zákazníka, doporučení vhodného modelu, předvedení a uzavření prodeje.",
         "B2B obchod s firemními zákazníky – příprava cenových nabídek, vyjednávání podmínek a smluv.",
         "Vedení zákazníků a obchodních případů v CRM, pravidelné reporty prodejů pro vedení."],
  }),
 dict(id="noblesse", title="Realitní konzultant", org="Noblesse Homes", place="Praha", date="04/2024 – 12/2024",
  b={
   "*": ["Uzavíral jsem 7–10 pronájmů měsíčně – od výběru bytu přes prohlídky až po nastěhování klienta.",
         "Klienti z ČR, Ukrajiny, Ruska, Kazachstánu i dalších zemí; poradenství při pronájmu, koupi i prodeji bytu.",
         "Komunikace s majiteli bytů (převážně Češi, také Američané), výběr spolehlivých nájemníků a vyjednávání podmínek.",
         "Kompletní agenda smluv a dokumentů – nájemní smlouvy, předávací protokoly, podklady pro majitele i klienty."],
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

EDU = [("Bakalář, Business Administration", "Česká zemědělská univerzita v Praze (ČZU)", "2020 – 2025",
        "Prospěch 3,8/4,0 · zaměření: finanční řízení, marketingová analytika, podniková strategie"),
       ("Přípravný jazykový kurz češtiny", "Oca Association, Praha", "2019 – 2020", "")]

LANGS = "kazaština – rodilý mluvčí · ruština – plynně (C2) · čeština – pokročilá (B2) · angličtina – pokročilá (B2)"

JOBS_EN = {
 "zapad": dict(title="Founder, Education Consultant & Program Coordinator", place="Prague", b={
   "*": ["Advised students from Kazakhstan and Central Asia who wanted to study in Czechia: choice of school and programme, application documents, preparation for arrival.",
         "Worked with partner educational institutions in Prague – communication, partnership terms, scheduling and commissions."],
   "RA": ["Kept records of clients, enquiries and payments; tracked deadlines and the completeness of each student's documents."],
   "S": ["Guided each client through the whole process, from the first enquiry through offer and contract to the start of the course.",
         "Found new clients and partners on my own – in person, by phone, via Instagram and referrals."],
   "E": ["Guided each client through the whole process, from the first enquiry through offer and contract to the start of the course.",
         "Found new clients and partners on my own – in person, by phone, via Instagram and referrals."],
   "M": ["Ran the @zapad_education Instagram: content planning, shooting and editing Reels (CapCut), copywriting and replying to messages.",
         "Tracked which posts brought enquiries and adjusted the content accordingly."],
   "C": ["Answered questions from clients and parents by phone, email and social media and saw every request through.",
         "Kept records of clients, enquiries and payments."]}),
 "aluf": dict(title="Sales Manager – e-scooters and e-bikes", place="Prague", b={
   "*": ["Monthly target of 20 units; I actually sold 30–35 units a month – 150–175% of target.",
         "Sole salesperson in the store: responsible for all sales, monthly turnover over CZK 1 million (e-scooters approx. CZK 80k, e-bikes approx. CZK 40k).",
         "B2C sales: identifying customer needs, recommending the right model, demonstrations and closing.",
         "B2B sales to corporate customers – price quotes, negotiating terms and contracts.",
         "Managed customers and deals in CRM; regular sales reports for management."]}),
 "noblesse": dict(title="Real Estate Consultant", place="Prague", b={
   "*": ["Closed 7–10 rentals a month – from choosing the flat through viewings to the client moving in.",
         "Clients from Czechia, Ukraine, Russia, Kazakhstan and other countries; advice on renting, buying and selling flats.",
         "Worked with landlords (mostly Czech, also American), selected reliable tenants and negotiated terms.",
         "Handled all contracts and paperwork – lease agreements, handover protocols, documents for owners and clients."]}),
 "hvld": dict(title="Finance Specialist – Internship", place="Prague", b={"*": ["Prepared financial overviews and reports in MS Excel; checked and organised data for the team."]}),
 "mirnock": dict(title="Junior Consultant – Internship", place="Prague", b={"*": ["Served 200+ clients a month – consultations, questions and requests; 95% client satisfaction.",
         "Contributed to 15% quarterly revenue growth."]}),
}
PROJECTS_EN = {
 "nomad": ("Co-founder – Nomad Travel Community", "11/2022 – 06/2024",
   ["Organised group trips and bus tours across Czechia and Europe – 1,000+ participants in total (approx. 500+ a year).",
    "Logistics (transport, accommodation, schedule), dealing with carriers and hotels, running Instagram and selling seats.",
    "Community of 1,000+ members, 40%+ year-on-year growth."]),
 "nauryz": ("Event organiser – Kazakh diaspora in Prague", "2019 – present",
   ["Co-organise the annual Nauryz festival in Pankrác park for 10–15 thousand visitors – organisation and concert programme."]),
 "embassy": ("Volunteer – Embassy of the Republic of Kazakhstan in Czechia", "2019 – present",
   ["Help at embassy events, presenting Kazakh culture, performing on the dombra."]),
 "content": ("Model and content creator", "Prague",
   ["Photo shoots for brands; shooting and editing my own short videos (Reels) in CapCut."]),
 "wat": ("Work and Travel USA", "2023 (4 months)", ["Lived and worked in the USA, everyday English in practice."]),
}
EDU_EN = [("Bachelor's degree, Business Administration", "Czech University of Life Sciences Prague (CZU)", "2020 – 2025",
        "GPA 3.8/4.0 · focus: financial management, marketing analytics, business strategy"),
       ("Czech language foundation course", "Oca Association, Prague", "2019 – 2020", "")]
SITE = "https://claude.ai/artifact/VDT9NpE1BpqUr62CBTJiWz"
PHOTO = "/tmp/claude-0/s/703186887634/scratchpad/img/cv_photo.jpg"
T = {
 "cs": dict(contact="+420 777 541 941  ·  ssagyngaliyev.eweg@gmail.com  ·  Praha", info="V ČR od roku 2019  ·  Nástup: ihned  ·  Řidičský průkaz sk. B",
   site=SITE, h=["Profil","Klíčové kompetence","Pracovní zkušenosti","Projekty a dobrovolnictví","Vzdělání","Jazyky","Dovednosti","O mně"],
   aichip="Práce s AI nástroji (weby, analýzy, obsah)", langs=LANGS,
   ai="AI nástroje (např. ChatGPT, Claude) – denně je používám pro texty, analýzy, prezentace, tvorbu webových stránek a automatizaci rutinní práce; díky nim rychle nastuduji nový obor a připravím pro firmu, co je potřeba.",
   sk="MS Office (Excel, Word, PowerPoint, Outlook) · práce v CRM · Instagram a tvorba obsahu · střih videa (CapCut) · vyjednávání a prezentace · organizace akcí a logistika · řidičský průkaz sk. B",
   about="Jsem komunikativní, rád pracuji s lidmi a dotahuji věci do konce. Nové věci se učím rychle a nebojím se technologií. Ve volném čase hraji na dombru (absolvent hudební školy) a reprezentuji kazašskou kulturu v Praze. Reference rád poskytnu na vyžádání."),
 "en": dict(contact="+420 777 541 941  ·  ssagyngaliyev.eweg@gmail.com  ·  Prague", info="In Czechia since 2019  ·  Available immediately  ·  Driving licence B",
   site=SITE+"#en", h=["Profile","Key skills","Work experience","Projects & volunteering","Education","Languages","Skills","About me"],
   aichip="Working with AI tools (websites, analysis, content)",
   langs="Kazakh – native · Russian – fluent (C2) · Czech – upper-intermediate (B2) · English – upper-intermediate (B2)",
   ai="AI tools (e.g. ChatGPT, Claude) – I use them daily for writing, analysis, presentations, building websites and automating routine work; they help me learn a new field fast and create whatever the company needs.",
   sk="MS Office (Excel, Word, PowerPoint, Outlook) · CRM · Instagram and content creation · video editing (CapCut) · negotiation and presentations · event organisation and logistics · driving licence B",
   about="I'm communicative, enjoy working with people and see things through. I learn fast and I'm comfortable with technology. In my free time I play the dombra (music school graduate) and represent Kazakh culture in Prague. References available on request."),
}

V=[]
def vac(**k): V.append(k)
exec(open('/tmp/claude-0/s/703186887634/scratchpad/tools/'+__import__('os').environ.get('VACS','vacs1.py')).read())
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
    pf = p.paragraph_format; pf.space_after = Pt(after); pf.space_before = Pt(before); pf.line_spacing = 1.05
    if align: p.alignment = align
    if text:
        r = p.add_run(text); r.font.size = Pt(size); r.bold = bold; r.italic = italic
        if color: r.font.color.rgb = color
    return p

def heading(doc, text):
    p = para(doc, text.upper(), size=11, bold=True, color=ACC, before=7, after=2)
    p.paragraph_format.keep_with_next = True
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

def add_link(p, url, text):
    rid = p.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement('w:hyperlink'); h.set(qn('r:id'), rid)
    r = OxmlElement('w:r'); rp = OxmlElement('w:rPr')
    c = OxmlElement('w:color'); c.set(qn('w:val'), '1F4E79'); rp.append(c)
    u = OxmlElement('w:u'); u.set(qn('w:val'), 'single'); rp.append(u)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '20'); rp.append(sz)
    r.append(rp); t = OxmlElement('w:t'); t.text = text; r.append(t); h.append(r); p._p.append(h)

def build(v):
    lang = v.get("lang","cs"); L = T[lang]
    doc = Document()
    s = doc.sections[0]
    s.page_height = Cm(29.7); s.page_width = Cm(21)
    s.left_margin = s.right_margin = Cm(1.8); s.top_margin = Cm(1.2); s.bottom_margin = Cm(1.0)
    st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    # header: text left, photo right
    ht = doc.add_table(rows=1, cols=2); set_cell_border_none(ht); ht.autofit = False
    ht.columns[0].width = Cm(14.6); ht.columns[1].width = Cm(2.8)
    c0, c1 = ht.rows[0].cells; c0.width = Cm(14.6); c1.width = Cm(2.8)
    def cp(cell, text, size, bold=False, color=None, after=0, first=False):
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(after)
        if text:
            r = p.add_run(text); r.font.size = Pt(size); r.bold = bold
            if color: r.font.color.rgb = color
        return p
    cp(c0, "Shynggys Sagyngaliyev", 22, True, ACC, 0, first=True)
    cp(c0, v["title"], 12.5, True, GREY, 6)
    cp(c0, L["contact"], 10)
    cp(c0, L["info"], 10)
    lp = cp(c0, "", 10); r0 = lp.add_run("Web: "); r0.font.size = Pt(10)
    add_link(lp, L["site"], L["site"].replace("https://",""))
    pp = c1.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pp.add_run().add_picture(PHOTO, width=Cm(2.45))

    H = L["h"]
    heading(doc, H[0]); para(doc, v["profile"], size=10.3, after=2)
    heading(doc, H[1])
    sk = v["skills"] + [L["aichip"]]; half = (len(sk)+1)//2
    t = doc.add_table(rows=half, cols=2); set_cell_border_none(t)
    for i, item in enumerate(sk):
        c = t.cell(i % half, i // half); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1.5)
        r = p.add_run("▪ "); r.font.color.rgb = ACC; r.font.size = Pt(10)
        r = p.add_run(item); r.font.size = Pt(10)

    heading(doc, H[2]); cat = v["cat"]
    for j in JOBS:
        if lang == "en":
            e = JOBS_EN[j["id"]]; title, place, bb = e["title"], e["place"], e["b"]
        else:
            title, place, bb = j["title"], j["place"], j["b"]
        date = j["date"]
        entry_head(doc, title, j["org"], date, place)
        bl = list(bb.get("*", []))
        extra = bb.get(cat, [])
        if cat == "E" and not extra: extra = bb.get("S", [])
        bl += [x for x in extra if x not in bl]
        for b_ in bl: bullet(doc, b_)

    heading(doc, H[3])
    doc.paragraphs[-1].paragraph_format.page_break_before = True
    doc.paragraphs[-1].paragraph_format.space_before = Pt(0)
    PR = PROJECTS_EN if lang == "en" else PROJECTS
    for key in v["projects"]:
        title, date, bl = PR[key]
        p = para(doc, "", after=1, before=2)
        r = p.add_run(title); r.bold = True; r.font.size = Pt(10.5)
        r = p.add_run("   " + date); r.font.size = Pt(9.5); r.font.color.rgb = GREY
        for b_ in bl: bullet(doc, b_)

    heading(doc, H[4])
    for title, org, date, note in (EDU_EN if lang == "en" else EDU):
        entry_head(doc, title, org, date)
        if note: bullet(doc, note)
    heading(doc, H[5]); para(doc, L["langs"], size=10, after=2)
    heading(doc, H[6]); para(doc, L["ai"], size=10, after=2); para(doc, L["sk"], size=10, after=2)
    heading(doc, H[7]); para(doc, L["about"], size=10, after=0)
    path = f"{OUT}/CV_Sagyngaliyev_{v['file']}.docx"
    doc.save(path); return path

if __name__ == "__main__":
    for v in V: print(build(v))
