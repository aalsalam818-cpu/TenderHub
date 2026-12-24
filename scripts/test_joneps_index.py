import json
import sys
import datetime
sys.path.insert(0, "scripts")
from fetch_ted import joneps_index, joneps_sector

assert joneps_sector("مركز عمليات الأمن السيبراني") == "التقنية", "Cybersecurity tender was misclassified"
assert joneps_sector("أجهزة مبدلات طاقة") == "الطاقة", "Power equipment tender was misclassified"

items = joneps_index()
ids = [x.get("id") for x in items]
today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date().isoformat()

# Active notice counts vary as submission deadlines pass and new notices are published.
assert len(items) >= 20, f"Expected at least 20 future-deadline JONEPS records, got {len(items)}"
assert len(ids) == len(set(ids)), "Duplicate JONEPS IDs"
assert all(x.get("s") == "joneps-index" and x.get("c") == "الأردن" for x in items)
assert all(x.get("n") and x.get("id") == "JONEPS-" + x["n"] for x in items)
assert all(x.get("t") and x.get("b") and x.get("p") and x.get("e") for x in items)
assert all(x["e"] >= today for x in items), "Expired JONEPS tender was included"
assert all(x.get("ze") and (x["e"] != today or "today" in x["ze"].lower()) for x in items), "Same-day closing notice lacks a cutoff-time warning"
assert all(x.get("u", "").startswith("https://www.joneps.gov.jo/") for x in items), "Missing official JONEPS source link"
assert all(len(x.get("t", "")) <= 220 for x in items)

print(json.dumps({
    "status": "PASS",
    "source": "TenderDaleel discovery with verified original JONEPS links",
    "records": len(items),
    "unique_ids": len(set(ids)),
    "with_deadline": sum(bool(x.get("e")) for x in items),
    "official_links": sum(x["u"].startswith("https://www.joneps.gov.jo/") for x in items),
    "sample": items[:3]
}, ensure_ascii=False, indent=2))
