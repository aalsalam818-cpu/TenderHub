# Fresh UAE public-source acceptance audit: 2027-01-01
import datetime
import json
from zoneinfo import ZoneInfo
import sys
sys.path.insert(0, "scripts")
from fetch_ted import dewa, DEWA_LAST_AUDIT, DEWA_LIST_URL

items = dewa()
ids = [item["id"] for item in items]
today = datetime.datetime.now(ZoneInfo("Asia/Dubai")).date().isoformat()
print("DEWA_LIVE_AUDIT", json.dumps(DEWA_LAST_AUDIT, ensure_ascii=False), "DUBAI_TODAY", today, "PUBLISHED", len(items))

assert len(ids) == len(set(ids)), "Duplicate DEWA IDs"
assert all(item["s"] == "dewa" and item["c"] == "الإمارات" for item in items)
assert all(item["id"] == "dewa-" + item["n"] for item in items)
assert all(item["t"] and item["b"] and item["p"] and item["e"] for item in items)
assert all(item["u"] == DEWA_LIST_URL for item in items)
assert all(item["v"] in {"فعالة", "ممددة"} for item in items)
assert all(datetime.date.fromisoformat(item["e"]) > datetime.date.fromisoformat(today) for item in items)
assert DEWA_LAST_AUDIT["page_rows"] >= len(items)
assert DEWA_LAST_AUDIT["unique_numbers"] == DEWA_LAST_AUDIT["page_rows"]
assert DEWA_LAST_AUDIT["skipped_closed"] >= 0
assert DEWA_LAST_AUDIT["skipped_same_day_cutoff_unverified"] >= 0
assert DEWA_LAST_AUDIT["page_rows"] == (
    len(items) + DEWA_LAST_AUDIT["skipped_closed"]
    + DEWA_LAST_AUDIT["skipped_expired"]
    + DEWA_LAST_AUDIT["skipped_same_day_cutoff_unverified"]
), "DEWA listing rows were not fully accounted for"

with open("data.json", encoding="utf-8") as source:
    feed_items = json.load(source).get("items", [])
feed_ids = {item.get("id") for item in feed_items if item.get("s") == "dewa"}
live_ids = set(ids)
assert feed_ids == live_ids, (
    "Published data.json DEWA IDs do not match the live verified DEWA listing: "
    f"feed={len(feed_ids)} live={len(live_ids)}"
)
print(json.dumps({
    "status": "PASS",
    "source": "DEWA official public open-tender listing",
    "audit": DEWA_LAST_AUDIT,
    "published_current": len(items),
    "unique_ids": len(set(ids)),
    "without_deadline": sum(not item["e"] for item in items),
    "sample": items[:3],
}, ensure_ascii=False, indent=2))
