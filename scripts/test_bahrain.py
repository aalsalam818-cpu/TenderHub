"""Live acceptance test for Bahrain Tender Board extraction; does not modify data.json."""
import json
from html.parser import HTMLParser
from fetch_ted import bahrain, bh_date, BahrainCards

assert bh_date("15 ديسمبر 2026") == "2026-12-15"
fixture = '<div data-index="1" data-type="External" class="rows"><div class="column" data-label="وصف المناقصة / رقم"><a href="/Ar/TenderDetails/?id=1%2f2026%2fBTB"><span>REF-1</span> اختبار عنوان المناقصة</a></div><div class="column" data-label="الجهة المتصرفة">جهة اختبار</div></div>'
parser = BahrainCards(); parser.feed(fixture)
assert len(parser.cards) == 1 and parser.cards[0]["anchor_span"] == "REF-1"

class DetailProbe(HTMLParser):
    def __init__(self):
        super().__init__(); self.labels=set(); self.links=[]; self.title=False; self.title_text=""
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if a.get("data-label"): self.labels.add(a["data-label"])
        if tag=="a" and a.get("href"): self.links.append(a["href"])
        if tag=="title": self.title=True
    def handle_endtag(self, tag):
        if tag=="title": self.title=False
    def handle_data(self, data):
        if self.title: self.title_text += data.strip()

items = bahrain()
detail_probe = {"accessible": False, "labels": [], "attachment_links": []}
try:
    import urllib.request
    req=urllib.request.Request(items[0]["u"], headers={"User-Agent":"TenderHub/1.0","Accept":"text/html"})
    with urllib.request.urlopen(req, timeout=30) as response:
        html=response.read().decode("utf-8", errors="replace")
        parser=DetailProbe(); parser.feed(html)
        detail_probe={"accessible": response.status==200, "http_status": response.status,
                      "page_title": parser.title_text[:180], "labels": sorted(parser.labels),
                      "attachment_links": [x for x in parser.links if any(ext in x.lower() for ext in (".pdf",".doc",".docx",".xls",".xlsx"))][:30],
                      "link_count": len(parser.links)}
except Exception as exc:
    detail_probe={"accessible": False, "error": str(exc)[:300]}
ids = [x["id"] for x in items]
assert len(items) >= 47, f"Expected records across 47 pages; got {len(items)}"
assert len(ids) == len(set(ids)), "Duplicate Bahrain IDs detected"
for item in items:
    assert item["s"] == "bh" and item["c"] == "البحرين"
    assert item["t"] and item["b"] and item["p"]
    assert item["v"] in ("مطروحة من المجلس", "داخلية")
    assert not item["q"] or len(item["q"]) == 10
    assert item["u"].startswith("https://tenderboard.gov.bh/Ar/TenderDetails/")
    assert len(item["p"]) == 10
    assert not item["e"] or len(item["e"]) == 10
print(json.dumps({
    "status": "PASS",
    "source": "Bahrain Tender Board",
    "records": len(items),
    "unique_ids": len(set(ids)),
    "with_closing_date": sum(bool(x["e"]) for x in items),
    "with_document_purchase_deadline": sum(bool(x["q"]) for x in items),
    "tender_types": {v: sum(x["v"] == v for x in items) for v in ("مطروحة من المجلس", "داخلية")},
    "detail_page_probe": detail_probe,
    "sample": items[:5]
}, ensure_ascii=False, indent=2))
