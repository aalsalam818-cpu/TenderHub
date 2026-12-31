# Fresh UAE public-source acceptance audit: 2027-01-01
import json
import sys
sys.path.insert(0, 'scripts')
from fetch_ted import uae
items=uae()
ids=[x['id'] for x in items]
assert len(items)>=8, f'Expected at least 8 UAE tenders from the complete official paginated listing, got {len(items)}'
assert len(ids)==len(set(ids)), 'Duplicate UAE tender IDs'
assert all(x['s']=='ae' and x['c']=='الإمارات' for x in items)
assert all(x['t'] and x['b'] and x['p'] and x['n'] for x in items)
assert all(x['u'].startswith('https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet/') for x in items)
assert all(x['u'].rstrip('/').endswith(x['n']) for x in items)
print(json.dumps({'status':'PASS','source':'UAE Ministry of Finance / Federal Digital Procurement Platform','records':len(items),'unique_ids':len(set(ids)),'with_closing_date':sum(bool(x['e']) for x in items),'without_closing_date':sum(not x['e'] for x in items),'sample':items[:3]},ensure_ascii=False,indent=2))