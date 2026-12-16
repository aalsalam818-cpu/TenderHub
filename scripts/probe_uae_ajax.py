import json, re, urllib.parse, urllib.request
from html.parser import HTMLParser
PAGE='https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/'
AJAX='https://mof.gov.ae/wp-admin/admin-ajax.php'
class P(HTMLParser):
 def __init__(self): super().__init__(); self.rows=[]; self.row=None; self.cell=None; self.links=[]; self.anchor=None
 def handle_starttag(self,t,a):
  if t=='a': self.anchor={'attrs':dict(a),'text':''}; self.links.append(self.anchor)
  if t=='tr': self.row=[]; self.rows.append(self.row)
  elif t in ('td','th') and self.row is not None: self.cell=''; self.row.append(self.cell)
 def handle_data(self,d):
  if self.cell is not None: self.row[-1]=(self.row[-1]+' '+' '.join(d.split())).strip()
  if self.anchor is not None: self.anchor['text']=(self.anchor['text']+' '+' '.join(d.split())).strip()
 def handle_endtag(self,t):
  if t in ('td','th'): self.cell=None
  elif t=='tr': self.row=None
  elif t=='a': self.anchor=None
def main():
 req=urllib.request.Request(PAGE,headers={'User-Agent':'Mozilla/5.0 TenderHub public check'})
 with urllib.request.urlopen(req,timeout=30) as r: html=r.read().decode('utf-8','replace')
 pos=html.find('admin-ajax.php')
 print(json.dumps({'page_bytes':len(html),'admin_ajax_context':html[max(0,pos-250):pos+300] if pos>=0 else 'not found','mofDpp_context':html[max(0,html.find('mofDpp')-200):html.find('mofDpp')+500] if 'mofDpp' in html else 'not found'},ensure_ascii=False))
 results=[]
 for page in (1,2,3,4,5):
  data=urllib.parse.urlencode({'action':'mof_dpp_fetch','page':page,'search':'','ministry':'','order':'','order_by':'','language':'en'}).encode()
  req=urllib.request.Request(AJAX,data=data,headers={'User-Agent':'Mozilla/5.0 TenderHub public check','Content-Type':'application/x-www-form-urlencoded','Referer':PAGE,'Origin':'https://mof.gov.ae','X-Requested-With':'XMLHttpRequest'})
  try:
   with urllib.request.urlopen(req,timeout=30) as r: body=r.read().decode('utf-8','replace'); status=r.status
   p=P(); p.feed(body); rows=[x for x in p.rows if any(x)]
   results.append({'page':page,'status':status,'bytes':len(body),'rows':rows[:12],'links':p.links[:100],'pagination_page_values':re.findall('data-page=[\"\\\'](\\d+)',body),'body_start':body[:300]})
  except Exception as e: results.append({'page':page,'error':type(e).__name__,'message':str(e)[:250]})
 print(json.dumps({'ajax_results':results},ensure_ascii=False,indent=2))
if __name__=='__main__': main()