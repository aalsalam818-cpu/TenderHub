#!/usr/bin/env python3
"""Read-only probe of official Jordan Open Data CKAN datasets.

This does not ingest records into TenderHub. It reports metadata freshness,
resource formats/URLs, and a bounded sample of downloadable CSV resources.
"""
import csv
import io
import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = "https://opendata.gov.jo/api/3/action/package_show"
DATASETS = [
    "tenders-of-government-entities-and-units-benefiting-from-the-government-procurement-depart-1231-2021",
    "tender-invitations-of-supplies-2414-2022",
    "tenders-from-the-department-of-lands-and-survey-3337-2024",
]
MAX_BYTES = 2 * 1024 * 1024

def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "TenderHub-readonly-source-check/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as response:
        raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("JSON response exceeded 2 MiB safety limit")
        return response.status, json.loads(raw.decode("utf-8"))

def inspect_resource(resource):
    result = {
        "name": resource.get("name"),
        "format": resource.get("format") or resource.get("mimetype"),
        "last_modified": resource.get("last_modified"),
        "created": resource.get("created"),
        "updated": resource.get("updated"),
        "qa_updated": (resource.get("qa") or {}).get("updated"),
        "size_bytes": resource.get("size"),
        "url": resource.get("url"),
        "state": resource.get("state"),
    }
    fmt = str(result["format"] or "").lower()
    url = result.get("url")
    if url and ("csv" in fmt or url.lower().endswith(".csv")):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "TenderHub-readonly-source-check/1.0"})
            with urllib.request.urlopen(req, timeout=20) as response:
                sample = response.read(MAX_BYTES + 1)
                result["download_http_status"] = response.status
            if len(sample) > MAX_BYTES:
                result["sample_limit_reached"] = True
                sample = sample[:MAX_BYTES]
            text = sample.decode("utf-8-sig", errors="replace")
            rows = list(csv.reader(io.StringIO(text)))
            result["sample_bytes"] = len(sample)
            result["csv_header"] = rows[0][:30] if rows else []
            result["sample_data_rows"] = max(0, len(rows) - 1)
            result["sample_is_truncated_or_bounded"] = len(sample) >= MAX_BYTES
        except Exception as exc:
            result["download_error"] = f"{type(exc).__name__}: {exc}"
    return result

def main():
    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "read-only metadata/resource probe; no TenderHub ingestion",
        "datasets": [],
    }
    failures = 0
    for dataset_id in DATASETS:
        entry = {"dataset_id": dataset_id}
        try:
            status, payload = get_json(BASE + "?" + urllib.parse.urlencode({"id": dataset_id}))
            entry["api_http_status"] = status
            entry["api_success"] = payload.get("success")
            if not payload.get("success"):
                entry["api_error"] = payload.get("error")
            else:
                data = payload.get("result") or {}
                entry.update({
                    "title": data.get("title"),
                    "notes": data.get("notes"),
                    "metadata_created": data.get("metadata_created"),
                    "metadata_modified": data.get("metadata_modified"),
                    "organization": (data.get("organization") or {}).get("title") or (data.get("organization") or {}).get("display_name"),
                    "license_title": data.get("license_title"),
                    "num_resources": data.get("num_resources"),
                    "resources": [inspect_resource(r) for r in data.get("resources", [])[:5]],
                })
        except Exception as exc:
            failures += 1
            entry["probe_error"] = f"{type(exc).__name__}: {exc}"
        report["datasets"].append(entry)
        time.sleep(1)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if failures == len(DATASETS):
        raise SystemExit("All official CKAN dataset probes failed")

if __name__ == "__main__":
    main()
