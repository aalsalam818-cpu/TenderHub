#!/usr/bin/env python3
"""Ensure verified NEPCO notices replace matching secondary JONEPS index copies."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.fetch_ted import prefer_official_nepco_records

sample = [
    {"id": "JONEPS-2026005116-00", "s": "joneps-index", "n": "2026005116-00"},
    {"id": "JONEPS-2026005108-00", "s": "joneps-index", "n": "2026005108-00"},
    {"id": "JONEPS-2026004999-00", "s": "joneps-index", "n": "2026004999-00"},
    {"id": "NEPCO-88-2026", "s": "nepco", "n": "88/2026", "j": "2026005116"},
    {"id": "NEPCO-83-2026", "s": "nepco", "n": "83/2026", "j": "2026005108"},
]
result = prefer_official_nepco_records(sample)
ids = {item["id"] for item in result}
assert "NEPCO-88-2026" in ids and "NEPCO-83-2026" in ids
assert "JONEPS-2026005116-00" not in ids
assert "JONEPS-2026005108-00" not in ids
assert "JONEPS-2026004999-00" in ids
print("PASS: official NEPCO records take precedence; unrelated JONEPS index records remain.")
