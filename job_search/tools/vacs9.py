A="V Aluf Drive jsem jako jediný prodejce prodával elektrokoloběžky a elektrokola firmám i jednotlivcům – při plánu 20 kusů 30–35 kusů měsíčně (150–175 %), s obratem přes 1 mil. Kč."
M="Na stáži v Mirnock jsem obsluhoval 200+ klientů měsíčně se spokojeností 95 %."
N="V Noblesse Homes jsem uzavíral 7–10 pronájmů měsíčně a vyřizoval kompletní smlouvy a dokumenty."
E="Spoluorganizoval jsem festival Nauryz v Praze pro 10–15 tisíc návštěvníků (organizace, partneři, koncertní program) a v Nomad Travel Community zajišťoval program a logistiku skupinových akcí."
C="Pro Nomad Travel Community a Zapad Education jsem vedl Instagram, natáčel a stříhal video obsah (CapCut) a plánoval komunikaci."
AI="AI nástroje používám denně pro texty, analýzy, prezentace a weby."
B="Vystudoval jsem Business Administration na ČZU (GPA 3.8/4.0)."
def V2(file,co,cat,id,title,profile,skills,msg,projects=("nomad","nauryz","embassy"),lang="cs"):
    vac(file=file,company=co,cat=cat,id=id,title=title,profile=profile,skills=skills,msg=msg,projects=list(projects),lang=lang)
CS="Zákaznický servis mi jde: "+M[0].lower()+M[1:]+" V Aluf Drive jsem vyřizoval objednávky, dotazy i reklamace firem i jednotlivců a vedl zákazníky v CRM."

V2("201_OBRAZ_Koordinator_kampani","OBRAZ – Obránci zvířat","M","2001557263","Koordinátor/ka kampaní",
 "Plánování a koordinace lidí. "+E+" Připravoval jsem harmonogram, rozděloval úkoly a hlídal termíny napříč dobrovolníky a partnery. "+C,
 ["Plán a harmonogram kampaně","Koordinace týmů","Hlídání termínů","Komunikace a sociální sítě","Práce s dobrovolníky","Řešení neshod","Komunikace CZ / EN / RU","Smysl pro cíl"],
 "reaguji na pozici koordinátora kampaní. "+E+" Připravoval jsem harmonogramy, rozděloval úkoly a propojoval lidi z různých skupin. Kampaně, které mají smysl, mě motivují.",("nauryz","content","nomad"))

V2("202_CREDITAS_Property_Manager","CREDITAS Real Estate Management","R","2001565366","Property Manager",
 "Realitní praxe a ekonomické vzdělání. "+N+" Řešil jsem požadavky nájemníků a majitelů, předávání bytů a dodavatele. Na stáži v HVLD jsem připravoval finanční přehledy a reporty v Excelu. "+B,
 ["Správa nemovitostí","Požadavky nájemců","Reporty a analýzy v Excelu","Smlouvy a dokumentace","Objednávky služeb","Ekonomické vzdělání (ČZU)","Komunikace CZ / EN / RU","Řidičský průkaz sk. B"],
 "reaguji na pozici Property Managera. "+N+" Řešil jsem požadavky nájemníků i majitelů a na stáži v HVLD připravoval reporty v Excelu. Vystudoval jsem Business Administration na ČZU a správa nemovitostí je obor, ve kterém chci růst.")

V2("203_People_for_You_Junior_PM_Real_Estate","People for You Company","R","2001543152","Junior Project Manager – Real Estate",
 "Absolvent, který chce propojit finance, nemovitosti a projekty. "+B+" "+N+" "+E+" Umím hlídat harmonogram a koordinovat více lidí najednou.",
 ["Koordinace partnerů a dodavatelů","Harmonogramy a rozpočty","Nemovitostní trh","Excel a reporty","Organizace projektů","Ekonomické vzdělání (ČZU)","Komunikace CZ / EN / RU","Řidičský průkaz sk. B"],
 "reaguji na pozici Junior Project Manager – Real Estate. Vystudoval jsem Business Administration na ČZU, v Noblesse Homes jsem uzavíral 7–10 pronájmů měsíčně a spoluorganizoval jsem akce pro tisíce lidí, kde jsem koordinoval partnery a termíny. Propojení financí, nemovitostí a projektů je přesně to, co hledám.")

V2("204_Albatros_Media_B2B_knihovny","Albatros Media","S","2001529525","Specialista/ka pro B2B a knihovny",
 "Rád buduji dlouhodobé vztahy. "+A+" Ve vlastním projektu Zapad Education jsem spolupracoval se vzdělávacími institucemi. Oslovovat nové partnery mi nevadí a ve věcech mám pořádek.",
 ["Péče o B2B partnery","Oslovování nových partnerů","Dlouhodobé vztahy","Nabídky a objednávky","Plnění plánu (150–175 %)","CRM a pořádek","Komunikace CZ / EN / RU","Zájem o knihy a vzdělávání"],
 "reaguji na pozici specialisty pro B2B a knihovny. "+A+" Spolupracoval jsem se vzdělávacími institucemi a rád buduji dlouhodobé vztahy. Knihy a vzdělávání jsou mi blízké.")

V2("205_Lyreco_B2B_obchodnik","Lyreco CE","S","2001458182","B2B obchodník – Praha",
 "B2B obchodník s výsledky. "+A+" Připravoval jsem nabídky pro firmy, vyjednával podmínky a vedl obchody v CRM.",
 ["B2B prodej","Akvizice firem","Nabídky a vyjednávání","Péče o zákazníky","Plnění plánu (150–175 %)","CRM","Komunikace CZ / EN / RU","Řidičský průkaz sk. B"],
 "reaguji na pozici B2B obchodníka v Praze. "+A+" Připravoval jsem nabídky pro firmy a vedl obchody v CRM. Prahu znám dobře a práce s firemními klienty mě baví.")

V2("206_EMS_Klientsky_specialista","EMS – Easy Marketing Solutions","C","2001567046","Klientský specialista",
 "Komunikativní a spolehlivý. "+M+" "+A+" Telefonování je pro mě přirozené.",
 ["Telefonická komunikace","Péče o klienty","Příjemné vystupování","Spolehlivost","Spokojenost klientů 95 %","CRM","Komunikace CZ / EN / RU","Plnění cílů"],
 "reaguji na pozici klientského specialisty. "+M+" V Aluf Drive jsem plnil plán na 150–175 % a telefonování je pro mě přirozené. Mohu nastoupit ihned.")

V2("207_Puma_Customer_Service","Puma Czech Republic","C","2001542992","Customer Service Representative",
 CS+" Produktové podklady a objednávky zpracovávám pečlivě. Angličtinu používám denně.",
 ["Péče o firemní zákazníky","Objednávky a doobjednávky","Dodací listy a podklady","E-commerce","Spokojenost klientů 95 %","CRM a Excel","Komunikace CZ / EN / RU","Pečlivost"],
 "reaguji na pozici Customer Service Representative. "+M+" V Aluf Drive jsem zpracovával objednávky a podklady pro firemní zákazníky. Sport a značka Puma mi jsou blízké.")

V2("208_THIMM_Zakaznicky_servis","THIMM Obaly","C","2001545101","Specialista/ka zákaznického servisu",
 CS+" Angličtinu používám pro běžnou komunikaci denně.",
 ["Požadavky zákazníků","Administrace zakázek","Obchodní podpora","Dlouhodobé vztahy","Spokojenost klientů 95 %","CRM a Excel","Komunikace CZ / EN / RU","Pečlivost"],
 "reaguji na pozici specialisty zákaznického servisu. "+M+" V Aluf Drive jsem administroval objednávky a vedl zákazníky v CRM. Jsem pečlivý a rád se naučím Váš obor.")

V2("209_BOELS_Zakaznicky_servis","BOELS Česká republika","C","2001537470","Specialista podpory zákaznického servisu",
 CS+" Rozumím technice a mám řidičský průkaz.",
 ["Telefon a e-mail","Zakázky na pronájem","Spolupráce s obchodníky","Plánování techniky","Spokojenost klientů 95 %","CRM","Komunikace CZ / EN / RU","Řidičský průkaz sk. B"],
 "reaguji na pozici specialisty podpory zákaznického servisu. "+M+" V Aluf Drive jsem zpracovával zakázky a komunikoval se zákazníky telefonem i e-mailem. Mohu nastoupit ihned.")

V2("210_GS1_Zakaznicky_servis","GS1 Czech Republic","C","2001554188","Specialista zákaznického servisu",
 CS+" Digitální nástroje a aplikace mi jdou – AI nástroje používám denně.",
 ["Informace o službách","Podpora v aplikacích","Zákaznická data v systémech","Administrativa","Spokojenost klientů 95 %","AI a digitální nástroje","Komunikace CZ / EN / RU","Zlepšování procesů"],
 "reaguji na pozici specialisty zákaznického servisu. "+M+" Digitální nástroje mi jdou a rád zákazníkům pomohu se v nich zorientovat.")

V2("211_Ford_Zakaznicky_servis","FORD MOTOR COMPANY","C","2001549995","Specialista zákaznického servisu",
 CS+" Auta a dopravní prostředky mě baví.",
 ["Dotazy přes e-mail a telefon","Řešení stížností","Spolupráce s dealery","Lidský přístup","Spokojenost klientů 95 %","CRM","Komunikace CZ / EN / RU","Řidičský průkaz sk. B"],
 "reaguji na pozici specialisty zákaznického servisu. "+M+" V Aluf Drive jsem řešil dotazy a reklamace zákazníků. Požadavky řeším profesionálně a lidsky.")

V2("212_CE_Industries_Recepcni_Office","CE Industries","C","2001570065","Recepční / Office Assistant",
 "Tvář kanceláře i její opora. "+M+" V Noblesse Homes jsem vedl smlouvy a dokumenty, ve vlastním projektu administrativu a komunikaci s partnery. "+L if False else "Tvář kanceláře i její opora. "+M+" V Noblesse Homes jsem vedl smlouvy a dokumenty, ve vlastním projektu administrativu a komunikaci s partnery. Mluvím česky, anglicky, rusky a kazašsky.",
 ["Recepce a návštěvy","Chod kanceláře","Telefon a e-mail CZ / EN","Administrativa","Objednávky","MS Office","Komunikace CZ / EN / RU / KZ","Příjemné vystupování"],
 "reaguji na pozici Recepční / Office Assistant. "+M+" V Noblesse Homes jsem vedl smlouvy a dokumenty. Rád budu tváří i oporou Vaší kanceláře.")

V2("213_CONTEG_Recepcni_asistent","CONTEG","C","2001563156","Recepční / asistent/ka s AJ",
 "Organizovaný, s angličtinou. Organizoval jsem cesty a ubytování pro skupiny v Nomad Travel Community, v Noblesse Homes vedl dokumenty a komunikaci. "+M,
 ["Chod recepce","Schůzky a návštěvy","Služební cesty a ubytování","Kurýři a pošta","Komunikace s úřady","MS Office","Komunikace CZ / EN / RU","Aktivní přístup"],
 "reaguji na pozici recepční / asistent s AJ. V Nomad Travel Community jsem zajišťoval cesty a ubytování pro skupiny, v Noblesse Homes vedl dokumenty a angličtinu používám denně. Mohu nastoupit ihned.")

V2("214_Alphaduct_Office_recepcni","Alphaduct","C","2001543528","Asistent/ka office oddělení – recepční",
 "Pečlivý a spolehlivý. "+M+" Na stáži v HVLD jsem pracoval v Excelu s finančními podklady, v Noblesse Homes vedl smlouvy a dokumenty. Jsem absolvent ČZU.",
 ["Recepce a návštěvy","Přepojování hovorů","Excel","Administrativa","Pečlivost","MS Office","Komunikace CZ / EN / RU","Spolehlivost"],
 "reaguji na pozici asistenta office oddělení. Na stáži v HVLD jsem pracoval v Excelu, v Noblesse Homes vedl smlouvy a dokumenty a v Mirnock obsluhoval 200+ klientů měsíčně. Jsem pečlivý a spolehlivý.")
