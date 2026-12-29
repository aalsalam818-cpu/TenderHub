"""Read-only deeper discovery for Dubai public procurement portals."""
import json, re, urllib.request, urllib.error
from http.cookiejar import CookieJar
from urllib.request import build_opener, HTTPCookieProcessor

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36 TenderHub/1.0"

def get(opener, url, referer=None, accept="text/html,application/xhtml+xml,*/*"):
    headers={"User-Agent":UA,"Accept":accept,"Accept-Language":"en-US,en;q=0.9,ar;q=0.8"}
    if referer: headers["Referer"]=referer
    req=urllib.request.Request(url,headers=headers)
    try:
        with opener.open(req,timeout=25) as r:
            raw=r.read(5_000_000)
            return {"status":r.status,"url":r.geturl(),"body":raw.decode("utf-8","replace"),"headers":dict(r.headers)}
    except urllib.error.HTTPError as e:
        raw=e.read(3000)
        return {"status":e.code,"url":e.geturl(),"body":raw.decode("utf-8","replace"),"headers":dict(e.headers)}

def main():
    # eSupply: use the official home page to establish guest cookies, then try
    # the exact public-opportunities route with all guest parameters advertised
    # by the official page. Never attempt supplier authentication.
    jar=CookieJar()
    op=build_opener(HTTPCookieProcessor(jar))
    home=get(op,"https://esupply.dubai.gov.ae/web/")
    print("ESUPPLY_HOME",json.dumps({"status":home["status"],"url":home["url"],"cookies":len(list(jar))}))
    base="https://esupply.dubai.gov.ae/esop/guest/go/public/opportunity/current"
    variants=[
      base+"?locale=en_GB&customLoginPage=%2Fesupply%2Fweb%2Findex.html&customGuest=",
      base+"?customGuest=&locale=en_GB&customLoginPage=%2Fesupply%2Fweb%2Findex.html",
      base+"?locale=en_GB&customLoginPage=/esupply/web/index.html",
    ]
    for n,url in enumerate(variants,1):
        result=get(op,url,"https://esupply.dubai.gov.ae/web/")
        body=result["body"]
        title=re.search(r"<title[^>]*>(.*?)</title>",body,re.I|re.S)
        print("ESUPPLY_GUEST",n,json.dumps({"status":result["status"],"url":result["url"],"title":re.sub(r"\\s+"," ",title.group(1)).strip() if title else "",
          "bytes":len(body),"body_sample":re.sub(r"\\s+"," ",body[:2500])[:1800]},ensure_ascii=False))

    # Digital Dubai's official tender page embeds a supplier application frame.
    dd=get(op,"https://www.digitaldubai.ae/tenders")
    frames=re.findall(r"<iframe\\b[^>]*>",dd["body"],re.I)
    print("DIGITAL_DUBAI",json.dumps({"status":dd["status"],"iframes":frames[:15]},ensure_ascii=False))
    for tag in frames:
        src=re.search(r"src=[\"']([^\"']+)",tag,re.I)
        if src:
            from urllib.parse import urljoin
            frame_url=urljoin(dd["url"],src.group(1))
            fr=get(op,frame_url,dd["url"])
            print("DIGITAL_DUBAI_FRAME",json.dumps({"url":fr["url"],"status":fr["status"],"bytes":len(fr["body"]),
              "sample":re.sub(r"\\s+"," ",fr["body"][:3500])[:2500]},ensure_ascii=False))

    # Dubai Police service app is a JS SPA. Inspect only its public bundle for
    # documented public routes; do not call authenticated APIs or submit forms.
    dp=get(op,"https://www.dubaipolice.gov.ae/app/services/")
    bundles=re.findall(r'<script[^>]+src=[\"']([^\"']+)',dp["body"],re.I)
    candidates=[x for x in bundles if "assets/index-" in x or "app/" in x]
    from urllib.parse import urljoin
    for bundle in candidates[:8]:
        url=urljoin(dp["url"],bundle)
        js=get(op,url,dp["url"],"application/javascript,*/*")
        body=js["body"]
        routes=sorted(set(re.findall(r"""(?:https?://[^\\\"'\\s<>]+|/[A-Za-z0-9_./?=&%-]*(?:tender|supplier|procure|service)[A-Za-z0-9_./?=&%-]*)""",body,re.I)))
        terms=[]
        for word in ("supplier","tender","procurement","api/"):
            positions=[m.start() for m in re.finditer(word,body,re.I)][:5]
            for pos in positions:
                terms.append(re.sub(r"\\s+"," ",body[max(0,pos-100):pos+220]))
        print("DUBAI_POLICE_BUNDLE",json.dumps({"url":url,"status":js["status"],"bytes":len(body),"routes":routes[:100],"contexts":terms[:20]},ensure_ascii=False))
    print("DUBAI_DETAIL_PROBE_DONE")

if __name__=="__main__": main()
