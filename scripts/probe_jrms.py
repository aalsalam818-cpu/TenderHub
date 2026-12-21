import re
import urllib.request
from html.parser import HTMLParser

URLS = ["https://www.jrms.jaf.mil.jo/Tendersar.aspx", "https://jrms.jaf.mil.jo/Tendersar.aspx"]
html = None
for URL in URLS:
    try:
        req = urllib.request.Request(URL, headers={"User-Agent":"TenderHub/1.0"})
        with urllib.request.urlopen(req, timeout=45) as response:
            html = response.read().decode("utf-8", "replace")
            print("HTTP", response.status, "URL", response.geturl(), "BYTES", len(html))
            break
    except Exception as exc:
        print("HOST_FAILED", URL, repr(exc))
if html is None:
    raise RuntimeError("All official JRMS hostnames failed TLS/HTTP validation")
print("TITLE", re.findall(r"<title[^>]*>(.*?)</title>", html, re.I|re.S)[:1])
for marker in ("عطاء", "Tender", "إغلاق", "موعد", ".pdf", "Tenders/"):
    print("MARKER", marker, html.count(marker))
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.items=[]; self.a=None
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            d=dict(attrs); self.a={"href":d.get("href",""),"text":""}
    def handle_data(self, data):
        if self.a is not None: self.a["text"] += " " + " ".join(data.split())
    def handle_endtag(self, tag):
        if tag=="a" and self.a is not None:
            if self.a["href"] and ("tender" in self.a["href"].lower() or ".pdf" in self.a["href"].lower() or "عطاء" in self.a["text"]):
                self.items.append(self.a)
            self.a=None
p=Links(); p.feed(html)
print("MATCHING_LINKS", len(p.items))
for x in p.items[:60]: print("LINK", x["text"][:180], x["href"])
print("TEXT_SNIPPET", re.sub(r"\\s+"," ",re.sub(r"<[^>]+>"," ",html))[:5000])
