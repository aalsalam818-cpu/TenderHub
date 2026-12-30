import datetime
import sys

sys.path.insert(0, "scripts")
from fetch_ted import fallback_source_items

NOW = datetime.datetime(2026, 12, 28, 12, 0, tzinfo=datetime.timezone.utc)

# A future due date cannot prove that a publisher's notice remains OPEN
# when the live publisher cannot be verified.
for source in ("adgpg", "dewa", "esupply", "digitaldubai"):
    stale_notice = {
        "id": f"{source}-stale-regression",
        "s": source,
        "c": "الإمارات",
        "t": "Regression fixture",
        "e": "2099-12-31",
    }
    assert fallback_source_items(source, [stale_notice], now_utc=NOW) == [], (
        f"{source} must fail closed after a source outage"
    )

# Fail-closed rules must not suppress other publishers' current records.
current_ted = {
    "id": "ted-current-regression",
    "s": "ted",
    "c": "ألمانيا",
    "t": "Current TED fixture",
    "e": "2099-12-31",
}
expired_ted = {
    "id": "ted-expired-regression",
    "s": "ted",
    "c": "ألمانيا",
    "t": "Expired TED fixture",
    "e": "2000-01-01",
}
other_source = {
    "id": "other-regression",
    "s": "other",
    "c": "ألمانيا",
    "t": "Wrong source fixture",
    "e": "2099-12-31",
}
assert fallback_source_items(
    "ted",
    [
        {
            "id": "digitaldubai-stale-regression",
            "s": "digitaldubai",
            "c": "الإمارات",
            "t": "Stale Dubai fixture",
            "e": "2099-12-31",
        },
        current_ted,
        expired_ted,
        other_source,
    ],
    now_utc=NOW,
) == [current_ted]

print("PASS: Dubai and ADGPG fail-closed plus non-Dubai fallback regression tests", flush=True)
