import json,re,sys,urllib.request,urllib.error,http.cookiejar
from urllib.parse import urlencode
from urllib.parse import urljoin
BASE="https://www.dubaipolice.gov.ae"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
cookies=http.cookiejar.CookieJar()
opener=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookies))
def get(url,accept="application/json,text/html,*/*"):
 req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":accept,"Accept-Language":"en-US,en;q=0.9","Referer":BASE+"/app/services/","Origin":BASE,"X-Requested-With":"XMLHttpRequest","Sec-Fetch-Mode":"cors","Sec-Fetch-Site":"same-origin"})
 try:
  with opener.open(req,timeout=12) as r:
   b=r.read(3_000_000).decode("utf-8","replace")
   return {"status":r.status,"url":r.geturl(),"body":b}
 except urllib.error.HTTPError as e:
  return {"status":e.code,"url":e.geturl(),"body":e.read(3000).decode("utf-8","replace")}
 except (urllib.error.URLError,TimeoutError,OSError) as e:
  return {"status":0,"url":url,"body":"NETWORK_ERROR: "+repr(e)}

def html_text(body):
 body=re.sub(r"<style[^>]*>.*?</style>|<script[^>]*>.*?</script>"," ",body,flags=re.I|re.S)
 body=re.sub(r"<img[^>]*>"," ",body,flags=re.I)
 return re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",body)).strip()[:1800]

home=get(BASE+"/app/services/")
bundles=re.findall(r'<script[^>]+src="([^"]+)"',home["body"],re.I)
bundle_url=next((urljoin(home["url"],x) for x in bundles if "assets/index-" in x),"")
bundle=get(bundle_url,"application/javascript,*/*") if bundle_url else {"status":0,"body":""}
js=bundle["body"]
api_context=[]
for m in list(re.finditer(r"/api/(?:home|menu|dp-services|dp-general-contents|dp-open-datas|dp-service-dashboards)",js,re.I))[:30]:
 api_context.append(re.sub(r"\s+"," ",js[max(0,m.start()-220):m.start()+350]))
routes=sorted(set(re.findall(r'/(?:api/)?(?:dp-[a-z-]+|public-tender|supplier-application)[A-Za-z0-9_./?=&%-]*',js,re.I)))
cms_contexts=[re.sub(r"\s+"," ",js[max(0,m.start()-250):m.start()+350]) for m in list(re.finditer(r"cmsUrl",js,re.I))[:30]]
base_contexts=[re.sub(r"\s+"," ",js[max(0,m.start()-500):m.start()+500]) for m in list(re.finditer(r"(?:_N|wN)\s*=",js))[:20]]
print("CMS_CONFIG",json.dumps(cms_contexts,ensure_ascii=False))
print("BASE_CONFIG",json.dumps(base_contexts,ensure_ascii=False))
print("BUNDLE",json.dumps({"status":bundle["status"],"url":bundle_url,"bytes":len(js),"routes":routes[:100],"contexts":api_context[:20]},ensure_ascii=False))
# Public frontend configuration resolved the API base to /dpcms.
CMS=BASE+"/dpcms"
checks=[
 ("api_header","/api/header",{"mode":"dp","locale":"en"}),
 ("api_menu","/api/menu",{"mode":"dp","locale":"en"}),
 ("api_home","/api/home",{"mode":"dp","locale":"en"}),
 ("dp_services_unfiltered","/api/dp-services",{"mode":"dp","locale":"en","pagination[pageSize]":"10"}),
 ("public_tender_service","/api/dp-services",{"mode":"dp","locale":"en","filters[url][$eq]":"/services/public-tender"}),
 ("public_tender_page","/api/dp-general-contents",{"mode":"dp","locale":"en","filters[url][$eq]":"/services/public-tender"}),
 ("service_dashboard","/api/dp-service-dashboards",{"mode":"dp","locale":"en","filters[name][$eq]":"public-tender"}),
 ("open_data_catalogue","/api/dp-open-datas",{"mode":"dp","locale":"en","pagination[pageSize]":"100"}),
]
for label,path,params in checks:
 url=CMS+path+"?"+urlencode(params)
 result=get(url)
 print("CMS_ENDPOINT",json.dumps({"name":label,"status":result["status"],"url":result["url"],"bytes":len(result["body"]),"title":re.search(r"<title[^>]*>(.*?)</title>",result["body"],re.I|re.S).group(1).strip() if re.search(r"<title[^>]*>(.*?)</title>",result["body"],re.I|re.S) else "", "text":html_text(result["body"]),"cookies":len(cookies)},ensure_ascii=False))
# A minimal, read-only retry checks whether the WAF rejection is triggered by
# query parameters or by the public collection paths themselves. No auth or evasion.
for path in ["/api/dp-services","/api/dp-general-contents","/api/dp-service-dashboards","/api/dp-open-datas"]:
 for suffix in ["","?locale=en"]:
  result=get(CMS+path+suffix)
  print("CMS_MINIMAL_ENDPOINT",json.dumps({"path":path,"query":suffix,"status":result["status"],"bytes":len(result["body"]),"title":re.search(r"<title[^>]*>(.*?)</title>",result["body"],re.I|re.S).group(1).strip() if re.search(r"<title[^>]*>(.*?)</title>",result["body"],re.I|re.S) else "", "text":html_text(result["body"])},ensure_ascii=False))
# Parse the unfiltered public services catalogue and test only direct public
# document URLs for entries whose own metadata mentions suppliers or tenders.
catalogue=get(CMS+"/api/dp-services")
try:
 payload=json.loads(catalogue["body"])
 rows=payload.get("data",[]) if isinstance(payload,dict) else []
 matches=[x for x in rows if re.search(r"supplier|tender|procurement",json.dumps(x,ensure_ascii=False),re.I)]
 print("CMS_SERVICE_CATALOGUE",json.dumps({"status":catalogue["status"],"count":len(rows),"matches":[{k:x.get(k) for k in ["id","documentId","name","url","serviceKey","updatedAt","action","portalLogin","uaePassLogin"]} for x in matches]},ensure_ascii=False))
 for x in matches:
  for key in [x.get("documentId"),str(x.get("id")) if x.get("id") is not None else None]:
   if key:
    detail=get(CMS+"/api/dp-services/"+key)
    print("CMS_SERVICE_DETAIL",json.dumps({"key":key,"status":detail["status"],"bytes":len(detail["body"]),"text":html_text(detail["body"])},ensure_ascii=False))
except Exception as e:
 print("CMS_SERVICE_CATALOGUE_PARSE_ERROR",repr(e))
print("DUBAI_POLICE_CMS_CHECK_DONE")
sys.exit(0)
paths=[
 "/api/dp-services","/api/dp-services/","/api/dp-general-contents","/api/dp-open-datas",
 "/api/dp-service-dashboards","/api/menu","/api/home","/services/public-tender",
 "/app/api/dp-services","/app/api/dp-general-contents","/app/api/dp-open-datas",
 "/app/api/dp-service-dashboards","/app/api/home","/app/api/menu","/app/services/public-tender",
 "/api/main/custom/content-type-data/dp-general-sub-content-page"
]
for path in paths:
 r=get(BASE+path)
 body=r["body"]
 print("ENDPOINT",json.dumps({"path":path,"status":r["status"],"final":r["url"],"bytes":len(body),
  "content_type":("json" if body.lstrip().startswith(("{","[")) else "html/text"),
  "sample":re.sub(r"\s+"," ",body[:1800])[:1400]},ensure_ascii=False))
print("DUBAI_POLICE_API_PROBE_DONE")
