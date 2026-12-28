"""Read-only diagnostic of the documented production API and CSP-listed beta hosts."""
import json,time,urllib.parse,urllib.request
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
PAGE="https://supplier.adgpg.gov.ae/pages/tender-list.html"
PATH="/SCAPI/ADGEs/AlMaqtaa/Tender/List"
HOSTS=["https://beta.adgpg.gov.ae","https://www.beta.adgpg.gov.ae"]
def probe(base):
    url=base+PATH
    data=urllib.parse.urlencode({"status":"OPEN","offset":"0","limit":"1","Category":"","Entity":"","Sorting":"LAST_CREATED","DueDate":"","Name":""}).encode()
    headers={"User-Agent":UA,"Accept":"application/json, text/plain, */*","Origin":"https://supplier.adgpg.gov.ae","Referer":PAGE,"Content-Type":"application/x-www-form-urlencoded;charset=UTF-8"}
    req=urllib.request.Request(url,data=data,headers=headers,method="POST")
    start=time.monotonic()
    try:
        with urllib.request.urlopen(req,timeout=12) as r:
            result={"status":r.status,"final_url":r.geturl(),"content_type":r.headers.get("Content-Type"),"elapsed":round(time.monotonic()-start,2)}
            try: result["body_prefix"]=r.read(2500).decode("utf-8","replace")
            except Exception as e: result["body_read_error"]=repr(e)
            return result
    except Exception as e:
        return {"error":repr(e),"status":getattr(e,"code",None),"url":getattr(e,"url",url),"elapsed":round(time.monotonic()-start,2)}
print(json.dumps({host:probe(host) for host in HOSTS},ensure_ascii=False,indent=2))
