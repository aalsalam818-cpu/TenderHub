import json
import re
from collections import Counter
import sys
import urllib.request

sys.path.insert(0, "scripts")
from fetch_ted import ADGPG_DETAIL_BASE, ADGPG_LAST_AUDIT, ADGPG_PUBLIC_DETAIL, adgpg, tender_is_current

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

# Inspect the official detail API for every listing row. The listing API does
# not expose EventType, so this is required to distinguish RFI from tenders.
event_types = Counter()
detail_errors = []
for item in items:
    tender_id = item["id"].removeprefix("adgpg-")
    detail_url = ADGPG_DETAIL_BASE + "/" + tender_id + "?recommendedLimit=3"
    detail_request = urllib.request.Request(
        detail_url,
        headers={
            "User-Agent": "Mozilla/5.0 Chrome/131.0.0.0 Safari/537.36",
            "Accept": "application/json, text/plain, */*",
            "Origin": "https://supplier.adgpg.gov.ae",
            "Referer": "https://supplier.adgpg.gov.ae/pages/tender-list.html",
        },
    )
    try:
        with urllib.request.urlopen(detail_request, timeout=30) as response:
            payload = json.loads(response.read(1_000_000).decode("utf-8", "replace"))
        detail = payload.get("TenderDetails") if isinstance(payload, dict) else None
        if not isinstance(detail, dict) or payload.get("ResponseStatus") != 200:
            raise RuntimeError("Invalid official detail response")
        if str(detail.get("InternalStatus") or "").upper() != "OPEN":
            raise RuntimeError("Detail API status is not OPEN")
        if str(detail.get("TenderNumber") or "").strip() != item["n"]:
            raise RuntimeError("List/detail tender number mismatch")
        if str(detail.get("DueDate") or "")[:10] != item["e"]:
            raise RuntimeError("List/detail deadline mismatch")
        event_type = str(detail.get("EventType") or "").strip().upper()
        if not event_type:
            raise RuntimeError("Missing official EventType")
        event_types[event_type] += 1
    except Exception as exc:
        detail_errors.append({"id": item["id"], "error": type(exc).__name__, "message": str(exc)[:250]})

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
