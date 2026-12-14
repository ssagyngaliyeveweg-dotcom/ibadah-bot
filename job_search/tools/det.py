import sys,subprocess,re
from bs4 import BeautifulSoup
for id in sys.argv[1:]:
    u=f"https://www.jobs.cz/rpd/{id}/"
    h=subprocess.run(["curl","-sL","-A","Mozilla/5.0","--max-time","30",u],capture_output=True,text=True).stdout
    s=BeautifulSoup(h,"html.parser")
    for t in s(["script","style","nav","footer","header"]): t.decompose()
    txt=re.sub(r"\n\s*\n+","\n",s.get_text("\n",strip=True))
    open(f"/tmp/claude-0/s/703186887634/scratchpad/det/{id}.txt","w").write(txt)
    print(id,len(txt))
