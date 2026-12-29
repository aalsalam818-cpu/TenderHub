import json
import re
import sys

sys.path.insert(0, "scripts")
from fetch_ted import assert_no_dubai_duplicate_tenders, dubai_tender_duplicate_key


def normalize_reference(value):
    translated = str(value or "").translate(str.maketrans(
        "٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789"
    )).casefold()
    return "".join(ch for ch in translated if ch.isalnum())


with open("data.json", encoding="utf-8") as source:
    payload = json.load(source)
items = payload.get("items")
assert isinstance(items, list), "data.json items must be a list"

all_ids = [item.get("id") for item in items]
assert all(all_ids), "Every published tender must have an ID"
assert len(all_ids) == len(set(all_ids)), "Duplicate tender IDs in published feed"

dubai_items = [
    item for item in items
    if item.get("c") == "الإمارات" and item.get("s") in {"dewa", "esupply", "digitaldubai"}
]
dewa_items = [item for item in dubai_items if item.get("s") == "dewa"]
esupply_items = [item for item in dubai_items if item.get("s") == "esupply"]

dewa_numbers = [normalize_reference(item.get("n")) for item in dewa_items]
dewa_numbers = [number for number in dewa_numbers if number]
assert len(dewa_numbers) == len(set(dewa_numbers)), "Duplicate DEWA tender references"

esupply_ids = [item.get("id") for item in esupply_items]
assert len(esupply_ids) == len(set(esupply_ids)), "Duplicate eSupply opportunity IDs"

# The production guard checks exact buyer + title + closing date matches
# across DEWA, eSupply and Digital Dubai. It deliberately does not merge fuzzy title matches.
assert_no_dubai_duplicate_tenders(items)

dewa_sample = {
    "id": "dewa-test-001", "s": "dewa", "c": "الإمارات",
    "b": "Dubai Utility", "t": "Supply of network equipment",
    "e": "2099-12-31",
}
esupply_duplicate = {
    "id": "esupply-test-002", "s": "esupply", "c": "الإمارات",
    "b": "Dubai Utility", "t": "Supply of network equipment",
    "e": "2099-12-31",
}
try:
    assert_no_dubai_duplicate_tenders([dewa_sample, esupply_duplicate])
except RuntimeError as error:
    assert "Potential duplicate Dubai tender" in str(error)
else:
    raise AssertionError("Cross-source duplicate fixture was not blocked")

# Different closing dates must remain separate; similar title alone is not enough.
different_deadline = dict(esupply_duplicate, e="2099-12-30")
assert_no_dubai_duplicate_tenders([dewa_sample, different_deadline])

# Abu Dhabi ADGPG records must not be conflated with Dubai source records.
abu_dhabi = dict(esupply_duplicate, id="adgpg-test-003", s="adgpg")
assert_no_dubai_duplicate_tenders([dewa_sample, abu_dhabi])

print(json.dumps({
    "status": "PASS",
    "feed_updated": payload.get("updated"),
    "total_published": len(items),
    "dubai_dewa": len(dewa_items),
    "dubai_esupply": len(esupply_items),
    "dubai_digitaldubai": sum(1 for item in dubai_items if item.get("s") == "digitaldubai"),
    "dubai_records_checked": len(dubai_items),
    "duplicate_ids": 0,
    "duplicate_dewa_references": 0,
    "exact_cross_source_duplicate_candidates": 0,
    "synthetic_duplicate_blocked": True,
    "false_positive_guards_passed": True,
}, ensure_ascii=False, indent=2))
