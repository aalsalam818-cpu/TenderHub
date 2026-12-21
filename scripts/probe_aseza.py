import re, urllib.request
from html.parser import HTMLParser
URLS=["https://www.aseza.jo/AR/Modules/Tenders","https://www.aseza.jo/EN/Modules/Tenders","https://aseza.jo/AR/Modules/Tenders","https://www.aseza.jo/AR/Modules/ArchivedTenders"]
class P(HTMLParser):
 def __init__(self): super().__init__(); self.links=[]; self.a=None
 def handle_starttag(self,t,attrs):
  if t=="a":
   d=dict(attrs); self.a={"href":d.get("href",""),"text":""}
 def handle_data(self,d):
  if self.a is not None: self.a["text"]+=" "+ " ".join(d.split())
 def handle_endtag(self,t):
  if t=="a" and self.a is not None:
   self.links.append(self.a); self.a=None
for url in URLS:
 print("\\nPAGE",url)
 try:
  req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0 TenderHub/1.0","Accept-Language":"ar,en;q=0.8"})
  with urllib.request.urlopen(req,timeout=18) as r:
   html=r.read().decode("utf-8","replace")
 except Exception as exc:
  print("FETCH_FAILED",repr(exc)); continue
 print("HTTP_OK","bytes",len(html),"title",re.findall(r"<title[^>]*>(.*?)</title>",html,re.I|re.S)[:1])
 for marker in ("api/","ajax","Tender","عطاء","EB_Tenders","ArchivedTenders","Tenders"):
  print("MARK",marker,html.lower().count(marker.lower()))
 p=P();p.feed(html)
 for x in p.links:
  if any(k in (x["href"]+" "+x["text"]).lower() for k in ("tender","عطاء","pdf","archived")):
   print("LINK",x["text"][:150],x["href"][:350])
 print("SCRIPTS",re.findall(r'<script[^>]+src="([^"]+)',html,re.I)[:30])
 print("SNIP",re.sub(r"\\s+"," ",re.sub(r"<[^>]+>"," ",html))[:1700])
