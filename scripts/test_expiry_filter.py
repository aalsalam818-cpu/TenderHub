#!/usr/bin/env python3
"""Offline regression tests for the fail-closed tender expiry policy."""
import sys
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_ted import COUNTRY_TIMEZONES, tender_expiry_reason, tender_is_current

TODAY = datetime.date(2026, 12, 25)
BEFORE_CUTOFF = datetime.datetime(2026, 12, 25, 11, 59)
AT_CUTOFF = datetime.datetime(2026, 12, 25, 12, 0)

def check(condition, message):
    if not condition:
        raise AssertionError(message)

check(tender_is_current({"e": "2026-12-26"}, today=TODAY), "Future deadline must remain visible")
check(tender_is_current({"e": "2026-12-25"}, today=TODAY), "Date-only deadline must remain visible through its date")
check(not tender_is_current({"c": "الأردن", "s": "apc", "e": "2026-12-25"}, today=TODAY), "Same-day Jordan notice without exact cutoff must fail closed for APC")
check(tender_expiry_reason({"c": "الأردن", "s": "apc", "e": "2026-12-25"}, today=TODAY) == "unverified_same_day_cutoff", "Same-day Jordan cutoff warning reason missing")
check(not tender_is_current({"c": "الأردن", "s": "joneps-index", "e": "2026-12-25"}, today=TODAY), "Same-day JONEPS notice without exact cutoff must fail closed")
check(not tender_is_current({"e": "2026-12-24"}, today=TODAY), "Past deadline must be hidden")
check(not tender_is_current({"c": "الأردن", "s": "gam", "e": "2026-12-30", "q": "2026-12-20"}, today=TODAY), "GAM tender with expired document-purchase deadline must be hidden")
check(tender_expiry_reason({"c": "الأردن", "s": "ywc", "e": "2026-12-30", "q": "2026-12-20"}, today=TODAY) == "document_purchase_closed_or_cutoff_unverified", "YWC document-purchase cutoff reason missing")
check(not tender_is_current({"c": "الأردن", "s": "gam", "e": "2026-12-30", "q": "2026-12-25"}, today=TODAY), "Same-day document-purchase deadline without exact cutoff must fail closed")
check(tender_is_current({"c": "الأردن", "s": "gam", "e": "2026-12-30", "q": "2026-12-26"}, today=TODAY), "Future document-purchase deadline must remain eligible")
check(tender_expiry_reason({"e": ""}, today=TODAY) == "missing_deadline", "Missing deadline must fail closed")
check(tender_expiry_reason({"e": None}, today=TODAY) == "missing_deadline", "Null deadline must fail closed")
check(tender_expiry_reason({"e": "2026-02-31"}, today=TODAY) == "invalid_deadline", "Impossible date must fail closed")
check(tender_expiry_reason({"e": "2026-12-25T12:00:00"}, today=TODAY) == "invalid_deadline", "Unexpected timestamp format must fail closed")

jordan = {"c": "الأردن", "e": "2026-12-25", "ct": "12:00"}
check(tender_is_current(jordan, today=TODAY, amman_now=BEFORE_CUTOFF), "Tender must remain open before verified Amman cutoff")
check(not tender_is_current(jordan, today=TODAY, amman_now=AT_CUTOFF), "Tender must disappear at verified Amman cutoff")
check(tender_expiry_reason({**jordan, "ct": "25:90"}, today=TODAY, amman_now=BEFORE_CUTOFF) == "invalid_cutoff", "Invalid cutoff must fail closed")
check(tender_is_current({"c": "البحرين", "e": "2026-12-25", "ct": "09:00"}, today=TODAY, amman_now=AT_CUTOFF), "Jordan cutoff metadata must not be applied to another country")

# Date-only notices expire on the source country's local calendar date.
utc_before_jordan_midnight = datetime.datetime(2026, 12, 24, 21, 0, tzinfo=datetime.timezone.utc)
utc_after_jordan_midnight = datetime.datetime(2026, 12, 25, 21, 0, tzinfo=datetime.timezone.utc)
check(not tender_is_current({"c": "الأردن", "e": "2026-12-25"}, now_utc=utc_before_jordan_midnight),
      "Jordan date-only notice without an exact cutoff must fail closed on its closing day")
check(tender_expiry_reason({"c": "الأردن", "e": "2026-12-25"}, now_utc=utc_before_jordan_midnight) == "unverified_same_day_cutoff",
      "Jordan same-day missing cutoff reason must be explicit")
check(not tender_is_current({"c": "الأردن", "e": "2026-12-25"}, now_utc=utc_after_jordan_midnight),
      "Jordan notice must disappear immediately after Jordan's closing date ends")

utc_before_germany_midnight = datetime.datetime(2026, 12, 24, 23, 30, tzinfo=datetime.timezone.utc)
utc_after_germany_midnight = datetime.datetime(2026, 12, 25, 23, 30, tzinfo=datetime.timezone.utc)
check(tender_is_current({"c": "ألمانيا", "e": "2026-12-25"}, now_utc=utc_before_germany_midnight),
      "German notice must remain visible through the German closing date")
check(not tender_is_current({"c": "ألمانيا", "e": "2026-12-25"}, now_utc=utc_after_germany_midnight),
      "German notice must disappear after the German closing date ends")

# Every country currently represented in the published or curated feed must
# have a timezone mapping. Unknown future country labels fail closed.
for filename in ("data.json", "jordan-data.json"):
    payload = json.loads((ROOT / filename).read_text(encoding="utf-8"))
    for record in payload.get("items", []):
        country = str(record.get("c") or "")
        check(country in COUNTRY_TIMEZONES,
              f"Country timezone missing for {country!r} in {filename}")
check(tender_expiry_reason({"c": "Unknown country", "e": "2026-12-26"},
                           now_utc=datetime.datetime(2026, 12, 25, 12, tzinfo=datetime.timezone.utc))
      == "timezone_unavailable", "Unknown country timezone must fail closed")

# Simulate a source outage: stale and undated cached notices are never reusable.
cached = [
    {"id": "stale", "s": "ted", "e": "2026-12-24"},
    {"id": "unknown", "s": "ted"},
    {"id": "current", "s": "ted", "e": "2026-12-26"},
]
reused = [x for x in cached if x.get("s") == "ted" and tender_is_current(x, today=TODAY)]
check([x["id"] for x in reused] == ["current"], "Source fallback must reuse only notices with a current verified deadline")

# A valid empty feed is still authoritative: it must not fall back to demo/sample records.
index_html = (ROOT / "index.html").read_text(encoding="utf-8")
check('if(raw===today&&t.c==="الأردن"&&!t.ct)return false;' in index_html,
      "Browser must hide same-day Jordan notices without a verified cutoff")
check('if(t.c==="الأردن"&&["gam","ywc"].includes(t.s)&&t.q){' in index_html,
      "Browser must hide Jordan notices after document-purchase cutoff")
fetch_source = (ROOT / "scripts/fetch_ted.py").read_text(encoding="utf-8")
check("if datetime.date.fromisoformat(deadline) <= today:" in fetch_source,
      "APC source must exclude same-day date-only deadlines")
check("items = [x for x in items if tender_is_current(x, amman_now=amman_now, now_utc=now_utc)]" in fetch_source,
      "Final publication expiry gate must filter fresh source records")
check(r"if(!/^\d{4}-\d{2}-\d{2}$/.test(raw))" in index_html,
      "Browser deadline validation must use digit classes, not escaped literal backslashes")
check(r"if(!/^(?:[01]\d|2[0-3]):[0-5]\d$/.test(String(t.ct)))" in index_html,
      "Browser Jordan cutoff validation must use digit classes")
check('T=REAL.items.filter(t=>!["jo","joneps-index"].includes(t.s)' in index_html,
      "JONEPS records must stay out of the live feed until current official status and notice links are independently verified")
check('.sort((a,b)=>String(b.p||"").localeCompare(String(a.p||""))||String(a.id||"").localeCompare(String(b.id||"")))' in index_html,
      "Live feed must sort by source publication date newest-first; undated records stay after dated records")
check('if(d&&Array.isArray(d.items))' in index_html,
      "A valid empty data.json must be loaded as the real feed")
check('if(d&&d.items&&d.items.length)' not in index_html,
      "The app must not treat an empty valid feed as a failed load and show sample records")
check('const r=(REAL?T:[]).filter' in index_html,
      "The main feed must never fall back to simulated alert records")
check('.slice(0,30):[])' in index_html,
      "The alerts feed must never show simulated records as live notices")

print("PASS: expiry rules, exact Jordan cutoffs, missing/invalid deadlines, and source-outage fallback")
