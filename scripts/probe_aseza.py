import re, socket, urllib.request, urllib.error
from html.parser import HTMLParser

HOSTS=["www.aseza.jo","aseza.jo"]
PAGES=[
 "https://www.aseza.jo/Default/AR/",
 "https://www.aseza.jo/Default/En",
 "https://www.aseza.jo/AR/Pages/Directorate_of_Engineering_Bids",
 "https://www.aseza.jo/AR/Modules/Tenders",
 "https://www.aseza.jo/EN/Modules/Tenders",
 "https://aseza.jo/Default/AR/",
 "https://aseza.jo/EN/Pages/Directorate_of_Engineering_Bids",
 "https://aseza.jo/AR/Modules/Tenders",
]
KNOWN_PDF="https://www.aseza.jo/EBV4.0/Root_Storage/AR/EB_Tenders/%D8%A7%D9%84%D8%B9%D8%B7%D8%A7%D8%A1%D8%A7%D8%AA/2026/144/%D8%A7%D8%B9%D9%84%D8%A7%D9%86_%D9%85%D8%B9%D8%AF%D9%84_%D9%84%D9%84%D8%B9%D8%B7%D8%A7%D8%A1_%D9%84%D9%88%D8%A7%D8%B2%D9%85_%D8%B1%D9%82%D9%85_144-2026.pdf"

class Links(HTMLParser):
 def __init__(self):
  super().__init__(); self.links=[]; self.a=None
 def handle_starttag(self,t,attrs):
  if t=="a":
   d=dict(attrs); self.a={"href":d.get("href",""),"text":""}
 def handle_data(self,d):
  if self.a is not None:self.a["text"]+=" "+" ".join(d.split())
 def handle_endtag(self,t):
  if t=="a" and self.a is not None:
   self.links.append(self.a); self.a=None

for host in HOSTS:
 try:
  print("DNS",host,sorted(set(x[4][0] for x in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM))))
 except Exception as exc: print("DNS_FAILED",host,repr(exc))

for url in PAGES+[KNOWN_PDF]:
 print("\nURL",url)
 try:
  req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0 (compatible; TenderHub/1.0)","Accept":"text/html,application/pdf,*/*","Accept-Language":"ar,en;q=0.8"})
  with urllib.request.urlopen(req,timeout=35) as response:
   body=response.read(250000)
   ctype=response.headers.get("Content-Type","")
   print("HTTP_OK",response.status,"type",ctype,"bytes_read",len(body),"final",response.geturl())
  if "pdf" in ctype.lower() or body.startswith(b"%PDF"):
   print("PDF_OK",body[:8]); continue
  html=body.decode("utf-8","replace")
  print("TITLE",re.findall(r"<title[^>]*>(.*?)</title>",html,re.I|re.S)[:1])
  parser=Links();parser.feed(html)
  found=[x for x in parser.links if any(k in (x["href"]+" "+x["text"]).lower() for k in ("tender","eb_tenders","عطاء","مناقصة","procurement"))]
  for x in found[:80]: print("LINK",x["text"][:120],x["href"][:500])
  scripts=re.findall(r'<script[^>]+src=["\']([^"\']+)',html,re.I)
  print("SCRIPTS",scripts[:25])
  for marker in ("EB_Tenders","Root_Storage","Tenders","عطاء","api/"):
   print("MARK",marker,html.lower().count(marker.lower()))
 except Exception as exc:
  print("FETCH_FAILED",repr(exc))
