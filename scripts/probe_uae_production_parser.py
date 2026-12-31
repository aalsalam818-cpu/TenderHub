"""Exercise the production UAE public-listing parser without changing project data."""
import json
import sys
from datetime import datetime, timezone
sys.path.insert(0, "scripts")
import fetch_ted

try:
    records = fetch_ted.uae()
    ids = [row["id"] for row in records]
    print(json.dumps({
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "result": "PASS",
        "active_records": len(records),
        "unique_ids": len(set(ids)),
        "duplicates": sorted({x for x in ids if ids.count(x) > 1}),
        "records": [
            {"id": r["id"], "number": r["n"], "buyer": r["b"],
             "title": r["t"], "open": r["p"], "close": r["e"], "url": r["u"]}
            for r in records
        ],
    }, ensure_ascii=False, indent=2))
    if len(ids) != len(set(ids)):
        raise SystemExit("Duplicate UAE RFQ identifiers detected")
except Exception as exc:
    print(json.dumps({
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "result": "FAIL",
        "error_type": type(exc).__name__,
        "error": str(exc),
    }, ensure_ascii=False, indent=2))
    raise SystemExit(0)
