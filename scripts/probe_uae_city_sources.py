"""Read-only discovery probe for official UAE emirate procurement portals.
No tender records are written or published by this script.
"""
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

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

def main():
    results = [inspect(name, url) for name, url in SOURCES]
    print(json.dumps({"results": results}, ensure_ascii=False, indent=2))
    successes = sum(1 for item in results if "http_status" in item and item["http_status"] == 200)
    print("UAE_CITY_PROBE_FINISHED successful_pages=", successes, "of", len(results))

if __name__ == "__main__":
    main()
