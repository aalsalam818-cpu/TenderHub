"""Inspect the official Abu Dhabi API URL value without calling the tender API."""
import json,urllib.request
URL="https://supplier.adgpg.gov.ae/assets/js/common.store.js"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
req=urllib.request.Request(URL,headers={"User-Agent":UA})
with urllib.request.urlopen(req,timeout=15) as r:
    source=r.read(500000).decode("utf-8","replace")
terms=["tenderlistingurl","tenderlistingurlvalue","get tenderlistingurlvalue","tenderdetailurl"]
out={}
for term in terms:
    i=source.find(term)
    out[term]=source[max(0,i-700):i+1800] if i>=0 else "not found"
print(json.dumps(out,ensure_ascii=False,indent=2))
