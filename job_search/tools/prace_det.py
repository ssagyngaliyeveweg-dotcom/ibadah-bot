import json,re,subprocess,sys,concurrent.futures as cf
d=json.load(open(sys.argv[1]))
def f(k):
    if not k.startswith('/nabidka/'): return k,None,None
    h=subprocess.run(['curl','-s','https://www.prace.cz'+k],capture_output=True,text=True).stdout
    dp=re.search(r'"datePosted":"([^"]+)"',h); ids=re.findall(r'\b(200\d{7}|1\d{9})\b',h)
    org=re.search(r'"hiringOrganization":\{[^}]*?"name":"([^"]+)"',h)
    return k,(dp[1][:10] if dp else None),(ids[0] if ids else None),(org[1] if org else '')
res={}
with cf.ThreadPoolExecutor(12) as ex:
    for r in ex.map(f,list(d)):
        if r[1] is None and len(r)==3: continue
        res[r[0]]=dict(title=d[r[0]],date=r[1],id=r[2],org=r[3])
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
