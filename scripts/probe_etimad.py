"""Read-only discovery probe for Saudi Etimad public tender pages.
This script never writes tender records or changes data.json.
"""
import json
import re
import urllib.request
from urllib.parse import quote, urlencode, urlsplit
from html.parser import HTMLParser

URLS = [
    "https://portal.etimad.sa/en-us/home/gettenderssection",
    "https://portal.etimad.sa/ar-sa/home/gettenderssection",
    "https://etimad.sa/",
]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = False
        self.title_text = []
        self.links = []
        self.scripts = []
        self.forms = []
        self.inputs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.title = True
        if tag == "a" and a.get("href"):
            self.links.append((a.get("href"), a.get("aria-label", "")))
        if tag == "script" and a.get("src"): self.scripts.append(a["src"])
        if tag == "form": self.forms.append({k:a.get(k,"") for k in ("action","method","id","class")})
        if tag in ("input","select"):
            self.inputs.append({k:a.get(k,"") for k in ("type","name","id","value")})
    def handle_endtag(self, tag):
        if tag == "title": self.title = False
    def handle_data(self, data):
        if self.title and data.strip(): self.title_text.append(data.strip())

def probe_public_tenders_api():
    """Read one page from Etimad's public visitor JSON listing."""
    params = {
        "PageSize": 24,
        "PageNumber": 1,
        "PublishDateId": 3,  # last 7 days
        "TenderCategory": 2,  # open for offers
    }
    url = "https://tenders.etimad.sa/Tender/AllSupplierTendersForVisitorAsync?" + urlencode(params)
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/141.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json, text/plain, */*",
    }
    print("\\n=== PUBLIC ETIMAD TENDERS JSON ===")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=45) as response:
            raw = response.read(2_000_000)
            payload = json.loads(raw.decode("utf-8", "replace"))
            rows = payload.get("data")
            total = payload.get("totalCount")
            if not isinstance(rows, list) or not isinstance(total, int):
                raise ValueError("Unexpected JSON structure: expected data[] and integer totalCount")
            fields = (
                "tenderId", "referenceNumber", "tenderIdString", "tenderName",
                "agencyName", "branchName", "tenderTypeId", "tenderTypeName",
                "tenderActivityId", "tenderActivityName", "tenderStatusId",
                "submitionDate", "lastOfferPresentationDate", "remainingDays",
                "condetionalBookletPrice", "invitationCost", "financialFees", "buyingCost", "isUGRP",
            )
            samples = [{key: row.get(key) for key in fields} for row in rows[:3]]
            detail_check = None
            sample = next((row for row in rows if not row.get("isUGRP") and row.get("tenderIdString")), None)
            if sample:
                detail_url = (
                    "https://tenders.etimad.sa/Tender/DetailsForVisitor?STenderId="
                    + quote(str(sample["tenderIdString"]), safe="")
                )
                try:
                    detail_req = urllib.request.Request(detail_url, headers=headers)
                    with urllib.request.urlopen(detail_req, timeout=35) as detail_response:
                        detail_body = detail_response.read(2_000_000).decode("utf-8", "replace")
                        detail_check = {
                            "requested_url": detail_url,
                            "http_status": detail_response.status,
                            "final_url": detail_response.geturl(),
                            "final_host": urlsplit(detail_response.geturl()).hostname,
                            "bytes": len(detail_body.encode("utf-8")),
                            "reference_found": str(sample.get("referenceNumber", "")) in detail_body,
                            "tender_name_found": str(sample.get("tenderName", "")) in detail_body,
                        }
                except Exception as detail_exc:
                    detail_check = {
                        "requested_url": detail_url,
                        "error": type(detail_exc).__name__,
                        "message": str(detail_exc)[:400],
                    }
            print(json.dumps({
                "requested_url": url,
                "http_status": response.status,
                "total_count_last_7_days": total,
                "rows_on_first_page": len(rows),
                "sample_rows": samples,
                "sample_detail_check": detail_check,
                "source": "https://tenders.etimad.sa",
            }, ensure_ascii=False, indent=2))
            return bool(rows)
    except Exception as exc:
        print(json.dumps({
            "requested_url": url,
            "error": type(exc).__name__,
            "message": str(exc)[:500],
        }, ensure_ascii=False))
        return False

def main():
    api_has_rows = probe_public_tenders_api()
    headers = {"User-Agent":"Mozilla/5.0 (compatible; TenderHub public-source verification/1.2)",
               "Accept":"text/html,application/xhtml+xml"}
    failures = 0
    for url in URLS:
        print("\n=== URL", url, "===")
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=35) as response:
                body = response.read(3_000_000).decode("utf-8", "replace")
                print("HTTP", response.status, "FINAL_URL", response.geturl(), "BYTES", len(body))
            p = PageParser(); p.feed(body)
            print("TITLE", " ".join(p.title_text)[:250])
            print("FORMS", p.forms[:15])
            print("INPUTS", p.inputs[:30])
            print("LINKS", p.links[:50])
            print("SCRIPTS", p.scripts[:50])
            # Show only endpoint-like strings found in page source, not arbitrary page content.
            candidates = sorted(set(re.findall(r"""(?i)(?:https?://[^\\"'\s<>]+|/[^\\"'\s<>]*(?:api|tender|competition|search)[^\\"'\s<>]*)""", body)))
            print("ENDPOINT_CANDIDATES", candidates[:80])
        except Exception as e:
            failures += 1
            print("ERROR", type(e).__name__, str(e)[:500])
    if failures == len(URLS) and not api_has_rows:
        raise SystemExit("All official Etimad page and public JSON probes failed")
    print("\nPROBE_FINISHED failures=", failures, "of", len(URLS))

if __name__ == "__main__":
    main()
