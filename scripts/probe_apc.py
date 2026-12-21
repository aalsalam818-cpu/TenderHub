import re, urllib.request
from html.parser import HTMLParser
from http.cookiejar import CookieJar
from urllib.request import build_opener, HTTPCookieProcessor
BASE="https://www.arabpotash.com"
URL=BASE+"/EN/Modules/Tenders"
class P(HTMLParser):
 def __init__(self): super().__init__(); self.links=[]; self.a=None
 def handle_starttag(self,t,attrs):
  if t=="a":
   d=dict(attrs); self.a={"href":d.get("href",""),"text":""}
 def handle_data(self,d):
  if self.a is not None: self.a["text"]+=" "+ " ".join(d.split())
 def handle_endtag(self,t):
  if t=="a" and self.a is not None: self.links.append(self.a); self.a=None
opener=build_opener(HTTPCookieProcessor(CookieJar()))
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0 TenderHub/1.0"})
 with opener.open(req,timeout=35) as r:
  if r.status!=200: raise RuntimeError("HTTP "+str(r.status))
  return r.read().decode("utf-8","replace")
html=get(URL)
print("LIST_BYTES",len(html),"TITLE",re.findall(r"<title[^>]*>(.*?)</title>",html,re.I|re.S)[:1])
p=P();p.feed(html)
items=[x for x in p.links if "TendersDetails" in x["href"]]
print("PAGINATION_LINKS")
for x in p.links:
 if any(k in x["href"].lower() for k in ("page=","pageindex","tenders")) and "TendersDetails" not in x["href"]:
  print("PAGE_LINK",x["text"],x["href"])
print("SCRIPT_SOURCES",re.findall(r'<script[^>]+src="([^"]+)',html,re.I)[:40])
print("HIDDEN_INPUTS",re.findall(r'<input[^>]+type="hidden"[^>]*>',html,re.I)[:30])

print("DETAIL_LINKS",len(items))
for x in items[:20]:
 print("CARD",x["href"],re.sub(r"\\s+"," ",x["text"])[:700])
for x in items[:3]:
 from urllib.parse import urljoin
 url=urljoin(URL,x["href"]); detail=get(url)
 print("DETAIL",url,"BYTES",len(detail))
 text=re.sub(r"\\s+"," ",re.sub(r"<[^>]+>"," ",detail))
 print("DETAIL_TEXT",text[text.find("Tender title"):text.find("Tender title")+1100])
 q=P();q.feed(detail)
 for y in q.links:
  if "sharepoint" in y["href"].lower() or "pdf" in y["href"].lower(): print("DOC",y["text"],y["href"])

from urllib.parse import urlencode
hidden={}
for tag in re.findall(r'<input[^>]+type="hidden"[^>]*>',html,re.I):
 n=re.search(r'name="([^"]+)"',tag,re.I); v=re.search(r'value="([^"]*)"',tag,re.I)
 if n: hidden[n.group(1)]=v.group(1) if v else ""
hidden["__EVENTTARGET"]="ctl00$ctl00$MainContent$ContentDetails$TendersDataPage$ctl01$ctl01"
hidden["__EVENTARGUMENT"]=""
data=urlencode(hidden).encode()
req=urllib.request.Request(URL,data=data,headers={"User-Agent":"Mozilla/5.0 TenderHub/1.0","Content-Type":"application/x-www-form-urlencoded","Referer":URL})
with opener.open(req,timeout=40) as r:
 page2=r.read().decode("utf-8","replace")
p2=P();p2.feed(page2)
items2=[x for x in p2.links if "TendersDetails" in x["href"]]
print("POSTBACK_PAGE2_BYTES",len(page2),"DETAIL_LINKS_PAGE2",len(items2))
for x in items2[:3]: print("PAGE2_CARD",x["href"],re.sub(r"\\s+"," ",x["text"])[:400])
print("PAGE2_TEXT", "Page 2 of" in re.sub(r"\\s+"," ",re.sub(r"<[^>]+>"," ",page2)))

for step in range(3,18):
 p=P();p.feed(page2)
 plain=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",page2))
 mark=re.search(r"Page\s+(\d+)\s+of\s+(\d+)",plain,re.I)
 print("PAGE_STATE",mark.groups() if mark else "missing","DETAILS",sum(1 for x in p.links if "TendersDetails" in x["href"]))
 controls=[x for x in p.links if "__doPostBack" in x["href"]]
 print("PAGE_CONTROL",[(x["text"].strip(),x["href"]) for x in controls])
 target=None
 if mark:
  current=int(mark.group(1)); wanted=current+1
  for x in controls:
   if x["text"].strip()==str(wanted):
    target=x;break
  if target is None:
   for x in controls:
    if x["text"].strip()=="...":
     target=x;break
 if target is None: break
 m=re.search(r"__doPostBack\('([^']+)','([^']*)'\)",target["href"])
 if not m: break
 hidden={}
 for tag in re.findall(r'<input\b[^>]*>',page2,re.I):
  if not re.search(r'type=["\']hidden["\']',tag,re.I): continue
  n=re.search(r'name=["\']([^"\']+)["\']',tag,re.I);v=re.search(r'value=["\']([^"\']*)["\']',tag,re.I)
  if n:hidden[n.group(1)]=v.group(1) if v else ""
 hidden["__EVENTTARGET"],hidden["__EVENTARGUMENT"]=m.groups()
 req=urllib.request.Request(URL,data=urlencode(hidden).encode(),headers={"User-Agent":"Mozilla/5.0","Content-Type":"application/x-www-form-urlencoded","Referer":URL})
 with opener.open(req,timeout=40) as r: page2=r.read().decode("utf-8","replace")

print('APC_PAGER_PROBE_COMPLETE')
