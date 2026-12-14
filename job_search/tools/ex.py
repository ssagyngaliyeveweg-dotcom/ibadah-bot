import sys,re
for id in sys.argv[1:]:
    t=open(f"det/{id}.txt").read()
    s=' / '.join(l for l in t.split('\n') if len(l)>2)
    lang=re.search(r'Jazyky: / ([^/]+)',s); 
    k=s.find('Pracovní nabídka /'); body=s[k+19:] if k>0 else s
    cut=re.search(r'Informace o pozici|Kontakt na|Odpovědět na nabídku|Podobné nabídky',body)
    if cut: body=body[:cut.start()]
    print(f"=== {id} | {lang.group(1).strip() if lang else '-'}")
    m=re.search(r'(?i)(požad|co od (tebe|vás)|očekáv|hledáme (někoho|tebe|vás)|requirement|what we.{0,12}(look|expect)|you (bring|have|are)|ideal|měl[ai]? bys|uplatníš|budeš|náplň)',body)
    a=body[:700]; b=body[m.start():m.start()+900] if m else body[700:1500]
    print(a,'\n  >>',b)
