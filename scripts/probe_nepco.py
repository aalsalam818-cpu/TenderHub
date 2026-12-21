import re, urllib.request
from html.parser import HTMLParser
URL = "https://nepco.com.jo/Tenders.aspx"
req = urllib.request.Request(URL, headers={"User-Agent":"TenderHub/1.0 public tender index","Accept":"text/html"})
with urllib.request.urlopen(req, timeout=45) as r:
    html = r.read().decode("utf-8", "replace")
print("HTTP fetch OK; bytes:", len(html))
print("title:", re.search(r"<title[^>]*>(.*?)</title>", html, re.I|re.S).group(1).strip() if re.search(r"<title[^>]*>(.*?)</title>", html, re.I|re.S) else "missing")
for marker in ("عطاء رقم", "تاريخ الإغلاق", "Details", "تفاصيل"):
    print("MARKER", marker, "count", html.count(marker))
class Links(HTMLParser):
    def __init__(self): super().__init__(); self.a=None; self.items=[]
    def handle_starttag(self, tag, attrs):
        if tag=="a":
            d=dict(attrs); self.a={"href":d.get("href",""),"text":""}
    def handle_data(self, data):
        if self.a: self.a["text"] += " " + " ".join(data.split())
    def handle_endtag(self, tag):
        if tag=="a" and self.a is not None:
            if self.a["text"].strip(): self.items.append(self.a)
            self.a=None
p=Links(); p.feed(html)
for x in p.items:
    if any(k in x["text"] for k in ("تفاصيل","Details")):
        print("DETAIL_LINK", repr(x))
for m in list(re.finditer("عطاء رقم", html))[:4]:
    print("CARD_HTML", re.sub(r"\\s+"," ",html[max(0,m.start()-500):m.start()+1800])[:1800])

# Trigger probe with the repository-compatible workflow runner.

print("LISTING_SNIPPETS")
for m in list(re.finditer("تاريخ الإغلاق", html))[:3]:
    print(re.sub(r"\\s+"," ",html[max(0,m.start()-1100):m.start()+700])[:1800])
if p.items:
    from urllib.parse import urljoin
    detail_link=next(x for x in p.items if "TenderPage.aspx" in x["href"])
    detail_url=urljoin(URL,detail_link["href"])
    print("DETAIL_URL",detail_url)
    with urllib.request.urlopen(urllib.request.Request(detail_url,headers={"User-Agent":"TenderHub/1.0"}),timeout=45) as r:
        detail_html=r.read().decode("utf-8","replace")
    print("DETAIL_BYTES",len(detail_html))
    for marker in ("تعلن شركة الكهرباء الوطنية","آخر موعد","موعد أقصاه","عطاء رقم","2026/"):
        print("DETAIL_MARKER",marker,detail_html.count(marker))
    print("DETAIL_TEXT_SNIPPET",re.sub(r"<[^>]+>"," ",detail_html)[:3500])

m=re.search(r'<span id="ContentPlaceHolder1_tenders_tenderNo_0".*?</div>\\s*</div>\\s*</div>',html,re.S)
if m: print("FIRST_CARD_FULL",re.sub(r"\\s+"," ",m.group(0))[:5000])
m=re.search("موعد أقصاه",detail_html)
if m: print("DETAIL_DEADLINE_HTML",re.sub(r"\\s+"," ",detail_html[max(0,m.start()-1500):m.start()+1200])[:3000])
