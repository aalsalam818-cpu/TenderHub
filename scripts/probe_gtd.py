#!/usr/bin/env python3
"""Read-only probe of the official Jordan Government Tenders Department page."""
import json
import re
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urljoin

URL = "https://www.gtd.gov.jo/AR/Modules/Tenders"
MAX_BYTES = 4 * 1024 * 1024

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []
        self.href = None
        self.label = []
    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            self.href = dict(attrs).get("href")
            self.label = []
    def handle_data(self, data):
        s = " ".join(data.split())
        if s and self.href is not None:
            self.label.append(s)
    def handle_endtag(self, tag):
        if tag.lower() == "a" and self.href is not None:
            self.items.append({"text": " ".join(self.label), "href": self.href})
            self.href, self.label = None, []

def main():
    req = urllib.request.Request(URL, headers={
        "User-Agent": "TenderHub-readonly-source-check/1.0",
        "Accept": "text/html,application/xhtml+xml",
    })
    with urllib.request.urlopen(req, timeout=25) as response:
        status, final_url = response.status, response.geturl()
        body = response.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise RuntimeError("GTD page exceeded 4 MiB safety limit")
    html = body.decode("utf-8", errors="replace")
    text = " ".join(re.sub(r"<[^>]+>", " ", html).split())
    parser = Links()
    parser.feed(html)
    pdfs = [
        {"text": x["text"], "url": urljoin(final_url, x["href"])}
        for x in parser.items
        if x["href"] and re.search(r"\\.pdf(?:$|[?#])", x["href"], re.I)
    ]
    details = [
        {"text": x["text"], "url": urljoin(final_url, x["href"])}
        for x in parser.items
        if x["href"] and re.search(r"(tender|eb_tenders|announcement)", x["href"], re.I)
    ]
    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": "Jordan Government Tenders Department (GTD)",
        "requested_url": URL, "final_url": final_url,
        "http_status": status, "bytes_read": len(body),
        "purpose": "read-only page probe; no documents downloaded, no import or publishing",
        "pdf_links_detected": len(pdfs), "pdf_links_sample": pdfs[:20],
        "tender_related_links_detected": len(details), "links_sample": details[:20],
        "text_sample": text[:1200],
        "guards": {
            "status_200": status == 200,
            "official_domain": final_url.startswith("https://www.gtd.gov.jo/"),
            "has_gtd_identity": "دائرة العطاءات الحكومية" in text or "Government Tenders Department" in text,
            "links_absolute": all(x["url"].startswith("https://") for x in pdfs + details),
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not all(report["guards"].values()):
        raise SystemExit("GTD page did not pass minimum identity/structure checks")

if __name__ == "__main__":
    main()
