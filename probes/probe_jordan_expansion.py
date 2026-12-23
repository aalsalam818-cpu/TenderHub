"""Read-only probe of additional official Jordan tender portals.
Fetches candidate pages concurrently with strict timeouts. Never writes production data.
"""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json, re

PAGES = {
    "GTD current tenders": ["https://www.gtd.gov.jo/ar/tenders/new", "https://www.gtd.gov.jo/default/ar"],
    "Ministry of Water and Irrigation": ["https://www.mwi.gov.jo/AR/Modules/tenders"],
    "Greater Amman Municipality": [
        "https://www.gamtenders.gov.jo/adlocaltenders.aspx",
        "https://www.gamtenders.gov.jo/adlocalentenders.aspx",
        "https://www.gamtenders.gov.jo/internationaltenders.aspx",
    ],
    "Aqaba Development Corporation": [
        "https://www.adc.jo/procurement-tenders",
        "https://adc.jo/procurement-tenders",
    ],
    "Ministry of Public Works and Housing": [
        "https://mpwh.gov.jo/AR/Modules/Tenders",
        "https://www.mpwh.gov.jo/Ar/Pages/gov_tender",
        "https://mpwh.gov.jo/AR/Pages/gov_tender",
    ],
    "Government Procurement Department": [
        "https://gpd.gov.jo/Default/En",
        "https://www.gpd.gov.jo/Default/En",
    ],
    "Jordan Petroleum Refinery": [
        "https://www.jopetrol.com.jo/AR/Modules/Tenders",
    ],
    "National Electric Power Company (NEPCO)": [
        "https://nepco.com.jo/Tenders.aspx",
    ],
}

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.a=None; self.in_title=False; self.title=""; self.text=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="a": self.a={"href":a.get("href",""),"text":""}
        if tag=="title": self.in_title=True
    def handle_data(self, data):
        value=" ".join(data.split())
        if not value: return
        self.text.append(value)
        if self.a is not None: self.a["text"] += (" " if self.a["text"] else "")+value
        if self.in_title: self.title += (" " if self.title else "")+value
    def handle_endtag(self, tag):
        if tag=="a" and self.a is not None:
            if self.a["href"]: self.links.append(self.a)
            self.a=None
        if tag=="title": self.in_title=False

def probe(item):
    source, url = item
    try:
        req=Request(url,headers={"User-Agent":"Mozilla/5.0 TenderHub official-source-check","Accept":"text/html,application/xhtml+xml","Accept-Language":"ar,en;q=0.8"})
        with urlopen(req,timeout=25) as response:
            raw=response.read(2_500_000); final=response.geturl(); status=response.status
            ctype=response.headers.get("Content-Type","")
        html=raw.decode("utf-8","replace"); p=PageParser(); p.feed(html)
        keywords=("عطاء","مناقصة","tender","procurement","شراء","توريد","إحالة","نتائج","deadline","آخر موعد")
        links=[]; seen=set()
        for a in p.links:
            label=(a["text"]+" "+a["href"]).strip()
            if any(k in label.lower() for k in keywords):
                absolute=urljoin(final,a["href"])
                if absolute not in seen:
                    seen.add(absolute); links.append({"text":a["text"][:160],"url":absolute})
        visible=" ".join(p.text)
        # Include a bounded text excerpt so tender numbers and closing dates can be verified.
        hits=[]
        for m in re.finditer(r"(?:مناقصة|عطاء|Tender|آخر موعد|Deadline|Tender No)",visible,re.I):
            hits.append(visible[max(0,m.start()-120):m.start()+360])
            if len(hits)>=24: break
        return {"source":source,"url":url,"final_url":final,"http_status":status,"content_type":ctype,
                "bytes":len(raw),"title":p.title,"tender_related_links":len(links),
                "sample_links":links[:35],"tender_text_samples":hits}
    except Exception as exc:
        return {"source":source,"url":url,"error":type(exc).__name__+": "+str(exc)[:220]}

def main():
    items=[(name,url) for name,urls in PAGES.items() for url in urls]
    results=[]
    with ThreadPoolExecutor(max_workers=7) as pool:
        futures=[pool.submit(probe,item) for item in items]
        for future in as_completed(futures): results.append(future.result())
    results.sort(key=lambda x:(x["source"],x["url"]))
    print(json.dumps({"checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
                      "read_only":True,"parallel":True,"timeout_seconds_per_page":25,
                      "pages":results},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
