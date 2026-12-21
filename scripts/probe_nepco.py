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
