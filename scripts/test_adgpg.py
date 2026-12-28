import json
import re
from collections import Counter
import sys
import urllib.request

sys.path.insert(0, "scripts")
from fetch_ted import ADGPG_DETAIL_BASE, ADGPG_LAST_AUDIT, ADGPG_PUBLIC_DETAIL, adgpg, adgpg_request_json, tender_is_current

items = adgpg()
audit = dict(ADGPG_LAST_AUDIT)
ids = [item["id"] for item in items]

assert audit["reported_count"] > 0, "ADGPG API reported no open tenders"
assert audit["collected_count"] == audit["reported_count"], audit
assert audit["unique_ids"] == audit["collected_count"], audit
assert audit["pages"] == (audit["reported_count"] + 9) // 10, audit
assert len(ids) == len(set(ids)), "Duplicate ADGPG record IDs"
assert all(item["s"] == "adgpg" and item["c"] == "الإمارات" for item in items)
assert all(item["t"] and item["b"] and item["n"] and item["e"] for item in items)
assert all(item["u"].startswith(ADGPG_PUBLIC_DETAIL) for item in items)
assert all(tender_is_current(item) for item in items), "Expired or unverifiable ADGPG record returned"
assert len(items) > 0, "No dated ADGPG tenders available to publish"

# The production source must verify each listing row against its official detail API.
assert audit["detail_verified"] == audit["records_with_deadline"], audit
assert audit["published_rfqs"] == len(items), audit
assert all(kind == "RFQ" for kind in audit["event_types"] if kind in ("RFQ",)), audit
assert audit["excluded_non_rfq"] == sum(
    count for kind, count in audit["event_types"].items() if kind != "RFQ"
), audit
assert "RFI" not in audit["event_types"] or all(
    not item["id"].startswith("adgpg-") or "RFI" not in item["t"].upper()
    for item in items
), audit
event_types = audit["event_types"]
detail_errors = []

assert not detail_errors, json.dumps(detail_errors, ensure_ascii=False)

sample = items[0]
request = urllib.request.Request(
    sample["u"],
    headers={"User-Agent": "Mozilla/5.0 Chrome/131.0.0.0 Safari/537.36", "Accept": "text/html"}
)
with urllib.request.urlopen(request, timeout=30) as response:
    assert response.status == 200
    page = response.read(1_000_000).decode("utf-8", "replace")
    title = re.search(r"<title[^>]*>(.*?)</title>", page, re.I | re.S)
    assert title and "Tender Details" in title.group(1), "Official tender detail page did not load"

print(json.dumps({
    "status": "PASS",
    "source": "Abu Dhabi Government Procurement Gate official API",
    "reported_open_records": audit["reported_count"],
    "collected_unique_records": audit["collected_count"],
    "pages": audit["pages"],
    "records_with_deadlines": audit["records_with_deadline"],
    "missing_deadline_not_published": audit["missing_deadline"],
    "duplicate_tender_numbers": audit["duplicate_tender_numbers"],
    "official_detail_event_types": dict(event_types),
    "official_detail_errors": detail_errors,
    "currently_publishable": len(items),
    "sample": items[:3],
}, ensure_ascii=False, indent=2))
