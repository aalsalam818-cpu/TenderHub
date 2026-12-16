"""Live acceptance test for Bahrain Tender Board extraction; does not modify data.json."""
import json
from fetch_ted import bahrain, bh_date, BahrainCards

assert bh_date("15 ديسمبر 2026") == "2026-12-15"
fixture = '<div data-index="1" data-type="External" class="rows"><div class="column" data-label="وصف المناقصة / رقم"><a href="/Ar/TenderDetails/?id=1%2f2026%2fBTB"><span>REF-1</span> اختبار عنوان المناقصة</a></div><div class="column" data-label="الجهة المتصرفة">جهة اختبار</div></div>'
parser = BahrainCards(); parser.feed(fixture)
assert len(parser.cards) == 1 and parser.cards[0]["anchor_span"] == "REF-1"

items = bahrain()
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
    "sample": items[:5]
}, ensure_ascii=False, indent=2))
