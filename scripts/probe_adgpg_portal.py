"""Read-only discovery of the public Abu Dhabi supplier portal's frontend API contract."""
import json, re, urllib.parse, urllib.request, http.cookiejar

BASE = "https://supplier.adgpg.gov.ae"
PAGE = BASE + "/pages/tender-list.html"
API = "https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"

def get(opener, url, limit=2_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/javascript,*/*"})
    try:
        with opener.open(req, timeout=6) as r:
            return r.status, r.geturl(), r.headers.get("Content-Type",""), r.read(limit)
    except Exception as e:
        return getattr(e,"code",0), getattr(e,"url",url), "", (e.read(5000) if hasattr(e,"read") else str(e).encode())

def main():
    jar = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    status, final, ctype, body = get(op, PAGE)
    html = body.decode("utf-8","replace")
    scripts = re.findall(r"""<script[^>]+src=["']([^"']+)""", html, re.I)
    found=[]
    for src in scripts[:10]:
        url=urllib.parse.urljoin(PAGE,src)
        st, fu, ct, raw=get(op,url)
        js=raw.decode("utf-8","replace")
        for needle in ("SCAPI","AlMaqtaa","Tender/List","Tender/Details","TenderCount","DueDate","LAST_CREATED"):
            for m in list(re.finditer(re.escape(needle),js,re.I))[:8]:
                found.append({"script":fu,"status":st,"needle":needle,"context":js[max(0,m.start()-350):m.end()+650]})
    fields={"status":"OPEN","offset":"0","limit":"10","Category":"","Entity":"","Sorting":"LAST_CREATED","DueDate":"","Name":""}
    data=urllib.parse.urlencode(fields).encode()
    headers={"User-Agent":UA,"Accept":"application/json, text/plain, */*","Content-Type":"application/x-www-form-urlencoded;charset=UTF-8","Origin":BASE,"Referer":PAGE}
    req=urllib.request.Request(API,data=data,headers=headers,method="POST")
    try:
        with urllib.request.urlopen(req,timeout=35) as r:
            api_status=r.status; api_body=r.read(20000).decode("utf-8","replace")
    except Exception as e:
        api_status=getattr(e,"code",0); api_body=e.read(20000).decode("utf-8","replace") if hasattr(e,"read") else str(e)
    print(json.dumps({"page":{"status":status,"url":final,"type":ctype,"bytes":len(body),"script_count":len(scripts),"script_paths":scripts},"cookies":sorted({c.name for c in jar}),"api_probe":{"status":api_status,"body":api_body[:5000]},"frontend_api_evidence":found[:80]},ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
