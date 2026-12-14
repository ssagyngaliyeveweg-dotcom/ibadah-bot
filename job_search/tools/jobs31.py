import sys,re,json,html,urllib.parse,subprocess
from bs4 import BeautifulSoup
def get(u):
    return subprocess.run(["curl","-sL","-A","Mozilla/5.0","--max-time","30",u],capture_output=True,text=True).stdout
out={}
for site in ["jobs.cz","prace.cz"]:
  for q in sys.argv[1:]:
    for page in (1,2):
        u=f"https://www.{site}/prace/praha/?q[]={urllib.parse.quote(q)}&date=31d&page={page}" if site=="jobs.cz" else f"https://www.prace.cz/nabidky/praha/?q[]={urllib.parse.quote(q)}&date=7d&page={page}"
        s=BeautifulSoup(get(u),"html.parser")
        cards=s.select("article.SearchResultCard")
        for c in cards:
            a=c.select_one(".SearchResultCard__titleLink")
            if not a: continue
            link=a["href"].split("?")[0]
            st=[x.get_text(" ",strip=True) for x in c.select(".SearchResultCard__status")]
            ft=[x.get_text(" ",strip=True) for x in c.select(".SearchResultCard__footerItem")]
            out.setdefault(link,{"title":a.get_text(" ",strip=True),"status":st,"footer":ft,"q":q,"site":site})
        if len(cards)<20: break
json.dump(out,open(sys.stdin.readline().strip() if False else "/tmp/claude-0/s/703186887634/scratchpad/data/list_1d.json","w"),ensure_ascii=False,indent=1)
print(len(out))
