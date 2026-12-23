"""Read-only ASP.NET postback probe for Greater Amman Municipality tenders."""
from urllib.request import Request, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar
from urllib.parse import urlencode, urljoin
from html.parser import HTMLParser
from datetime import datetime, timezone
import json, re

URL="https://www.gamtenders.gov.jo/adlocaltenders.aspx"
OPENER=build_opener(HTTPCookieProcessor(CookieJar()))
class P(HTMLParser):
 def __init__(self):
  super().__init__(); self.hidden={}; self.fields={}; self.links=[]; self.text=[]; self.a=None
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=="input" and a.get("name"):
   self.fields[a["name"]]=a.get("value","")
   if a.get("type","").lower()=="hidden": self.hidden[a["name"]]=a.get("value","")
  if t=="a":
   self.a={"href":a.get("href",""),"text":""}
 def handle_data(self,d):
  x=" ".join(d.split())
  if x:
   self.text.append(x)
   if self.a is not None:self.a["text"]+=(" " if self.a["text"] else "")+x
 def handle_endtag(self,t):
  if t=="a" and self.a is not None:
   if self.a["href"]:self.links.append(self.a)
   self.a=None

def get(url, data=None):
 headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
 "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
 "Accept-Language":"ar,en-US;q=0.8,en;q=0.7",
 "Referer":URL}
 body=urlencode(data).encode() if data is not None else None
 if body is not None:headers["Content-Type"]="application/x-www-form-urlencoded"
 req=Request(url,data=body,headers=headers)
 with OPENER.open(req,timeout=8) as r:return r.geturl(),r.status,r.read(5_000_000).decode("utf-8","replace")

def main():
 final,status,html=get(URL)
 p=P();p.feed(html)
 candidates=[]
 for a in p.links:
  m=re.search(r"__doPostBack\('([^']+)','([^']*)'\)",a["href"])
  if m and ("localtender" in m.group(1).lower() or "lnkdetails" in m.group(1).lower()):
   candidates.append({"target":m.group(1),"argument":m.group(2),"title":a["text"]})
 results=[]
 for c in candidates[:30]:
  form=dict(p.fields)
  form.update({"__EVENTTARGET":c["target"],"__EVENTARGUMENT":c["argument"]})
  try:
   f,s,h=get(final,form); q=P();q.feed(h)
   txt=" ".join(q.text)
   results.append({"tender":c,"status":s,"final_url":f,"title":txt[:5000],
    "links":[{"text":x["text"],"url":urljoin(f,x["href"])} for x in q.links if x["href"] and not x["href"].lower().startswith("javascript:")][:20],
    "hidden_fields":list(q.hidden.keys())[:30]})
  except Exception as e:results.append({"tender":c,"error":type(e).__name__+": "+str(e)[:240]})
 print(json.dumps({"checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),"read_only":True,
  "initial_status":status,"initial_hidden_fields":list(p.hidden.keys())[:40],"initial_form_fields":list(p.fields.keys())[:60],
  "candidate_count":len(candidates),"results":results},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
