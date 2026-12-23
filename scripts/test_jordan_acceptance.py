#!/usr/bin/env python3
"""Acceptance checks for the published Jordan tender dataset."""
# This script is intentionally read-only; it never changes tender records.
import json
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
STATUS = json.loads((ROOT / "status.json").read_text(encoding="utf-8"))
ITEMS = DATA.get("items", [])
TODAY = (datetime.now(timezone.utc) + timedelta(hours=3)).date().isoformat()

jordan = [item for item in ITEMS if item.get("c") == "الأردن"]
errors = []

def check(condition, message):
    if not condition:
        errors.append(message)

check(bool(jordan), "No Jordan records found in data.json")
ids = [item.get("id") for item in jordan]
check(all(ids), "A Jordan record has no ID")
check(len(ids) == len(set(ids)), "Duplicate Jordan record IDs")

for item in jordan:
    ident = item.get("id", "<missing-id>")
    check(bool(item.get("t") or item.get("a")), f"{ident}: missing title")
    check(bool(item.get("b")), f"{ident}: missing buyer")
    check(bool(item.get("e")) and bool(re.fullmatch(r"20\d{2}-\d{2}-\d{2}", str(item.get("e", "")))),
          f"{ident}: missing or invalid closing date")
    check(bool(item.get("u")) and str(item.get("u", "")).startswith("https://"),
          f"{ident}: missing or non-HTTPS original URL")
    if item.get("e") and str(item["e"]) < TODAY:
        errors.append(f"{ident}: expired closing date {item['e']}")
    if item.get("s") == "joneps-index":
        check(bool(re.fullmatch(r"JONEPS-[0-9]{10}-[0-9]{2}", ident)),
              f"{ident}: invalid JONEPS ID")
        check(str(item.get("u", "")).startswith("https://www.joneps.gov.jo/"),
              f"{ident}: not an original JONEPS URL")
        check(bool(re.fullmatch(r"[0-9]{10}-[0-9]{2}", str(item.get("n", "")))),
              f"{ident}: invalid original tender number")

source_counts = Counter(item.get("s", "missing") for item in jordan)
joneps_count = source_counts.get("joneps-index", 0)
check(joneps_count > 0, "No JONEPS records in Jordan dataset")
check(STATUS.get("joneps-index") == joneps_count,
      f"status.json JONEPS count {STATUS.get('joneps-index')} != published {joneps_count}")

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
    "source_counts": dict(sorted(source_counts.items())),
    "duplicate_ids": len(ids) - len(set(ids)),
    "missing_urls": sum(not item.get("u") for item in jordan),
    "missing_deadlines": sum(not item.get("e") for item in jordan),
    "expired_records": sum(bool(item.get("e")) and str(item["e"]) < TODAY for item in jordan),
    "errors": errors,
}, ensure_ascii=False, indent=2))
if errors:
    raise SystemExit(1)
