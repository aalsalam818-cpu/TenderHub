"""Read-only second-pass probe for additional official Jordan tender sources."""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json, re

PAGES = [
 ("GAM home/current cards","https://www.gamtenders.gov.jo/default.aspx"),
 ("GAM local advertised tenders","https://www.gamtenders.gov.jo/adlocaltenders.aspx"),
 ("GAM international tenders","https://www.gamtenders.gov.jo/internationaltenders.aspx"),
 ("GTD current tenders","https://gtd.gov.jo/ar/tenders/new"),
 ("GTD current tenders www","https://www.gtd.gov.jo/ar/tenders/new"),
 ("GTD official under-offering register","https://gtd.gov.jo/AR/Modules/TendersUnderOffering"),
 ("GTD official homepage","https://gtd.gov.jo/Default/Ar/"),
 ("GTD English openings index","https://gtd.gov.jo/EN/modules/tendersopening"),
 ("MWI tenders","https://www.mwi.gov.jo/AR/Modules/tenders"),
 ("MWI official current tender register","https://mwi.gov.jo/Ar/Modules/Tenders"),
 ("Miyahuna official tenders","https://www.miyahuna.com.jo/ar/modules/tenders"),
 ("Yarmouk Water official tenders","https://yw.com.jo/Tenders.aspx"),
 ("Yarmouk Water official tenders www","https://www.yw.com.jo/EN/Tenders.aspx"),
 ("Aqaba Water official tenders","https://aw.jo/%D8%A7%D9%84%D8%B9%D8%B7%D8%A7%D8%A1%D8%A7%D8%AA/"),
 ("JEPCO current tenders","https://www.jepco.com.jo/ar/Home/%D8%B9%D8%B1%D8%B6-%D8%A7%D9%84%D9%85%D9%86%D8%A7%D9%82%D8%B5%D8%A7%D8%AA-%D8%A7%D9%84%D8%AD%D8%A7%D9%84%D9%8A%D8%A9"),
 ("ADC procurement","https://adc.jo/procurement-tenders"),
 ("ADC procurement www","https://www.adc.jo/procurement-tenders"),
 ("JONEPS official portal home","https://www.joneps.gov.jo/"),
 ("JONEPS official tender invitations list","https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do"),
 ("JONEPS prequalification invitations","https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000"),
 ("JONEPS expressions of interest","https://www.joneps.gov.jo/ep/invt/selectListEOIAL.do"),
]
class Parser(HTMLParser):
 def __init__(self):
  super().__init__(); self.title=""; self.in_title=False; self.text=[]; self.links=[]; self.a=None; self.rows=[]; self.row=None; self.cell=None
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=="title": self.in_title=True
  if t=="a": self.a={"href":a.get("href",""),"text":""}
  if t=="tr": self.row=[]
  if t in ("td","th") and self.row is not None: self.cell=""
 def handle_data(self,d):
  v=" ".join(d.split())
  if not v:return
  self.text.append(v)
  if self.in_title:self.title+=(" " if self.title else "")+v
  if self.a is not None:self.a["text"]+=(" " if self.a["text"] else "")+v
  if self.cell is not None:self.cell+=(" " if self.cell else "")+v
 def handle_endtag(self,t):
  if t=="title":self.in_title=False
  if t in ("td","th") and self.cell is not None:
   self.row.append(self.cell); self.cell=None
  if t=="tr" and self.row is not None:
   if self.row:self.rows.append(self.row)
   self.row=None
  if t=="a" and self.a is not None:
   if self.a["href"]:self.links.append(self.a)
   self.a=None

def fetch(item):
 name,url=item
 try:
  req=Request(url,headers={"User-Agent":"Mozilla/5.0 (compatible; TenderHub/1.0; official tender monitoring)","Accept":"text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8","Accept-Language":"ar,en;q=0.8"})
  with urlopen(req,timeout=15) as r:
   raw=r.read(4_000_000); final=r.geturl(); status=r.status; ctype=r.headers.get("Content-Type","")
  if "pdf" in ctype.lower() or raw[:4]==b"%PDF":
   return {"source":name,"url":url,"final_url":final,"http_status":status,"content_type":ctype,"bytes":len(raw),"note":"PDF response; needs PDF extraction before records can be accepted"}
  p=Parser(); p.feed(raw.decode("utf-8","replace")); body=" ".join(p.text)
  key=re.compile(r"عطاء|مناقصة|tender|procurement|آخر موعد|deadline|closing|تاريخ",re.I)
  links=[]
  for a in p.links:
   label=(a["text"]+" "+a["href"]).strip()
   if key.search(label):
    links.append({"text":a["text"][:180],"url":urljoin(final,a["href"])})
  rows=[]
  for row in p.rows:
   joined=" | ".join(row)
   if re.search(r"20\d{2}|عطاء|مناقصة|Tender",joined,re.I):rows.append(row[:12])
  snippets=[]
  for m in re.finditer(r"(?:رقم المناقصة|رقم العطاء|Tender No|Tender Number|آخر موعد|تاريخ الإغلاق|Deadline|closing date|Tender Date)",body,re.I):
   snippets.append(body[max(0,m.start()-180):m.start()+420])
   if len(snippets)>=30:break
  return {"source":name,"url":url,"final_url":final,"http_status":status,"content_type":ctype,"bytes":len(raw),
          "title":p.title,"rows":rows[:80],"links":links[:60],"text_samples":snippets}
 except Exception as e:return {"source":name,"url":url,"error":type(e).__name__+": "+str(e)[:220]}

def main():
 import contextlib, importlib.util, io
 from pathlib import Path
 out=[]
 with ThreadPoolExecutor(max_workers=9) as ex:
  fs=[ex.submit(fetch,x) for x in PAGES]
  for f in as_completed(fs):out.append(f.result())
 out.sort(key=lambda x:x["source"])

 # Execute the repository's real production parsers in read-only mode.
 # These functions return records but do not write data.json.
 root=Path(__file__).resolve().parents[1]
 spec=importlib.util.spec_from_file_location("tenderhub_fetch_ted",root/"scripts"/"fetch_ted.py")
 module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
 parser_results=[]
 for name,fn in [
  ("GAM local tenders",module.greater_ammam),
  ("NEPCO",module.nepco),
  ("Arab Potash",module.arab_potash),
  ("Jordan Phosphate Mines",module.jordan_phosphate),
  ("Jordan Petroleum Refinery",module.jopetrol),
 ]:
  captured=io.StringIO()
  try:
   with contextlib.redirect_stdout(captured):
    records=fn()
   parser_results.append({"source":name,"status":"PASS","records":len(records),
                          "unique_ids":len({x.get("id") for x in records}),
                          "records_data":records,"diagnostic":captured.getvalue()[-5000:]})
  except Exception as exc:
   parser_results.append({"source":name,"status":"FAIL","error":type(exc).__name__+": "+str(exc)[:1000],
                          "diagnostic":captured.getvalue()[-5000:]})
 report={"checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
         "read_only":True,"pages":out,"production_parser_checks":parser_results}
 print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
