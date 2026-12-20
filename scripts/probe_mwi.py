#!/usr/bin/env python3
"""Read-only probe of the official Jordan MWI tender listing; no import or publishing."""
import json
import re
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urljoin

URL = "https://www.mwi.gov.jo/ar/modules/tenders"
MAX_BYTES = 4 * 1024 * 1024

class ListingParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self._href = None
        self._text = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        value = " ".join(data.split())
        if value and self._href is not None:
            self._text.append(value)

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._href is not None:
            self.links.append({"text": " ".join(self._text), "href": self._href})
            self._href = None
            self._text = []

def main():
    req = urllib.request.Request(URL, headers={
        "User-Agent": "TenderHub-readonly-source-check/1.0",
        "Accept": "text/html,application/xhtml+xml",
    })
    with urllib.request.urlopen(req, timeout=25) as response:
        status = response.status
        final_url = response.geturl()
        body = response.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise RuntimeError("MWI listing exceeded 4 MiB safety limit")

    html = body.decode("utf-8", errors="replace")
    parser = ListingParser()
    parser.feed(html)
    all_text = re.sub(r"<[^>]+>", " ", html)
    all_text = " ".join(all_text.split())

    # Collect only links that appear to be individual tender-detail pages.
    detail_links = []
    for item in parser.links:
        href = item.get("href") or ""
        label = item.get("text") or ""
        if href and re.search(r"(details|tender|announcement|listdetails)", href + " " + label, re.I):
            detail_links.append({
                "text": label,
                "url": urljoin(final_url, href)
            })

    page_markers = re.findall(r"(?:صفحة|Page)\\s*([0-9]+)\\s*(?:من|of)\\s*([0-9]+)", all_text, re.I)
    # Detect distinct tender-like titles in visible anchors, without assuming
    # every announcement is an open invitation (awards/addenda may be present).
    tender_like_titles = [
        item["text"] for item in parser.links
        if item["text"] and len(item["text"]) >= 8
        and not re.fullmatch(r"[0-9\\s.…-]+", item["text"])
    ]

    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": "Jordan Ministry of Water and Irrigation",
        "requested_url": URL,
        "final_url": final_url,
        "http_status": status,
        "bytes_read": len(body),
        "purpose": "read-only first-page probe; no records imported or published",
        "visible_detail_links_detected": len(detail_links),
        "detail_links_sample": detail_links[:15],
        "page_markers_detected": page_markers,
        "tender_like_anchor_count": len(tender_like_titles),
        "tender_like_titles_sample": tender_like_titles[:15],
        "parser_guard": {
            "has_detail_links": bool(detail_links),
            "detail_links_are_absolute": all(
                item["url"].startswith(("https://", "http://"))
                for item in detail_links
            ),
            "contains_arabic_tender_page_heading": "العطاءات" in all_text,
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if (status != 200 or not report["parser_guard"]["contains_arabic_tender_page_heading"]
            or not detail_links or not report["parser_guard"]["detail_links_are_absolute"]):
        raise SystemExit("MWI listing did not pass minimum structural checks")

if __name__ == "__main__":
    main()
