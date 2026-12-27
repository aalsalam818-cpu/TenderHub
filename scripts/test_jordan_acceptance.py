#!/usr/bin/env python3
"""Acceptance checks for the published Jordan tender dataset."""
# This script is intentionally read-only; it never changes tender records.
import json
import re
from collections import Counter
import unicodedata
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
STATUS = json.loads((ROOT / "status.json").read_text(encoding="utf-8"))
CURATED = json.loads((ROOT / "jordan-data.json").read_text(encoding="utf-8")).get("items", [])
CURATED_CUTOFFS = {str(item.get("id")): str(item.get("ct")) for item in CURATED if item.get("id") and item.get("ct")}
ITEMS = DATA.get("items", [])
NOW_AMMAN = datetime.now(timezone.utc).astimezone(ZoneInfo("Asia/Amman"))
TODAY = NOW_AMMAN.date().isoformat()

jordan = [item for item in ITEMS if item.get("c") == "الأردن"]
errors = []

def check(condition, message):
    if not condition:
        errors.append(message)

def valid_iso_date(value):
    try:
        return bool(re.fullmatch(r"20\d{2}-\d{2}-\d{2}", str(value))) and datetime.strptime(str(value), "%Y-%m-%d").date().isoformat() == str(value)
    except ValueError:
        return False

check(bool(jordan), "No Jordan records found in data.json")
ids = [item.get("id") for item in jordan]
check(all(ids), "A Jordan record has no ID")
check(len(ids) == len(set(ids)), "Duplicate Jordan record IDs")

# Catch the same official tender imported from different feeds under different IDs.
# Use issuing buyer + tender number; listing-page URLs are shared by many tenders
# and are deliberately not treated as unique tender identities.
def normalized_identity(value):
    value = unicodedata.normalize("NFKC", str(value or "")).casefold()
    return re.sub(r"[\W_]+", "", value, flags=re.UNICODE)

identity_groups = {}
for item in jordan:
    buyer = normalized_identity(item.get("b"))
    number = normalized_identity(re.sub(r"^IFB\s*", "", str(item.get("n") or ""), flags=re.I))
    if buyer and number:
        identity_groups.setdefault((buyer, number), []).append(item)
for identity, records in identity_groups.items():
    if len(records) > 1:
        labels = ", ".join(str(record.get("id")) for record in records)
        check(False, f"Duplicate Jordan buyer/number identity {identity}: {labels}")

for item in jordan:
    ident = item.get("id", "<missing-id>")
    check(bool(item.get("t") or item.get("a")), f"{ident}: missing title")
    check(bool(item.get("b")), f"{ident}: missing buyer")
    check(valid_iso_date(item.get("e")),
          f"{ident}: missing or invalid closing date")
    check(bool(item.get("u")) and str(item.get("u", "")).startswith("https://"),
          f"{ident}: missing or non-HTTPS original URL")
    if item.get("e") and str(item["e"]) < TODAY:
        errors.append(f"{ident}: expired closing date {item['e']}")
    # Apply verified cutoff metadata from the maintained Jordan source pack
    # even when an automatic source returns the same tender without its time.
    cutoff = str(item.get("ct") or CURATED_CUTOFFS.get(ident, "")).strip()
    if item.get("e") == TODAY and not cutoff:
        errors.append(f"{ident}: closing date is today but exact cutoff is unverified; cannot publish as active")
    if cutoff:
        try:
            if not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", cutoff):
                raise ValueError("cutoff must be HH:MM")
            cutoff_time = datetime.strptime(cutoff, "%H:%M").time()
            if item.get("e") == TODAY and NOW_AMMAN.time() >= cutoff_time:
                errors.append(f"{ident}: passed closing cutoff {cutoff} Amman time")
        except ValueError:
            errors.append(f"{ident}: invalid closing cutoff time {cutoff}")
    if item.get("s") == "jopetrol":
        check("/TendersDetails/" in str(item.get("u", "")),
              f"{ident}: known refinery tender must link to its official detail page")
    if item.get("s") in {"joneps-index", "jo"}:
        number = str(item.get("n", ""))
        check(bool(re.fullmatch(r"[0-9]{10}-[0-9]{2}", number)),
              f"{ident}: invalid original JONEPS tender number")
        from urllib.parse import urlsplit, parse_qs
        parsed_url = urlsplit(str(item.get("u", "")))
        query = parse_qs(parsed_url.query)
        check(parsed_url.scheme == "https" and parsed_url.netloc == "www.joneps.gov.jo",
              f"{ident}: not an HTTPS JONEPS-domain URL")
        if item.get("s") == "joneps-index":
            check(parsed_url.path == "/ep/invt/GoodsDetails.do",
                  f"{ident}: secondary-index record must use its JONEPS detail URL")
            parts = number.split("-")
            check(query.get("tendNo") == [parts[0]] and query.get("tendSeq") == [parts[1]],
                  f"{ident}: JONEPS detail URL does not match tender number")
            check(ident == "JONEPS-" + number, f"{ident}: ID does not match tender number")
        elif item.get("s") == "jo":
            check(parsed_url.path == "/ep/invt/selectListTendInvitAL.do"
                  and query.get("menuId") == ["EP03000000"] and query.get("noneMn") == ["Y"],
                  f"{ident}: curated JONEPS record must link to the known official listing, not an invented detail URL")

ywc = [item for item in jordan if item.get("s") == "ywc"]
check(len(ywc) == 1, "Expected one curated Yarmouk Water tender record")
if ywc:
    item = ywc[0]
    check(item.get("id") == "YWC-C-T-W-2026-092", "Unexpected Yarmouk Water tender ID")
    check(item.get("e") == "2026-12-28", "Yarmouk Water submission date changed")
    check(item.get("q") == "2026-12-21", "Yarmouk Water document-sale date changed")
    check("exact submission time is not shown" in item.get("ze", ""), "Yarmouk Water missing unknown-cutoff warning")
    curated_ywc = next((x for x in CURATED if x.get("id") == "YWC-C-T-W-2026-092"), {})
    check("document-sale deadline as 21 Dec 2026, now passed" in curated_ywc.get("ze", ""),
          "Yarmouk Water missing expired document-sale warning")
source_counts = Counter(item.get("s", "missing") for item in jordan)

# Keep the published counts for independently refreshed Jordan sources aligned
# with the source-run status. Curated snapshots are intentionally excluded.
for source in ("joneps-index", "aseza-index", "nepco", "apc", "jopetrol", "jpmc"):
    published_count = source_counts.get(source, 0)
    check(STATUS.get(source) == published_count,
          f"status.json {source} count {STATUS.get(source)} != published {published_count}")

# Greater Amman local tenders are counted separately from the curated
# international notice, which is also tagged with source "gam".
gam_items = [item for item in jordan
             if item.get("s") == "gam"
             and str(item.get("u", "")).rstrip("/").endswith("adlocaltenders.aspx")]
gam_numbers = [str(item.get("n", "")) for item in gam_items]
check(len(gam_items) > 0, "No published Greater Amman local tenders found")
check(len(gam_numbers) == len(set(gam_numbers)), "Duplicate Greater Amman tender numbers")
check(STATUS.get("gam") == len(gam_items),
      f"status.json GAM count {STATUS.get('gam')} != published local {len(gam_items)}")
for item in gam_items:
    ident = item.get("id", "<missing-id>")
    check(bool(re.fullmatch(r"\d{1,4}/\d{1,4}/20\d{2}", str(item.get("n", "")))),
          f"{ident}: invalid Greater Amman tender number")
    check(valid_iso_date(item.get("q")),
          f"{ident}: missing or invalid document-sale deadline")
    if item.get("q") and item.get("e"):
        check(str(item["q"]) <= str(item["e"]),
              f"{ident}: document-sale deadline follows submission deadline")

# The previously unresolved GAM row was opened through its official detail
# postback. Keep its verified submission deadline in the draft snapshot.
gam_1292 = next((item for item in gam_items if item.get("n") == "1292/2/2026"), None)
check(gam_1292 is not None, "GAM 1292/2/2026 missing from published local tenders")
if gam_1292:
    check(gam_1292.get("e") == "2026-12-30", "GAM 1292/2/2026 submission deadline changed")
    check(gam_1292.get("q") == "2026-12-14", "GAM 1292/2/2026 document-sale deadline changed")
    check(gam_1292.get("ct") == "12:00", "GAM 1292/2/2026 submission cutoff changed")

joneps_index_count = source_counts.get("joneps-index", 0)
joneps_curated_count = source_counts.get("jo", 0)
joneps_crosslink_items = [item for item in jordan if item.get("j")]
joneps_crosslink_count = len(joneps_crosslink_items)
joneps_numbers = {str(item.get("n", "")) for item in jordan if item.get("s") in {"joneps-index", "jo"}}
for item in joneps_crosslink_items:
    reference = str(item.get("j", ""))
    check(bool(re.fullmatch(r"20[0-9]{8}", reference)),
          f"{item.get('id', '<missing-id>')}: invalid JONEPS cross-reference")
    joneps_numbers.add(reference)
joneps_count = len(joneps_numbers)
check(joneps_count > 0, "No JONEPS records or cross-references in Jordan dataset")
check(STATUS.get("joneps-index") == joneps_index_count,
      f"status.json JONEPS index count {STATUS.get('joneps-index')} != published {joneps_index_count}")

try:
    updated = datetime.fromisoformat(str(DATA.get("updated", "")).replace("Z", "+00:00"))
    age_hours = (datetime.now(timezone.utc) - updated.astimezone(timezone.utc)).total_seconds() / 3600
    check(age_hours <= 24, f"data.json is stale ({age_hours:.1f} hours old)")
except Exception:
    errors.append("data.json updated timestamp is missing or invalid")

print(json.dumps({
    "result": "FAIL" if errors else "PASS",
    "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "jordan_records": len(jordan),
    "joneps_records": joneps_count,
    "joneps_index_records": joneps_index_count,
    "joneps_curated_records": joneps_curated_count,
    "joneps_crosslink_records": joneps_crosslink_count,
    "joneps_unique_references": joneps_count,
    "source_counts": dict(sorted(source_counts.items())),
    "duplicate_ids": len(ids) - len(set(ids)),
    "missing_urls": sum(not item.get("u") for item in jordan),
    "missing_deadlines": sum(not item.get("e") for item in jordan),
    "expired_records": sum(bool(item.get("e")) and str(item["e"]) < TODAY for item in jordan),
    "errors": errors,
}, ensure_ascii=False, indent=2))
if errors:
    raise SystemExit(1)
