import json,re,sys,urllib.request,urllib.error
from urllib.parse import urljoin
BASE="https://www.dubaipolice.gov.ae"
UA="Mozilla/5.0 TenderHub public procurement read-only probe/1.0"
def get(url,accept="application/json,text/html,*/*"):
 req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":accept,"Accept-Language":"en-US,en;q=0.9","Referer":BASE+"/app/services/","Origin":BASE})
 try:
  with urllib.request.urlopen(req,timeout=25) as r:
   b=r.read(3_000_000).decode("utf-8","replace")
   return {"status":r.status,"url":r.geturl(),"body":b}
 except urllib.error.HTTPError as e:
  return {"status":e.code,"url":e.geturl(),"body":e.read(3000).decode("utf-8","replace")}
 except (urllib.error.URLError,TimeoutError,OSError) as e:
  return {"status":0,"url":url,"body":"NETWORK_ERROR: "+repr(e)}
home=get(BASE+"/app/services/")
bundles=re.findall(r'<script[^>]+src="([^"]+)"',home["body"],re.I)
bundle_url=next((urljoin(home["url"],x) for x in bundles if "assets/index-" in x),"")
bundle=get(bundle_url,"application/javascript,*/*") if bundle_url else {"status":0,"body":""}
js=bundle["body"]
api_context=[]
for m in list(re.finditer(r"/api/(?:home|menu|dp-services|dp-general-contents|dp-open-datas|dp-service-dashboards)",js,re.I))[:30]:
 api_context.append(re.sub(r"\\s+"," ",js[max(0,m.start()-220):m.start()+350]))
routes=sorted(set(re.findall(r'/(?:api/)?(?:dp-[a-z-]+|public-tender|supplier-application)[A-Za-z0-9_./?=&%-]*',js,re.I)))
cms_contexts=[re.sub(r"\\s+"," ",js[max(0,m.start()-250):m.start()+350]) for m in list(re.finditer(r"cmsUrl",js,re.I))[:30]]\nbase_contexts=[re.sub(r"\\s+"," ",js[max(0,m.start()-500):m.start()+500]) for m in list(re.finditer(r"(?:const|let|var)\\s+_N\\s*=|(?:const|let|var)\\s+wN\\s*=",js))[:20]]
print("CMS_CONFIG",json.dumps(cms_contexts,ensure_ascii=False))\nprint("BASE_CONFIG",json.dumps(base_contexts,ensure_ascii=False))
sys.exit(0)  # collect the public CMS host before probing individual endpoints
print("BUNDLE",json.dumps({"status":bundle["status"],"url":bundle_url,"bytes":len(js),"routes":routes[:100],"contexts":api_context[:20]},ensure_ascii=False))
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
  "sample":re.sub(r"\\s+"," ",body[:1800])[:1400]},ensure_ascii=False))
print("DUBAI_POLICE_API_PROBE_DONE")
