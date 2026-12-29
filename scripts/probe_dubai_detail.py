"""Read-only deeper discovery for Dubai public procurement portals."""
import json, re, urllib.request, urllib.error, urllib.parse, html
from http.cookiejar import CookieJar
from urllib.request import build_opener, HTTPCookieProcessor
from urllib.parse import urljoin

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36 TenderHub/1.0"

def get(opener, url, referer=None, accept="text/html,application/xhtml+xml,*/*"):
    headers={"User-Agent":UA,"Accept":accept,"Accept-Language":"en-US,en;q=0.9,ar;q=0.8"}
    if referer:
        headers["Referer"]=referer
    req=urllib.request.Request(url,headers=headers)
    try:
        with opener.open(req,timeout=25) as r:
            raw=r.read(5_000_000)
            return {"status":r.status,"url":r.geturl(),"body":raw.decode("utf-8","replace")}
    except urllib.error.HTTPError as e:
        raw=e.read(3000)
        return {"status":e.code,"url":e.geturl(),"body":raw.decode("utf-8","replace")}

def main():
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
        class TableRows(__import__("html.parser",fromlist=["HTMLParser"]).HTMLParser):
            def __init__(self):
                super().__init__(); self.rows=[]; self.row=None; self.cell=None; self.text=[]
            def handle_starttag(self,tag,attrs):
                if tag=="tr": self.row=[]
                elif tag in ("td","th") and self.row is not None: self.cell=""
            def handle_data(self,data):
                value=" ".join(data.split())
                if value:
                    self.text.append(value)
                    if self.cell is not None: self.cell=(self.cell+" "+value).strip()
            def handle_endtag(self,tag):
                if tag in ("td","th") and self.cell is not None:
                    self.row.append(self.cell); self.cell=None
                elif tag=="tr" and self.row is not None:
                    if any(self.row): self.rows.append(self.row)
                    self.row=None
        parser=TableRows(); parser.feed(body)
        tender_context=[]
        for match in list(re.finditer(r"(?i)(?:opportunity|tender|closing date|submission deadline|rfq|rfi)",body))[:35]:
            tender_context.append(re.sub(r"\s+"," ",body[max(0,match.start()-140):match.start()+260]))
        print("ESUPPLY_GUEST",n,json.dumps({"status":result["status"],"url":result["url"],
          "title":re.sub(r"\s+"," ",title.group(1)).strip() if title else "",
          "bytes":len(body),"table_rows":len(parser.rows),"sample_rows":parser.rows[:35],
          "visible_text":parser.text[:250],"tender_context":tender_context[:25],
          "body_sample":re.sub(r"\s+"," ",body[:1200])[:1000]},ensure_ascii=False))

    # Extract official eSupply opportunity identities, pagination controls and
    # form state. This is still read-only and uses only the guest list page.
    first_url=variants[0]
    first=get(op,first_url,"https://esupply.dubai.gov.ae/web/")
    body=first["body"]
    form_match=re.search(r'<form\b[^>]*id=["\']OpportunityListManager["\'][^>]*>(.*?)</form>',body,re.I|re.S)
    form_body=form_match.group(1) if form_match else ""
    form_tag=re.search(r'<form\b[^>]*id=["\']OpportunityListManager["\'][^>]*>',body,re.I)
    form_action=re.search(r'action=["\']([^"\']+)',form_tag.group(0),re.I) if form_tag else None
    hidden=[]
    for tag in re.findall(r'<input\b[^>]*>',form_body,re.I):
        nm=re.search(r'name=["\']([^"\']+)',tag,re.I)
        val=re.search(r'value=["\']([^"\']*)',tag,re.I)
        typ=re.search(r'type=["\']([^"\']+)',tag,re.I)
        if nm and (not typ or typ.group(1).lower()=="hidden"):
            hidden.append((nm.group(1),val.group(1) if val else ""))
    detail_calls=re.findall(r'goToDetail\([^)]{1,200}\)',body,re.I)
    page_buttons=re.findall(r'<button\b[^>]*class=["\'][^"\']*PaginationButton[^"\']*["\'][^>]*>.*?</button>',body,re.I|re.S)
    total_match=re.search(r'class=["\']textB js-fullsize-cnt["\'][^>]*>(\d+)',body,re.I)
    print("ESUPPLY_STRUCTURE",json.dumps({"status":first["status"],"form_action":form_action.group(1) if form_action else "",
      "hidden_inputs":hidden[:100],"detail_calls":detail_calls[:20],
      "detail_call_count":len(detail_calls),"page_buttons":page_buttons[:8],
      "total_count":int(total_match.group(1)) if total_match else None},ensure_ascii=False))
    # Follow the official guest pagination POST exactly as the page's button does.
    form_url=urljoin(first["url"],form_action.group(1)) if form_action else first["url"]
    post_fields=[("filterEnabled","false"),("searchButtonPressed","true"),
                 ("opportunityListManager.pagerComponent.page","2"),("userAct","navigation")]
    post_req=urllib.request.Request(form_url,data=urllib.parse.urlencode(post_fields).encode("utf-8"),
      headers={"User-Agent":UA,"Accept":"text/html,application/xhtml+xml,*/*",
       "Content-Type":"application/x-www-form-urlencoded","Referer":first["url"],
       "Origin":"https://esupply.dubai.gov.ae"})
    with op.open(post_req,timeout=30) as response:
        page2_body=response.read(5_000_000).decode("utf-8","replace")
        page2_status=response.status
    page2_parser=TableRows(); page2_parser.feed(page2_body)
    def opportunity_ids(page_body):
        decoded=html.unescape(page_body)
        return re.findall(r"goToDetail\\(\\s*'([0-9]+)'\\s*,\\s*'([0-9]+)'\\s*\\)",decoded)
    ids1=opportunity_ids(body)
    ids2=opportunity_ids(page2_body)
    print("ESUPPLY_PAGE2",json.dumps({"status":page2_status,"table_rows":len(page2_parser.rows),
      "sample_rows":page2_parser.rows[:8],"last_rows":page2_parser.rows[-3:],
      "detail_ids":len(ids2),"unique_ids":len(set(x[0] for x in ids2)),
      "first_ids":ids2[:5],"total_list_rows":len(ids1)+len(ids2),
      "unique_all_ids":len(set(x[0] for x in ids1+ids2))},ensure_ascii=False))
    if ids1:
        detail_url=urljoin(first["url"],"/esop/toolkit/opportunity/current/"+ids1[0][0]+"/detail.si")
        detail=get(op,detail_url,first["url"])
        print("ESUPPLY_DETAIL_SAMPLE",json.dumps({"url":detail["url"],"status":detail["status"],
          "bytes":len(detail["body"]),"title":(re.search(r"<title[^>]*>(.*?)</title>",detail["body"],re.I|re.S).group(1)
          if re.search(r"<title[^>]*>(.*?)</title>",detail["body"],re.I|re.S) else ""),
          "contains_closing":bool(re.search(r"closing|deadline",detail["body"],re.I)),
          "sample":re.sub(r"\\s+"," ",detail["body"][:1600])[:1200]},ensure_ascii=False))
    
    dd=get(op,"https://www.digitaldubai.ae/tenders")
    frames=re.findall(r'<iframe\b[^>]*>',dd["body"],re.I)
    print("DIGITAL_DUBAI",json.dumps({"status":dd["status"],"iframes":frames[:15]},ensure_ascii=False))
    for tag in frames:
        src=re.search(r"""src=["']([^"']+)""",tag,re.I)
        if src:
            frame_url=urljoin(dd["url"],src.group(1))
            fr=get(op,frame_url,dd["url"])
            print("DIGITAL_DUBAI_FRAME",json.dumps({"url":fr["url"],"status":fr["status"],"bytes":len(fr["body"]),
              "sample":re.sub(r"\s+"," ",fr["body"][:3500])[:2500]},ensure_ascii=False))

    dp=get(op,"https://www.dubaipolice.gov.ae/app/services/")
    bundles=re.findall(r"""<script[^>]+src=["']([^"']+)""",dp["body"],re.I)
    candidates=[x for x in bundles if "assets/index-" in x or "app/" in x]
    for bundle in candidates[:8]:
        url=urljoin(dp["url"],bundle)
        js=get(op,url,dp["url"],"application/javascript,*/*")
        body=js["body"]
        routes=sorted(set(re.findall(r'/(?:[A-Za-z0-9_./?=&%-]*(?:tender|supplier|procure|service)[A-Za-z0-9_./?=&%-]*)',body,re.I)))
        terms=[]
        for word in ("supplier","tender","procurement","api/"):
            positions=[m.start() for m in re.finditer(word,body,re.I)][:5]
            for pos in positions:
                terms.append(re.sub(r"\s+"," ",body[max(0,pos-100):pos+220]))
        chunks=sorted(set(re.findall(r'assets/SupplierApplication-[A-Za-z0-9_-]+\.js',body)))
        print("DUBAI_POLICE_BUNDLE",json.dumps({"url":url,"status":js["status"],"bytes":len(body),
          "routes":routes[:100],"contexts":terms[:20],"supplier_chunks":chunks},ensure_ascii=False))
        for chunk in chunks[:3]:
            cu=urljoin(url,chunk)
            cj=get(op,cu,dp["url"],"application/javascript,*/*")
            cb=cj["body"]
            cr=sorted(set(re.findall(r'/(?:[A-Za-z0-9_./?=&%-]*(?:tender|supplier|procure|service)[A-Za-z0-9_./?=&%-]*)',cb,re.I)))
            print("DUBAI_POLICE_SUPPLIER_CHUNK",json.dumps({"url":cu,"status":cj["status"],"bytes":len(cb),"routes":cr[:100],
              "terms":[re.sub(r"\s+"," ",cb[max(0,m.start()-100):m.start()+220]) for m in list(re.finditer(r"supplier|tender|procurement",cb,re.I))[:15]]},ensure_ascii=False))
    print("DUBAI_DETAIL_PROBE_DONE")

if __name__=="__main__":
    main()
