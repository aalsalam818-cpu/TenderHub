#!/usr/bin/env python3
"""Read-only live verification of NEPCO's official tender register.

Uses the same listing/detail parser as the scheduled production updater, but
never writes data.json. It reports overlap with JONEPS secondary-index IDs only
as cross-source corroboration; NEPCO remains the authoritative source for its
own notices.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.fetch_ted import nepco  # noqa: E402


def main():
    records = nepco()
    if not records:
        raise RuntimeError("NEPCO official parser returned no current records")

    data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    jordan = json.loads((ROOT / "jordan-data.json").read_text(encoding="utf-8"))
    secondary_refs = {
        str(item.get("n", "")).split("-")[0]
        for item in list(data.get("items", [])) + list(jordan.get("items", []))
        if item.get("s") == "joneps-index" and item.get("n")
    }
    overlaps = [
        {
            "nepco_id": item.get("id"),
            "nepco_number": item.get("n"),
            "joneps_reference": item.get("j"),
            "deadline": item.get("e"),
            "title": item.get("t"),
            "official_detail_url": item.get("u"),
        }
        for item in records
        if str(item.get("j", "")) in secondary_refs
    ]
    print(json.dumps({
        "status": "PASS",
        "source": "NEPCO official listing plus individual official detail pages",
        "read_only": True,
        "current_record_count": len(records),
        "unique_ids": len({item.get("id") for item in records}),
        "missing_deadlines": sum(not item.get("e") for item in records),
        "joneps_secondary_index_crosschecks": len(overlaps),
        "crosschecks": overlaps,
        "records": records,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
