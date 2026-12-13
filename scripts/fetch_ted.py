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

CPV_AR = {
    "03": "توريد منتجات زراعية وغذائية خام", "09": "توريد وقود أو طاقة", "14": "توريد مواد تعدين", "15": "توريد مواد غذائية ومشروبات",
    "16": "توريد آليات زراعية", "18": "توريد ألبسة وأحذية", "19": "توريد جلود وأقمشة وبلاستيك", "22": "طباعة ومطبوعات",
    "24": "توريد مواد كيميائية", "30": "توريد حواسيب وأجهزة مكتبية", "31": "توريد معدات كهربائية", "32": "معدات اتصالات وشبكات",
    "33": "توريد أدوية ومعدات طبية", "34": "توريد مركبات ومعدات نقل", "35": "معدات أمن وإطفاء", "37": "معدات رياضية وموسيقية",
    "38": "أجهزة مخبرية وقياس", "39": "توريد أثاث وتجهيزات ومواد تنظيف", "41": "توريد مياه", "42": "توريد آلات صناعية",
    "43": "آليات إنشاء وتعدين", "44": "توريد مواد بناء", "45": "أعمال إنشائية", "4521": "إنشاء مبانٍ",
    "4523": "إنشاء وصيانة طرق", "4524": "أعمال منشآت مائية", "4526": "أعمال أسقف وأعمال إنشائية خاصة", "453": "تمديدات وتركيبات المباني",
    "454": "أعمال تشطيب المباني", "48": "توريد برمجيات وأنظمة", "50": "خدمات صيانة وإصلاح", "51": "خدمات تركيب",
    "55": "خدمات فندقية ومطاعم", "60": "خدمات نقل", "63": "خدمات مساندة للنقل والسفر", "64": "خدمات بريد واتصالات",
    "65": "خدمات مياه وكهرباء وغاز", "66": "خدمات مالية وتأمين", "70": "خدمات عقارية", "71": "خدمات هندسية ومعمارية",
    "72": "خدمات تقنية المعلومات", "73": "خدمات بحث وتطوير", "75": "خدمات إدارية عامة", "76": "خدمات النفط والغاز",
    "77": "خدمات زراعية وتنسيق حدائق", "79": "خدمات أعمال واستشارات وحراسة", "80": "خدمات تعليم وتدريب", "85": "خدمات صحية واجتماعية",
    "90": "خدمات نظافة وصرف صحي وبيئة", "92": "خدمات ثقافية ورياضية", "98": "خدمات متنوعة"}

def describe(cpv):
    return next((CPV_AR[cpv[:n]] for n in (4, 3, 2) if cpv[:n] in CPV_AR), "")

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
            "t": title[:220], "a": describe(first(n.get("classification-cpv"))), "b": first(n.get("buyer-name"))[:120],
            "p": first(n.get("publication-date"))[:10],
            "e": first(n.get("deadline-receipt-tender-date-lot"))[:10]}

WB_URL = "https://search.worldbank.org/api/v2/procnotices?format=json&rows=500&srt=noticedate&order=desc&os="
WB_COUNTRIES = {"Egypt": "مصر", "Yemen": "اليمن", "Syria": "سوريا", "West Bank": "فلسطين", "Iraq": "العراق",
                "Jordan": "الأردن", "Lebanon": "لبنان", "Morocco": "المغرب", "Tunisia": "تونس", "Algeria": "الجزائر",
                "Libya": "ليبيا", "Sudan": "السودان", "Somalia": "الصومال", "Djibouti": "جيبوتي",
                "Mauritania": "موريتانيا", "Comoros": "جزر القمر", "Saudi": "السعودية", "Kuwait": "الكويت",
                "Oman": "عُمان", "Qatar": "قطر", "Bahrain": "البحرين", "United Arab": "الإمارات"}
WB_WORDS = [("البناء", "construction|building|civil works|rehabilitation|travaux|construction"), ("النقل", "road|transport|bridge|port |vehicle|route|piste|voirie|طريق"),
            ("المياه", "water|sanitation|sewer|irrigation|eau|assainissement"), ("الطاقة", "energy|electric|solar|power|grid|énergie"),
            ("الصحة", "health|medical|hospital|santé"), ("التعليم", "school|education|university|école"),
            ("التقنية", "software|computer|digital|information system| it |informatique"), ("الزراعة", "agricult|livestock|farm|seed|agricole")]

def wb_date(value):
    value = str(value or "")[:11].strip()
    for fmt, size in (("%Y-%m-%d", 10), ("%d-%b-%Y", 11)):
        try:
            return datetime.datetime.strptime(value[:size], fmt).date().isoformat()
        except ValueError:
            pass
    return ""

def worldbank():
    raw = []
    for offset in range(0, 4000, 500):
        with urllib.request.urlopen(urllib.request.Request(WB_URL + str(offset), headers={"Accept": "application/json"}), timeout=90) as r:
            batch = json.load(r).get("procnotices", [])
        raw += list(batch.values()) if isinstance(batch, dict) else batch
    oldest = (datetime.date.today() - datetime.timedelta(days=90)).isoformat()
    today = datetime.date.today().isoformat()
    items = {}
    for n in raw:
        name = str(n.get("project_ctry_name") or "")
        country = next((ar for en, ar in WB_COUNTRIES.items() if name.startswith(en) or name.startswith(en + "n")), None)
        kind = str(n.get("notice_type") or "")
        number = str(n.get("id") or "")
        published, ends = wb_date(n.get("noticedate")), wb_date(n.get("submission_deadline_date") or n.get("submission_date"))
        title = str(n.get("bid_description") or n.get("project_name") or "").strip()
        if not (country and title and re.fullmatch(r"[A-Za-z0-9-]+", number)):
            continue
        if "Award" in kind or "General Procurement" in kind:
            continue
        if (ends and ends < today) or (not ends and published < oldest):
            continue
        text = " " + title.lower() + " "
        items[number] = {"id": number, "s": "wb", "c": country,
                         "k": next((k for k, words in WB_WORDS if re.search(words, text)), "أخرى"),
                         "t": title[:220], "b": str(n.get("project_name") or "")[:120], "p": published, "e": ends}
    if not items:
        raise RuntimeError(f"0 Arab notices from {len(raw)}; sample: " + json.dumps(raw[:2])[:1800])
    return list(items.values())

def ted():
    notices = []
    for page in range(1, 9):
        batch = search(page)
        notices += batch
        if len(batch) < 250:
            break
    items = [x for x in map(convert, notices) if x]
    if not items:
        raise RuntimeError("no usable notices; sample: " + json.dumps(notices[:1])[:1500])
    return items

def main():
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes")
    try:
        old = json.load(open("data.json"))["items"]
    except Exception:
        old = []
    items, status = [], {"at": now}
    for source, fetch in (("ted", ted), ("wb", worldbank)):
        try:
            got = fetch()
            status[source] = len(got)
        except Exception as e:
            detail = e.read().decode(errors="replace")[:500] if isinstance(e, urllib.error.HTTPError) else ""
            status[source] = f"{e} {detail}"
            got = [x for x in old if x.get("s", "ted") == source]  # keep last good data
        items += got
    items.sort(key=lambda x: x["p"], reverse=True)
    if items:
        json.dump({"updated": now, "items": items}, open("data.json", "w"), ensure_ascii=False, separators=(",", ":"))
    json.dump(status, open("status.json", "w"), ensure_ascii=False)

main()
