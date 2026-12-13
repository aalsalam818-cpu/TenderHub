"""Fetch recent EU contract notices from the official TED Search API into data.json."""
import json, re, sys, datetime, urllib.request, urllib.error

URL = "https://api.ted.europa.eu/v3/notices/search"
QUERY = "publication-date>=today(-4) AND notice-type IN (cn-standard cn-social cn-desg) SORT BY publication-date DESC"
FIELDS = ["publication-number", "notice-title", "buyer-name", "buyer-country",
          "classification-cpv", "publication-date", "deadline-receipt-tender-date-lot"]
COUNTRIES = dict(zip(
    "DEU FRA ITA ESP PRT NLD BEL LUX AUT CHE GBR IRL DNK SWE NOR FIN ISL POL CZE SVK HUN ROU BGR GRC CYP MLT HRV SVN SRB BIH MNE MKD ALB EST LVA LTU UKR MDA TUR".split(),
    "ألمانيا,فرنسا,إيطاليا,إسبانيا,البرتغال,هولندا,بلجيكا,لوكسمبورغ,النمسا,سويسرا,بريطانيا,أيرلندا,الدنمارك,السويد,النرويج,فنلندا,آيسلندا,بولندا,التشيك,سلوفاكيا,المجر,رومانيا,بلغاريا,اليونان,قبرص,مالطا,كرواتيا,سلوفينيا,صربيا,البوسنة والهرسك,الجبل الأسود,مقدونيا الشمالية,ألبانيا,إستونيا,لاتفيا,ليتوانيا,أوكرانيا,مولدوفا,تركيا".split(",")))
# CPV prefixes, most specific first
SECTORS = [("4523", "النقل"), ("45", "البناء"), ("44", "البناء"), ("71", "البناء"), ("33", "الصحة"), ("85", "الصحة"), ("80", "التعليم"),
           ("72", "التقنية"), ("48", "التقنية"), ("302", "التقنية"), ("32", "التقنية"),
           ("09", "الطاقة"), ("41", "المياه"), ("651", "المياه"), ("904", "المياه"), ("65", "الطاقة"),
           ("34", "النقل"), ("60", "النقل"), ("63", "النقل"), ("03", "الزراعة"), ("16", "الزراعة"), ("77", "الزراعة")]

def first(v):
    """TED values may be a string, a list, or a {language: value} object."""
    if isinstance(v, dict):
        v = v.get("eng") or next(iter(v.values()), "")
    if isinstance(v, list):
        return first(v[0]) if v else ""
    return str(v or "")

def sector(cpv):
    return next((name for prefix, name in SECTORS if cpv.startswith(prefix)), "أخرى")

def search(page):
    body = json.dumps({"query": QUERY, "fields": FIELDS, "limit": 250, "page": page}).encode()
    req = urllib.request.Request(URL, body, {"Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r).get("notices", [])

def convert(n):
    number = first(n.get("publication-number"))
    country = COUNTRIES.get(first(n.get("buyer-country")))
    title = first(n.get("notice-title")).strip()
    if not (re.fullmatch(r"\d+-\d{4}", number) and country and title):
        return None
    return {"id": number, "c": country, "k": sector(first(n.get("classification-cpv"))),
            "t": title[:220], "b": first(n.get("buyer-name"))[:120],
            "p": first(n.get("publication-date"))[:10],
            "e": first(n.get("deadline-receipt-tender-date-lot"))[:10]}

def main():
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes")
    try:
        notices = []
        for page in range(1, 9):
            batch = search(page)
            notices += batch
            if len(batch) < 250:
                break
        items = [x for x in map(convert, notices) if x]
        if not items:
            raise RuntimeError("no usable notices; sample: " + json.dumps(notices[:1])[:1500])
    except Exception as e:
        detail = e.read().decode(errors="replace")[:1500] if isinstance(e, urllib.error.HTTPError) else ""
        json.dump({"at": now, "ok": False, "error": f"{e} {detail}"}, open("status.json", "w"))
        return
    json.dump({"updated": now, "items": items}, open("data.json", "w"), ensure_ascii=False, separators=(",", ":"))
    json.dump({"at": now, "ok": True, "count": len(items)}, open("status.json", "w"))

main()
