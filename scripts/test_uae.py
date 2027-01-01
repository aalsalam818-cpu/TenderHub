# Fresh UAE public-source acceptance audit: 2027-01-01
import json
import sys
import datetime
from zoneinfo import ZoneInfo
sys.path.insert(0, 'scripts')
from fetch_ted import uae
items=uae()
ids=[x['id'] for x in items]
assert all(x.get('e') for x in items), 'A federal record without a closing date was published'
assert len(ids)==len(set(ids)), 'Duplicate UAE tender IDs'
assert all(x['s']=='ae' and x['c']=='الإمارات' for x in items)
assert all(x['t'] and x['b'] and x['p'] and x['n'] for x in items)
assert all(x['u'].startswith('https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet/') for x in items)
assert all(x['u'].rstrip('/').endswith(x['n']) for x in items)
now=datetime.datetime.now(ZoneInfo('Asia/Dubai'))
today=now.date()
for item in items:
    deadline=datetime.date.fromisoformat(item['e'])
    assert deadline>=today, f"Expired federal RFQ published: {item['id']}"
    if deadline==today:
        assert item.get('ct'), f"Same-day federal RFQ lacks closing time: {item['id']}"
        cutoff=datetime.datetime.strptime(item['ct'],'%H:%M').time()
        assert now.time().replace(tzinfo=None)<cutoff, f"Past-deadline federal RFQ published: {item['id']}"
print(json.dumps({'status':'PASS','source':'UAE Ministry of Finance / Federal Digital Procurement Platform','records':len(items),'unique_ids':len(set(ids)),'with_closing_date':sum(bool(x['e']) for x in items),'without_closing_date':sum(not x['e'] for x in items),'sample':items[:3]},ensure_ascii=False,indent=2))