"""Test Abu Dhabi's exact browser POST contract and supporting reference APIs."""
import http.cookiejar,json,re,urllib.parse,urllib.request
PAGE="https://supplier.adgpg.gov.ae/pages/tender-list.html"
COMMON="https://supplier.adgpg.gov.ae/assets/js/common.store.js"
TENDER="https://supplier.adgpg.gov.ae/assets/js/page.tenderlist.js"
API="https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List"
CATS="https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/Categories"
ENTITIES="https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/Entities"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
def fetch(op,url,data=None,headers=None,timeout=25,limit=15000):
    req=urllib.request.Request(url,data=data,headers=headers or {"User-Agent":UA},method="POST" if data is not None else "GET")
    try:
        with op.open(req,timeout=timeout) as r:
            return r.status,r.geturl(),r.headers.get("Content-Type",""),r.read(limit).decode("utf-8","replace")
    except Exception as e:
        return getattr(e,"code",0),getattr(e,"url",url),"",e.read(limit).decode("utf-8","replace") if hasattr(e,"read") else str(e)
def main():
    jar=http.cookiejar.CookieJar();op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    fetch(op,PAGE)
    cs,cu,ct,common=fetch(op,COMMON)
    ts,tu,tt,tender=fetch(op,TENDER)
    ci=common.find("tenderlistingurlvalue")
    fi=tender.find("async fetcher()")
    fields={"status":"OPEN","offset":"0","limit":"10","Category":"","Entity":"","Sorting":"LAST_CREATED","DueDate":"","Name":""}
    body=("&".join(k+"="+v for k,v in fields.items())).encode()
    headers={"User-Agent":UA,"Accept":"*/*","Content-Type":"application/x-www-form-urlencoded;charset=UTF-8","Origin":"https://supplier.adgpg.gov.ae","Referer":PAGE}
    ps,pu,pc,pb=fetch(op,API,body,headers,timeout=25)
    gs,gu,gc,gb=fetch(op,CATS,headers={"User-Agent":UA,"Accept":"application/json, text/plain, */*","Origin":"https://supplier.adgpg.gov.ae","Referer":PAGE},timeout=15)
    es,eu,ec,eb=fetch(op,ENTITIES,headers={"User-Agent":UA,"Accept":"application/json, text/plain, */*","Origin":"https://supplier.adgpg.gov.ae","Referer":PAGE},timeout=15)
    print(json.dumps({"common_store_status":cs,"common_store_fragment":common[max(0,ci-500):ci+1200] if ci>=0 else "not found","fetcher_source":tender[fi:fi+1800] if fi>=0 else "not found","listing_post":{"status":ps,"url":pu,"content_type":pc,"body":pb[:10000]},"categories_get":{"status":gs,"url":gu,"content_type":gc,"body":gb[:3000]},"entities_get":{"status":es,"url":eu,"content_type":ec,"body":eb[:3000]},"cookie_names":sorted({c.name for c in jar})},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
