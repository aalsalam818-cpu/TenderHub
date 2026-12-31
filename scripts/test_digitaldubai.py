# Fresh UAE public-source acceptance audit: 2027-01-01
import datetime
import json
import re
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, "scripts")
import fetch_ted as feed
from fetch_ted import digital_dubai, DIGITAL_DUBAI_LAST_AUDIT, DIGITAL_DUBAI_TENDER_URL

items = digital_dubai()
now = datetime.datetime.now(ZoneInfo("Asia/Dubai")).date()
ids = [item["id"] for item in items]

assert len(ids) == len(set(ids)), "Duplicate Digital Dubai tender IDs"
assert DIGITAL_DUBAI_LAST_AUDIT["unique_numbers"] == DIGITAL_DUBAI_LAST_AUDIT["page_rows"]
assert len(items) + DIGITAL_DUBAI_LAST_AUDIT["skipped_expired"] + DIGITAL_DUBAI_LAST_AUDIT["skipped_same_day_cutoff_unverified"] == DIGITAL_DUBAI_LAST_AUDIT["page_rows"], "Unaccounted Digital Dubai rows"
assert items or DIGITAL_DUBAI_LAST_AUDIT["explicit_empty_state"] or DIGITAL_DUBAI_LAST_AUDIT["page_rows"] > 0, "Empty result without a verified empty state"

for item in items:
    assert item["s"] == "digitaldubai" and item["c"] == "الإمارات"
    assert item["id"].startswith("digitaldubai-")
    assert item["t"] and item["b"] and item["p"] and item["e"]
    assert item["u"] == DIGITAL_DUBAI_TENDER_URL
    assert re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]{1,39}", item["n"])
    assert datetime.date.fromisoformat(item["e"]) > now, "Expired Digital Dubai tender was published"

# Exercise the production merge/expiry/dedup/write path without external providers.
stub_sources = {
    "ted": "ted", "worldbank": "worldbank", "bahrain": "bahrain", "uae": "uae",
    "dewa": "dewa", "esupply": "esupply", "adgpg": "adgpg",
    "joneps_index": "joneps_index", "aseza_index": "aseza_index",
    "nepco": "nepco", "arab_potash": "arab_potash",
    "greater_ammam": "greater_ammam", "jopetrol": "jopetrol",
    "jordan_phosphate": "jordan_phosphate",
}
for name in stub_sources.values():
    setattr(feed, name, lambda: [])
feed.digital_dubai = lambda: items
feed.main()

with open("data.json", encoding="utf-8") as source_file:
    written_data = json.load(source_file)
with open("status.json", encoding="utf-8") as status_file:
    written_status = json.load(status_file)
written = [item for item in written_data["items"] if item.get("s") == "digitaldubai"]
assert len(written) == len(items), "Production pipeline did not preserve every current Digital Dubai record"
assert written_status.get("digitaldubai") == len(items), "Production pipeline source count is incorrect"
assert len({item["id"] for item in written}) == len(written), "Production pipeline emitted duplicate Digital Dubai IDs"
assert written_data["updated"] and written_status["published_active_total"] == len(written_data["items"])

print(json.dumps({
    "status": "PASS",
    "source": "Digital Dubai official public tender table",
    "source_url": DIGITAL_DUBAI_TENDER_URL,
    "audit": DIGITAL_DUBAI_LAST_AUDIT,
    "published_current": len(items),
    "unique_ids": len(set(ids)),
    "expired_not_published": DIGITAL_DUBAI_LAST_AUDIT["skipped_expired"],
    "same_day_without_cutoff_not_published": DIGITAL_DUBAI_LAST_AUDIT["skipped_same_day_cutoff_unverified"],
    "sample": items[:3],
}, ensure_ascii=False, indent=2))
