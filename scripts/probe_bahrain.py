"""Read-only structure probe for Bahrain's official tender dashboard.

No tender records are imported. Capture table cell attributes and relevant
JavaScript hints to identify how the portal opens tender details.
"""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from datetime import datetime, timezone
import json
import re

URL = "https://etendering.tenderboard.gov.bh/Tenders/publicDash?CTRL_STRDIRECTION=LTR"

class PageProbe(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables = []
        self._table = -1
        self._row = None
        self._row_attrs = {}
        self._cell = None
        self._anchor = None
        self.scripts = []
        self._in_script = False
        self._script_text = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "table":
            self.tables.append([])
            self._table = len(self.tables) - 1
        elif tag == "tr" and self._table >= 0:
            self._row = []
            self._row_attrs = {k: v for k, v in attrs.items()
                               if k in ("id", "class", "onclick", "title", "role")
                               or k.startswith("data-")}
            self.tables[self._table].append({"_row_attrs": self._row_attrs, "_cells": self._row})
        elif tag in ("td", "th") and self._row is not None:
            keep = {k: v for k, v in attrs.items()
                    if k in ("id", "class", "onclick", "title", "role")
                    or k.startswith("data-")}
            self._cell = {"text": "", "links": [], "attrs": keep}
            self._row.append(self._cell)
        elif tag == "a":
            self._anchor = {"href": attrs.get("href", ""), "text": ""}
        elif tag == "script":
            self._in_script = True
            self._script_text = ""
            if attrs.get("src"):
                self.scripts.append({"src": attrs["src"], "hints": []})

    def handle_data(self, data):
        if self._in_script:
            self._script_text += data
        value = " ".join(data.split())
        if value and self._cell is not None:
            self._cell["text"] = (self._cell["text"] + " " + value).strip()
        if value and self._anchor is not None:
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
            self._row_attrs = {}
        elif tag == "table":
            self._table = -1
        elif tag == "script":
            if self._script_text.strip():
                hints = re.findall(
                    r".{0,90}(?:tender|detail|publicDash|ajax|\.aspx|\.ashx).{0,120}",
                    self._script_text, flags=re.I
                )
                if hints:
                    self.scripts.append({"inline_hints": hints[:20]})
            self._in_script = False
            self._script_text = ""

def main():
    req = Request(URL, headers={"User-Agent": "TenderHub-source-check/1.0", "Accept": "text/html"})
    with urlopen(req, timeout=30) as response:
        html = response.read().decode("utf-8", errors="replace")
        status, final_url = response.status, response.geturl()
    parser = PageProbe()
    parser.feed(html)
    rows = [
        {"row_attrs": item["_row_attrs"],
         "cells": [{"text": c["text"], "links": c["links"], "attrs": c["attrs"]}
                   for c in item["_cells"]]}
        for table in parser.tables for item in table
        if any(c["text"] for c in item["_cells"])
    ]
    result = {
        "source": "Bahrain Tender Board", "url": URL, "final_url": final_url,
        "http_status": status,
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="minutes"),
        "table_count": len(parser.tables), "nonempty_rows": len(rows),
        "sample_rows": rows[:15], "script_hints": parser.scripts[:30],
        "detail_function_snippets": [
            html[max(0, m.start()-500):min(len(html), m.end()+1800)]
            for m in list(re.finditer(r"function\\s+openSelectedLiveTenderModal", html, re.I))[:3]
        ],
        "html_bytes": len(html.encode("utf-8")),
        "adapter_status": "structure_probe_only_no_records_imported"
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if status != 200 or not rows:
        raise SystemExit("Bahrain public page did not expose parseable table rows.")

if __name__ == "__main__":
    main()
