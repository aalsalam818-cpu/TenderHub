"""Published UAE data integrity acceptance test."""
import json
import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

data=json.loads(Path("data.json").read_text(encoding="utf-8"))
status=json.loads(Path("status.json").read_text(encoding="utf-8"))
items=data.get("items",[])
uae=[x for x in items if x.get("c")=="الإمارات"]
today=datetime.datetime.now(ZoneInfo("Asia/Dubai")).date()
assert str(status.get("ae-coverage","")).startswith("complete:"), "Federal DPP coverage is not marked complete"
ids=[x.get("id") for x in items]
assert None not in ids and len(ids)==len(set(ids)), "Duplicate or missing global IDs"

for item in uae:
    assert item.get("id") and item.get("s") and item.get("t") and item.get("b"), f"Incomplete UAE identity: {item}"
    assert item.get("e"), f"UAE tender missing closing date: {item.get('id')}"
    assert item.get("u","").startswith("https://"), f"UAE tender missing HTTPS source URL: {item.get('id')}"
    deadline=datetime.date.fromisoformat(item["e"])
    assert deadline>=today, f"Expired UAE tender still published: {item.get('id')} {item.get('e')}"
    if item.get("s")=="ae":
        assert item.get("n") and item["u"].rstrip("/").endswith(item["n"]), f"Federal RFQ link/number mismatch: {item.get('id')}"
        if deadline==today:
            assert item.get("ct"), f"Same-day federal deadline missing exact closing time: {item.get('id')}"

counts={}
for item in uae:
    counts[item["s"]]=counts.get(item["s"],0)+1
for source in ("ae","adgpg","ajman","dewa","esupply","digitaldubai","sharjah"):
    reported=status.get(source)
    if isinstance(reported,int):
        assert reported==counts.get(source,0), f"status.json {source}={reported}, but data.json contains {counts.get(source,0)}"

assert status.get("published_active_total")==len(items), "Published total in status.json does not match data.json"
federal=[x for x in uae if x.get("s")=="ae"]
federal_numbers=[x.get("n") for x in federal]
assert len(federal_numbers)==len(set(federal_numbers)), "Duplicate federal RFQ numbers"
print(json.dumps({
    "status":"PASS",
    "updated":data.get("updated"),
    "published_total":len(items),
    "uae_total":len(uae),
    "uae_by_source":counts,
    "federal_unique_rfqs":len(federal_numbers),
    "expired_uae":0,
    "missing_deadline_or_https_url":0,
    "federal_coverage":status.get("ae-coverage")
},ensure_ascii=False,indent=2))
