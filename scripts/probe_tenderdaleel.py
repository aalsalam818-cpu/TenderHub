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
        super().__init__(); self.links=[]; self.text=[]; self.attrs=[]; self.stack=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="a": self.links.append({"href":a.get("href",""),"text":""})
        if any(k.startswith("data-") for k in a): self.attrs.append({"tag":tag,"attrs":{k:v for k,v in a.items() if k.startswith("data-") or k=="class"}})
    def handle_data(self,data):
        x=" ".join(data.split())
        if x:
            self.text.append(x)
            if self.links: self.links[-1]["text"]=(self.links[-1]["text"]+" "+x).strip()

def main():
    url=BASE+"?"+urlencode(QUERY)
    req=Request(url,headers={"User-Agent":"TenderHub public index diagnostic/1.0","Accept":"text/html"})
    with urlopen(req,timeout=45) as r:
        body=r.read().decode("utf-8","replace")
        status=r.status; final=r.geturl()
    p=P();p.feed(body)
    result={"url":url,"final_url":final,"status":status,"bytes":len(body.encode()),"title":re.findall(r"<title[^>]*>(.*?)</title>",body,re.I|re.S)[:1],"joneps_refs":re.findall(r"JONEPS\\s+([0-9]{10}-[0-9]{2})",body)[:30],"page_markers":re.findall(r"page=([0-9]+)",body)[:20],"links":p.links[:100],"data_attrs":p.attrs[:100],"text_sample":p.text[:180]}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if status!=200 or not result["joneps_refs"]: raise SystemExit("Index page did not expose JONEPS records")

if __name__=="__main__": main()
