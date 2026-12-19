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
class Cards(HTMLParser):
 def __init__(self): super().__init__(); self.cards=[]; self.card=None; self.depth=0; self.capture=None; self.li=None; self.anchor=None
 def handle_starttag(self,t,attrs):
  a=dict(attrs); classes=set((a.get('class') or '').split())
  if t=='div' and 'mof-dpp-list__item' in classes:
   self.card={'title':'','number':'','entity':'','open':'','close':'','url':''}; self.depth=1; return
  if self.card is None: return
  if t=='div': self.depth+=1
  if t=='p' and 'mof-dpp-list__item__title' in classes: self.capture='title'
  elif t=='p' and not classes and not self.card['number']: self.capture='number'
  elif t=='span' and 'mof-button' in classes: self.capture='entity'
  if t=='li': self.li={'text':'','href':''}
  elif t=='a' and self.li is not None: self.anchor=a.get('href','')
 def handle_data(self,d):
  v=' '.join(d.split())
  if not v: return
  if self.capture: self.card[self.capture]=(self.card[self.capture]+' '+v).strip()
  if self.li is not None: self.li['text']=(self.li['text']+' '+v).strip()
 def handle_endtag(self,t):
  if t=='a':
   if self.li is not None and self.anchor: self.li['href']=self.anchor
   self.anchor=None
  elif t=='li' and self.li is not None:
   v=self.li['text']
   if v.startswith('Open Date'): self.card['open']=v[len('Open Date'):].strip()
   elif v.startswith('Close Date'): self.card['close']=v[len('Close Date'):].strip()
   elif v.startswith('Link'): self.card['url']=self.li['href']
   self.li=None
  elif t in ('p','span'): self.capture=None
  elif t=='div' and self.card is not None:
   self.depth-=1
   if self.depth<=0: self.cards.append(self.card); self.card=None; self.capture=None; self.li=None; self.anchor=None
def main():
 print(json.dumps({'probe_mode':'direct official public AJAX POST; no preliminary page GET','ajax_endpoint':AJAX},ensure_ascii=False))
 results=[]
 page_count=5
 for page in range(1,page_count+1):
  data=urllib.parse.urlencode({'action':'mof_dpp_fetch','page':page,'search':'','ministry':'','order':'','order_by':'','language':'en'}).encode()
  req=urllib.request.Request(AJAX,data=data,headers={'User-Agent':'Mozilla/5.0 TenderHub public check','Content-Type':'application/x-www-form-urlencoded','Referer':PAGE,'Origin':'https://mof.gov.ae','X-Requested-With':'XMLHttpRequest'})
  try:
   last_error=None
   for attempt in range(3):
    try:
     with urllib.request.urlopen(req,timeout=30) as r: body=r.read().decode('utf-8','replace'); status=r.status
     last_error=None
     break
    except Exception as exc:
     last_error=exc
   if last_error is not None: raise last_error
   if page == 1: open('uae-page1.html','w',encoding='utf-8').write(body)
   p=P(); p.feed(body); rows=[x for x in p.rows if any(x)]; card_parser=Cards(); card_parser.feed(body)
   results.append({'page':page,'status':status,'bytes':len(body),'rows':rows[:12],'cards':card_parser.cards[:20],'links':p.links[:100],'pagination_pages':sorted({int(x['attrs']['data-page']) for x in p.links if 'data-page' in x['attrs']}),'body_start':body[:300],'body_context':body[max(0,body.find('process_manage_extranet')-1800):body.find('process_manage_extranet')+1800] if 'process_manage_extranet' in body else ''})
  except Exception as e: results.append({'page':page,'error':type(e).__name__,'message':str(e)[:250]})
 details=[]
 for tender_id in ('13450','13426'):
  url='https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet/'+tender_id
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 TenderHub public check','Accept':'text/html'})
   with urllib.request.urlopen(req,timeout=25) as r: detail=r.read().decode('utf-8','replace'); details.append({'id':tender_id,'status':r.status,'final_url':r.geturl(),'bytes':len(detail),'title':detail[detail.lower().find('<title'):detail.lower().find('</title>')+8] if '<title' in detail.lower() else ''})
  except Exception as e: details.append({'id':tender_id,'error':type(e).__name__,'message':str(e)[:250]})
 print(json.dumps({'ajax_results':results,'detail_checks':details},ensure_ascii=False,indent=2))
 failed=[x for x in results if x.get('status') != 200 or not x.get('cards')]
 if failed: raise SystemExit('UAE AJAX pagination incomplete: '+json.dumps(failed,ensure_ascii=False))
if __name__=='__main__': main()