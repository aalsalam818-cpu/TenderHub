# Fresh UAE public-source acceptance audit: 2027-01-01
import datetime
import json
import re
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, "scripts")
import fetch_ted as feed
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
# Exercise the production merge/expiry/dedup/write path without depending on
# unrelated external providers during this eSupply-specific acceptance test.
stub_sources = {
    "ted": "ted", "worldbank": "worldbank", "bahrain": "bahrain", "uae": "uae",
    "dewa": "dewa", "adgpg": "adgpg", "joneps_index": "joneps_index",
    "aseza_index": "aseza_index", "nepco": "nepco", "arab_potash": "arab_potash",
    "greater_ammam": "greater_ammam", "jopetrol": "jopetrol",
    "jordan_phosphate": "jordan_phosphate",
}
for name in stub_sources.values():
    setattr(feed, name, lambda: [])
feed.esupply = lambda: items
feed.main()
with open("data.json", encoding="utf-8") as source_file:
    written_data = json.load(source_file)
with open("status.json", encoding="utf-8") as status_file:
    written_status = json.load(status_file)
written_esupply = [item for item in written_data["items"] if item.get("s") == "esupply"]
assert len(written_esupply) == len(items), "Production pipeline did not preserve every current eSupply record"
assert written_status.get("esupply") == len(items), "Production pipeline status count is incorrect"
assert len({item["id"] for item in written_esupply}) == len(written_esupply), "Production pipeline emitted duplicate eSupply IDs"
assert written_data["updated"] and written_status["published_active_total"] == len(written_data["items"])

print(json.dumps({
    "status": "PASS",
    "audit": ESUPPLY_LAST_AUDIT,
    "published_current": len(items),
    "unique_ids": len(set(ids)),
    "without_deadline": sum(not x["e"] or not x["ct"] for x in items),
    "sample": items[:3],
}, ensure_ascii=False, indent=2))
