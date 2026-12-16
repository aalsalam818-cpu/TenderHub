"""Live acceptance test for Bahrain Tender Board extraction; does not modify data.json."""
import json
from fetch_ted import bahrain

items = bahrain()
ids = [x["id"] for x in items]
assert len(items) >= 47, f"Expected records across 47 pages; got {len(items)}"
assert len(ids) == len(set(ids)), "Duplicate Bahrain IDs detected"
for item in items:
    assert item["s"] == "bh" and item["c"] == "البحرين"
    assert item["t"] and item["b"] and item["p"]
    assert item["u"].startswith("https://tenderboard.gov.bh/Ar/TenderDetails/")
    assert len(item["p"]) == 10
    assert not item["e"] or len(item["e"]) == 10
print(json.dumps({
    "status": "PASS",
    "source": "Bahrain Tender Board",
    "records": len(items),
    "unique_ids": len(set(ids)),
    "with_closing_date": sum(bool(x["e"]) for x in items),
    "sample": items[:5]
}, ensure_ascii=False, indent=2))
