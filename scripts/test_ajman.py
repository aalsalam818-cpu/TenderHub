import json
import sys
import urllib.request

sys.path.insert(0, "scripts")
from fetch_ted import AJMAN_LAST_AUDIT, AJMAN_TENDER_LIST, ajman, tender_is_current, fallback_source_items

stale = {
    "id": "ajman-stale-regression", "s": "ajman", "c": "الإمارات",
    "t": "Old Ajman tender", "e": "2099-12-31", "ct": "23:59",
}
assert fallback_source_items("ajman", [stale]) == [], "Ajman fallback must not retain stale records"

items = ajman()
audit = dict(AJMAN_LAST_AUDIT)
ids = [x["id"] for x in items]
numbers = [x["n"] for x in items]
assert audit["reported_count"] == audit["collected_count"] == len(items), audit
assert audit["unique_numbers"] == len(set(numbers)) == len(items), audit
assert len(ids) == len(set(ids)), "Duplicate Ajman IDs"
assert all(x["s"] == "ajman" and x["c"] == "الإمارات"] for x in items)
assert all(x["t"] and x["b"] and x["n"] and x["e"] and x["ct"] for x in items)
assert all(x["u"].startswith(AJMAN_TENDER_LIST) for x in items)
assert all(tender_is_current(x) for x in items), "Expired or cutoff-passed Ajman tender"
sample = items[0]
req = urllib.request.Request(sample["u"], headers={"User-Agent":"Mozilla/5.0 TenderHub test/1.0"})
with urllib.request.urlopen(req, timeout=35) as response:
    page = response.read(2_000_000).decode("utf-8", "replace")
    assert response.status == 200
    assert sample["n"] in page and sample["t"] in page, "Ajman detail identity mismatch"
    assert "تاريخ الإغلاق" in page, "Ajman official closing field missing"
print(json.dumps({
    "status":"PASS", "source":"Ajman Finance Department official public tender listing",
    "reported_active":audit["reported_count"], "detail_verified":audit["detail_verified"],
    "unique_numbers":audit["unique_numbers"], "published":len(items), "sample":items[:3]
}, ensure_ascii=False, indent=2))
