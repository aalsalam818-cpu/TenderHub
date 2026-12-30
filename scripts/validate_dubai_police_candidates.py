"""Validate Dubai Police discovery leads without publishing them to the public feed."""
import datetime
import json
import pathlib
import re
import sys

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
        sources = row.get("evidence_sources", [])
        if len(set(sources)) < 2:
            raise ValueError("candidate requires two independent discovery indexes")
    return payload


def main():
    payload = load_candidates()
    # This validator deliberately has no writer and no import path to fetch_ted.
    # It cannot add candidates to data.json or make them public.
    if PUBLIC_FEED.exists():
        feed = json.loads(PUBLIC_FEED.read_text(encoding="utf-8"))
        public_ids = {str(x.get("id", "")) for x in feed if isinstance(x, dict)}
        leaked = [x["external_ref"] for x in payload["candidates"]
                  if "dubai-police-" + x["external_ref"] in public_ids]
        if leaked:
            raise SystemExit("quarantine leakage into public feed: " + ", ".join(leaked))
    print("PASS: %d Dubai Police leads validated; all remain quarantine-only"
          % len(payload["candidates"]))


if __name__ == "__main__":
    main()
