"""Run the production GAM adapter alone; read-only, no data-file writes."""
import importlib.util
import json
import datetime
from zoneinfo import ZoneInfo

spec = importlib.util.spec_from_file_location("tender_feed", "scripts/fetch_ted.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
records = module.greater_ammam()
curated = json.load(open("jordan-data.json", encoding="utf-8"))["items"]
international = [x for x in curated if x.get("id") == "GAM-1-1-2027"]
assert len(international) == 1, "missing or duplicate curated GAM international tender"
notice = international[0]
assert notice.get("n") == "1/1/2027"
assert notice.get("e") == "2027-02-01"
assert notice.get("q") == "2026-12-07"
assert notice.get("ct") == "12:00", "curated GAM international cutoff missing"
assert "وقد انقضى" in notice.get("z", ""), "expired document-purchase deadline must be disclosed"
assert notice.get("u") == "https://www.gamtenders.gov.jo/internationaltenders.aspx"
today = datetime.date.today().isoformat()
ids = [x.get("id") for x in records]
assert len(ids) == len(set(ids)), "duplicate GAM IDs"
by_number = {str(x.get("n")): x for x in records}
assert "1292/2/2026" in by_number, "GAM active local tender 1292/2/2026 missing from live adapter"
assert by_number["1292/2/2026"].get("e") == "2026-12-30", "GAM 1292 submission deadline mismatch"
assert by_number["1292/2/2026"].get("q") == "2026-12-14", "GAM 1292 document-sale deadline mismatch"
assert by_number["1292/2/2026"].get("ct") == "12:00", "GAM 1292 submission cutoff mismatch"
for item in records:
    assert item.get("s") == "gam" and item.get("c") == "الأردن"
    assert item.get("n") and item.get("u", "").startswith("https://www.gamtenders.gov.jo/")
    assert item.get("e") and item["e"] >= today, "missing or expired submission deadline"
    assert item.get("q") and item["q"] <= item["e"], "missing or invalid document-sale deadline"
    assert item.get("ct") == "12:00", "missing exact GAM submission cutoff"
# Exact-cutoff regression: visible one minute before noon, expired at noon Amman time.
sample = {"c": "الأردن", "e": "2026-12-30", "ct": "12:00"}
before = datetime.datetime(2026, 12, 30, 11, 59, tzinfo=ZoneInfo("Asia/Amman"))
at_cutoff = datetime.datetime(2026, 12, 30, 12, 0, tzinfo=ZoneInfo("Asia/Amman"))
assert module.tender_expiry_reason(sample, today="2026-12-30", amman_now=before) == ""
assert module.tender_expiry_reason(sample, today="2026-12-30", amman_now=at_cutoff) == "passed_cutoff"
curated_before = datetime.datetime(2027, 2, 1, 11, 59, tzinfo=ZoneInfo("Asia/Amman"))
curated_at = datetime.datetime(2027, 2, 1, 12, 0, tzinfo=ZoneInfo("Asia/Amman"))
assert module.tender_expiry_reason(notice, today="2027-02-01", amman_now=curated_before) == "document_purchase_closed_or_cutoff_unverified"
assert module.tender_expiry_reason(notice, today="2027-02-01", amman_now=curated_at) == "document_purchase_closed_or_cutoff_unverified"
print(json.dumps({
    "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    "count": len(records),
    "unique_ids": len(set(ids)),
    "records": records,
}, ensure_ascii=False, indent=2))
