#!/usr/bin/env python3
"""Read-only connectivity/structure probe for a public Jordan tender index."""
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from html.parser import HTMLParser
import json, re

BASE="https://tenderdaleel.com/app"
QUERY={"active":"1","country":"JO","lang":"en","page":"1","sort":"deadline_asc","source":"joneps"}

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.text=[]; self.attrs=[]; self.cards=[]; self.card=None; self.depth=0; self.anchor=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="article" and "mc-row" in (a.get("class") or "").split():
            self.card={"id":a.get("data-tender-id",""),"text":"","links":[]}; self.depth=1
        elif self.card is not None and tag=="div": self.depth+=1
        if tag=="a":
            self.anchor={"href":a.get("href",""),"text":""}
        if any(k.startswith("data-") for k in a): self.attrs.append({"tag":tag,"attrs":{k:v for k,v in a.items() if k.startswith("data-") or k=="class"}})
    def handle_data(self,data):
        x=" ".join(data.split())
        if x:
            self.text.append(x)
            if self.card is not None: self.card["text"]=(self.card["text"]+" "+x).strip()
            if self.anchor is not None: self.anchor["text"]=(self.anchor["text"]+" "+x).strip()
    def handle_endtag(self,tag):
        if tag=="a" and self.anchor is not None:
            if self.card is not None:self.card["links"].append(self.anchor)
            self.links.append(self.anchor); self.anchor=None
        elif tag=="div" and self.card is not None:
            self.depth-=1
        elif tag=="article" and self.card is not None:
            self.cards.append(self.card);self.card=None;self.depth=0

def main():
    url=BASE+"?"+urlencode(QUERY)
    req=Request(url,headers={"User-Agent":"TenderHub public index diagnostic/1.0","Accept":"text/html"})
    with urlopen(req,timeout=45) as r:
        body=r.read().decode("utf-8","replace")
        status=r.status; final=r.geturl()
    p=P();p.feed(body)
    details=[]
    for card in p.cards[:3]:
        if not card["links"]: continue
        detail_url="https://tenderdaleel.com"+card["links"][0]["href"]
        req=Request(detail_url,headers={"User-Agent":"TenderHub public index diagnostic/1.0","Accept":"text/html"})
        with urlopen(req,timeout=30) as r: detail_body=r.read().decode("utf-8","replace")
        q=P();q.feed(detail_body)
        schema=re.findall(r'<script[^>]+type=["\\\\']application/ld\\\\+json["\\\\'][^>]*>(.*?)</script>',detail_body,re.I|re.S)
        details.append({"detail_url":detail_url,"status":200,"title":re.findall(r"<title[^>]*>(.*?)</title>",detail_body,re.I|re.S)[:1],"schema":schema[:2],"text":q.text[:120],"links":[x for x in q.links if "joneps.gov.jo" in x.get("href","")]})
    result={"url":url,"final_url":final,"status":status,"bytes":len(body.encode()),"title":re.findall(r"<title[^>]*>(.*?)</title>",body,re.I|re.S)[:1],"joneps_refs":re.findall(r"JONEPS\\s+([0-9]{10}-[0-9]{2})",body)[:30],"page_markers":re.findall(r"page=([0-9]+)",body)[:20],"links":p.links[:100],"cards":p.cards[:25],"data_attrs":p.attrs[:100],"text_sample":p.text[:180],"details":details}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if status!=200 or not p.cards: raise SystemExit("Index page did not expose tender cards")

if __name__=="__main__": main()
