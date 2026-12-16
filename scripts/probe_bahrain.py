"""Read-only connectivity probe for Bahrain's official public tender dashboard.

This deliberately does not write to data.json. It records the public page's
table rows and links so the extraction adapter can be implemented against
observed markup rather than guessed selectors.
"""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
import json
from datetime import datetime, timezone

URL = "https://etendering.tenderboard.gov.bh/Tenders/publicDash?CTRL_STRDIRECTION=LTR"

class PageProbe(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables = []
        self.links = []
        self._table = -1
        self._row = None
        self._cell = None
        self._anchor = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "table":
            self.tables.append([])
            self._table = len(self.tables) - 1
        elif tag == "tr" and self._table >= 0:
            self._row = []
            self.tables[self._table].append(self._row)
        elif tag in ("td", "th") and self._row is not None:
            self._cell = {"text": "", "links": []}
            self._row.append(self._cell)
        elif tag == "a":
            self._anchor = {"href": attrs.get("href", ""), "text": ""}

    def handle_data(self, data):
        value = " ".join(data.split())
        if not value:
            return
        if self._cell is not None:
            self._cell["text"] = (self._cell["text"] + " " + value).strip()
        if self._anchor is not None:
            self._anchor["text"] = (self._anchor["text"] + " " + value).strip()

    def handle_endtag(self, tag):
        if tag == "a" and self._anchor is not None:
            if self._cell is not None and self._anchor["href"]:
                self._cell["links"].append(self._anchor)
            self._anchor = None
        elif tag in ("td", "th"):
            self._cell = None
        elif tag == "tr":
            self._row = None
        elif tag == "table":
            self._table = -1

def main():
    req = Request(URL, headers={"User-Agent": "TenderHub-source-check/1.0", "Accept": "text/html"})
    with urlopen(req, timeout=30) as response:
        html = response.read().decode("utf-8", errors="replace")
        status = response.status
        final_url = response.geturl()
    parser = PageProbe()
    parser.feed(html)
    nonempty = [
        [{"text": c["text"], "links": c["links"]} for c in row]
        for table in parser.tables for row in table
        if any(c["text"] for c in row)
    ]
    result = {
        "source": "Bahrain Tender Board",
        "url": URL,
        "final_url": final_url,
        "http_status": status,
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="minutes"),
        "table_count": len(parser.tables),
        "nonempty_rows": len(nonempty),
        "sample_rows": nonempty[:12],
        "adapter_status": "probe_only_no_records_imported"
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if status != 200 or not nonempty:
        raise SystemExit("Bahrain public page did not expose parseable table rows; no data imported.")

if __name__ == "__main__":
    main()
