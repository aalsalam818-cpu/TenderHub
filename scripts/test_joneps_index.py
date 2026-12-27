import json
import sys
import datetime
sys.path.insert(0, "scripts")
from fetch_ted import joneps_index, joneps_sector

assert joneps_sector("مركز عمليات الامن السيبراني") == "التقنية", "Cybersecurity tender was misclassified"
assert joneps_sector("أجهزة مبدلات طاقة") == "الطاقة", "Power equipment tender was misclassified"

items = joneps_index()
ids = [x.get("id") for x in items]
today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date().isoformat()

# Active notice counts vary as submission deadlines pass and new notices are published.
# Active counts vary; same-day records without verified cutoffs are excluded.
assert len(ids) == len(set(ids)), "Duplicate JONEPS IDs"
assert all(x.get("s") == "joneps-index" and x.get("c") == "الأردن" for x in items)
assert all(x.get("n") and x.get("id") == "JONEPS-" + x["n"] for x in items)
assert all(x.get("t") and x.get("b") and x.get("p") and x.get("e") for x in items)
assert all(x["e"] > today for x in items), "Same-day or expired JONEPS tender was included"
from urllib.parse import urlsplit, parse_qs
for item in items:
    parsed = urlsplit(item.get("u", ""))
    query = parse_qs(parsed.query)
    tender_number, tender_seq = item["n"].split("-")
    assert parsed.scheme == "https" and parsed.netloc == "www.joneps.gov.jo" and parsed.path == "/ep/invt/GoodsDetails.do", "Missing JONEPS-domain detail URL"
    assert query.get("tendNo") == [tender_number] and query.get("tendSeq") == [tender_seq], "JONEPS detail URL does not match tender number"
assert all(len(x.get("t", "")) <= 220 for x in items)

print(json.dumps({
    "status": "PASS",
    "source": "TenderDaleel secondary index; JONEPS-domain links extracted but live reachability not verified",
    "records": len(items),
    "unique_ids": len(set(ids)),
    "with_deadline": sum(bool(x.get("e")) for x in items),
    "joneps_domain_detail_urls": sum(x["u"].startswith("https://www.joneps.gov.jo/ep/invt/GoodsDetails.do?") for x in items),
    "live_reachability": "not_verified_from_runner",
    "sample": items[:3]
}, ensure_ascii=False, indent=2))
