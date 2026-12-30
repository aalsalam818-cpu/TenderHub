"""Validate Dubai Police discovery leads without publishing them to the public feed."""
import datetime
import json
import pathlib
import re
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parents[1]
CANDIDATE_FILE = ROOT / "data" / "quarantine" / "dubai_police_candidates.json"
PUBLIC_FEED = ROOT / "data.json"


def load_candidates(path=CANDIDATE_FILE):
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("publication_status") != "quarantine_only":
        raise ValueError("Dubai Police candidates must remain quarantined")
    rows = payload.get("candidates")
    if not isinstance(rows, list):
        raise ValueError("candidates must be a list")
    seen = set()
    for row in rows:
        ref = str(row.get("external_ref", "")).strip()
        if not re.fullmatch(r"[0-9]{6,20}", ref):
            raise ValueError("invalid external reference: " + ref)
        if ref in seen:
            raise ValueError("duplicate external reference: " + ref)
        seen.add(ref)
        if row.get("status") != "unverified_quarantine":
            raise ValueError("unverified candidate cannot change publication status")
        if row.get("authority_claim") != "Dubai Police":
            raise ValueError("unexpected authority claim")
        datetime.date.fromisoformat(row["deadline"])
        urls = row.get("evidence_urls", [])
        if not urls:
            raise ValueError("candidate requires traceable evidence URLs")
        if any(urlparse(url).scheme != "https" or not urlparse(url).netloc for url in urls):
            raise ValueError("evidence URL must be an absolute HTTPS URL")
        if row.get("evidence_strength") != "cross_listed_aggregator_only":
            raise ValueError("aggregator-only evidence must remain explicitly unverified")
    return payload


def public_feed_ids(path=PUBLIC_FEED):
    """Read both supported feed encodings and return IDs from the actual items array."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    # Some repository revisions store the JSON document as a JSON string.
    if isinstance(raw, str):
        raw = json.loads(raw)
    if isinstance(raw, dict):
        rows = raw.get("items")
    elif isinstance(raw, list):
        rows = raw
    else:
        rows = None
    if not isinstance(rows, list):
        raise ValueError("public feed must be a list or an object with an items list")
    return {str(row.get("id", "")) for row in rows if isinstance(row, dict)}


def assert_no_quarantine_leak(payload, feed_path=PUBLIC_FEED):
    if not feed_path.exists():
        return
    public_ids = public_feed_ids(feed_path)
    leaked = [row["external_ref"] for row in payload["candidates"]
              if "dubai-police-" + row["external_ref"] in public_ids]
    if leaked:
        raise ValueError("quarantine leakage into public feed: " + ", ".join(leaked))


def main():
    payload = load_candidates()
    # This validator deliberately has no writer and no import path to fetch_ted.
    # It cannot add candidates to data.json or make them public.
    assert_no_quarantine_leak(payload)
    print("PASS: %d Dubai Police leads validated; all remain quarantine-only"
          % len(payload["candidates"]))


if __name__ == "__main__":
    main()
