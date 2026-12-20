#!/usr/bin/env python3
"""Read-only NEPCO public tender listing probe; never imports into TenderHub."""
import json
import re
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urljoin

# Arabic listing exposes the full public list; the English mirror may be partial.
URL = "https://www.nepco.com.jo/Tenders.aspx"
MAX_BYTES = 3 * 1024 * 1024

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.links = []
        self._href = None
        self._link_text = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            attrs = dict(attrs)
            self._href = attrs.get("href")
            self._link_text = []

    def handle_data(self, data):
        value = " ".join(data.split())
        if value:
            self.text_parts.append(value)
            if self._href is not None:
                self._link_text.append(value)

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._href is not None:
            self.links.append({"text": " ".join(self._link_text), "href": self._href})
            self._href = None
            self._link_text = []

def main():
    req = urllib.request.Request(URL, headers={
        "User-Agent": "TenderHub-readonly-source-check/1.2",
        "Accept": "text/html,application/xhtml+xml",
    })
    with urllib.request.urlopen(req, timeout=25) as response:
        status = response.status
        final_url = response.geturl()
        body = response.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise RuntimeError("Listing exceeded 3 MiB safety limit")

    parser = PageParser()
    parser.feed(body.decode("utf-8", errors="replace"))
    text = "\n".join(parser.text_parts)

    # Accept the official Arabic listing labels and the English mirror labels.
    numbers = re.findall(
        r"(?:عطاء\s+رقم\s*[:：]?\s*|Bidding\s+No\.?\s*:\s*)([A-Z0-9/-]+)",
        text, flags=re.I
    )
    close_dates = re.findall(
        r"(?:تاريخ\s+الإغلاق\s*[:：]?\s*|Close\s+Date\s*:\s*)(\d{4}-\d{2}-\d{2})",
        text, flags=re.I
    )
    detail_links = [
        {"text": link["text"], "url": urljoin(final_url, link["href"])}
        for link in parser.links
        if link.get("href") and re.search(r"TenderPage\.aspx", link["href"], re.I)
    ]
    joneps_refs = sorted(set(re.findall(
        r"(?:JONEPS|الشراء\s+الإلكتروني\s+الموحد)[^\n]{0,100}?([0-9]{10,})",
        text, flags=re.I
    )))

    # Associate each visible NEPCO listing card with its own JONEPS reference.
    # Candidate crosswalk only; do not merge records on tender number alone.
    tender_headers = list(re.finditer(
        r"(?:عطاء\s+رقم\s*[:：]?\s*|Bidding\s+No\.?\s*:\s*)([A-Z0-9/-]+)",
        text, flags=re.I
    ))
    crosswalk = []
    for index, match in enumerate(tender_headers):
        end = tender_headers[index + 1].start() if index + 1 < len(tender_headers) else len(text)
        card_text = text[match.end():end]
        ref_match = re.search(
            r"(?:JONEPS|الشراء\s+الإلكتروني\s+الموحد)[^\n]{0,100}?([0-9]{10,})",
            card_text, flags=re.I
        )
        date_match = re.search(
            r"(?:تاريخ\s+الإغلاق\s*[:：]?\s*|Close\s+Date\s*:\s*)(\d{4}-\d{2}-\d{2})",
            card_text, flags=re.I
        )
        crosswalk.append({
            "nepco_tender_number": match.group(1),
            "joneps_reference_number": ref_match.group(1) if ref_match else None,
            "close_date": date_match.group(1) if date_match else None,
        })

    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": "National Electric Power Company (NEPCO)",
        "requested_url": URL,
        "final_url": final_url,
        "http_status": status,
        "bytes_read": len(body),
        "purpose": "read-only listing probe; no records imported or published",
        "listing_count_detected": len(numbers),
        "unique_bidding_numbers": sorted(set(numbers)),
        "close_dates_detected": close_dates,
        "detail_links_detected": len(detail_links),
        "detail_links_sample": detail_links[:12],
        "joneps_reference_numbers_detected": joneps_refs,
        "nepco_to_joneps_crosswalk_candidates": crosswalk,
        "crosswalk_items_with_joneps_ref": sum(
            1 for item in crosswalk if item["joneps_reference_number"]
        ),
        "parser_guard": {
            "has_tender_numbers": bool(numbers),
            "has_close_dates": bool(close_dates),
            "has_detail_links": bool(detail_links),
            "detail_links_are_absolute": all(
                item["url"].startswith(("https://", "http://"))
                for item in detail_links
            ),
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if (status != 200 or not numbers or not close_dates or not detail_links
            or not report["parser_guard"]["detail_links_are_absolute"]):
        raise SystemExit("NEPCO listing did not pass minimum structural checks")

if __name__ == "__main__":
    main()
