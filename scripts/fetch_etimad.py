"""Read-only importer for the public Saudi Etimad visitor tender listing.

Fetches open-for-offers notices from the official Etimad public JSON endpoint.
No account, credentials, or writes to the repository are used.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

BASE = "https://tenders.etimad.sa"
LISTING = BASE + "/Tender/AllSupplierTendersForVisitorAsync"
PAGE_SIZE = 24
PUBLISH_DATE_ID = 3  # published within the last 7 days
TENDER_CATEGORY = 2  # open for offers
MAX_PAGES = 100
MAX_RESTARTS = 3
PAUSE_SECONDS = 1.0

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/141.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
}

def request_page(page):
    params = {
        "PageSize": PAGE_SIZE,
        "PageNumber": page,
        "PublishDateId": PUBLISH_DATE_ID,
        "TenderCategory": TENDER_CATEGORY,
    }
    url = LISTING + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=45) as response:
        payload = json.loads(response.read(4_000_000).decode("utf-8", "replace"))
    if not isinstance(payload, dict):
        raise ValueError("Etimad returned a non-object JSON response")
    rows = payload.get("data")
    total = payload.get("totalCount")
    if not isinstance(rows, list) or not isinstance(total, int):
        raise ValueError("Etimad JSON schema mismatch: expected data[] and totalCount")
    return rows, total

def date_only(value):
    value = str(value or "").strip()
    return value[:10] if re.match(r"^\\d{4}-\\d{2}-\\d{2}", value) else ""

def sector_for(activity):
    value = str(activity or "").lower()
    groups = [
        ("الصحة", ("طبي", "صحي", "دواء", "مستشفى", "صيدل", "علاج")),
        ("التقنية", ("تقنية", "حاسب", "برمج", "اتصالات", "شبكات", "نظم المعلومات", "الالكترون")),
        ("التعليم", ("تعليم", "تدريب", "مدرس", "جامع", "تعليمي")),
        ("الطاقة", ("كهرب", "طاقة", "نفط", "غاز", "وقود", "بتروكيما")),
        ("المياه", ("مياه", "صرف صحي", "تحلية", "ري")),
        ("النقل", ("نقل", "مركبات", "سيارات", "طيران", "شحن", "طرق")),
        ("الزراعة", ("زراع", "محاصيل", "حيوانات", "بيطر", "أعلاف")),
        ("البناء", ("إنشاء", "انشاء", "مقاولات", "مبان", "بناء", "ترميم", "هندسة", "صيانة المباني")),
    ]
    for label, words in groups:
        if any(word in value for word in words):
            return label
    return "أخرى"

def convert(row, today):
    if row.get("isUGRP"):
        return None
    reference = str(row.get("referenceNumber") or "").strip()
    name = str(row.get("tenderName") or "").strip()
    agency = str(row.get("agencyName") or "").strip()
    encoded_id = row.get("tenderIdString")
    published = date_only(row.get("submitionDate"))
    deadline = date_only(row.get("lastOfferPresentationDate"))
    if not (reference and name and agency and encoded_id and published):
        return None
    if deadline and deadline < today:
        return None
    detail_url = (
        BASE + "/Tender/DetailsForVisitor?STenderId="
        + urllib.parse.quote(str(encoded_id), safe="")
    )
    activity = str(row.get("tenderActivityName") or "").strip()
    return {
        "id": "SA-" + reference,
        "s": "sa",
        "c": "السعودية",
        "k": sector_for(activity),
        "t": name[:300],
        "a": activity[:180],
        "b": agency[:180],
        "p": published,
        "e": deadline,
        "n": reference,
        "v": str(row.get("tenderTypeName") or "").strip(),
        "u": detail_url,
    }

def fetch():
    today = datetime.now(ZoneInfo("Asia/Riyadh")).date().isoformat()
    last_error = None
    for restart in range(MAX_RESTARTS + 1):
        raw_seen = set()
        output = {}
        total_count = None
        page = 1
        restart_needed = False
        while page <= MAX_PAGES:
            try:
                rows, total_count = request_page(page)
            except urllib.error.HTTPError as exc:
                if exc.code == 400 and page > 1:
                    if total_count is not None and page * PAGE_SIZE >= total_count:
                        break
                    last_error = "HTTP 400 at page " + str(page)
                    restart_needed = True
                    break
                raise
            if not rows:
                break
            for row in rows:
                key = row.get("tenderId") or row.get("referenceNumber")
                if key is None:
                    continue
                raw_seen.add(str(key))
                if str(key) in output:
                    continue
                item = convert(row, today)
                if item:
                    output[str(key)] = item
            if total_count is not None and len(raw_seen) >= total_count:
                break
            if len(rows) < PAGE_SIZE:
                break
            page += 1
            if page <= MAX_PAGES:
                time.sleep(PAUSE_SECONDS)
        else:
            raise RuntimeError("Etimad pagination exceeded safety limit of " + str(MAX_PAGES))
        if not restart_needed:
            items = sorted(output.values(), key=lambda item: (item["p"], item["id"]), reverse=True)
            if not items:
                raise RuntimeError("Etimad returned no valid open tender records")
            return items
        if restart < MAX_RESTARTS:
            time.sleep(3)
    raise RuntimeError("Etimad pagination could not complete safely: " + str(last_error))

def main():
    items = fetch()
    print(json.dumps({
        "source": BASE,
        "filter": {"published_within_days": 7, "open_for_offers": True},
        "count": len(items),
        "items": items,
    }, ensure_ascii=False, separators=(",", ":")))

if __name__ == "__main__":
    main()
