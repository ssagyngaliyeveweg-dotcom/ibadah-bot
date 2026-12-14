import re,html,json,sys,subprocess
out={}
qs=sys.argv[2:]
for q in qs:
  for pg in (1,2):
    u=f"https://www.prace.cz/nabidky/praha/?q%5B%5D={q.replace(' ','+')}&date=1d&page={pg}"
    h=subprocess.run(['curl','-s',u],capture_output=True,text=True).stdout
    for m in re.finditer(r'<a[^>]+href="(/nabidka/[^"?]+)[^"]*"[^>]*>(.*?)</a>',h,re.S):
        t=html.unescape(re.sub(r'<[^>]+>',' ',m[2])); t=re.sub(r'\s+',' ',t).strip()
        if t: out.setdefault(m[1],t)
    for m in re.finditer(r'href="(https://www\.jobs\.cz/rpd/(\d+)/[^"]*)"[^>]*>(.*?)</a>',h,re.S):
        t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',m[3]))).strip()
        if t: out.setdefault('rpd:'+m[2],t)
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1);print(len(out))
