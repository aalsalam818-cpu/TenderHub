"""Read-only test of the GET request used by Abu Dhabi's official frontend."""
import http.cookiejar, json, re, urllib.parse, urllib.request
PAGE="https://supplier.adgpg.gov.ae/pages/tender-list.html"
SCRIPT="https://supplier.adgpg.gov.ae/assets/js/page.tenderlist.js"
API="https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
HEADERS={"User-Agent":UA,"Accept":"application/json, text/plain, */*","Origin":"https://supplier.adgpg.gov.ae","Referer":PAGE}
def read(opener,req,limit=20000):
    try:
        with opener.open(req,timeout=20) as r:
            return r.status,r.headers.get("Content-Type",""),r.read(limit).decode("utf-8","replace")
    except Exception as e:
        return getattr(e,"code",0),"",e.read(limit).decode("utf-8","replace") if hasattr(e,"read") else str(e)
def main():
    jar=http.cookiejar.CookieJar()
    op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    _,_,_=read(op,urllib.request.Request(PAGE,headers={"User-Agent":UA}))
    ss,st,js=read(op,urllib.request.Request(SCRIPT,headers={"User-Agent":UA}))
    m=re.search(r"async fetcher\(\)\s*\{[\s\S]{0,2500}?\n\s*\},",js)
    fields={"status":"OPEN","offset":"0","limit":"10","Category":"","Entity":"","Sorting":"LAST_CREATED","DueDate":"","Name":""}
    url=API+"?"+urllib.parse.urlencode(fields)
    status,ctype,body=read(op,urllib.request.Request(url,headers=HEADERS,method="GET"))
    print(json.dumps({"script_status":ss,"frontend_fetcher":m.group(0) if m else "not found","get_url":url,"get_status":status,"get_content_type":ctype,"get_body":body[:15000],"cookie_names":sorted({c.name for c in jar})},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
