A="V Aluf Drive jsem jako jediný prodejce prodával elektrokoloběžky a elektrokola firmám i jednotlivcům – při plánu 20 kusů 30–35 kusů měsíčně (150–175 %), s obratem přes 1 mil. Kč."
M="Na stáži v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 %."
N="V Noblesse Homes jsem uzavíral 7–10 pronájmů měsíčně a vyřizoval kompletní smlouvy a dokumenty."
E="Spoluorganizoval jsem festival Nauryz v Praze pro 10–15 tisíc návštěvníků (organizace, partneři, koncertní program) a v Nomad Travel Community zajišťoval program a logistiku skupinových akcí."
C="Pro Nomad Travel Community a Zapad Education jsem vedl Instagram, natáčel a stříhal video obsah (CapCut) a plánoval komunikaci."
AI="AI nástroje používám denně pro texty, analýzy, prezentace a weby."
B="Vystudoval jsem Business Administration na ČZU (GPA 3.8/4.0)."
def V2(file,co,cat,id,title,profile,skills,msg,projects=("nomad","nauryz","embassy"),lang="cs"):
    vac(file=file,company=co,cat=cat,id=id,title=title,profile=profile,skills=skills,msg=msg,projects=list(projects),lang=lang)

ZE="At Zapad Education (10/2025–09/2026) I advised students from Kazakhstan and Central Asia on studying in Czechia: choosing a school, preparing documents, the visa process and arrival."
V2("241_TU_Prague_City_Admissions_Administrator","TU Prague City","C","2001578216","Admissions and Recruitment Administrator",
 "Student recruitment and admissions support. "+ZE+" I went through the Czech student visa process myself. At Aluf Drive I sold 150–175% of target, and at Mirnock I looked after 200+ clients a month with 95% satisfaction.",
 ["Admissions and applicant communication","Czech visa applications","Student recruitment","Welcome Days and events","Application tracking (CRM)","Sales and customer service","English, Czech, Russian, Kazakh","Business Administration, ČZU"],
 "I am applying for the Admissions and Recruitment Administrator position. "+ZE+" I went through the Czech student visa process myself, so I understand it from both sides. I also have sales experience (150–175% of target at Aluf Drive) and enjoy helping students take the next step.",("embassy","nauryz","nomad"),lang="en")

V2("242_AAU_Study_Abroad_Coordinator","Anglo-American University","E","2001530704","Study Abroad Coordinator",
 "International students and education. "+ZE+" I volunteered at the Embassy of Kazakhstan and co-organised the Nauryz festival in Prague for 10,000–15,000 visitors. I graduated in Business Administration at ČZU (GPA 3.8).",
 ["Student advising","Documents and visa process","International partners","Event and group logistics","Intercultural communication","CRM and reporting","English, Czech, Russian, Kazakh","Business Administration, ČZU"],
 "I am applying for the Study Abroad Coordinator position. "+ZE+" I also volunteered at the Embassy of Kazakhstan and co-organised the Nauryz festival in Prague. I studied in Prague as an international student myself, so I know what students need to feel at home.",("embassy","nauryz","nomad"),lang="en")

V2("243_NGSS_Junior_Projektovy_manazer","Next Generation Security Solutions","E","2001583295","Junior projektový manažer Cyber & IT Security",
 "Organizovaný absolvent, který dotahuje věci do konce. "+B+" "+E+" Připravuji reporty a prezentace, "+AI[0].lower()+AI[1:],
 ["Koordinace aktivit a lidí","Projektová administrativa","Reporty a prezentace","Hlídání termínů","Komunikace s týmy a dodavateli","MS Office, Excel","Komunikace CZ / EN / RU","Zájem o IT a bezpečnost"],
 "reaguji na pozici junior projektového manažera. "+B+" "+E+" Připravuji reporty a prezentace a "+AI[0].lower()+AI[1:]+" Svět IT a kybernetické bezpečnosti mě zajímá a rád se učím od zkušenějších.",("nauryz","nomad","embassy"))

V2("244_AMI_PR_Account_Executive","AMI Communications","M","2001549036","PR Account Executive",
 "Komunikace, obsah a práce s partnery. "+C+" "+E+" "+AI,
 ["Komunikační projekty","Obsah a sociální sítě","Práce s partnery a médii","Organizace akcí","Texty a prezentace","AI nástroje denně","Komunikace CZ / EN / RU / KZ","Business Administration, ČZU"],
 "reaguji na pozici PR Account Executive. "+C+" "+E+" Pro festival jsem jednal s partnery a sponzory. Profesionální PR praxi v agentuře zatím nemám, ale komunikace mě baví a rychle se učím.",("content","nauryz","nomad"))
