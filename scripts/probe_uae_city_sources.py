"""Read-only discovery probe for official UAE emirate procurement portals.
No tender records are written or published by this script.
"""
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar

SOURCES = [
    ("Abu Dhabi Government Procurement Gate tenders",
     "https://supplier.adgpg.gov.ae/pages/tender-list.html"),
    ("Dubai Government eSupply home",
     "https://esupply.dubai.gov.ae/esupply/web/index.html"),
    ("Dubai Government eSupply public current opportunities",
     "https://esupply.dubai.gov.ae/esop/guest/go/public/opportunity/current?customLoginPage=%2Fesupply%2Fweb%2Findex.html&locale=en_GB"),
    ("Dubai Electricity and Water Authority open tenders",
     "https://www.dewa.gov.ae/en/supplier/services/list-of-tender-documents"),
]

class ProbeParser(HTMLParser):
    def __init__(self, base):
        super().__init__()
        self.base = base
        self.title_on = False
        self.title = []
        self.text = []
        self.links = []
        self.scripts = []
        self.tables = []
        self.table = None
        self.row = None
        self.cell = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.title_on = True
        if tag == "script" and a.get("src"):
            self.scripts.append(urljoin(self.base, a["src"]))
        if tag == "a" and a.get("href"):
            self.links.append({"url": urljoin(self.base, a["href"]), "text": ""})
            self.anchor = self.links[-1]
        if tag == "table":
            self.table = []
            self.tables.append(self.table)
        elif tag == "tr" and self.table is not None:
            self.row = []
            self.table.append(self.row)
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []
            self.row.append(self.cell)

    def handle_endtag(self, tag):
        if tag == "title":
            self.title_on = False
        elif tag == "a":
            self.anchor = None
        elif tag in ("td", "th"):
            self.cell = None
        elif tag == "tr":
            self.row = None
        elif tag == "table":
            self.table = None

    def handle_data(self, data):
        value = " ".join(data.split())
        if not value:
            return
        if self.title_on:
            self.title.append(value)
        if len(self.text) < 3000:
            self.text.append(value)
        if getattr(self, "anchor", None) is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + value).strip()
        if self.cell is not None:
            self.cell.append(value)

def inspect(name, url):
    request = Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; TenderHub official-source discovery/1.0)",
        "Accept": "text/html,application/xhtml+xml"
    })
    try:
        if name == "Dubai Government eSupply public current opportunities":
            # Establish the public guest session from the official portal first.
            opener = build_opener(HTTPCookieProcessor(CookieJar()))
            home = Request("https://esupply.dubai.gov.ae/esupply/web/index.html",
                           headers={"User-Agent": request.get_header("User-agent")})
            with opener.open(home, timeout=30) as home_response:
                home_response.read(1_000_000)
            with opener.open(request, timeout=30) as response:
                raw = response.read(5_000_000)
                final_url = response.geturl()
                status = response.status
        else:
            with urlopen(request, timeout=30) as response:
                raw = response.read(5_000_000)
                final_url = response.geturl()
                status = response.status
        body = raw.decode("utf-8", "replace")
        parser = ProbeParser(final_url)
        parser.anchor = None
        parser.feed(body)
        rows = []
        for table in parser.tables:
            for row in table:
                cells = [" ".join(cell).strip() for cell in row]
                if any(cells):
                    rows.append(cells)
        endpoint_candidates = sorted(set(re.findall(
            r"""(?i)(?:https?://[^\"'\\s<>]+|/[^\"'\\s<>]*(?:api|tender|opportunit|search|rfq|graphql)[^\"'\\s<>]*)""",
            body
        )))
        return {
            "name": name, "requested_url": url, "final_url": final_url,
            "http_status": status, "html_bytes": len(raw),
            "title": " ".join(parser.title)[:300],
            "table_rows": len(rows), "sample_rows": rows[:15],
            "visible_text_sample": " ".join(parser.text)[:3500],
            "scripts": parser.scripts[:80], "links": parser.links[:120],
            "endpoint_candidates": endpoint_candidates[:100],
            "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds")
        }
    except Exception as exc:
        return {
            "name": name, "requested_url": url,
            "error": type(exc).__name__, "message": str(exc)[:500],
            "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds")
        }

def inspect_assets():
    assets = {
        "ADGPG tender-list JavaScript": "https://supplier.adgpg.gov.ae/assets/js/page.tenderlist.js",
        "ADGPG shared store JavaScript": "https://supplier.adgpg.gov.ae/assets/js/common.store.js",
        "ADGPG helper JavaScript": "https://supplier.adgpg.gov.ae/assets/js/helper.js",
        "Dubai eSupply guest script include": "https://esupply.dubai.gov.ae/esop/guest/jai/mfe?part=scriptInclude",
        "Dubai eSupply guest JS module": "https://esupply.dubai.gov.ae/esop/guest/jai/mfe?part=jsModule",
        "Dubai eSupply main JavaScript": "https://esupply.dubai.gov.ae/esupply/js/main.js",
        "DEWA JavaScript bundle": "https://www.dewa.gov.ae/bundles/js?v=ii8mhO1iagDz6pOrW55-LFP0_UnUpfHgDQVv9y4QgWg1"
    }
    output = []
    for name, url in assets.items():
        try:
            req = Request(url, headers={"User-Agent": "Mozilla/5.0 TenderHub public-source probe"})
            with urlopen(req, timeout=30) as response:
                raw = response.read(4_000_000)
                text_body = raw.decode("utf-8", "replace")
                candidates = sorted(set(re.findall(
                    r"""(?i)(?:https?://[^\"'\\s<>]+|/[^\"'\\s<>]*(?:api|tender|opportunit|search|rfq|graphql)[^\"'\\s<>]*)""",
                    text_body
                )))
                interesting = []
                markers = ("almaqt", "fetch(", "axios", ".post(", ".get(", "endpoint",
                           "tender-li", "tenderlist", "apiurl", "baseurl", "limit",
                           "offset", "method:")
                for line_number, line in enumerate(text_body.splitlines(), 1):
                    if any(marker in line.lower() for marker in markers):
                        interesting.append({"line": line_number, "text": line[:1000]})
                sample_limit = 30000 if name == "ADGPG tender-list JavaScript" else 10000 if name == "ADGPG shared store JavaScript" else 1200
                output.append({"name": name, "url": url, "status": response.status,
                               "bytes": len(raw), "content_type": response.headers.get("Content-Type"),
                               "endpoint_candidates": candidates[:160],
                               "interesting_lines": interesting[:180],
                               "text_sample": text_body[:sample_limit]})
        except Exception as exc:
            output.append({"name": name, "url": url, "error": type(exc).__name__,
                           "message": str(exc)[:400]})
    return output

def probe_adgpg_api():
    base = "https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender"
    list_url = base + "/List"
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
        "Origin": "https://supplier.adgpg.gov.ae",
        "Referer": "https://supplier.adgpg.gov.ae/pages/tender-list.html"
    }
    all_items = []
    page_report = []
    try:
        expected_count = None
        for offset in range(0, 200, 10):
            body = ("status=OPEN&offset=" + str(offset) +
                    "&limit=10&Category=&Entity=&Sorting=LAST_CREATED&DueDate=&Name=")
            request = Request(list_url, data=body.encode("utf-8"), headers=headers, method="POST")
            with urlopen(request, timeout=30) as response:
                parsed = json.loads(response.read(4_000_000).decode("utf-8", "replace"))
                if response.status != 200 or not isinstance(parsed.get("TenderList"), list):
                    raise RuntimeError("Unexpected ADGPG list response: " + repr(parsed.get("ResponseStatus")))
            if expected_count is None:
                expected_count = int(parsed.get("TenderCount") or 0)
            elif int(parsed.get("TenderCount") or 0) != expected_count:
                raise RuntimeError("ADGPG TenderCount changed during pagination")
            items = parsed.get("TenderList") or []
            page_report.append({"offset": offset, "returned": len(items)})
            if not items:
                break
            all_items.extend(items)
            if len(all_items) >= expected_count:
                break
        ids = [str(item.get("TenderID")) for item in all_items]
        if len(ids) != len(set(ids)):
            raise RuntimeError("Duplicate ADGPG TenderID across pages")
        details = []
        for item in all_items[:3]:
            tender_id = item.get("TenderID")
            detail_url = base + "/Details/" + str(tender_id) + "?recommendedLimit=3"
            req = Request(detail_url, headers={
                "User-Agent": headers["User-Agent"], "Accept": "application/json, text/plain, */*",
                "Origin": "https://supplier.adgpg.gov.ae",
                "Referer": "https://supplier.adgpg.gov.ae/pages/tender-list.html"
            })
            try:
                with urlopen(req, timeout=30) as response:
                    detail_body = response.read(1_000_000).decode("utf-8", "replace")
                    detail = json.loads(detail_body)
                    details.append({"tender_id": tender_id, "status": response.status,
                                    "keys": sorted(detail.keys()) if isinstance(detail, dict) else [],
                                    "sample": detail})
            except Exception as exc:
                details.append({"tender_id": tender_id, "error": type(exc).__name__,
                                "message": str(exc)[:400]})
        public_detail = {}
        if all_items:
            tender_id = all_items[0].get("TenderID")
            public_url = "https://supplier.adgpg.gov.ae/pages/tender-detail.html?tenderid=" + str(tender_id)
            try:
                req = Request(public_url, headers={"User-Agent": headers["User-Agent"], "Accept": "text/html"})
                with urlopen(req, timeout=30) as response:
                    raw = response.read(1_000_000).decode("utf-8", "replace")
                    title = re.search(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)
                    public_detail = {"url": public_url, "status": response.status,
                                     "final_url": response.geturl(),
                                     "title": re.sub(r"\\s+", " ", title.group(1)).strip() if title else ""}
            except Exception as exc:
                public_detail = {"url": public_url, "error": type(exc).__name__,
                                 "message": str(exc)[:400]}
        return {
            "list_url": list_url, "http_status": 200,
            "reported_tender_count": expected_count,
            "collected_count": len(all_items), "unique_ids": len(set(ids)),
            "page_report": page_report,
            "sample": all_items[:5], "detail_samples": details,
            "public_detail_page": public_detail,
            "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds")
        }
    except Exception as exc:
        return {"list_url": list_url, "error": type(exc).__name__,
                "message": str(exc)[:500], "page_report": page_report,
                "collected_count": len(all_items)}

def main():
    results = [inspect(name, url) for name, url in SOURCES]
    assets = inspect_assets()
    adgpg_api = probe_adgpg_api()
    print(json.dumps({"results": results, "assets": assets, "adgpg_api": adgpg_api}, ensure_ascii=False, indent=2))
    successes = sum(1 for item in results if "http_status" in item and item["http_status"] == 200)
    print("UAE_CITY_PROBE_FINISHED successful_pages=", successes, "of", len(results))

if __name__ == "__main__":
    main()
