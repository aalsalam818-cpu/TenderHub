"""Extract the exact fetch contract used by the official Abu Dhabi frontend."""
import json, urllib.request
PAGE="https://supplier.adgpg.gov.ae/pages/tender-list.html"
SCRIPT="https://supplier.adgpg.gov.ae/assets/js/page.tenderlist.js"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA})
    with urllib.request.urlopen(req,timeout=20) as r:
        return r.status,r.read(2_000_000).decode("utf-8","replace")
def main():
    ps,_=get(PAGE); ss,js=get(SCRIPT)
    i=js.find("async fetcher()")
    print(json.dumps({"portal_status":ps,"script_status":ss,"fetcher_index":i,"fetcher_source":js[i:i+3500] if i>=0 else "not found"},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
