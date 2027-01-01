import json
import sys

sys.path.insert(0, "scripts")
from fetch_ted import SHARJAH_LAST_AUDIT, sharjah, tender_is_current

# RFI-only current listings are verified at detail level and excluded from feed.
items = sharjah()
audit = dict(SHARJAH_LAST_AUDIT)
ids = [x["id"] for x in items]
assert audit["reported_current_opportunities"] == audit["parsed_rows"], audit
assert audit["detail_verified"] == audit["parsed_rows"], audit
assert audit["published_bid_solicitations"] == len(items), audit
assert len(ids) == len(set(ids)), "Duplicate Sharjah IDs"
assert all(x["s"] == "sharjah" and x["c"] == "الإمارات" for x in items)
assert all(x["t"] and x["b"] and x["n"] and x["e"] and x["ct"] for x in items)
assert all(x["u"].startswith("https://www.eprocurement.sfd.gov.ae/") for x in items)
assert all(tender_is_current(x) for x in items), "Expired Sharjah opportunity"
assert all("دعوة عروض" in x["z"] for x in items), "RFI or unclassified opportunity entered tender feed"
print(json.dumps({
    "status": "PASS",
    "source": "Sharjah Finance Department JAGGAER public current opportunities",
    **audit,
    "published": len(items),
    "excluded_rfi": audit["excluded_rfi"],
    "sample": items[:3],
}, ensure_ascii=False, indent=2))
