"""Compare the official Abu Dhabi portal's GET contract with the existing client request."""
import http.cookiejar, json, re, urllib.parse, urllib.request

PAGE="https://supplier.adgpg.gov.ae/pages/tender-list.html"
SCRIPT="https://supplier.adgpg.gov.ae/assets/js/page.tenderlist.js"
API="https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
HEADERS={"User-Agent":UA,"Accept":"application/json, text/plain, */*","Origin":"https://supplier.adgpg.gov.ae","Referer":PAGE}

def read(opener, req, limit=100000):
    try:
        with opener.open(req,timeout=40) as r:
            return r.status,r.headers.get("Content-Type",""),r.read(limit).decode("utf-8","replace")
    except Exception as e:
        return getattr(e,"code",0), "", e.read(limit).decode("utf-8","replace") if hasattr(e,"read") else str(e)

def main():
    jar=http.cookiejar.CookieJar()
    op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    page_req=urllib.request.Request(PAGE,headers={"User-Agent":UA})
    page_status,page_type,page_body=read(op,page_req)
    script_status,script_type,script_body=read(op,urllib.request.Request(SCRIPT,headers={"User-Agent":UA}))
    m=re.search(r"async fetcher\\(\\)\\s*\\{([\\s\\S]*?)\\n\\s*\\},",script_body)
    fetcher=m.group(0) if m else "fetcher source not found"
    params={"status":"OPEN","offset":"0","limit":"10","Category":"","Entity":"","Sorting":"LAST_CREATED","DueDate":"","Name":""}
    query=urllib.parse.urlencode(params)
    get_req=urllib.request.Request(API+"?"+query,headers=HEADERS,method="GET")
    get_status,get_type,get_body=read(op,get_req,20000)
    post_req=urllib.request.Request(API,data=query.encode(),headers={**HEADERS,"Content-Type":"application/x-www-form-urlencoded;charset=UTF-8"},method="POST")
    post_status,post_type,post_body=read(op,post_req,20000)
    report={"portal":{"status":page_status,"content_type":page_type},"script":{"status":script_status,"content_type":script_type,"fetcher":fetcher[:4000]},"cookie_names":sorted({c.name for c in jar}),"official_frontend_style_get":{"status":get_status,"content_type":get_type,"body":get_body[:12000]},"old_post_style":{"status":post_status,"content_type":post_type,"body":post_body[:3000]}}
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
