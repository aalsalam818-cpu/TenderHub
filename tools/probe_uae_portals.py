"""Read-only discovery audit of official UAE procurement portals; no records are published."""
import json, re, datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlencode

SOURCES = [
 ("Federal DPP", "https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/"),
 ("Federal MOEI engineering tenders service", "https://www.moei.gov.ae/en/services/participate-in-engineering-project-tenders"),
 ("Federal MOEI tenders index", "https://www.moei.gov.ae/en/about-ministry/tenders"),
 ("Federal MOEI Arabic tenders index", "https://www.moei.gov.ae/ar/about-ministry/tenders"),
 ("UAE University public tenders", "https://eprocurement.uaeu.ac.ae/p_tenders.jsp"),
 ("UAE University eProcurement home", "https://eprocurement.uaeu.ac.ae/index.jsp"),
 ("RAK Municipality Reem projects and tenders", "https://reem.rak.ae/media-center/news-updates/projects-and-tenders/"),
 ("RAK Municipality news and updates", "https://reem.rak.ae/media-center/news-updates/"),
 ("Abu Dhabi ADGPG", "https://supplier.adgpg.gov.ae/pages/tender-list.html"),
 ("Dubai eSupply home", "https://esupply.dubai.gov.ae/web/"),
 ("Dubai Municipality tenders and biddings", "https://www.dm.gov.ae/municipality-business/tenders-biddings/"),
 ("Dubai Government procurement platforms", "https://www.dubai.ae/ar/government-procurement"),
 ("Dubai eSupply guest list", "https://esupply.dubai.gov.ae/esop/guest/go/public/opportunity/current?locale=en_GB&customLoginPage=%2Fesupply%2Fweb%2Findex.html&customGuest="),
 ("DEWA open tenders", "https://www.dewa.gov.ae/en/supplier/services/list-of-tender-documents"),
 ("Digital Dubai tenders", "https://www.digitaldubai.ae/tenders"),
 ("Sharjah SFD eProcurement home", "https://www.eprocurement.sfd.gov.ae/"),
 ("Sharjah SFD eProcurement login", "https://www.eprocurement.sfd.gov.ae/web/login.html"),
 ("Sharjah Airport tendering portal", "https://eprocurement.sharjahairport.ae/"),
 ("Sharjah Airport new supplier portal", "https://supplierregistration.sharjahairport.ae/"),
 ("Ajman DOF tenders and procurement", "https://www.ajmanded.ae/en/quick-links/tenders-and-procurement"),
 ("Ajman DOF portal", "https://ajmandof.ae/"),
 ("Ajman Tawreed tender details", "https://tawreed.ajman.ae/ords/r/tawreed_fusion/isupplier-dof109109/tender-details"),
 ("RAK Public Services RakSupply", "https://supply.rak.ae/"),
 ("RAK Department of Finance services", "https://finance.rak.ae/services"),
 ("Fujairah Public Works English", "https://pwad.fujairah.ae/en"),
 ("Fujairah Public Works tenders Arabic", "https://pwad.fujairah.ae/ar/tenders"),
 ("Fujairah Ports suppliers hub", "https://fujairahport.ae/e-services/suppliers-hub/"),
 ("Fujairah Municipality bids", "https://www.fujmun.gov.ae/bids.aspx?lang=en"),
 ("Fujairah Development Foundation contractor registration", "https://ffrd.fujairah.ae/ar/services/contractor-registration"),
 ("RAK Transport Authority contractors and suppliers", "https://www.rakta.gov.ae/contractors-suppliers-information/"),
 ("Umm Al Quwain government", "https://www.uaq.ae/"),
 ("Umm Al Quwain University tender announcements", "https://uaqu.ac.ae/Tender.aspx"),
 ("UAE official tendering and awarding guide", "https://u.ae/en/information-and-services/business/public-private-people-partnership/ppp/government-tendering-and-awarding"),
 ("Sharjah public current opportunities", "https://www.eprocurement.sfd.gov.ae/esop/guest/go/public/opportunity/current?locale=en_GB&customLoginPage=%2Fweb%2Flogin.html"),
 ("Ajman official active tenders", "https://ajmandof.ae/ar/tenders/"),
 ("Ajman official sample tender detail", "https://ajmandof.ae/ar/tenders/300000148653680"),
 ("RAK PSD Coupa public events", "https://supplier.coupahost.com/quotes/public_events?customer=psd_rak"),
 ("Fujairah Public Works Arabic home", "https://pwad.fujairah.ae/ar/"),
 ("Fujairah Ports suppliers hub", "https://fujairahport.ae/e-services/suppliers-hub/"),
 ("Umm Al Quwain unified services portal", "https://portal.uaq.ae/"),
]

class Page(HTMLParser):
 def __init__(self, base):
  super().__init__(convert_charrefs=True); self.base=base; self.title_on=False
  self.title=[]; self.text=[]; self.links=[]; self.anchor=None; self.scripts=[]; self.inline_scripts=[]; self.in_script=False; self.script_text=[]; self.asset_links=[]; self.hidden=0
 def handle_starttag(self, tag, attrs):
  a=dict(attrs)
  if tag in ("script","style"):
   self.hidden += 1
   return
  if tag=="title": self.title_on=True
  if tag=="script": self.in_script=True; self.script_text=[]
  if tag=="link" and a.get("href"): self.asset_links.append(urljoin(self.base,a["href"]))
  if tag=="a" and a.get("href"):
   self.anchor={"text":"","url":urljoin(self.base,a["href"])}; self.links.append(self.anchor)
  if tag=="script" and a.get("src"): self.scripts.append(urljoin(self.base,a["src"]))
 def handle_endtag(self, tag):
  if tag in ("script","style") and self.hidden:
   self.hidden -= 1
   return
  if tag=="title": self.title_on=False
  if tag=="script":
   if self.script_text: self.inline_scripts.append(" ".join(self.script_text)[:6000])
   self.in_script=False; self.script_text=[]
  if tag=="a": self.anchor=None
 def handle_data(self, data):
  if self.hidden:return
  v=" ".join(data.split())
  if not v:return
  if self.title_on:self.title.append(v)
  if self.in_script:self.script_text.append(v)
  if len(self.text)<12000:self.text.append(v)
  if self.anchor is not None:self.anchor["text"]=(self.anchor["text"]+" "+v).strip()

def inspect(source):
 name,url=source
 req=Request(url,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","Accept":"text/html,application/xhtml+xml,*/*"})
 try:
  with urlopen(req,timeout=25) as r:
   raw=r.read(5_000_000); final=r.geturl(); status=r.status; ctype=r.headers.get("Content-Type","")
  body=raw.decode("utf-8","replace")
  p=Page(final); p.feed(body)
  text=" ".join(p.text)
  terms=re.compile(r"tender|procurement|opportunit|rfq|bid|مناقصة|ممارسة|مشتريات|عطاء|مورد",re.I)
  contexts=[]
  for m in list(terms.finditer(text))[:25]:
   contexts.append(text[max(0,m.start()-100):m.start()+220])
  relevant_links=[x for x in p.links if terms.search(x["text"]+" "+x["url"])]
  deep_patterns = r"AM-NEG-1648|300000148653680|CSN\.eventId|public_events|eventId|Tender No|tender-result|opportunity|RFQ|tender|More Details|Bids Submission"
  deep_contexts=[re.sub(r"\s+"," ",body[max(0,m.start()-180):m.start()+520])
                 for m in list(re.finditer(deep_patterns,body,re.I))[:35]]
  return {"source":name,"requested_url":url,"final_url":final,"http_status":status,"content_type":ctype,"bytes":len(raw),
          "title":" ".join(p.title)[:250],"text_sample":text[:8000],"term_contexts":contexts,
          "html_contexts":deep_contexts,"relevant_links":relevant_links[:80],"all_links":p.links[:300],
          "form_tags":re.findall(r"<form\b[^>]*>",body,re.I)[:20],
          "input_tags":re.findall(r"<input\b[^>]*>",body,re.I)[:40],
          "select_tags":re.findall(r"<select\b[^>]*>",body,re.I)[:20],
          "tender_form_contexts":[re.sub(r"\s+"," ",body[max(0,m.start()-250):m.start()+700]) for m in list(re.finditer(r"Tender type|Search in Tenders|نوع المناقصة",body,re.I))[:10]],
          "moei_inline_tender_scripts":[re.sub(r"\s+"," ",body[m.start():m.start()+12000]) for m in list(re.finditer(r"""window\.addEventListener\(\s*['"]requirejsLoaded""",body,re.I))[:4]],
          "scripts":p.scripts[:50],"script_srcs_regex":[urljoin(final,u) for u in re.findall(r"<script[^>]+src=[\'\"]([^\'\"]+)",body,re.I)][:80],"inline_scripts":p.inline_scripts[:20],"asset_links":[u for u in p.asset_links if any(k in u.lower() for k in ("js","css","api","tender","opportun"))][:80]}
 except Exception as e:
  return {"source":name,"requested_url":url,"error":type(e).__name__,"message":str(e)[:500]}

def probe_moei_api():
 # The official MOEI tenders page calls this public JSON integration from its page script.
 base="https://www.moei.gov.ae"
 headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
  "Accept":"application/json, text/plain, */*","Content-Type":"application/json; charset=UTF-8",
  "Origin":base,"Referer":base+"/en/about-ministry/tenders"}
 out={"endpoint":base+"/api/PublicApi/GeIntegrationResult","requests":[]}
 for integration_id in (32,33):
  payload={"integrationId":integration_id,"itemId":"English"}
  try:
   req=Request(out["endpoint"],data=json.dumps(payload).encode(),headers=headers,method="POST")
   with urlopen(req,timeout=30) as r:
    raw=r.read(8_000_000).decode("utf-8","replace")
    parsed=json.loads(raw)
    item={"integration_id":integration_id,"http_status":r.status,"content_type":r.headers.get("Content-Type",""),
     "code":parsed.get("code"),"keys":list(parsed.keys()),"data_keys":list(parsed.get("data",{}).keys()) if isinstance(parsed.get("data"),dict) else [],
     "records":parsed.get("data",{}).get("Data",[]) if isinstance(parsed.get("data"),dict) else parsed.get("data"),
     "record_count":len(parsed.get("data",{}).get("Data",[])) if isinstance(parsed.get("data"),dict) and isinstance(parsed.get("data",{}).get("Data"),list) else None,
     "raw_sample":raw[:1200]}
    out["requests"].append(item)
  except Exception as e:
   out["requests"].append({"integration_id":integration_id,"error":type(e).__name__,"message":str(e)[:800]})
 for path in ("/App_themes/fg21009/ajax-templates/pages/tenders_en.html",
              "/App_themes/fg21009/ajax-templates/pages/tendersType_en.html"):
  try:
   with urlopen(Request(base+path,headers={"User-Agent":headers["User-Agent"]}),timeout=20) as r:
    out.setdefault("templates",[]).append({"url":r.geturl(),"status":r.status,"body":r.read(200_000).decode("utf-8","replace")[:12000]})
  except Exception as e:
   out.setdefault("templates",[]).append({"url":base+path,"error":type(e).__name__,"message":str(e)[:400]})
 return out

def main():
 with ThreadPoolExecutor(max_workers=10) as pool:
  results=list(pool.map(inspect,SOURCES))
 # Keep DEWA markup evidence separate so its parser can be repaired from the actual response.
 dewa=next((x for x in results if x["source"]=="DEWA open tenders"),None)
 report={"checked_at":datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
         "read_only":True,"sources":results}
 report["moei_public_api"]=probe_moei_api()
 uaeu=next((x for x in results if x["source"]=="UAE University public tenders"),None)
 if uaeu:
  report["uaeu_listing_audit"]={"http_status":uaeu.get("http_status"),
   "title":uaeu.get("title"),"text_sample":uaeu.get("text_sample","")[:12000],
   "all_links":uaeu.get("all_links",[]),
   "detail_contexts":[x for x in uaeu.get("html_contexts",[]) if "More Details" in x or "Bids Submission" in x][:30]}

 # Sharjah's official login page links to a guest-current-opportunities route.
 # Try a fresh cookie-backed guest session without entering supplier credentials.
 try:
  from http.cookiejar import CookieJar
  from urllib.request import build_opener, HTTPCookieProcessor
  op=build_opener(HTTPCookieProcessor(CookieJar()))
  login_url="https://www.eprocurement.sfd.gov.ae/web/login.html"
  with op.open(Request(login_url,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"}),timeout=25) as r:
   login_body=r.read(2_000_000).decode("utf-8","replace"); login_status=r.status
  guest_url="https://www.eprocurement.sfd.gov.ae/esop/guest/go/public/opportunity/current?locale=en_GB&customLoginPage=/web/login.html"
  with op.open(Request(guest_url,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","Referer":login_url}),timeout=25) as r:
   guest_body=r.read(4_000_000).decode("utf-8","replace"); guest_status=r.status; guest_final=r.geturl()
  gp=Page(guest_final); gp.feed(guest_body)
  report["sharjah_cookie_guest"]={"login_status":login_status,"guest_status":guest_status,
   "final_url":guest_final,"bytes":len(guest_body),"title":" ".join(gp.title),
   "text_sample":" ".join(gp.text)[:6000],
   "contexts":[re.sub(r"\s+"," ",guest_body[max(0,m.start()-150):m.start()+500])
               for m in list(re.finditer(r"opportunity|tender|rfq|closing|deadline",guest_body,re.I))[:20]]}
  sharjah_rows=re.findall(r"<tr\b[^>]*>.*?</tr>",guest_body,re.I|re.S)
  target_row=next((row for row in sharjah_rows if "توريد وتركيب وتهيئة" in row), "")
  decoded_row=__import__("html").unescape(target_row)
  detail_calls=re.findall(r"goToDetail\s*\(([^)]*)\)",decoded_row,re.I)
  report["sharjah_detail_discovery"]={"matching_rows":len([row for row in sharjah_rows if "توريد وتركيب وتهيئة" in row]),
   "row_html":re.sub(r"\s+"," ",target_row)[:5000],"detail_calls":detail_calls}
  if detail_calls:
   detail_id=re.search(r"(\d+)",detail_calls[0])
   if detail_id:
    detail_url=urljoin(guest_final,"/esop/toolkit/opportunity/current/"+detail_id.group(1)+"/detail.si")
    with op.open(Request(detail_url,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","Referer":guest_final}),timeout=25) as r:
     detail_html=r.read(4_000_000).decode("utf-8","replace")
    dp=Page(detail_url);dp.feed(detail_html)
    report["sharjah_detail_discovery"].update({"detail_url":detail_url,"detail_status":r.status,
     "detail_title":" ".join(dp.title),"detail_text":" ".join(dp.text)[:7000],
     "detail_links":[x for x in dp.links if re.search(r"document|download|attachment|tender",x["url"]+" "+x["text"],re.I)][:50]})
 except Exception as e:
  report["sharjah_cookie_guest"]={"error":type(e).__name__,"message":str(e)[:500]}
 # Inspect the public RAK PSD events bundle for its anonymous listing endpoint.
 try:
  rak=next(x for x in results if x["source"]=="RAK PSD Coupa public events")
  js_url=next((u for u in rak.get("script_srcs_regex",[]) if "publicEvents-" in u),None)
  if js_url:
   with urlopen(Request(js_url,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"}),timeout=25) as r:
    js=r.read(5_000_000).decode("utf-8","replace"); js_status=r.status
   terms=r"public_events|publicEvents|events|quotes|api/|fetch|axios|XMLHttpRequest"
   endpoint_pattern=r"""(?:"|')(/[^"']{1,180})(?:"|')"""
   report["rak_public_events_bundle"]={"url":js_url,"http_status":js_status,"bytes":len(js),
    "endpoint_candidates":sorted(set(re.findall(endpoint_pattern,js))),
    "contexts":[re.sub(r"\\s+"," ",js[max(0,m.start()-180):m.start()+420])
                for m in list(re.finditer(terms,js,re.I))[:45]],
    "fetch_events_contexts":[re.sub(r"\\s+"," ",js[max(0,m.start()-1400):m.start()+1200])
                for m in list(re.finditer(r"fetch_events",js,re.I))[:8]]}
  else: report["rak_public_events_bundle"]={"error":"publicEvents bundle not found","scripts":rak.get("scripts",[]),"script_srcs_regex":rak.get("script_srcs_regex",[]),"asset_links":rak.get("asset_links",[]),"inline_scripts":rak.get("inline_scripts",[])[:10]}
  # Read-only POST to the documented public events listing endpoint (no participation actions).
  try:
   rak_url="https://supplier.coupahost.com/quotes/public_events?customer=psd_rak"
   rak_op=build_opener(HTTPCookieProcessor())
   with rak_op.open(Request(rak_url,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","Accept":"text/html"}),timeout=25) as r:
    rak_html=r.read(5_000_000).decode("utf-8","replace")
   csrf_param=re.search(r'<meta name="csrf-param" content="([^"]+)"',rak_html,re.I)
   csrf_token=re.search(r'<meta name="csrf-token" content="([^"]+)"',rak_html,re.I)
   if not (csrf_param and csrf_token):
    report["rak_public_events_data"]={"error":"CSRF metadata not present on public page"}
   else:
    api="https://supplier.coupahost.com/quotes/public_events/psd_rak/fetch_events"
    payload={csrf_param.group(1):csrf_token.group(1),"search":"","page":"1","per_page":"15",
     "sort_by":"","sort_direction":"","event_id":"","supplier_specific_events":"false",
     "supplier_participated_events":"false","only_expired_events":"false","selected_category":""}
    body=urlencode(payload).encode()
    req=Request(api,data=body,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
     "Accept":"application/json","Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
     "X-Requested-With":"XMLHttpRequest","Referer":rak_url})
    with rak_op.open(req,timeout=25) as r:
     response_body=r.read(5_000_000).decode("utf-8","replace")
     report["rak_public_events_data"]={"http_status":r.status,"content_type":r.headers.get("Content-Type",""),
      "response":json.loads(response_body) if "json" in r.headers.get("Content-Type","").lower() else response_body[:7000]}
  except Exception as e:
   report["rak_public_events_data"]={"error":type(e).__name__,"message":str(e)[:1000]}
 except Exception as e:
  report["rak_public_events_bundle"]={"error":type(e).__name__,"message":str(e)[:500]}
 if dewa and "http_status" in dewa:
  req=Request(dewa["final_url"],headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","Accept":"text/html,application/xhtml+xml,*/*"})
  try:
   with urlopen(req,timeout=25) as r: html=r.read(8_000_000).decode("utf-8","replace")
   report["dewa_markup"]={"bytes":len(html),"has_tender_no":bool(re.search(r"Tender No",html,re.I)),
    "has_name_of_tenderer":bool(re.search(r"Name of Tenderer",html,re.I)),
    "has_status":bool(re.search(r"Tender Status",html,re.I)),
    "has_floating_date":bool(re.search(r"Floating Date",html,re.I)),
    "has_closing_date":bool(re.search(r"Closing Date",html,re.I)),
    "html_start":html[:1800],
    "tender_no_contexts":[re.sub(r"\s+"," ",html[max(0,m.start()-300):m.start()+700]) for m in list(re.finditer(r"Tender No",html,re.I))[:6]],
          "form_tags":re.findall(r"<form\b[^>]*>",body,re.I)[:20],
    "table_tags":len(re.findall(r"<table\b",html,re.I))}
  except Exception as e: report["dewa_markup"]={"error":type(e).__name__,"message":str(e)[:500]}
 print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=="__main__":main()
