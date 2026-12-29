import datetime
import json
import re
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, "scripts")
from fetch_ted import esupply, ESUPPLY_LAST_AUDIT, ESUPPLY_DETAIL_BASE

items = esupply()
now = datetime.datetime.now(ZoneInfo("Asia/Dubai"))
ids = [item["id"] for item in items]
assert ESUPPLY_LAST_AUDIT["total_current_listed"] == 0 or len(items) >= 1, "Current eSupply opportunities exist but none passed the deadline filter"
assert len(ids) == len(set(ids)), "Duplicate eSupply IDs"
assert ESUPPLY_LAST_AUDIT["collected_rows"] == ESUPPLY_LAST_AUDIT["total_current_listed"], "Pagination incomplete"
assert ESUPPLY_LAST_AUDIT["unique_opportunity_ids"] == ESUPPLY_LAST_AUDIT["collected_rows"], "Duplicate or missing opportunity IDs"
assert ESUPPLY_LAST_AUDIT["sample_detail_verified"] == bool(ESUPPLY_LAST_AUDIT["collected_rows"]), "Official eSupply detail verification mismatch"
assert len(items) + ESUPPLY_LAST_AUDIT["skipped_expired"] + ESUPPLY_LAST_AUDIT["skipped_unverifiable_deadline"] == ESUPPLY_LAST_AUDIT["total_current_listed"], "Unaccounted eSupply rows"
for item in items:
    assert item["s"] == "esupply" and item["c"] == "الإمارات"
    assert item["id"].startswith("esupply-")
    assert item["t"] and item["b"] and item["p"] and item["e"] and item["ct"]
    assert re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", item["ct"])
    assert item["u"].startswith(ESUPPLY_DETAIL_BASE)
    deadline = datetime.datetime.strptime(item["e"] + " " + item["ct"], "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo("Asia/Dubai"))
    assert deadline > now, "Expired eSupply opportunity was published"
print(json.dumps({
    "status": "PASS",
    "audit": ESUPPLY_LAST_AUDIT,
    "published_current": len(items),
    "unique_ids": len(set(ids)),
    "without_deadline": sum(not x["e"] or not x["ct"] for x in items),
    "sample": items[:3],
}, ensure_ascii=False, indent=2))
