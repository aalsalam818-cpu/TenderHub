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
        super().__init__(); self.labels=set(); self.links=[]; self.scripts=[]; self.forms=[]; self.iframes=[]; self.controls=[]; self.title=False; self.title_text=""; self.text_parts=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if a.get("data-label"): self.labels.add(a["data-label"])
        if tag=="a" and a.get("href"): self.links.append(a["href"])
        if tag=="script" and a.get("src"): self.scripts.append(a["src"])
        if tag=="form": self.forms.append({"action":a.get("action",""),"method":a.get("method","")})
        if tag in ("input","select","button"): self.controls.append({"tag":tag,"name":a.get("name",""),"id":a.get("id",""),"type":a.get("type",""),"value":a.get("value","")})
        if tag=="iframe" and a.get("src"): self.iframes.append(a["src"])
        if tag=="title": self.title=True
    def handle_endtag(self, tag):
        if tag=="title": self.title=False
    def handle_data(self, data):
        value=" ".join(data.split())
        if self.title: self.title_text += value
        if value: self.text_parts.append(value)

items = bahrain()
detail_probe = {"accessible": False, "labels": [], "attachment_links": []}
try:
    import urllib.request
    req=urllib.request.Request(items[0]["u"], headers={"User-Agent":"TenderHub/1.0","Accept":"text/html"})
    with urllib.request.urlopen(req, timeout=30) as response:
        html=response.read().decode("utf-8", errors="replace")
        parser=DetailProbe(); parser.feed(html)
        import re
        endpoints=sorted(set(re.findall(r"""["']([^"']*(?:WebService|TenderDetails|Attachment|Document|MediaHandler)[^"']*)["']""",html,re.I)))
        detail_probe={"accessible": response.status==200, "http_status": response.status, "final_url": response.geturl(), "html_bytes": len(html.encode("utf-8")),
                      "page_title": parser.title_text[:180], "labels": sorted(parser.labels),
                      "attachment_links": [x for x in parser.links if any(ext in x.lower() for ext in (".pdf",".doc",".docx",".xls",".xlsx"))][:30],
                      "script_sources": parser.scripts[:30], "forms": parser.forms[:20], "form_controls": parser.controls[:80], "iframes": parser.iframes[:20], "contains_tender_number": items[0]["n"] in " ".join(parser.text_parts), "contains_tender_title": items[0]["t"][:35] in " ".join(parser.text_parts),
                      "possible_detail_endpoints": endpoints[:40], "visible_text_sample": " | ".join(parser.text_parts)[:1600],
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
    assert item["q"] and len(item["q"]) == 10, f"Missing/invalid document purchase deadline: {item['id']}"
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
