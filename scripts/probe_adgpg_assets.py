import json, re, urllib.request, urllib.parse

BASE = "https://supplier.adgpg.gov.ae"
URL = BASE + "/pages/tender-list.html"
HEADERS = {"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36","Accept":"text/html,application/xhtml+xml"}
def get(url):
    req=urllib.request.Request(url,headers=HEADERS)
    with urllib.request.urlopen(req,timeout=25) as r:
        return r.status,r.geturl(),r.headers.get("Content-Type",""),r.read(5_000_000).decode("utf-8","replace")
status,final,ctype,html=get(URL)
scripts=re.findall(r'<script[^>]+src=["\']([^"\']+)',html,re.I)
links=[]
for src in scripts:
    u=urllib.parse.urljoin(final,src)
    try:
        st,fu,ct,js=get(u)
        hits=[]
        for token in ("SCAPI","Tender/List","Tender/Details","TenderCount","TenderList","fetch(","axios","XMLHttpRequest","graphql","api/"):
            for m in list(re.finditer(re.escape(token),js,re.I))[:12]:
                hits.append({"token":token,"snippet":js[max(0,m.start()-180):min(len(js),m.end()+360)]})
        if hits or "tender" in src.lower() or "api" in src.lower():
            links.append({"src":u,"status":st,"content_type":ct,"length":len(js),"hits":hits[:80]})
    except Exception as e:
        links.append({"src":u,"error":str(e)})
print("ASSET_PROBE="+json.dumps({"page_status":status,"final_url":final,"content_type":ctype,"script_count":len(scripts),"scripts":links},ensure_ascii=False))
