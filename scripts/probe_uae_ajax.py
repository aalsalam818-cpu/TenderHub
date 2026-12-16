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
 for page in (1,2,3,4,5,6):
  data=urllib.parse.urlencode({'action':'mof_dpp_fetch','page':page,'search':'','ministry':'','order':'','order_by':'','language':'en'}).encode()
  req=urllib.request.Request(AJAX,data=data,headers={'User-Agent':'Mozilla/5.0 TenderHub public check','Content-Type':'application/x-www-form-urlencoded','Referer':PAGE,'Origin':'https://mof.gov.ae','X-Requested-With':'XMLHttpRequest'})
  try:
   with urllib.request.urlopen(req,timeout=30) as r: body=r.read().decode('utf-8','replace'); status=r.status
   p=P(); p.feed(body); rows=[x for x in p.rows if any(x)]
   results.append({'page':page,'status':status,'bytes':len(body),'rows':rows[:12],'links':p.links[:100],'pagination_pages':sorted({int(x['attrs']['data-page']) for x in p.links if 'data-page' in x['attrs']}),'body_start':body[:300],'body_context':body[max(0,body.find('process_manage_extranet')-1800):body.find('process_manage_extranet')+1800] if 'process_manage_extranet' in body else ''})
  except Exception as e: results.append({'page':page,'error':type(e).__name__,'message':str(e)[:250]})
 details=[]
 for tender_id in ('13450','13426'):
  url='https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet/'+tender_id
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 TenderHub public check','Accept':'text/html'})
   with urllib.request.urlopen(req,timeout=25) as r: detail=r.read().decode('utf-8','replace'); details.append({'id':tender_id,'status':r.status,'final_url':r.geturl(),'bytes':len(detail),'title':detail[detail.lower().find('<title'):detail.lower().find('</title>')+8] if '<title' in detail.lower() else ''})
  except Exception as e: details.append({'id':tender_id,'error':type(e).__name__,'message':str(e)[:250]})
 print(json.dumps({'ajax_results':results,'detail_checks':details},ensure_ascii=False,indent=2))
if __name__=='__main__': main()