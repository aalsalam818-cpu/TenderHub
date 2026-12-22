"""Read-only discovery probe for additional official Jordan tender portals.
This probe never writes tender data and never changes existing source adapters.
"""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urljoin
import json, re
from datetime import datetime, timezone

SOURCES = {
    "GTD current tenders": [
        "https://www.gtd.gov.jo/ar/tenders/new",
        "https://www.gtd.gov.jo/default/ar",
    ],
    "Ministry of Water and Irrigation": [
        "https://www.mwi.gov.jo/AR/Modules/tenders",
    ],
    "Greater Amman Municipality tenders": [
        "https://www.gamtenders.gov.jo/localtenders.aspx",
        "https://www.gamtenders.gov.jo/internationaltenders.aspx",
        "https://www.gamtenders.gov.jo/",
    ],
    "Aqaba Development Corporation procurement": [
        "https://www.adc.jo/procurement-tenders",
    ],
}

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.a=None; self.title=False; self.title_text=""
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="a": self.a={"href":a.get("href",""),"text":""}
        if tag=="title": self.title=True
    def handle_data(self, data):
        value=" ".join(data.split())
        if self.a is not None and value: self.a["text"] += (" " if self.a["text"] else "")+value
        if self.title and value: self.title_text += (" " if self.title_text else "")+value
    def handle_endtag(self, tag):
        if tag=="a" and self.a is not None:
            if self.a["href"]: self.links.append(self.a)
            self.a=None
        if tag=="title": self.title=False

def probe(url):
    req=Request(url,headers={"User-Agent":"Mozilla/5.0 TenderHub read-only source discovery","Accept":"text/html,application/xhtml+xml","Accept-Language":"ar,en;q=0.8"})
    with urlopen(req,timeout=25) as response:
        raw=response.read(2_500_000)
        final=response.geturl(); status=response.status; ctype=response.headers.get("Content-Type","")
    html=raw.decode("utf-8","replace")
    parser=Links(); parser.feed(html)
    keywords=("عطاء","مناقصة","tender","procurement","شراء","توريد","إحالة","نتائج")
    relevant=[]
    seen=set()
    for link in parser.links:
        label=(link["text"]+" "+link["href"]).strip()
        if any(k in label.lower() for k in keywords):
            absolute=urljoin(final,link["href"])
            if absolute not in seen:
                seen.add(absolute); relevant.append({"text":link["text"][:180],"url":absolute})
    return {"url":url,"final_url":final,"http_status":status,"content_type":ctype,
            "bytes":len(raw),"title":parser.title_text,"tender_related_links":len(relevant),
            "sample_links":relevant[:35],
            "mentions_tender_terms":sum(html.lower().count(k) for k in ("tender","عطاء","مناقصة"))}

def main():
    report={"checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),"read_only":True,"sources":{}}
    for name, urls in SOURCES.items():
        attempts=[]
        for url in urls:
            try:
                attempts.append(probe(url))
                if attempts[-1]["http_status"]==200: break
            except Exception as exc:
                attempts.append({"url":url,"error":type(exc).__name__+": "+str(exc)[:240]})
        report["sources"][name]=attempts
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
