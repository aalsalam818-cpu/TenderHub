"""Read-only diagnostic: capture API response headers before reading a bounded body."""
import json, socket, time, urllib.parse, urllib.request
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
PAGE="https://supplier.adgpg.gov.ae/pages/tender-list.html"
BASES=[
 "https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List",
 "https://adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List",
 "https://supplier.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List",
]
def probe(url, method="POST", limit="1"):
    fields={"status":"OPEN","offset":"0","limit":limit,"Category":"","Entity":"","Sorting":"LAST_CREATED","DueDate":"","Name":""}
    data=urllib.parse.urlencode(fields).encode() if method=="POST" else None
    if method=="GET": url += "?"+urllib.parse.urlencode(fields)
    headers={"User-Agent":UA,"Accept":"application/json, text/plain, */*","Origin":"https://supplier.adgpg.gov.ae","Referer":PAGE,"Content-Type":"application/x-www-form-urlencoded;charset=UTF-8"}
    req=urllib.request.Request(url,data=data,headers=headers,method=method)
    started=time.monotonic()
    try:
        with urllib.request.urlopen(req,timeout=18) as r:
            meta={"status":r.status,"final_url":r.geturl(),"headers":dict(r.headers.items()),"elapsed_before_body":round(time.monotonic()-started,2)}
            try: meta["first_4096"]=r.read(4096).decode("utf-8","replace")
            except Exception as e: meta["body_read_error"]=repr(e)
            return meta
    except Exception as e:
        return {"error":repr(e),"status":getattr(e,"code",None),"url":getattr(e,"url",url),"elapsed":round(time.monotonic()-started,2)}
def main():
    out={}
    for base in BASES:
        out[base]={"post_limit_1":probe(base,"POST","1")}
    out["official_get_limit_1"]=probe(BASES[0],"GET","1")
    detail="https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/Details/1462134?recommendedLimit=3"
    out["detail_get"]=probe(detail,"GET")
    try: out["dns"]={h:sorted({x[4][0] for x in socket.getaddrinfo(h,443,type=socket.SOCK_STREAM)}) for h in ["www.adgpg.gov.ae","adgpg.gov.ae","supplier.adgpg.gov.ae"]}
    except Exception as e: out["dns_error"]=repr(e)
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
