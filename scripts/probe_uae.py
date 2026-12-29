"""Read-only discovery probe for official UAE public procurement listings.
This script never writes tender records or changes data.json.
"""
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.error import URLError, HTTPError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

SOURCES = [
    ("UAE Federal Ministry of Finance page 1",
     "https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/"),
    ("UAE Federal Ministry of Finance page 2",
     "https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/?mof-dpp-page=2"),
    ("UAE Federal Ministry of Finance page 3",
     "https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/?mof-dpp-page=3"),
    ("UAE Federal Ministry of Finance page 4",
     "https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/?mof-dpp-page=4"),
    ("UAE Federal Ministry of Finance page 5",
     "https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/?mof-dpp-page=5"),
    ("UAE Federal DPP page script",
     "https://mof.gov.ae/wp-content/plugins/mof-dpp/assets/script.js?ver=7.2"),
    ("Dubai Government eSupply home",
     "https://esupply.dubai.gov.ae/web/"),
    ("Dubai Government eSupply current opportunities",
     "https://esupply.dubai.gov.ae/esop/guest/go/public/opportunity/current?customLoginPage=%2Fesupply%2Fweb%2Findex.html&locale=en_GB"),
    ("Dubai Digital Authority public tenders",
     "https://www.digitaldubai.ae/tenders"),
    ("Dubai Police official supplier services",
     "https://www.dubaipolice.gov.ae/app/services/"),
    ("Abu Dhabi Government public tenders",
     "https://www.almaqtaa.gov.ae/en/For-Suppliers/Public-Tenders"),
]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title_on = False
        self.title = []
        self.text = []
        self.links = []
        self.forms = []
        self.controls = []
        self.scripts = []
        self.tables = []
        self.table = None
        self.row = None
        self.cell = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.title_on = True
        if tag == "a" and a.get("href"):
            self.links.append({"href": urljoin(self.base, a["href"]),
                               "text": "", "title": a.get("title", "")})
            self.anchor = self.links[-1]
        if tag == "form":
            self.forms.append({k: a.get(k, "") for k in ("action", "method", "id", "class")})
            self.forms[-1]["action"] = urljoin(self.base, self.forms[-1]["action"])
        if tag in ("input", "select", "button"):
            self.controls.append({"tag": tag, **{k: a.get(k, "") for k in
                                  ("name", "id", "type", "value", "aria-label")}})
        if tag == "script" and a.get("src"):
            self.scripts.append(urljoin(self.base, a["src"]))
        if tag == "table":
            self.table = []
            self.tables.append(self.table)
        if tag == "tr" and self.table is not None:
            self.row = []
            self.table.append(self.row)
        if tag in ("td", "th") and self.row is not None:
            self.cell = []
            self.row.append(self.cell)

    def handle_endtag(self, tag):
        if tag == "title":
            self.title_on = False
        if tag == "a":
            self.anchor = None
        if tag in ("td", "th"):
            self.cell = None
        if tag == "tr":
            self.row = None
        if tag == "table":
            self.table = None

    def handle_data(self, data):
        value = " ".join(data.split())
        if not value:
            return
        if self.title_on:
            self.title.append(value)
        if len(self.text) < 5000:
            self.text.append(value)
        if getattr(self, "anchor", None) is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + value).strip()
        if self.cell is not None:
            self.cell.append(value)

def inspect(name, url):
    print("\n=== SOURCE:", name, "===")
    req = Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; TenderHub public-source verification/1.0)",
        "Accept": "text/html,application/xhtml+xml"
    })
    try:
        with urlopen(req, timeout=45) as response:
            raw = response.read(5_000_000)
            body = raw.decode("utf-8", "replace")
            final_url = response.geturl()
            status = response.status
        p = PageParser()
        p.base = final_url
        p.anchor = None
        p.feed(body)
        rows = []
        for table in p.tables:
            for row in table:
                cells = [" ".join(c).strip() for c in row]
                if any(cells):
                    rows.append(cells)
        endpoint_candidates = sorted(set(re.findall(
            r"""(?i)(?:https?://[^\"'\s<>]+|/[^\"'\s<>]*(?:api|tender|opportunit|search|rfq)[^\"'\s<>]*)""",
            body)))
        print(json.dumps({
            "name": name, "requested_url": url, "final_url": final_url,
            "http_status": status, "html_bytes": len(raw),
            "title": " ".join(p.title)[:300],
            "table_rows": len(rows), "sample_rows": rows[:20],
            "visible_text_sample": " ".join(p.text)[:5000],
            "forms": p.forms[:30], "controls": p.controls[:100],
            "links": p.links[:120], "scripts": p.scripts[:80],
            "endpoint_candidates": endpoint_candidates[:100],
            "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds")
        }, ensure_ascii=False, indent=2))
        return True
    except Exception as exc:
        print(json.dumps({"name": name, "requested_url": url,
                          "error": type(exc).__name__, "message": str(exc)[:500]},
                         ensure_ascii=False))
        return False

def main():
    results = [inspect(name, url) for name, url in SOURCES]
    print("\nPROBE_FINISHED successful_pages=", sum(results), "of", len(results))
    if not any(results):
        raise SystemExit("All official UAE source probes failed")

if __name__ == "__main__":
    main()
