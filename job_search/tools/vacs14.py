A="V Aluf Drive jsem jako jediný prodejce prodával elektrokoloběžky a elektrokola firmám i jednotlivcům – při plánu 20 kusů 30–35 kusů měsíčně (150–175 %), s obratem přes 1 mil. Kč."
M="Na stáži v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 %."
N="V Noblesse Homes jsem uzavíral 7–10 pronájmů měsíčně a vyřizoval kompletní smlouvy a dokumenty."
E="Spoluorganizoval jsem festival Nauryz v Praze pro 10–15 tisíc návštěvníků (organizace, partneři, koncertní program) a v Nomad Travel Community zajišťoval program a logistiku skupinových akcí."
C="Pro Nomad Travel Community a Zapad Education jsem vedl Instagram, natáčel a stříhal video obsah (CapCut) a plánoval komunikaci."
AI="AI nástroje používám denně pro texty, analýzy, prezentace a weby."
B="Vystudoval jsem Business Administration na ČZU (GPA 3.8/4.0)."
def V2(file,co,cat,id,title,profile,skills,msg,projects=("nomad","nauryz","embassy"),lang="cs"):
    vac(file=file,company=co,cat=cat,id=id,title=title,profile=profile,skills=skills,msg=msg,projects=list(projects),lang=lang)

V2("245_DZV_Projektovy_manazer_MA","DOMY ZLATÝ VRCH","E","linkedin","Projektový manažer M&A",
 "Koordinace projektů s více stranami a dotahování dohod. "+E+" Hlídal jsem termíny a úkoly mezi partnery, sponzory, místem konání a účinkujícími. "+N+" "+A+" "+B,
 ["Koordinace více stran a termínů","Podklady a dokumentace","Smlouvy a předání","Příprava jednání a zápisy","Obchodní jednání s firmami","Excel, reporty a prezentace","Komunikace CZ / EN / RU / KZ","AI nástroje pro analýzy"],
 "x",("nauryz","nomad","embassy"))
