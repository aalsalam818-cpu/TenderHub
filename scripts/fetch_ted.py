"""Fetch recent EU contract notices from the official TED Search API into data.json."""
import json, re, sys, time, datetime, urllib.request, urllib.error, urllib.parse, concurrent.futures
from html.parser import HTMLParser

ARABIC_DIGIT_TRANSLATION = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")

def normalize_arabic_digits(value):
    return str(value).translate(ARABIC_DIGIT_TRANSLATION)

def tender_expiry_reason(item, today=None, amman_now=None, now_utc=None):
    """Return why a tender must be hidden, or an empty string while still current.

    Date-only deadlines expire at midnight after the tendering country's local
    closing date. Jordan notices with a verified ct field expire at that exact
    Amman-local cutoff. Missing/invalid deadlines fail closed.
    """
    explicit_today = today is not None
    if now_utc is None:
        now_utc = datetime.datetime.now(datetime.timezone.utc)
    if today is None:
        today = now_utc.date()
    elif isinstance(today, str):
        try:
            today = datetime.date.fromisoformat(today)
        except ValueError:
            return "invalid_reference_date"

    local_now = None
    timezone_name = COUNTRY_TIMEZONES.get(str(item.get("c") or ""))
    if not explicit_today and not timezone_name:
        return "timezone_unavailable"
    if timezone_name and not explicit_today:
        try:
            from zoneinfo import ZoneInfo
            local_now = now_utc.astimezone(ZoneInfo(timezone_name))
            today = local_now.date()
        except Exception:
            # A timezone database issue must not keep known-expired records visible.
            return "timezone_unavailable"

    raw_deadline = str(item.get("e") or "").strip()
    if not raw_deadline:
        return "missing_deadline"
    try:
        deadline = datetime.date.fromisoformat(raw_deadline)
    except ValueError:
        return "invalid_deadline"
    if deadline.isoformat() != raw_deadline:
        return "invalid_deadline"
    if item.get("c") == "الأردن" and item.get("s") in {"gam", "ywc"}:
        raw_purchase_deadline = str(item.get("q") or "").strip()
        if raw_purchase_deadline:
            try:
                purchase_deadline = datetime.date.fromisoformat(raw_purchase_deadline)
            except ValueError:
                return "invalid_document_purchase_deadline"
            if purchase_deadline.isoformat() != raw_purchase_deadline:
                return "invalid_document_purchase_deadline"
            if purchase_deadline <= today:
                return "document_purchase_closed_or_cutoff_unverified"
    if deadline < today:
        return "expired"
    if item.get("c") == "الأردن" and deadline == today and not str(item.get("ct") or "").strip():
        return "unverified_same_day_cutoff"

    cutoff = str(item.get("ct") or "").strip()
    if deadline == today and item.get("c") == "الأردن" and cutoff:
        try:
            cutoff_time = datetime.datetime.strptime(cutoff, "%H:%M").time()
        except ValueError:
            return "invalid_cutoff"
        if amman_now is None:
            amman_now = local_now or now_utc.astimezone(__import__("zoneinfo").ZoneInfo("Asia/Amman"))
        current_amman_time = amman_now.time().replace(tzinfo=None)
        if current_amman_time >= cutoff_time:
            return "passed_cutoff"
    if deadline == today and item.get("c") == "الإمارات" and item.get("s") in {"esupply", "ajman", "ae"}:
        if not cutoff:
            return "unverified_same_day_cutoff"
        try:
            cutoff_time = datetime.datetime.strptime(cutoff, "%H:%M").time()
        except ValueError:
            return "invalid_cutoff"
        if local_now is None:
            return "timezone_unavailable"
        if local_now.time().replace(tzinfo=None) >= cutoff_time:
            return "passed_cutoff"
    return ""


def tender_is_current(item, today=None, amman_now=None, now_utc=None):
    return not tender_expiry_reason(item, today=today, amman_now=amman_now, now_utc=now_utc)



def dubai_tender_duplicate_key(item):
    """Stable conservative fingerprint for the two public Dubai listing feeds.

    Only exact buyer + title + closing-date matches are treated as duplicate
    candidates across the public Dubai listing feeds. Similar titles alone are deliberately not merged.
    """
    if item.get("c") != "الإمارات" or item.get("s") not in {"dewa", "esupply", "digitaldubai"}:
        return None
    def normalize(value):
        value = normalize_arabic_digits(str(value or "")).casefold()
        return "".join(character for character in value if character.isalnum())
    buyer = normalize(item.get("b"))
    title = normalize(item.get("t"))
    deadline = str(item.get("e") or "").strip()
    if not buyer or not title or not deadline:
        return None
    return buyer, title, deadline


def assert_no_dubai_duplicate_tenders(items):
    """Fail closed if DEWA/eSupply repeat the same buyer/title/deadline.

    A conflict is not silently deleted: the feed update stops so a human can
    inspect the official references before either record is suppressed.
    """
    seen = {}
    for item in items:
        key = dubai_tender_duplicate_key(item)
        if key is None:
            continue
        previous = seen.get(key)
        if previous is not None:
            raise RuntimeError(
                "Potential duplicate Dubai tender; refusing publication: "
                + str(previous.get("s")) + "/" + str(previous.get("id"))
                + " conflicts with " + str(item.get("s")) + "/" + str(item.get("id"))
            )
        seen[key] = item

def fallback_source_items(source, old, amman_now=None, now_utc=None):
    """Return safe last-known records after a source failure.

    ADGPG and DEWA are deliberately fail-closed: a future due date alone
    is not proof that a previously observed tender remains OPEN after an outage.
    """
    if source in {"ae", "adgpg", "dewa", "esupply", "digitaldubai", "ajman", "sharjah"}:
        return []
    return [
        item for item in old
        if item.get("s", "ted") == source
        and tender_is_current(item, amman_now=amman_now, now_utc=now_utc)
        and item.get("id") not in EXPIRED_WB_IDS
    ]

URL = "https://api.ted.europa.eu/v3/notices/search"
QUERY = "publication-date>=today(-4) AND notice-type IN (cn-standard cn-social cn-desg) SORT BY publication-date DESC"
FIELDS = ["publication-number", "notice-title", "buyer-name", "buyer-country",
          "classification-cpv", "publication-date", "deadline-receipt-tender-date-lot"]
COUNTRIES = dict(zip(
    "DEU FRA ITA ESP PRT NLD BEL LUX AUT CHE GBR IRL DNK SWE NOR FIN ISL POL CZE SVK HUN ROU BGR GRC CYP MLT HRV SVN SRB BIH MNE MKD ALB EST LVA LTU UKR MDA TUR".split(),
    "ألمانيا,فرنسا,إيطاليا,إسبانيا,البرتغال,هولندا,بلجيكا,لوكسمبورغ,النمسا,سويسرا,بريطانيا,أيرلندا,الدنمارك,السويد,النرويج,فنلندا,آيسلندا,بولندا,التشيك,سلوفاكيا,المجر,رومانيا,بلغاريا,اليونان,قبرص,مالطا,كرواتيا,سلوفينيا,صربيا,البوسنة والهرسك,الجبل الأسود,مقدونيا الشمالية,ألبانيا,إستونيا,لاتفيا,ليتوانيا,أوكرانيا,مولدوفا,تركيا".split(",")))

# Closing dates are calendar dates in the tendering country's local time.
COUNTRY_TIMEZONES = {
    "ألمانيا":"Europe/Berlin", "فرنسا":"Europe/Paris", "إيطاليا":"Europe/Rome",
    "إسبانيا":"Europe/Madrid", "البرتغال":"Europe/Lisbon", "هولندا":"Europe/Amsterdam",
    "بلجيكا":"Europe/Brussels", "لوكسمبورغ":"Europe/Luxembourg", "النمسا":"Europe/Vienna",
    "سويسرا":"Europe/Zurich", "بريطانيا":"Europe/London", "أيرلندا":"Europe/Dublin",
    "الدنمارك":"Europe/Copenhagen", "السويد":"Europe/Stockholm", "النرويج":"Europe/Oslo",
    "فنلندا":"Europe/Helsinki", "آيسلندا":"Atlantic/Reykjavik", "بولندا":"Europe/Warsaw",
    "التشيك":"Europe/Prague", "سلوفاكيا":"Europe/Bratislava", "المجر":"Europe/Budapest",
    "رومانيا":"Europe/Bucharest", "بلغاريا":"Europe/Sofia", "اليونان":"Europe/Athens",
    "قبرص":"Asia/Nicosia", "مالطا":"Europe/Malta", "كرواتيا":"Europe/Zagreb",
    "سلوفينيا":"Europe/Ljubljana", "صربيا":"Europe/Belgrade", "البوسنة والهرسك":"Europe/Sarajevo",
    "الجبل الأسود":"Europe/Podgorica", "مقدونيا الشمالية":"Europe/Skopje", "ألبانيا":"Europe/Tirane",
    "إستونيا":"Europe/Tallinn", "لاتفيا":"Europe/Riga", "ليتوانيا":"Europe/Vilnius",
    "أوكرانيا":"Europe/Kyiv", "مولدوفا":"Europe/Chisinau", "تركيا":"Europe/Istanbul",
    "الأردن":"Asia/Amman", "البحرين":"Asia/Bahrain", "الإمارات":"Asia/Dubai",
    "السعودية":"Asia/Riyadh", "قطر":"Asia/Qatar", "الكويت":"Asia/Kuwait",
    "عُمان":"Asia/Muscat", "مصر":"Africa/Cairo", "اليمن":"Asia/Aden",
    "فلسطين":"Asia/Gaza", "العراق":"Asia/Baghdad", "لبنان":"Asia/Beirut",
    "سوريا":"Asia/Damascus", "المغرب":"Africa/Casablanca", "تونس":"Africa/Tunis",
    "الجزائر":"Africa/Algiers", "ليبيا":"Africa/Tripoli", "السودان":"Africa/Khartoum",
    "الصومال":"Africa/Mogadishu", "جيبوتي":"Africa/Djibouti", "موريتانيا":"Africa/Nouakchott",
    "جزر القمر":"Indian/Comoro",
}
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
    headers = {"Content-Type": "application/json", "Accept": "application/json",
               "User-Agent": "TenderHub/1.0 public tender index"}
    # Keep the scheduled refresh bounded when the external TED API stalls.
    # Two short attempts are enough; on persistent outage main() safely keeps
    # the last verified TED records and continues refreshing other sources.
    for attempt in range(2):
        req = urllib.request.Request(URL, body, headers)
        try:
            with urllib.request.urlopen(req, timeout=18) as r:
                return json.load(r).get("notices", [])
        except urllib.error.HTTPError as exc:
            # Retry only temporary rate-limit/server responses; never bypass TLS or other errors.
            if exc.code != 429 and exc.code not in (500, 502, 503, 504):
                raise
            if attempt == 1:
                raise
            retry_after = exc.headers.get("Retry-After", "")
            try:
                delay = min(8, max(1, int(retry_after)))
            except (TypeError, ValueError):
                delay = 3
            time.sleep(delay)
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt == 1:
                raise
            print(f"[TED] temporary API timeout; retrying once: {exc}", flush=True)
            time.sleep(2)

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
# These two Jordan notices closed at 11:00 Amman on 21 Dec 2026; the API exposes only the date.
EXPIRED_WB_IDS = {"OP00486196", "OP00486232"}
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
        with urllib.request.urlopen(urllib.request.Request(WB_URL + str(offset), headers={"Accept": "application/json"}), timeout=15) as r:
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
        if number in EXPIRED_WB_IDS:
            continue
        if "Award" in kind or "General Procurement" in kind:
            continue
        if (ends and ends < today) or (not ends and published < oldest):
            continue
        text = " " + title.lower() + " "
        items[number] = {"id": number, "n": number, "s": "wb", "c": country,
                         "k": next((k for k, words in WB_WORDS if re.search(words, text)), "أخرى"),
                         "t": title[:220], "b": str(n.get("project_name") or "")[:120], "p": published, "e": ends,
                         "u": f"https://projects.worldbank.org/en/projects-operations/procurement-detail/{number}"}
    if not items:
        raise RuntimeError(f"0 Arab notices from {len(raw)}; sample: " + json.dumps(raw[:2])[:1800])
    return list(items.values())

def ted():
    notices = []
    for page in range(1, 9):
        if page > 1:
            time.sleep(1.2)
        batch = search(page)
        notices += batch
        if len(batch) < 250:
            break
    items = [x for x in map(convert, notices) if x]
    if not items:
        raise RuntimeError("no usable notices; sample: " + json.dumps(notices[:1])[:1500])
    return items

# Bahrain Tender Board official Arabic public tender listing (read-only JSON web service).
BH_BASE = "https://tenderboard.gov.bh"
BH_PAGE = BH_BASE + "/AR/Tenders/PublicTenders/"
BH_COUNT = BH_BASE + "/AR/Templates/TenderBoardWebService.aspx/GetCurrentPublicTenderPageCount"
BH_LIST = BH_BASE + "/AR/Templates/TenderBoardWebService.aspx/GetCurrentPublicTenderByPage"
BH_MONTHS = {"يناير":1,"فبراير":2,"مارس":3,"أبريل":4,"ابريل":4,"مايو":5,"يونيو":6,"يوليو":7,"أغسطس":8,"اغسطس":8,"سبتمبر":9,"أكتوبر":10,"اكتوبر":10,"نوفمبر":11,"ديسمبر":12}

class BahrainCards(__import__("html.parser", fromlist=["HTMLParser"]).HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards=[]; self.card=None; self.depth=0; self.column=""; self.anchor=None; self.in_span=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="div" and a.get("data-index"):
            self.card={"index":a["data-index"],"type":a.get("data-type",""),"status":a.get("data-status",""),"fields":{},"href":"","anchor_text":"","anchor_span":""}; self.depth=1; self.column=""; self.anchor=None; return
        if self.card is None: return
        if tag=="div":
            self.depth+=1
            if "column" in (a.get("class") or "").split(): self.column=a.get("data-label","")
        elif tag=="a": self.anchor={"href":a.get("href",""),"text":"","span":""}
        elif tag=="span" and self.anchor is not None: self.in_span=True
    def handle_data(self,data):
        if self.card is None: return
        v=" ".join(data.split())
        if not v:return
        if self.column:self.card["fields"][self.column]=(self.card["fields"].get(self.column,"")+" "+v).strip()
        if self.anchor is not None:
            self.anchor["text"]=(self.anchor["text"]+" "+v).strip()
            if self.in_span:self.anchor["span"]=(self.anchor["span"]+" "+v).strip()
    def handle_endtag(self,tag):
        if self.card is None:return
        if tag=="span":self.in_span=False
        elif tag=="a" and self.anchor is not None:
            self.card["href"]=self.anchor["href"]; self.card["anchor_text"]=self.anchor["text"]; self.card["anchor_span"]=self.anchor["span"]; self.anchor=None
        elif tag=="div":
            self.depth-=1
            if self.depth<=0:self.cards.append(self.card);self.card=None;self.column="";self.anchor=None

def bh_date(value):
    m=re.search(r"(\d{1,2})\s+([\u0600-\u06ff]+)\s+(\d{4})",str(value or ""))
    if not m:return ""
    month=BH_MONTHS.get(m.group(2))
    if not month:return ""
    try:return datetime.date(int(m.group(3)),month,int(m.group(1))).isoformat()
    except ValueError:return ""

def bh_sector(title):
    x=title.lower()
    for words,name in [(("إنشاء","بناء","تطوير","صيانة","طرق"),"البناء"),(("توربين","كهرباء","طاقة","وقود"),"الطاقة"),(("مياه","أنابيب","صرف"),"المياه"),(("برمجيات","نظام","رسائل","تقنية"),"التقنية"),(("أدوية","طبي","مستشفى"),"الصحة"),(("أعلاف","زراعة","طيور"),"الزراعة"),(("مركبات","سيارات","نقل"),"النقل"),(("أثاث","مكاتب","تجهيز"),"التجهيزات")]:
        if any(w in x for w in words):return name
    return "أخرى"

def bahrain():
    headers={"User-Agent":"TenderHub/1.0 (public tender index)","Accept":"application/json, text/javascript, */*","Content-Type":"application/json; charset=utf-8","Referer":BH_PAGE}
    common={"tenderNumber":"","ministry":"0","category":"0","tendertype":"0","closingDate_filter":"","publicTenderOnly":"false","prequalificationOnly":"false","auctionOnly":"false","sortingType":"0","listPage":"mainList","smeTendersOnly":"false","sectionName":"0"}
    def post(url,payload):
        req=urllib.request.Request(url,json.dumps(payload).encode("utf-8"),headers,method="POST")
        with urllib.request.urlopen(req,timeout=15) as r:return json.load(r)
    # Touch the public listing page first and use its official AJAX service.
    req=urllib.request.Request(BH_PAGE,headers={"User-Agent":headers["User-Agent"],"Accept":"text/html"})
    with urllib.request.urlopen(req,timeout=15) as r:
        if r.status!=200:raise RuntimeError("Bahrain listing page HTTP "+str(r.status))
    count=int(post(BH_COUNT,dict(common,Page="-1")).get("d",0))
    if count<1 or count>500:raise RuntimeError("Unexpected Bahrain page count: "+str(count))
    out={}; page_stats=[]
    from urllib.parse import urljoin, urlparse, parse_qs, unquote
    for page in range(1,count+1):
        data=post(BH_LIST,dict(common,Page=str(page)))
        fragment=data.get("d","") or ""
        parser=BahrainCards();parser.feed(fragment)
        if not parser.cards:raise RuntimeError("Bahrain page "+str(page)+" returned no tender cards")
        page_stats.append({"page":page,"records":len(parser.cards)})
        for card in parser.cards:
            fields=card["fields"]; anchor=card["anchor_text"]; number=card["anchor_span"].strip()
            desc=anchor
            if number and desc.startswith(number):desc=desc[len(number):].strip(" -–—")
            if not number:
                descfield=fields.get("وصف المناقصة / رقم","").strip()
                number=(descfield.split(" ",1)[0] if descfield else "")
                desc=descfield[len(number):].strip()
            org=fields.get("الجهة المتصرفة","").strip()
            published=bh_date(fields.get("تاريخ النشر",""))
            purchase=bh_date(fields.get("آخر موعد لشراء وثائق المناقصة",""))
            closing=bh_date(fields.get("تاريخ الاغلاق",""))
            tender_type="مطروحة من المجلس" if card.get("type")=="External" else "داخلية"
            href=card["href"]
            q=parse_qs(urlparse(href).query).get("id",[""])[0]
            tender_ref=unquote(q).split(" (",1)[0].strip() if q else ""
            url=urljoin(BH_BASE,href)
            if not (number and desc and org and published and url.startswith(BH_BASE+"/Ar/TenderDetails/")):
                raise RuntimeError("Incomplete Bahrain tender record on page "+str(page)+": "+json.dumps(card,ensure_ascii=False)[:900])
            key="bh-"+re.sub(r"[^A-Za-z0-9]+","-",tender_ref or number).strip("-").lower()
            record={"id":key,"s":"bh","c":"البحرين","k":bh_sector(desc),"t":desc[:220],"a":"","b":org[:120],"p":published,"e":closing,"u":url,"n":number,"q":purchase,"v":tender_type}
            if key in out and out[key]!=record:raise RuntimeError("Conflicting duplicate Bahrain tender: "+key)
            out[key]=record
    if not out:raise RuntimeError("Bahrain source returned zero tenders")
    # Reject obvious malformed or repeated listing records before exposing them to the app.
    if len(out)<count:raise RuntimeError("Parsed fewer Bahrain tenders than listing pages")
    return list(out.values())

# UAE Ministry of Finance public federal tender listing (official AJAX service).
UAE_PAGE = 'https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/'
UAE_AJAX = 'https://mof.gov.ae/wp-admin/admin-ajax.php'
UAE_DETAIL_PREFIX = 'https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet'

class UAEListCards(HTMLParser):
    def __init__(self):
        super().__init__(); self.cards=[]; self.card=None; self.depth=0; self.capture=None; self.li=None; self.anchor=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); classes=set((a.get('class') or '').split())
        if tag=='div' and 'mof-dpp-list__item' in classes:
            self.card={'title':'','number':'','entity':'','open':'','close':'','url':''}; self.depth=1; return
        if self.card is None: return
        if tag=='div': self.depth+=1
        if tag=='p' and 'mof-dpp-list__item__title' in classes: self.capture='title'
        elif tag=='p' and not classes and not self.card['number']: self.capture='number'
        elif tag=='span' and 'mof-button' in classes: self.capture='entity'
        if tag=='li': self.li={'text':'','href':''}
        elif tag=='a' and self.li is not None: self.anchor=a.get('href','')
    def handle_data(self, data):
        value=' '.join(data.split())
        if not value: return
        if self.capture: self.card[self.capture]=(self.card[self.capture]+' '+value).strip()
        if self.li is not None: self.li['text']=(self.li['text']+' '+value).strip()
    def handle_endtag(self, tag):
        if tag=='a':
            if self.li is not None and self.anchor: self.li['href']=self.anchor
            self.anchor=None
        elif tag=='li' and self.li is not None:
            value=self.li['text']
            if value.startswith('Open Date'): self.card['open']=value[len('Open Date'):].strip()
            elif value.startswith('Close Date'): self.card['close']=value[len('Close Date'):].strip()
            elif value.startswith('Link'): self.card['url']=self.li['href']
            self.li=None
        elif tag in ('p','span'): self.capture=None
        elif tag=='div' and self.card is not None:
            self.depth-=1
            if self.depth<=0:
                self.cards.append(self.card); self.card=None; self.capture=None; self.li=None; self.anchor=None

def uae_date(value):
    day, _ = uae_date_and_time(value)
    return day

def uae_date_and_time(value):
    value=' '.join(str(value or '').split())
    if not value: return '', ''
    formats=(
        ('%d/%m/%Y %I:%M:%S %p', True),
        ('%d/%m/%Y %I:%M %p', True),
        ('%d/%m/%Y %H:%M:%S', True),
        ('%d/%m/%Y %H:%M', True),
        ('%d/%m/%Y', False),
    )
    for fmt, has_time in formats:
        try:
            parsed=datetime.datetime.strptime(value,fmt)
            return parsed.date().isoformat(), parsed.strftime('%H:%M') if has_time else ''
        except ValueError:
            pass
    raise RuntimeError('Unrecognized UAE tender date: '+value)

def uae_sector(title):
    value=title.lower()
    groups=[
        (('إنشاء','بناء','تطوير','صيانة','طرق','construction','building','works','maintenance'),'البناء'),
        (('تقنية','نظام','برمجيات','حواسيب','أجهزة','digital','software','system','computer','cryptography','server','cisco'),'التقنية'),
        (('نقل','مركبات','سيارات','transport','vehicle','logistics'),'النقل'),
        (('صحة','طبي','أدوية','مستشفى','تأمين صحي','health','medical','hospital','insurance'),'الصحة'),
        (('زراعة','مبيد','أعلاف','agriculture','pesticide','farm'),'الزراعة'),
        (('كهرباء','طاقة','وقود','energy','electric','power'),'الطاقة'),
        (('توريد','تجهيز','مستلزمات','أثاث','supply','supplies','equipment','furniture'),'التجهيزات'),
        (('خدمات','استشارات','خدمة','services','consultancy','consulting'),'الخدمات')
    ]
    return next((name for words,name in groups if any(word in value for word in words)),'أخرى')

def uae():
    headers={
        'User-Agent':'Mozilla/5.0 TenderHub public tender index/1.0',
        'Accept':'text/html,application/xhtml+xml,application/json,*/*',
        'Accept-Language':'en-US,en;q=0.9,ar;q=0.8',
        'Referer':UAE_PAGE,
        'Origin':'https://mof.gov.ae',
        'X-Requested-With':'XMLHttpRequest',
        'Content-Type':'application/x-www-form-urlencoded; charset=UTF-8',
        'Connection':'keep-alive',
    }
    import ssl, http.client
    from zoneinfo import ZoneInfo
    connection=None

    def fetch_page(page):
        nonlocal connection
        fields={'action':'mof_dpp_fetch','page':page,'search':'','ministry':'','order':'','order_by':'','language':'en'}
        payload=urllib.parse.urlencode(fields)
        last_error=None
        for attempt in range(4):
            try:
                if connection is None:
                    connection=http.client.HTTPSConnection(
                        'mof.gov.ae',timeout=25,context=ssl.create_default_context()
                    )
                connection.request('POST','/wp-admin/admin-ajax.php',body=payload,headers=headers)
                response=connection.getresponse()
                fragment=response.read(8_000_000).decode('utf-8','replace')
                if response.status!=200:
                    raise RuntimeError('UAE MoF AJAX HTTP '+str(response.status)+' on page '+str(page))
                if 'mof-dpp-list__item' not in fragment:
                    raise RuntimeError('UAE MoF AJAX page '+str(page)+' did not contain tender cards')
                return fragment
            except (OSError,ssl.SSLError,http.client.HTTPException,RuntimeError) as exc:
                last_error=exc
                if connection is not None:
                    try: connection.close()
                    except Exception: pass
                    connection=None
                if attempt<3:
                    time.sleep(attempt+1)
        raise RuntimeError('UAE MoF public AJAX page '+str(page)+' failed: '+str(last_error)[:350])

    try:
        first=fetch_page(1)
        page_numbers=[int(value) for value in re.findall(r"""data-page=["'](\d+)""",first,re.I)]
        last_page=max(page_numbers or [1])
        if last_page<2:
            raise RuntimeError('UAE MoF public AJAX pagination was not discoverable; refusing an incomplete first-page snapshot')
        if last_page>20:
            raise RuntimeError('Unexpected UAE MoF public page count: '+str(last_page))

        output={}
        seen_numbers=set()
        page_counts=[]
        skipped_unverifiable=0
        skipped_expired=0
        today=datetime.datetime.now(ZoneInfo('Asia/Dubai')).date()

        for page in range(1,last_page+1):
            fragment=first if page==1 else fetch_page(page)
            parser=UAEListCards()
            parser.feed(fragment)
            if not parser.cards:
                raise RuntimeError('UAE MoF page '+str(page)+' returned no tender cards')
            page_counts.append({'page':page,'records':len(parser.cards)})
            for card in parser.cards:
                number=card['number'].strip()
                title=card['title'].strip()
                entity=card['entity'].strip()
                opened=uae_date(card['open'])
                closed, close_time=uae_date_and_time(card['close'])
                url=card['url'].strip()
                if not (re.fullmatch(r'\d{4,8}',number) and title and entity and opened
                        and url.startswith(UAE_DETAIL_PREFIX.rstrip('/'))
                        and url.rstrip('/').endswith(number)):
                    raise RuntimeError('Incomplete UAE tender card on page '+str(page)+': '+json.dumps(card,ensure_ascii=False)[:900])
                if number in seen_numbers:
                    raise RuntimeError('Duplicate UAE federal RFQ across pages: '+number)
                seen_numbers.add(number)
                if not closed:
                    skipped_unverifiable+=1
                    continue
                open_day=datetime.date.fromisoformat(opened)
                close_day=datetime.date.fromisoformat(closed)
                if close_day<today:
                    skipped_expired+=1
                    continue
                if close_day==today and not close_time:
                    skipped_unverifiable+=1
                    continue
                if close_day==today:
                    cutoff=datetime.datetime.strptime(close_time,'%H:%M').time()
                    current=datetime.datetime.now(ZoneInfo('Asia/Dubai')).time().replace(tzinfo=None)
                    if current>=cutoff:
                        skipped_expired+=1
                        continue
                record={'id':'ae-'+number,'s':'ae','c':'الإمارات','k':uae_sector(title),
                        't':title[:220],'a':'','b':entity[:160],'p':opened,'e':closed,
                        'u':url,'n':number}
                if close_time:
                    record['ct']=close_time
                key=record['id']
                if key in output and output[key]!=record:
                    raise RuntimeError('Conflicting duplicate UAE tender: '+key)
                output[key]=record

        parsed_total=sum(x['records'] for x in page_counts)
        if len(seen_numbers)!=parsed_total:
            raise RuntimeError('UAE federal RFQ count mismatch across pages')
        if not seen_numbers:
            raise RuntimeError('UAE federal pagination returned no RFQ identities; refusing an empty snapshot')
        if len(output)+skipped_unverifiable+skipped_expired!=parsed_total:
            raise RuntimeError('UAE federal records are unaccounted for after filtering')
        print('UAE federal AJAX pagination audit: '+json.dumps({
            'last_page':last_page,'pages':page_counts,'parsed':parsed_total,
            'published_current':len(output),'skipped_expired':skipped_expired,
            'skipped_missing_or_unverifiable_deadline':skipped_unverifiable,
            'unique_rfq_numbers':len(seen_numbers)
        },ensure_ascii=False),flush=True)
        return list(output.values())
    finally:
        if connection is not None:
            connection.close()



# Dubai Electricity and Water Authority (DEWA) public open-tender register.
DEWA_LIST_URL = "https://www.dewa.gov.ae/en/supplier/services/list-of-tender-documents"
DEWA_LAST_AUDIT = {}

def dewa_date(value):
    value = " ".join(str(value or "").split())
    arabic_months = {
        "يناير":"Jan", "فبراير":"Feb", "مارس":"Mar", "أبريل":"Apr", "ابريل":"Apr",
        "مايو":"May", "يونيو":"Jun", "يوليو":"Jul", "أغسطس":"Aug", "اغسطس":"Aug",
        "سبتمبر":"Sep", "أكتوبر":"Oct", "اكتوبر":"Oct", "نوفمبر":"Nov", "ديسمبر":"Dec",
    }
    for arabic, english in arabic_months.items():
        value = value.replace("-" + arabic + "-", "-" + english + "-")
    for fmt in ("%d-%b-%Y", "%d-%B-%Y", "%d-%m-%Y"):
        try:
            return datetime.datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise RuntimeError("Unrecognized DEWA tender date: " + value)

def dewa_sector(title):
    return uae_sector(title)

def dewa():
    """Read DEWA's public listing; publish only Active/Extended rows with future/current deadlines."""
    from zoneinfo import ZoneInfo
    headers = {
        "User-Agent": "Mozilla/5.0 TenderHub public tender index/1.0",
        "Accept": "text/html,application/xhtml+xml",
    }
    body = ""
    request_errors = []
    # DEWA intermittently serves the page shell without the tender rows on the
    # first request. Retry the public listing, including its canonical host, while
    # keeping TLS verification enabled. Accept a response only when tender blocks
    # are actually present in the returned HTML.
    listing_urls = [DEWA_LIST_URL]
    canonical_url = DEWA_LIST_URL.replace("https://www.", "https://", 1)
    if canonical_url != DEWA_LIST_URL:
        listing_urls.append(canonical_url)
    # DEWA's official Arabic public page exposes the same tender register and
    # remains a verified fallback when the English page serves only its shell.
    listing_urls.append("https://dewa.gov.ae/open-tender")
    for listing_url in listing_urls:
        for attempt in range(2):
            try:
                request = urllib.request.Request(listing_url, headers=headers)
                with urllib.request.urlopen(request, timeout=30) as response:
                    if response.status != 200:
                        raise RuntimeError("DEWA listing HTTP " + str(response.status))
                    candidate = response.read(8_000_000).decode("utf-8", "replace")
                if (
                    re.search(r"Si No\s*:\s*\d+", candidate, re.I)
                    or re.search(r"الرقم التسلسلي\s*:\s*\d+", candidate)
                ):
                    body = candidate
                    break
                request_errors.append(listing_url + ": page shell contained no tender blocks")
            except Exception as exc:
                request_errors.append(listing_url + ": " + type(exc).__name__ + ": " + str(exc)[:180])
            if attempt == 0:
                time.sleep(2)
        if body:
            break
    if not body:
        raise RuntimeError(
            "DEWA public listing returned no visible tender blocks after verified retries: "
            + repr(request_errors[-4:])
        )

    class TenderResultCards(HTMLParser):
        """Parse each official DEWA tender-result card, not the page-wide text stream."""
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.depth = 0
            self.current = []
            self.cards = []
        def handle_starttag(self, tag, attrs):
            if tag != "div":
                return
            classes = set(dict(attrs).get("class", "").split())
            if self.depth == 0 and "tender-result" in classes:
                self.depth = 1
                self.current = []
            elif self.depth:
                self.depth += 1
        def handle_endtag(self, tag):
            if tag == "div" and self.depth:
                self.depth -= 1
                if self.depth == 0:
                    value = re.sub(r"\s+", " ", " ".join(self.current)).strip()
                    if value:
                        self.cards.append(value)
                    self.current = []
        def handle_data(self, data):
            if self.depth:
                value = " ".join(data.split())
                if value:
                    self.current.append(value)

    card_parser = TenderResultCards()
    card_parser.feed(body)
    rows = []
    malformed_cards = []
    for card in card_parser.cards:
        number_match = re.search(r"Tender No\s*:\s*([A-Za-z0-9][A-Za-z0-9./_-]{2,30})", card, re.I)
        title_status_match = re.search(
            r"Name of Tenderer\s*:\s*(.*?)\s*Tender Status\s*:\s*([A-Za-z]+)",
            card, re.I | re.S,
        )
        floating_match = re.search(
            r"Floating Date\s*:\s*(\d{1,2}-[A-Za-z]{3,9}-\d{4})", card, re.I
        )
        closing_match = re.search(
            r"Closing Date\s*:\s*(\d{1,2}-[A-Za-z]{3,9}-\d{4})", card, re.I
        )
        if not (number_match and title_status_match and floating_match and closing_match):
            malformed_cards.append(card[:700])
            continue
        rows.append({
            "number": number_match.group(1),
            "title": title_status_match.group(1).strip(),
            "status": title_status_match.group(2).strip(),
            "floating": floating_match.group(1),
            "closing": closing_match.group(1),
        })

    # Some DEWA responses contain a malformed final wrapper with inline script
    # text inside it. Recover from visible page text, not script text, and require
    # every "Si No" tender block to have all five official fields.
    if malformed_cards or not rows:
        class VisibleText(HTMLParser):
            def __init__(self):
                super().__init__(convert_charrefs=True)
                self.parts = []
                self.skip_depth = 0
            def handle_starttag(self, tag, attrs):
                if tag.lower() in {"script", "style", "noscript"}:
                    self.skip_depth += 1
            def handle_endtag(self, tag):
                if tag.lower() in {"script", "style", "noscript"} and self.skip_depth:
                    self.skip_depth -= 1
            def handle_data(self, data):
                if not self.skip_depth:
                    value = " ".join(data.split())
                    if value:
                        self.parts.append(value)

        visible = VisibleText()
        visible.feed(body)
        visible_body = " ".join(visible.parts)
        blocks = re.split(r"(?=Si No\s*:\s*\d+)", visible_body, flags=re.I)
        recovered = []
        for block in blocks:
            if not re.match(r"Si No\s*:\s*\d+", block, re.I):
                continue
            number_match = re.search(r"Tender No\s*:\s*([A-Za-z0-9][A-Za-z0-9./_-]{2,30})", block, re.I)
            title_status_match = re.search(
                r"Name of Tenderer\s*:\s*(.*?)\s*Tender Status\s*:\s*([A-Za-z]+)",
                block, re.I | re.S,
            )
            floating_match = re.search(r"Floating Date\s*:\s*(\d{1,2}-[A-Za-z]{3,9}-\d{4})", block, re.I)
            closing_match = re.search(r"Closing Date\s*:\s*(\d{1,2}-[A-Za-z]{3,9}-\d{4})", block, re.I)
            if not (number_match and title_status_match and floating_match and closing_match):
                recovered = []
                break
            recovered.append({
                "number": number_match.group(1),
                "title": title_status_match.group(1).strip(),
                "status": title_status_match.group(2).strip(),
                "floating": floating_match.group(1),
                "closing": closing_match.group(1),
            })
        visible_count = len(re.findall(r"Si No\s*:\s*\d+", visible_body, flags=re.I))
        if recovered and len(recovered) == visible_count:
            rows = recovered
            malformed_cards = []
        else:
            # Arabic official DEWA page: same tender register, localized labels
            # and status values. Require all visible tender blocks to parse.
            arabic_blocks = re.split(r"(?=الرقم التسلسلي\s*:\s*\d+)", visible_body)
            arabic_rows = []
            for block in arabic_blocks:
                if not re.match(r"الرقم التسلسلي\s*:\s*\d+", block):
                    continue
                number_match = re.search(r"رقم المناقصة\s*:\s*([A-Za-z0-9][A-Za-z0-9./_-]{2,30})", block)
                title_match = re.search(r"وصف المناقصة\s*:\s*(.*?)\s*حالة المناقصة\s*:\s*(فعال|تمديد|مغلق)", block, re.I | re.S)
                floating_match = re.search(r"تاريخ الإعلان\s*:\s*(\d{1,2}-[\u0600-\u06FF]+-\d{4})", block)
                closing_match = re.search(r"تاريخ الإغلاق\s*:\s*(\d{1,2}-[\u0600-\u06FF]+-\d{4})", block)
                if not (number_match and title_match and floating_match and closing_match):
                    arabic_rows = []
                    break
                raw_status = title_match.group(2)
                status = "Active" if raw_status == "فعال" else "Extended" if raw_status == "تمديد" else "Closed"
                arabic_rows.append({
                    "number": number_match.group(1),
                    "title": title_match.group(1).strip(),
                    "status": status,
                    "floating": floating_match.group(1),
                    "closing": closing_match.group(1),
                })
            arabic_count = len(re.findall(r"الرقم التسلسلي\s*:\s*\d+", visible_body))
            if arabic_rows and len(arabic_rows) == arabic_count:
                rows = arabic_rows
                malformed_cards = []

    if not rows:
        title_match = re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S)
        raise RuntimeError(
            "DEWA public listing parser matched zero tender cards; "
            + "cards=" + str(len(card_parser.cards))
            + "; malformed=" + repr(malformed_cards[:2])
            + "; visible_records=" + str(len(re.findall(r"Si No\s*:\s*\d+", body, flags=re.I)))
            + "; bytes=" + str(len(body))
            + "; page_title=" + (title_match.group(1).strip() if title_match else "")
        )
    if malformed_cards:
        raise RuntimeError(
            "DEWA listing contains unparsed tender cards: "
            + str(len(malformed_cards)) + "/" + str(len(card_parser.cards))
            + "; samples=" + repr(malformed_cards[:2])
        )

    today = datetime.datetime.now(ZoneInfo("Asia/Dubai")).date()
    output = {}
    skipped_closed = 0
    skipped_expired = 0
    skipped_same_day_cutoff_unverified = 0
    for match in rows:
        number = match["number"]
        title = match["title"]
        raw_status = match["status"]
        floating = match["floating"]
        closing = match["closing"]
        status = raw_status.strip().lower()
        if status == "closed":
            skipped_closed += 1
            continue
        if status not in {"active", "extended"}:
            raise RuntimeError("Unknown DEWA tender status for " + number + ": " + raw_status)
        title = " ".join(title.split()).strip()
        published = dewa_date(floating)
        deadline = dewa_date(closing)
        if not title:
            raise RuntimeError("DEWA tender title missing for " + number)
        closing_day = datetime.date.fromisoformat(deadline)
        if closing_day < today:
            skipped_expired += 1
            continue
        if closing_day == today:
            # DEWA lists the date but not the per-notice time. Hide same-day
            # notices rather than assuming the deadline has not passed.
            skipped_same_day_cutoff_unverified += 1
            continue
        key = "dewa-" + number
        record = {
            "id": key, "s": "dewa", "c": "الإمارات",
            "k": dewa_sector(title), "t": title[:220], "a": "",
            "b": "هيئة كهرباء ومياه دبي (DEWA)",
            "p": published, "e": deadline, "u": DEWA_LIST_URL, "n": number,
            "v": "ممددة" if status == "extended" else "فعالة",
            "z": "إعلان من قائمة DEWA العامة؛ قد يتطلب شراء الوثائق أو تسجيل المورد للاطلاع على التفاصيل والتقديم.",
            "ze": "Public DEWA listing notice; purchasing tender documents or vendor registration may be required for full documents and bid submission.",
        }
        if key in output:
            raise RuntimeError("Duplicate DEWA tender number: " + number)
        output[key] = record
    # An empty current set is valid when every public row is explicitly closed,
    # expired, or same-day with no verified cutoff. Never retain stale old rows.
    DEWA_LAST_AUDIT.clear()
    DEWA_LAST_AUDIT.update({
        "page_rows": len(rows), "published_current": len(output),
        "skipped_closed": skipped_closed, "skipped_expired": skipped_expired,
        "skipped_same_day_cutoff_unverified": skipped_same_day_cutoff_unverified,
        "unique_numbers": len({m["number"] for m in rows}),
    })
    if DEWA_LAST_AUDIT["unique_numbers"] != len(rows):
        raise RuntimeError("DEWA listing contains duplicate tender numbers")
    return list(output.values())


# Dubai Government eSupply public opportunities (guest-accessible list).
ESUPPLY_HOME_URL = "https://esupply.dubai.gov.ae/web/"
ESUPPLY_GUEST_URL = "https://esupply.dubai.gov.ae/esop/guest/go/public/opportunity/current?locale=en_GB&customLoginPage=%2Fesupply%2Fweb%2Findex.html&customGuest="
ESUPPLY_DETAIL_BASE = "https://esupply.dubai.gov.ae/esop/toolkit/opportunity/current/"
ESUPPLY_LAST_AUDIT = {}

def esupply():
    """Fetch every public current opportunity from eSupply using a cookie-backed guest session."""
    import html as html_module
    from http.cookiejar import CookieJar
    from urllib.request import Request, build_opener, HTTPCookieProcessor
    from zoneinfo import ZoneInfo

    zone = ZoneInfo("Asia/Dubai")
    now_local = datetime.datetime.now(zone)
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36 TenderHub/1.0",
        "Accept": "text/html,application/xhtml+xml,*/*",
        "Accept-Language": "en-US,en;q=0.9,ar;q=0.8",
    }
    opener = build_opener(HTTPCookieProcessor(CookieJar()))

    def get(url, referer=None):
        h = dict(headers)
        if referer:
            h["Referer"] = referer
        req = urllib.request.Request(url, headers=h)
        with opener.open(req, timeout=30) as response:
            if response.status != 200:
                raise RuntimeError("eSupply HTTP " + str(response.status) + " for " + url[:180])
            return response.geturl(), response.read(8_000_000).decode("utf-8", "replace")

    _, _ = get(ESUPPLY_HOME_URL)
    current_url, first_body = get(ESUPPLY_GUEST_URL, ESUPPLY_HOME_URL)

    class OpportunityRows(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.rows = []
            self.row = None
            self.cell = None
        def handle_starttag(self, tag, attrs):
            if tag == "tr":
                self.row = []
            elif tag in ("td", "th") and self.row is not None:
                self.cell = ""
        def handle_data(self, data):
            value = " ".join(data.split())
            if value and self.cell is not None:
                self.cell = (self.cell + " " + value).strip()
        def handle_endtag(self, tag):
            if tag in ("td", "th") and self.cell is not None:
                self.row.append(self.cell)
                self.cell = None
            elif tag == "tr" and self.row is not None:
                if any(self.row):
                    self.rows.append(self.row)
                self.row = None

    def parse_page(body, page_number):
        parser = OpportunityRows()
        parser.feed(body)
        header = ["Row Number", "Response Currency", "Buyer Organisation",
                  "Project Title", "Publication Date", "Supply Category", "Closing date/time"]
        header_index = next((i for i, row in enumerate(parser.rows) if row[:7] == header), None)
        if header_index is None:
            raise RuntimeError("eSupply page " + str(page_number) + " has no recognized opportunity table")
        rows = [row for row in parser.rows[header_index + 1:] if len(row) >= 7]
        decoded = html_module.unescape(body)
        detail_ids = re.findall(r"goToDetail\(\s*'([0-9]+)'\s*,\s*'([^']+)'\s*\)", decoded)
        if len(detail_ids) != len(rows):
            raise RuntimeError("eSupply page " + str(page_number) + " row/detail mismatch: "
                               + str(len(rows)) + "/" + str(len(detail_ids)))
        total_match = re.search(r'class="textB js-fullsize-cnt"[^>]*>(\d+)', body, re.I)
        if not total_match:
            raise RuntimeError("eSupply total opportunity count missing on page " + str(page_number))
        total_count = int(total_match.group(1))
        page_numbers = [int(x) for x in re.findall(r'Go to page\s+(\d+)', body, re.I)]
        form_match = re.search(r'<form\b[^>]*id=["\']OpportunityListManager["\'][^>]*>(.*?)</form>',
                               body, re.I | re.S)
        form_tag = re.search(r'<form\b[^>]*id=["\']OpportunityListManager["\'][^>]*>', body, re.I)
        if not form_match or not form_tag:
            raise RuntimeError("eSupply opportunity pagination form missing")
        action_match = re.search(r'action=["\']([^"\']+)', form_tag.group(0), re.I)
        if not action_match:
            raise RuntimeError("eSupply pagination form action missing")
        hidden = []
        for tag in re.findall(r'<input\b[^>]*>', form_match.group(1), re.I):
            name_match = re.search(r'name=["\']([^"\']+)', tag, re.I)
            value_match = re.search(r'value=["\']([^"\']*)', tag, re.I)
            type_match = re.search(r'type=["\']([^"\']+)', tag, re.I)
            if name_match and (not type_match or type_match.group(1).lower() == "hidden"):
                hidden.append((html_module.unescape(name_match.group(1)),
                               html_module.unescape(value_match.group(1)) if value_match else ""))
        return {"rows": rows, "ids": detail_ids, "total": total_count,
                "pages": max([1] + page_numbers), "action": action_match.group(1),
                "hidden": hidden}

    first = parse_page(first_body, 1)
    if first["total"] < 0 or first["total"] > 5000:
        raise RuntimeError("Unexpected eSupply current opportunity count: " + str(first["total"]))
    if first["pages"] > 20:
        raise RuntimeError("Unexpected eSupply pagination size: " + str(first["pages"]))
    all_rows = list(first["rows"])
    all_ids = list(first["ids"])
    page_report = [{"page": 1, "rows": len(first["rows"])}]
    list_url = urllib.parse.urljoin(current_url, first["action"])
    for page_number in range(2, first["pages"] + 1):
        fields = dict(first["hidden"])
        fields["opportunityListManager.pagerComponent.page"] = str(page_number)
        fields["userAct"] = "navigation"
        request_headers = dict(headers)
        request_headers.update({"Content-Type": "application/x-www-form-urlencoded",
                                "Referer": current_url, "Origin": "https://esupply.dubai.gov.ae"})
        request = urllib.request.Request(list_url, data=urllib.parse.urlencode(fields).encode("utf-8"),
                                         headers=request_headers, method="POST")
        with opener.open(request, timeout=30) as response:
            if response.status != 200:
                raise RuntimeError("eSupply page " + str(page_number) + " HTTP " + str(response.status))
            page_body = response.read(8_000_000).decode("utf-8", "replace")
        page_data = parse_page(page_body, page_number)
        if page_data["total"] != first["total"]:
            raise RuntimeError("eSupply total count changed during pagination")
        all_rows.extend(page_data["rows"])
        all_ids.extend(page_data["ids"])
        page_report.append({"page": page_number, "rows": len(page_data["rows"])})

    all_ids_only = [entry[0] for entry in all_ids]
    if len(all_rows) != first["total"]:
        raise RuntimeError("eSupply pagination incomplete: collected " + str(len(all_rows))
                           + " of " + str(first["total"]))
    if len(all_ids_only) != len(set(all_ids_only)):
        raise RuntimeError("Duplicate eSupply opportunity IDs across pages")
    if len(all_ids_only) != len(all_rows):
        raise RuntimeError("eSupply opportunity identity count mismatch")

    output = {}
    skipped_expired = 0
    skipped_unverifiable = 0
    for row, identity in zip(all_rows, all_ids):
        row_number, currency, buyer, title, published_raw, category, closing_raw = row[:7]
        opportunity_id, group_id = identity
        if not (opportunity_id.isdigit() and buyer.strip() and title.strip()):
            raise RuntimeError("eSupply opportunity has missing identity, buyer, or title")
        try:
            published_dt = datetime.datetime.strptime(published_raw.strip(), "%d/%m/%Y %H:%M")
            closing_dt = datetime.datetime.strptime(closing_raw.strip(), "%d/%m/%Y %H:%M")
        except ValueError:
            skipped_unverifiable += 1
            continue
        if closing_dt.replace(tzinfo=zone) <= now_local:
            skipped_expired += 1
            continue
        record_id = "esupply-" + opportunity_id
        record = {
            "id": record_id, "s": "esupply", "c": "الإمارات",
            "k": uae_sector(title), "t": title.strip()[:220], "a": "",
            "b": buyer.strip()[:160], "p": published_dt.date().isoformat(),
            "e": closing_dt.date().isoformat(), "ct": closing_dt.strftime("%H:%M"),
            "u": ESUPPLY_DETAIL_BASE + opportunity_id + "/detail.si",
            "z": "إعلان من قائمة eSupply العامة؛ قد يتطلب التسجيل كمورد للمشاركة وتقديم العرض.",
            "ze": "Public eSupply opportunity listing; supplier registration may be required to participate and submit a bid.",
        }
        if record_id in output:
            raise RuntimeError("Duplicate eSupply opportunity ID: " + record_id)
        output[record_id] = record

    detail_verified = False
    if all_ids:
        sample_detail = ESUPPLY_DETAIL_BASE + all_ids[0][0] + "/detail.si"
        _, detail_body = get(sample_detail, current_url)
        if not re.search(r"<title[^>]*>.*?</title>", detail_body, re.I | re.S):
            raise RuntimeError("eSupply sample detail page has no title")
        detail_verified = True

    ESUPPLY_LAST_AUDIT.clear()
    ESUPPLY_LAST_AUDIT.update({
        "total_current_listed": first["total"], "pages": page_report,
        "collected_rows": len(all_rows), "unique_opportunity_ids": len(set(all_ids_only)),
        "published_future_deadline": len(output), "skipped_expired": skipped_expired,
        "skipped_unverifiable_deadline": skipped_unverifiable,
        "sample_detail_verified": detail_verified,
    })
    return list(output.values())


# Digital Dubai's public tender notice table (guest-readable).
DIGITAL_DUBAI_TENDER_URL = "https://www.digitaldubai.ae/TenderApplication"
DIGITAL_DUBAI_LAST_AUDIT = {}

def digital_dubai_date(value):
    value = " ".join(str(value or "").split())
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise RuntimeError("Unrecognized Digital Dubai tender date: " + value)

def digital_dubai():
    """Read only the public Digital Dubai tender table; never use supplier credentials."""
    from zoneinfo import ZoneInfo
    request = urllib.request.Request(
        DIGITAL_DUBAI_TENDER_URL,
        headers={
            "User-Agent": "Mozilla/5.0 TenderHub public tender index/1.0",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError("Digital Dubai tender page HTTP " + str(response.status))
        body = response.read(5_000_000).decode("utf-8", "replace")

    class PublicTenderTable(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.rows = []
            self.row = None
            self.cell = None
            self.text = []
        def handle_starttag(self, tag, attrs):
            if tag == "tr":
                self.row = []
            elif tag in ("td", "th") and self.row is not None:
                self.cell = ""
        def handle_data(self, data):
            value = " ".join(data.split())
            if value:
                self.text.append(value)
                if self.cell is not None:
                    self.cell = (self.cell + " " + value).strip()
        def handle_endtag(self, tag):
            if tag in ("td", "th") and self.cell is not None:
                self.row.append(self.cell)
                self.cell = None
            elif tag == "tr" and self.row is not None:
                if any(self.row):
                    self.rows.append(self.row)
                self.row = None

    parser = PublicTenderTable()
    parser.feed(body)
    page_text = re.sub(r"\s+", " ", " ".join(parser.text)).strip()
    if re.search(r"\bNo Tender Available\b", page_text, re.I) or re.search(r"\bNo Tender Available\b", body, re.I):
        DIGITAL_DUBAI_LAST_AUDIT.clear()
        DIGITAL_DUBAI_LAST_AUDIT.update({
            "page_rows": 0, "published_current": 0, "skipped_expired": 0,
            "skipped_same_day_cutoff_unverified": 0, "unique_numbers": 0,
            "explicit_empty_state": True,
        })
        return []

    def normalize_header(value):
        return re.sub(r"[^a-z]", "", str(value or "").casefold())

    header_index = None
    for index, row in enumerate(parser.rows):
        header = [normalize_header(value) for value in row]
        if (len(header) >= 4
                and "tender" in header[0]
                and "title" in header[1]
                and "open" in header[2]
                and "close" in header[3]):
            header_index = index
            break
    if header_index is None:
        raise RuntimeError(
            "Digital Dubai public tender table header not recognized; "
            + "page_text=" + page_text[:700] + "; body=" + re.sub(r"\s+", " ", body[:900])
        )

    source_rows = [row for row in parser.rows[header_index + 1:] if any(str(x).strip() for x in row)]
    if not source_rows:
        raise RuntimeError("Digital Dubai table has no rows and no explicit empty-state message")
    today = datetime.datetime.now(ZoneInfo("Asia/Dubai")).date()
    output = {}
    skipped_expired = 0
    skipped_same_day = 0
    seen_numbers = set()
    for row in source_rows:
        if len(row) < 4:
            raise RuntimeError("Digital Dubai tender row has fewer than four columns")
        number, title, opened_raw, closing_raw = [str(x).strip() for x in row[:4]]
        number = normalize_arabic_digits(number)
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]{1,39}", number):
            raise RuntimeError("Digital Dubai tender number is missing or malformed: " + number)
        if not title:
            raise RuntimeError("Digital Dubai tender title missing for " + number)
        if number in seen_numbers:
            raise RuntimeError("Duplicate Digital Dubai tender number: " + number)
        seen_numbers.add(number)
        opened = digital_dubai_date(opened_raw)
        closing = digital_dubai_date(closing_raw)
        closing_day = datetime.date.fromisoformat(closing)
        if closing_day < today:
            skipped_expired += 1
            continue
        if closing_day == today:
            # The public table exposes a date but no closing time; fail closed.
            skipped_same_day += 1
            continue
        record_id = "digitaldubai-" + number
        output[record_id] = {
            "id": record_id, "s": "digitaldubai", "c": "الإمارات",
            "k": uae_sector(title), "t": title[:220], "a": "",
            "b": "Digital Dubai", "p": opened, "e": closing,
            "u": DIGITAL_DUBAI_TENDER_URL, "n": number,
            "z": "إعلان من جدول المناقصات العامة لدبي الرقمية؛ لا يتضمن الجدول وقت الإغلاق.",
            "ze": "Public Digital Dubai tender-table notice; the table does not expose a closing time.",
        }

    DIGITAL_DUBAI_LAST_AUDIT.clear()
    DIGITAL_DUBAI_LAST_AUDIT.update({
        "page_rows": len(source_rows), "published_current": len(output),
        "skipped_expired": skipped_expired,
        "skipped_same_day_cutoff_unverified": skipped_same_day,
        "unique_numbers": len(seen_numbers), "explicit_empty_state": False,
    })
    if DIGITAL_DUBAI_LAST_AUDIT["unique_numbers"] != DIGITAL_DUBAI_LAST_AUDIT["page_rows"]:
        raise RuntimeError("Digital Dubai tender references are not unique")
    if len(output) + skipped_expired + skipped_same_day != len(source_rows):
        raise RuntimeError("Digital Dubai tender rows were not fully accounted for")
    return list(output.values())


# Abu Dhabi Government Procurement Gate public tender API.
ADGPG_LIST_URL = "https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List"
ADGPG_DETAIL_BASE = "https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/Details"
ADGPG_PUBLIC_DETAIL = "https://supplier.adgpg.gov.ae/pages/tender-detail.html?tenderid="
ADGPG_LAST_AUDIT = {}

def adgpg_request_json(request, label):
    """Use short bounded retries for the official ADGPG public API; never bypass TLS."""
    last_error = None
    # The official public endpoint has repeatedly timed out or returned gateway errors.
    # Keep scheduled refreshes bounded; do not spend several minutes retrying
    # an endpoint whose public replacement must be discovered separately.
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                if response.status != 200:
                    raise RuntimeError(label + " HTTP " + str(response.status))
                raw = response.read(4_000_000)
            payload = json.loads(raw.decode("utf-8", "replace"))
            if (isinstance(payload, dict) and
                    payload.get("ResponseStatus") in (408, 425, 429, 500, 502, 503, 504)):
                last_error = RuntimeError("official API ResponseStatus " +
                                          str(payload.get("ResponseStatus")))
            else:
                return payload
        except urllib.error.HTTPError as exc:
            if exc.code not in (408, 425, 429, 500, 502, 503, 504):
                raise
            last_error = exc
        except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
            last_error = exc
        if attempt == 0:
            time.sleep(2)
    raise RuntimeError(label + " failed after 2 attempts: " +
                       type(last_error).__name__ + ": " + str(last_error)[:300])

def adgpg_iso_date(value, field_name):
    value = str(value or "").strip()
    if not value:
        return ""
    try:
        parsed = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        try:
            return datetime.date.fromisoformat(value).isoformat()
        except ValueError:
            raise RuntimeError("Invalid ADGPG " + field_name + ": " + value)
    return parsed.date().isoformat()

def adgpg():
    """Fetch every public OPEN Abu Dhabi tender page; reject partial or repeated pages."""
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
        "Origin": "https://supplier.adgpg.gov.ae",
        "Referer": "https://supplier.adgpg.gov.ae/pages/tender-list.html",
    }
    output = {}
    candidates = []
    seen_ids = set()
    number_to_ids = {}
    page_report = []
    expected_count = None
    missing_deadline = 0
    for offset in range(0, 10000, 10):
        fields = {
            "status": "OPEN", "offset": str(offset), "limit": "10",
            "Category": "", "Entity": "", "Sorting": "LAST_CREATED",
            "DueDate": "", "Name": "",
        }
        body = urllib.parse.urlencode(fields).encode("utf-8")
        request = urllib.request.Request(ADGPG_LIST_URL, data=body, headers=headers, method="POST")
        payload = adgpg_request_json(request, "ADGPG listing")
        if not isinstance(payload, dict) or payload.get("ResponseStatus") != 200:
            raise RuntimeError("Unexpected ADGPG API response status: " + repr(payload.get("ResponseStatus") if isinstance(payload, dict) else type(payload).__name__))
        page_count = payload.get("TenderCount")
        if not isinstance(page_count, int) or page_count < 0 or page_count > 10000:
            raise RuntimeError("Invalid ADGPG TenderCount: " + repr(page_count))
        if expected_count is None:
            expected_count = page_count
        elif page_count != expected_count:
            raise RuntimeError("ADGPG TenderCount changed during pagination")
        page = payload.get("TenderList")
        if not isinstance(page, list):
            raise RuntimeError("ADGPG TenderList is not an array")
        expected_page_size = min(10, max(0, expected_count - offset))
        if len(page) != expected_page_size:
            raise RuntimeError("Incomplete ADGPG page at offset " + str(offset) +
                               ": expected " + str(expected_page_size) + ", got " + str(len(page)))
        page_report.append({"offset": offset, "returned": len(page)})
        for raw in page:
            if not isinstance(raw, dict):
                raise RuntimeError("Malformed ADGPG tender row")
            tender_id = raw.get("TenderID")
            if not isinstance(tender_id, int) or tender_id <= 0:
                raise RuntimeError("Invalid ADGPG TenderID")
            if tender_id in seen_ids:
                raise RuntimeError("Duplicate ADGPG TenderID: " + str(tender_id))
            seen_ids.add(tender_id)
            if str(raw.get("InternalStatus") or "").upper() != "OPEN":
                raise RuntimeError("ADGPG returned a non-open record in OPEN results: " + str(tender_id))
            title = " ".join(str(raw.get("TenderName") or "").split())
            entity = " ".join(str(raw.get("EntityName") or "").split())
            number = " ".join(str(raw.get("TenderNumber") or "").split())
            if not title or not entity or not number:
                raise RuntimeError("Incomplete ADGPG tender identity: " + str(tender_id))
            number_to_ids.setdefault(number, []).append(tender_id)
            deadline = adgpg_iso_date(raw.get("DueDate"), "DueDate")
            if not deadline:
                # No deadline means no publication; never infer one from DueDays.
                missing_deadline += 1
                continue
            opened = adgpg_iso_date(raw.get("BiddingOpenDate"), "BiddingOpenDate")
            candidates.append({
                "tender_id": tender_id, "title": title, "entity": entity,
                "number": number, "deadline": deadline, "opened": opened,
                "description": str(raw.get("TenderDetails") or ""),
            })
        if offset + len(page) >= expected_count:
            break
    if expected_count is None or len(seen_ids) != expected_count:
        raise RuntimeError("ADGPG pagination incomplete: collected " + str(len(seen_ids)) +
                           " of " + str(expected_count))
    def fetch_detail(candidate):
        tender_id = candidate["tender_id"]
        detail_url = ADGPG_DETAIL_BASE + "/" + str(tender_id) + "?recommendedLimit=3"
        detail_headers = {
            "User-Agent": headers["User-Agent"],
            "Accept": "application/json, text/plain, */*",
            "Origin": headers["Origin"], "Referer": headers["Referer"],
        }
        request = urllib.request.Request(detail_url, headers=detail_headers)
        payload = adgpg_request_json(request, "ADGPG detail " + str(tender_id))
        detail = payload.get("TenderDetails") if isinstance(payload, dict) else None
        if not isinstance(detail, dict) or payload.get("ResponseStatus") != 200:
            raise RuntimeError("Invalid ADGPG detail response for " + str(tender_id))
        if str(detail.get("InternalStatus") or "").upper() != "OPEN":
            raise RuntimeError("ADGPG detail is not OPEN for " + str(tender_id))
        if str(detail.get("TenderNumber") or "").strip() != candidate["number"]:
            raise RuntimeError("ADGPG list/detail number mismatch for " + str(tender_id))
        if adgpg_iso_date(detail.get("DueDate"), "detail DueDate") != candidate["deadline"]:
            raise RuntimeError("ADGPG list/detail deadline mismatch for " + str(tender_id))
        event_type = str(detail.get("EventType") or "").strip().upper()
        if not event_type:
            raise RuntimeError("ADGPG detail missing EventType for " + str(tender_id))
        return candidate, event_type, detail

    event_types = {}
    if candidates:
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for candidate, event_type, detail in pool.map(fetch_detail, candidates):
                event_types[event_type] = event_types.get(event_type, 0) + 1
                # TenderHub's UAE feed is tender-only: exclude RFI and every
                # unrecognized event type until its procurement meaning is verified.
                if event_type != "RFQ":
                    continue
                title = candidate["title"]
                description = str(detail.get("TenderDetails") or candidate["description"])
                record = {
                    "id": "adgpg-" + str(candidate["tender_id"]), "s": "adgpg", "c": "الإمارات",
                    "k": uae_sector(title + " " + description),
                    "t": title[:220], "a": description[:1200],
                    "b": candidate["entity"][:160], "p": candidate["opened"], "e": candidate["deadline"],
                    "u": ADGPG_PUBLIC_DETAIL + str(candidate["tender_id"]), "n": candidate["number"][:100],
                }
                output[record["id"]] = record
    ADGPG_LAST_AUDIT.clear()
    ADGPG_LAST_AUDIT.update({
        "reported_count": expected_count, "collected_count": len(seen_ids),
        "unique_ids": len(seen_ids), "pages": len(page_report),
        "missing_deadline": missing_deadline, "page_report": page_report,
        "records_with_deadline": len(candidates),
        "detail_verified": len(candidates), "event_types": event_types,
        "excluded_non_rfq": sum(count for kind, count in event_types.items() if kind != "RFQ"),
        "published_rfqs": len(output),
        "duplicate_tender_numbers": {number: ids for number, ids in number_to_ids.items() if len(ids) > 1},
    })
    print("[source] ADGPG pagination audit: " + json.dumps(ADGPG_LAST_AUDIT, ensure_ascii=False), flush=True)
    return list(output.values())

# Jordan JONEPS discovery feed. TenderDaleel is a secondary public index;
# each imported record is required to carry the original JONEPS detail URL.
TD_BASE = "https://tenderdaleel.com"
TD_PAGE = TD_BASE + "/app"

class TenderDaleelCards(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards=[]; self.card=None; self.anchor=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="article" and "mc-row" in (a.get("class") or "").split():
            self.card={"id":a.get("data-tender-id",""),"text":"","links":[]}
        elif tag=="a" and self.card is not None:
            self.anchor={"href":a.get("href",""),"text":""}
    def handle_data(self, data):
        value=" ".join(data.split())
        if not value:return
        if self.card is not None:self.card["text"]=(self.card["text"]+" "+value).strip()
        if self.anchor is not None:self.anchor["text"]=(self.anchor["text"]+" "+value).strip()
    def handle_endtag(self, tag):
        if tag=="a" and self.anchor is not None:
            if self.card is not None:self.card["links"].append(self.anchor)
            self.anchor=None
        elif tag=="article" and self.card is not None:
            self.cards.append(self.card);self.card=None

class TenderDaleelDetail(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[];self.text=[];self.headings=[];self.heading=None
        self.jsonld=[];self.in_jsonld=False;self.skip=0
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag in ("script","style"):
            if tag=="script" and a.get("type","").lower()=="application/ld+json":self.in_jsonld=True
            else:self.skip+=1
        if tag in ("h1","h2"):self.heading={"tag":tag,"text":""}
        if tag=="a":self._anchor={"href":a.get("href",""),"text":""}
    def handle_data(self, data):
        value=" ".join(data.split())
        if self.in_jsonld:
            self._jsonld_current=getattr(self,"_jsonld_current","")+data
            return
        if self.skip or not value:return
        self.text.append(value)
        if self.heading is not None:self.heading["text"]=(self.heading["text"]+" "+value).strip()
        if getattr(self,"_anchor",None) is not None:self._anchor["text"]=(self._anchor["text"]+" "+value).strip()
    def handle_endtag(self, tag):
        if tag=="script" and self.in_jsonld:
            self.jsonld.append(getattr(self,"_jsonld_current",""));self._jsonld_current="";self.in_jsonld=False
        elif tag in ("script","style") and self.skip:self.skip=max(0,self.skip-1)
        if tag in ("h1","h2") and self.heading is not None:
            if self.heading["text"]:self.headings.append(self.heading)
            self.heading=None
        if tag=="a" and getattr(self,"_anchor",None) is not None:
            self.links.append(self._anchor);self._anchor=None


AJMAN_TENDER_LIST = "https://ajmandof.ae/ar/tenders/"
AJMAN_LAST_AUDIT = {}


SHARJAH_LIST_URL = "https://www.eprocurement.sfd.gov.ae/esop/guest/go/public/opportunity/current?locale=en_GB&customLoginPage=/web/login.html"
SHARJAH_LAST_AUDIT = {}

class SharjahOpportunityRows(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows = []
        self.row = None
        self.cell = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "tr":
            self.row = {"cells": [], "onclick": []}
        elif self.row is not None and tag in {"td", "th"}:
            self.cell = []
        elif self.row is not None and tag == "a" and attrs.get("onclick"):
            self.row["onclick"].append(attrs["onclick"])
    def handle_data(self, data):
        if self.row is not None and self.cell is not None:
            value = " ".join(data.split())
            if value:
                self.cell.append(value)
    def handle_endtag(self, tag):
        if self.row is None:
            return
        if tag in {"td", "th"} and self.cell is not None:
            self.row["cells"].append(" ".join(self.cell).strip())
            self.cell = None
        elif tag == "tr":
            if self.row["cells"]:
                self.rows.append(self.row)
            self.row = None
            self.cell = None

def sharjah():
    """Read Sharjah's public JAGGAER opportunities; publish only bid invitations, never RFIs."""
    from http.cookiejar import CookieJar
    from urllib.request import Request, build_opener, HTTPCookieProcessor
    import html as html_module
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml",
    }
    opener = build_opener(HTTPCookieProcessor(CookieJar()))
    login_url = "https://www.eprocurement.sfd.gov.ae/web/login.html"
    with opener.open(Request(login_url, headers=headers), timeout=25) as response:
        if response.status != 200:
            raise RuntimeError("Sharjah JAGGAER login landing HTTP " + str(response.status))
        response.read(2_000_000)
    with opener.open(Request(SHARJAH_LIST_URL, headers={**headers, "Referer": login_url}), timeout=25) as response:
        if response.status != 200:
            raise RuntimeError("Sharjah public opportunities HTTP " + str(response.status))
        listing_html = response.read(5_000_000).decode("utf-8", "replace")
        listing_url = response.geturl()
    listing_parser = AjmanPageText()
    listing_parser.feed(listing_html)
    listing_text = re.sub(r"\s+", " ", " ".join(listing_parser.parts))
    count_match = re.search(r"Showing Result\s+\d+\s*-\s*\d+\s+of\s+(\d+)\s+Current Opportunities", listing_text, re.I)
    if not count_match:
        raise RuntimeError("Sharjah public current-opportunity count missing")
    reported_count = int(count_match.group(1))
    row_parser = SharjahOpportunityRows()
    row_parser.feed(listing_html)
    rows = []
    for row in row_parser.rows:
        cells = row["cells"]
        if len(cells) < 6 or not row["onclick"]:
            continue
        call = html_module.unescape(row["onclick"][0])
        match = re.search(r"goToDetail\s*\(\s*'(\d+)'\s*,\s*'([^']+)'\s*\)", call)
        if not match:
            # Header rows contain sortable links but no opportunity detail ID.
            continue
        rows.append({
            "detail_id": match.group(1),
            "group_id": match.group(2),
            "currency": cells[1],
            "buyer": cells[2],
            "title": cells[3],
            "category": cells[4],
            "deadline_raw": cells[5],
        })
    if len(rows) != reported_count:
        raise RuntimeError("Sharjah listing pagination mismatch: reported " + str(reported_count) + ", parsed " + str(len(rows)))
    output = []
    excluded_rfi = 0
    excluded_unknown = []
    verified = 0
    for row in rows:
        detail_url = "https://www.eprocurement.sfd.gov.ae/esop/toolkit/opportunity/current/" + row["detail_id"] + "/detail.si"
        with opener.open(Request(detail_url, headers={**headers, "Referer": listing_url}), timeout=25) as response:
            if response.status != 200:
                raise RuntimeError("Sharjah detail HTTP " + str(response.status) + " for " + row["detail_id"])
            detail_html = response.read(5_000_000).decode("utf-8", "replace")
        detail_parser = AjmanPageText()
        detail_parser.feed(detail_html)
        detail_text = re.sub(r"\s+", " ", " ".join(detail_parser.parts))
        if row["title"] not in detail_text:
            raise RuntimeError("Sharjah detail title does not match listing for " + row["detail_id"])
        if row["buyer"] not in detail_text and "Buyer Organisation" not in detail_text:
            raise RuntimeError("Sharjah detail buyer context missing for " + row["detail_id"])
        deadline = datetime.datetime.strptime(row["deadline_raw"], "%d/%m/%Y %H:%M")
        if row["deadline_raw"] not in detail_text:
            raise RuntimeError("Sharjah listing deadline not confirmed on detail page for " + row["detail_id"])
        lots_section = detail_text.split("Published Lots", 1)[1].split("Buyer Details", 1)[0] if "Published Lots" in detail_text and "Buyer Details" in detail_text else ""
        lot_types = re.findall(r"\b(RFI|RFQ|RFP|ITT|ITB)\s+([A-Za-z0-9_-]+)", lots_section, re.I)
        normalized_types = {kind.upper() for kind, _ in lot_types}
        verified += 1
        if not lot_types or not normalized_types.issubset({"RFI", "RFQ", "RFP", "ITT", "ITB"}):
            excluded_unknown.append(row["detail_id"])
            continue
        eligible_types = normalized_types.intersection({"RFQ", "RFP", "ITT", "ITB"})
        if not eligible_types:
            excluded_rfi += 1
            continue
        project_match = re.search(r"Project Code\s+([A-Za-z0-9_-]+)", detail_text)
        description_match = re.search(r"Description\s+(.+?)\s+Notes", detail_text)
        project_code = project_match.group(1) if project_match else "sharjah-" + row["detail_id"]
        title_lower = row["title"].lower()
        sector = "التقنية" if any(x in title_lower for x in ("computer", "storage", "backup", "حوسبة", "تخزين", "نسخ احتياطي", "تقنية")) else "الخدمات"
        output.append({
            "id": "sharjah-" + row["detail_id"], "s": "sharjah", "c": "الإمارات",
            "k": sector, "t": row["title"][:220],
            "a": description_match.group(1)[:1000] if description_match else "",
            "b": row["buyer"], "p": "", "e": deadline.date().isoformat(),
            "ct": deadline.strftime("%H:%M"), "u": detail_url, "n": project_code,
            "v": "منشور",
            "z": "فرصة منشورة في بوابة المشتريات الحكومية بالشارقة؛ نوعها دعوة عروض وليس طلب معلومات.",
            "ze": "Published Sharjah government procurement opportunity; verified as a bid solicitation, not an RFI.",
        })
    SHARJAH_LAST_AUDIT.clear()
    SHARJAH_LAST_AUDIT.update({
        "reported_current_opportunities": reported_count,
        "parsed_rows": len(rows), "detail_verified": verified,
        "published_bid_solicitations": len(output), "excluded_rfi": excluded_rfi,
        "excluded_unclassified": len(excluded_unknown),
    })
    if excluded_unknown:
        raise RuntimeError("Sharjah contains unclassified opportunity types; refusing publication: " + repr(excluded_unknown))
    return output


def ajman_date(value, label):
    value = normalize_arabic_digits(str(value or "")).strip()
    try:
        return datetime.datetime.strptime(value, "%d/%m/%Y %H:%M")
    except ValueError as exc:
        raise RuntimeError("Invalid Ajman " + label + ": " + value) from exc

class AjmanPageText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.links = []
        self.anchor = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and attrs.get("href"):
            self.anchor = {"url": urllib.parse.urljoin(AJMAN_TENDER_LIST, attrs["href"]), "text": ""}
            self.links.append(self.anchor)
    def handle_endtag(self, tag):
        if tag == "a":
            self.anchor = None
    def handle_data(self, data):
        value = " ".join(data.split())
        if not value:
            return
        self.parts.append(value)
        if self.anchor is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + value).strip()

def ajman():
    """Fetch public active Ajman tenders and verify each against its official detail page."""
    headers = {
        "User-Agent": "Mozilla/5.0 TenderHub public-source audit/1.0",
        "Accept": "text/html,application/xhtml+xml",
    }
    request = urllib.request.Request(AJMAN_TENDER_LIST, headers=headers)
    with urllib.request.urlopen(request, timeout=35) as response:
        if response.status != 200:
            raise RuntimeError("Ajman tender listing HTTP " + str(response.status))
        listing_html = response.read(5_000_000).decode("utf-8", "replace")
    listing = AjmanPageText()
    listing.feed(listing_html)
    listing_text = normalize_arabic_digits(re.sub(r"\s+", " ", " ".join(listing.parts)))
    count_match = re.search(r"(\d+)\s+مناقصات نشطة", listing_text)
    if not count_match:
        raise RuntimeError("Ajman active tender count missing from public listing")
    reported_count = int(count_match.group(1))
    detail_links = {}
    for link in listing.links:
        match = re.search(r"/ar/tenders/(\d+)(?:$|[?#])", link["url"])
        if match:
            detail_links[match.group(1)] = link["url"]
    if len(detail_links) != reported_count:
        raise RuntimeError(
            "Ajman listing/detail link count mismatch: reported "
            + str(reported_count) + ", found " + str(len(detail_links))
        )
    output = []
    seen_numbers = set()
    for tender_id, detail_url in sorted(detail_links.items()):
        req = urllib.request.Request(detail_url, headers=headers)
        with urllib.request.urlopen(req, timeout=35) as response:
            if response.status != 200:
                raise RuntimeError("Ajman detail HTTP " + str(response.status) + " for " + tender_id)
            detail_html = response.read(5_000_000).decode("utf-8", "replace")
        detail = AjmanPageText()
        detail.feed(detail_html)
        detail_text = normalize_arabic_digits(re.sub(r"\s+", " ", " ".join(detail.parts)))
        detail_text = re.sub(r"[\u200e\u200f\u202a-\u202e]", "", detail_text)
        title_match = re.search(r"<h1[^>]*>(.*?)</h1>", detail_html, re.I | re.S)
        if title_match:
            title = re.sub(r"<[^>]+>", " ", title_match.group(1))
            title = " ".join(__import__("html").unescape(title).split())
        else:
            raise RuntimeError("Ajman detail title missing for " + tender_id)
        entity_match = re.search(r"الجهة\s+(.+?)\s+رقم المناقصة", detail_text)
        number_match = re.search(r"رقم المناقصة\s+(.+?)\s+عنوان المناقصة", detail_text)
        status_match = re.search(r"نشط\s+(?:متبقٍ|متبقي|تم التمديد)", detail_text)
        opening_match = re.search(r"تاريخ الفتح\s+(\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2})", detail_text)
        closing_match = re.search(r"تاريخ الإغلاق\s+(\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2})", detail_text)
        if not all((entity_match, number_match, status_match, opening_match, closing_match)):
            raise RuntimeError("Ajman detail missing required active tender fields for " + tender_id + ": " + repr({"entity":bool(entity_match),"number":bool(number_match),"status":bool(status_match),"opening":bool(opening_match),"closing":bool(closing_match),"sample":detail_text[detail_text.find("تفاصيل المناقصة"):detail_text.find("تفاصيل المناقصة")+900]}))
        entity = " ".join(entity_match.group(1).split())
        number = " ".join(number_match.group(1).split())
        if number in seen_numbers:
            raise RuntimeError("Duplicate Ajman tender number: " + number)
        seen_numbers.add(number)
        if not entity or not title or title not in detail_text:
            raise RuntimeError("Ajman detail identity mismatch for " + tender_id)
        opened = ajman_date(opening_match.group(1), "opening date")
        closing = ajman_date(closing_match.group(1), "closing date")
        if closing <= opened:
            raise RuntimeError("Ajman closing time is not after opening time for " + number)
        output.append({
            "id": "ajman-" + tender_id, "s": "ajman", "c": "الإمارات",
            "k": "البناء" if "طرق" in title or "إنشاء" in title else "أخرى",
            "t": title[:220], "a": "", "b": entity,
            "p": opened.date().isoformat(), "e": closing.date().isoformat(),
            "ct": closing.strftime("%H:%M"), "u": detail_url, "n": number,
            "v": "نشط",
            "z": "إعلان نشط من صفحة دائرة المالية في عجمان؛ يلزم تسجيل المورد للمشاركة والتقديم.",
            "ze": "Active Ajman Finance Department public tender notice; supplier registration is required to participate and submit a bid.",
        })
    if len(output) != reported_count:
        raise RuntimeError("Ajman published count does not match active listing")
    AJMAN_LAST_AUDIT.clear()
    AJMAN_LAST_AUDIT.update({
        "reported_count": reported_count, "collected_count": len(output),
        "unique_numbers": len(seen_numbers), "detail_verified": len(output),
    })
    return output

def td_get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"TenderHub public tender index/1.0","Accept":"text/html"})
    with urllib.request.urlopen(req,timeout=15) as response:
        if response.status!=200:raise RuntimeError("TenderDaleel HTTP "+str(response.status))
        return response.read().decode("utf-8","replace")

def td_date(value):
    value=" ".join(str(value or "").split())
    for fmt in ("%d %b %Y","%d %B %Y","%Y-%m-%d"):
        try:return datetime.datetime.strptime(value,fmt).date().isoformat()
        except ValueError:pass
    return ""

def joneps_sector(title):
    value=(title or "").lower()
    # Explicit priority rules prevent energy and cybersecurity tenders from
    # being misclassified by broad medical/supplies keywords in long titles.
    if any(word in value for word in ("cybersecurity","cyber security","الأمن السيبراني","الامن السيبراني","امن سيبراني","امن المعلومات","أمن المعلومات")):
        return "التقنية"
    if any(word in value for word in ("مبدلات طاقة","محولات","محول","كهرباء","طاقة","transformer","electrical","electricity")):
        return "الطاقة"
    groups=[
        (("construction","building","civil works","road","maintenance","إنشاء","بناء","طرق","صيانة","أعمال"),"البناء"),
        (("medical","hospital","medicine","pharma","health","مستشفى","طبي","أدوية","صحي","مختبر","مختبرات"),"الصحة"),
        (("software","computer","server","digital","it ","system","برمجيات","حواسيب","حاسوب","نظام","تقنية","خوادم"),"التقنية"),
        (("vehicle","bus","transport","truck","سيارة","مركبة","باص","حافلة","نقل","شاحنة"),"النقل"),
        (("agric","farm","livestock","feed","seed","زراعة","زراعي","أعلاف","بذور","مواشي"),"الزراعة"),
        (("water","sewer","wastewater","irrigation","مياه","صرف صحي","ري","مضخات"),"المياه"),
        (("electric","energy","power","كهرباء","طاقة","محول"),"الطاقة"),
        (("furniture","office","school","equipment","supply","supplies","توريد","أثاث","مكتبي","تجهيزات","لوازم"),"التجهيزات"),
        (("consult","service","خدمات","استشارات","تدريب","تأمين"),"الخدمات")
    ]
    return next((name for words,name in groups if any(word in value for word in words)),"أخرى")

def joneps_index():
    """Fetch active JONEPS records from a public secondary index and retain original links."""
    from urllib.parse import urlencode, urljoin
    # Use the canonical www host used by the currently indexed JONEPS listing.
    joneps_td_base = "https://www.tenderdaleel.com"
    joneps_td_page = joneps_td_base + "/app"
    all_cards=[]; page_stats=[]
    for page in range(1,21):
        query=urlencode({"active":"1","country":"JO","lang":"en","page":str(page),"sort":"deadline_asc","source":"joneps"})
        page_url=joneps_td_page+"?"+query
        body=td_get(page_url)
        parser=TenderDaleelCards();parser.feed(body)
        if not parser.cards:
            if page==1:raise RuntimeError("Jordan JONEPS index returned no active tender cards")
            break
        page_stats.append({"page":page,"records":len(parser.cards)})
        all_cards.extend(parser.cards)
        # A short page is not necessarily the last page; continue until an empty page.
    if not all_cards:raise RuntimeError("Jordan JONEPS index returned zero records")
    seen_cards=set();out={}
    today=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=3)).date().isoformat()
    for card in all_cards:
        detail_href=next((x["href"] for x in card["links"] if re.fullmatch(r"/tender/[0-9]+\?lang=en",x.get("href",""))), "")
        if not detail_href:raise RuntimeError("JONEPS index card has no detail page: "+card.get("id",""))
        detail_url=urljoin(joneps_td_base,detail_href)
        detail_body=td_get(detail_url)
        detail=TenderDaleelDetail();detail.feed(detail_body)
        schema=next((json.loads(x) for x in detail.jsonld if x.strip().startswith("{")),None)
        if not isinstance(schema,dict):raise RuntimeError("JONEPS detail has no structured identity: "+detail_url)
        number=str(schema.get("identifier") or "").strip()
        if not re.fullmatch(r"[0-9]{10}-[0-9]{2}",number):raise RuntimeError("Invalid JONEPS number: "+number)
        official=next((x["href"] for x in detail.links if "joneps.gov.jo/" in x.get("href","") and "View on JONEPS" in x.get("text","")), "")
        if not official.startswith("https://www.joneps.gov.jo/"):raise RuntimeError("Original JONEPS link missing for "+number)
        if number in seen_cards:raise RuntimeError("Duplicate JONEPS tender number across index pages: "+number)
        seen_cards.add(number)
        text=detail.text
        def after(label):
            try:return text[text.index(label)+1]
            except (ValueError,IndexError):return ""
        deadline=td_date(after("Deadline"))
        published=td_date(after("Published")) or str(schema.get("datePublished",""))[:10]
        if not deadline:raise RuntimeError("Missing JONEPS deadline for "+number)
        if deadline<=today:continue  # no exact cutoff is published; do not list a same-day notice as open
        headings=detail.headings
        arabic=next((x["text"] for x in headings if x["tag"]=="h1"),str(schema.get("name") or "")).strip()
        english=next((x["text"] for x in headings if x["tag"]=="h2"),"").strip()
        title=english or arabic
        buyer=str((schema.get("provider") or {}).get("name") or "").strip()
        if not title or not buyer:raise RuntimeError("Missing title or buyer for "+number)
        category=after("Sector / category")
        record={"id":"JONEPS-"+number,"s":"joneps-index","c":"الأردن","k":joneps_sector(title+" "+arabic),
                "t":title[:220],"a":arabic[:220],"b":buyer[:140],"p":published,"e":deadline,
                "u":official,"n":number,
                "z":("تاريخ الإغلاق اليوم؛ ساعة الإغلاق غير متحققة. راجع إعلان JONEPS الأصلي فوراً." if deadline==today else "اكتشاف آلي عبر فهرس ثانوي؛ راجع رابط JONEPS الأصلي للتأكد من الشروط والتعديلات والوثائق."),
                "ze":("Closing date is today; cutoff time is unverified. Check the original JONEPS notice immediately." if deadline==today else "Discovered automatically via a secondary index; verify terms, amendments and documents on the original JONEPS notice.")}
        if record["id"] in out and out[record["id"]]!=record:raise RuntimeError("Conflicting JONEPS record "+number)
        out[record["id"]]=record
    if not out:raise RuntimeError("No current JONEPS records with verifiable original links")
    return list(out.values())


# ASEZA opportunities discovered through TenderDaleel, with mandatory original ASEZA links.
def aseza_index():
    from urllib.parse import urlencode, urljoin
    buyer = "سلطة منطقة العقبة الاقتصادية الخاصة"
    params = urlencode({"buyer": buyer, "lang": "en"})
    def aseza_get(url):
        request = urllib.request.Request(url, headers={"User-Agent": "TenderHub/1.0 public tender index"})
        with urllib.request.urlopen(request, timeout=15) as response:
            if response.status != 200:
                raise RuntimeError("ASEZA index HTTP " + str(response.status))
            return response.read(1500000).decode("utf-8", errors="replace")

    body = aseza_get(TD_PAGE + "?" + params)
    cards_parser = TenderDaleelCards()
    cards_parser.feed(body)
    cards = cards_parser.cards
    if not cards or len(cards) > 100:
        raise RuntimeError("ASEZA secondary index returned unexpected card count: " + str(len(cards)))

    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date().isoformat()
    out = {}
    seen = set()
    for card in cards:
        href = next((x["href"] for x in card["links"]
                     if re.fullmatch(r"/tender/[0-9]+\?lang=en", x.get("href", ""))), "")
        if not href:
            raise RuntimeError("ASEZA index card has no detail page: " + str(card.get("id", "")))
        detail_url = urljoin(TD_BASE, href)
        detail_body = aseza_get(detail_url)
        detail = TenderDaleelDetail()
        detail.feed(detail_body)
        combined = " ".join(detail.text).replace("ـ", "")
        number_match = re.search(r"\b(\d{1,3})\s*/\s*(?:(?:ه|هـ|H)\s*/\s*)?2026\b", combined, re.I)
        if not number_match:
            # The secondary index also exposes archived award notices such as 2024/79.
            # They are not current tenders; skip them without failing the entire source.
            if re.search(r"\b20\d{2}\s*/\s*\d{1,3}\b", combined):
                continue
            raise RuntimeError("ASEZA tender number missing in " + detail_url)
        number = number_match.group(1) + "/2026"
        if re.search(r"/\s*(?:ه|هـ|H)\s*/\s*2026\b", combined, re.I):
            number = number_match.group(1) + "/H/2026"
        if number in seen:
            raise RuntimeError("Duplicate ASEZA tender number: " + number)
        seen.add(number)

        def after(label):
            try:
                return detail.text[detail.text.index(label) + 1]
            except (ValueError, IndexError):
                return ""
        published = td_date(after("Published"))
        deadline = td_date(after("Deadline"))
        # Secondary index also lists result notices and incomplete archived entries.
        # Exclude them rather than guessing a closing date.
        if not deadline or deadline < today:
            continue
        official = next((x["href"] for x in detail.links
                         if "aseza.jo/Ar/TendersDetails/" in x.get("href", "")
                         and "View on ASEZA" in x.get("text", "")), "")
        if not official.startswith("https://www.aseza.jo/Ar/TendersDetails/"):
            raise RuntimeError("Original ASEZA detail link missing for " + detail_url)

        title = next((x["text"] for x in detail.headings if x["tag"] == "h2"), "")
        arabic = next((x["text"] for x in detail.headings if x["tag"] == "h1"), "")
        title = (title or arabic).strip()
        if not title:
            raise RuntimeError("ASEZA title missing for " + number)
        key = "ASEZA-" + number.replace("/", "-")
        record = {"id": key, "s": "aseza-index", "c": "الأردن",
                  "k": joneps_sector(title + " " + arabic), "t": title[:220],
                  "a": arabic[:220], "b": "سلطة منطقة العقبة الاقتصادية الخاصة",
                  "p": published, "e": deadline, "u": official, "n": number,
                  "z": "اكتشاف آلي عبر فهرس ثانوي؛ رابط الإعلان الأصلي من موقع سلطة العقبة. تحقق من الملاحق والتعديلات على الموقع الرسمي.",
                  "ze": "Discovered via a secondary index; original ASEZA notice link retained. Verify amendments and documents on the official site."}
        out[key] = record

    if not out:
        raise RuntimeError("ASEZA index returned no current notices with original official links")
    return list(out.values())


# Jordan Petroleum Refinery official active-tenders portal.
JOPETROL_LIST = "https://www.jopetrol.com.jo/AR/Modules/Tenders"

class JOPetrolPage(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.parts=[]; self.links=[]; self.anchor=None
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            a=dict(attrs); self.anchor={"href":a.get("href",""),"text":""}
    def handle_data(self, data):
        value=" ".join(data.split())
        if value:
            self.parts.append(value)
            if self.anchor is not None:
                self.anchor["text"] += (" " if self.anchor["text"] else "")+value
    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            if self.anchor["href"]:
                self.links.append(self.anchor)
            self.anchor=None

def jopetrol_date(value):
    value=str(value or "").strip()
    for fmt in ("%Y/%m/%d", "%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(value,fmt).date().isoformat()
        except ValueError:
            pass
    raise RuntimeError("Unrecognized Jordan Petroleum Refinery date: "+value)

def jopetrol():
    from http.cookiejar import CookieJar
    from urllib.request import Request, build_opener, HTTPCookieProcessor
    from urllib.parse import urlencode
    import html as html_module

    opener=build_opener(HTTPCookieProcessor(CookieJar()))
    headers={
        "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
        "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language":"ar,en-US;q=0.8,en;q=0.7",
        "Referer":JOPETROL_LIST,
    }

    def request(fields=None):
        body=urlencode(fields).encode("utf-8") if fields is not None else None
        request_headers=dict(headers)
        if body is not None:
            request_headers["Content-Type"]="application/x-www-form-urlencoded"
        req=urllib.request.Request(JOPETROL_LIST,data=body,headers=request_headers)
        with opener.open(req,timeout=15) as response:
            if response.status != 200:
                raise RuntimeError("Jordan Petroleum Refinery HTTP "+str(response.status))
            return response.read(5_000_000).decode("utf-8","replace")

    def hidden_fields(body):
        fields={}
        for tag in re.findall(r'<input\b[^>]*>',body,re.I):
            if not re.search(r'type=["\']hidden["\']',tag,re.I):
                continue
            name=re.search(r'name=["\']([^"\']+)["\']',tag,re.I)
            value=re.search(r'value=["\']([^"\']*)["\']',tag,re.I)
            if name:
                fields[name.group(1)]=html_module.unescape(value.group(1)) if value else ""
        return fields

    def plain(body):
        parser=JOPetrolPage(); parser.feed(body)
        return re.sub(r"\s+"," "," ".join(parser.parts)).strip(),parser

    def next_page(parser,target_page):
        candidates=[x for x in parser.links if x["text"].strip()==str(target_page)]
        if not candidates:
            # ASP.NET renders a forward ellipsis when the next page number is hidden.
            ellipses=[x for x in parser.links if x["text"].strip() in ("...","…")]
            candidates=ellipses[-1:]
        for link in candidates:
            match=re.search(r"__doPostBack\('([^']+)','([^']*)'\)",link["href"])
            if match:
                return match.group(1),match.group(2)
        return None

    body=request()
    page_text,parser=plain(body)
    total_match=re.search(r"صفحة\s*1\s*من\s*(\d+)",page_text)
    if not total_match:
        raise RuntimeError("Jordan Petroleum Refinery pagination total missing: "+page_text[-500:])
    total_pages=int(total_match.group(1))
    if total_pages<1 or total_pages>30:
        raise RuntimeError("Unexpected Jordan Petroleum Refinery page count: "+str(total_pages))

    amman_now=datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=3)
    today=amman_now.date().isoformat()
    try:
        curated_pack=json.load(open("jordan-data.json",encoding="utf-8")).get("items",[])
    except FileNotFoundError:
        curated_pack=[]
    verified_cutoffs={str(x.get("n","")).strip():str(x.get("ct","")).strip()
                      for x in curated_pack if x.get("s")=="jopetrol" and x.get("n") and x.get("ct")}
    curated_detail_urls={str(x.get("n","")).strip():str(x.get("u","")).strip()
                         for x in curated_pack if x.get("s")=="jopetrol" and x.get("n")
                         and "/TendersDetails/" in str(x.get("u",""))}
    card_re=re.compile(
        r"رقم العطاء\s*:\s*(\d{1,4}\s*/\s*\d{4})\s*"
        r"موضوع العطاء\s*:\s*(.*?)\s*"
        r"تاريخ طرح العطاء\s*:\s*(\d{4}/\d{2}/\d{2})\s*"
        r"تاريخ الاغلاق\s*:\s*(\d{4}/\d{2}/\d{2})",
        re.I)
    out={}
    for page_no in range(1,total_pages+1):
        page_text,parser=plain(body)
        page_marker=re.search(r"صفحة\s*"+str(page_no)+r"\s*من\s*"+str(total_pages),page_text)
        if not page_marker:
            raise RuntimeError("Jordan Petroleum Refinery did not reach page "+str(page_no))
        matches=list(card_re.finditer(page_text))
        if not matches or len(matches)>50:
            raise RuntimeError("Unexpected Jordan Petroleum Refinery card count on page "+str(page_no)+": "+str(len(matches)))
        for match in matches:
            number=re.sub(r"\s+","",match.group(1))
            title=match.group(2).strip()
            # Auctions/disposals are not procurement tenders for this feed.
            if any(word in title for word in ("مزاودة","مزايده","مزاد")):
                continue
            published=jopetrol_date(match.group(3))
            deadline=jopetrol_date(match.group(4))
            if deadline<today:
                continue
            cutoff=verified_cutoffs.get(number,"")
            if deadline==today and cutoff:
                try:
                    cutoff_time=datetime.datetime.strptime(cutoff,"%H:%M").time()
                except ValueError:
                    raise RuntimeError("Invalid verified JOPETROL cutoff for "+number+": "+cutoff)
                if amman_now.time()>=cutoff_time:
                    continue
            if published>deadline:
                raise RuntimeError("Jordan Petroleum Refinery publication date follows closing date: "+number)
            key="JOPETROL-"+number.replace("/","-")
            record={"id":key,"s":"jopetrol","c":"الأردن","k":joneps_sector(title),
                    "t":title[:220],"a":"","b":"شركة مصفاة البترول الأردنية",
                    "p":published,"e":deadline,"u":curated_detail_urls.get(number,JOPETROL_LIST),"n":number,
                    "z":("موعد الإغلاق اليوم؛ ساعة الإغلاق غير متحققة." if deadline==today and not cutoff else "المصدر: قائمة العطاءات المطروحة حالياً على الموقع الرسمي لشركة مصفاة البترول الأردنية. الرابط يفتح القائمة الرسمية؛ راجع المرفقات وأي تحديثات قبل التقديم."),
                    "ze":("Closing date is today; cutoff time is unverified." if deadline==today and not cutoff else "Source: current tenders listing on the official Jordan Petroleum Refinery website. Link opens the official listing; check attachments and amendments before bidding.")}
            if cutoff:
                record["ct"]=cutoff
            if key in out and out[key]!=record:
                raise RuntimeError("Conflicting Jordan Petroleum Refinery tender "+number)
            out[key]=record

        if page_no<total_pages:
            target=next_page(parser,page_no+1)
            if target is None:
                raise RuntimeError("Jordan Petroleum Refinery next-page control missing after page "+str(page_no))
            fields=hidden_fields(body)
            fields["__EVENTTARGET"],fields["__EVENTARGUMENT"]=target
            body=request(fields)

    if not out:
        raise RuntimeError("Jordan Petroleum Refinery returned no current, verified procurement tenders")
    return list(out.values())


# NEPCO official tender listing and detail pages.
NEPCO_BASE = "https://nepco.com.jo"
NEPCO_LIST = NEPCO_BASE + "/Tenders.aspx"

def nepco_date(value):
    value = str(value or "").strip()
    for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise RuntimeError("Unrecognized NEPCO date: " + value)

def nepco():
    from urllib.parse import urljoin
    headers = {"User-Agent": "TenderHub/1.0 public tender index", "Accept": "text/html"}
    def get(url):
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as response:
            if response.status != 200:
                raise RuntimeError("NEPCO HTTP " + str(response.status))
            return response.read().decode("utf-8", "replace")

    html = get(NEPCO_LIST)
    # The official ASP.NET listing exposes stable field IDs per card.
    numbers = {int(x) for x in re.findall(r'id="ContentPlaceHolder1_tenders_tenderNo_(\d+)"', html)}
    if not numbers or len(numbers) > 100:
        raise RuntimeError("Unexpected NEPCO tender card count: " + str(len(numbers)))

    class DetailLinks(HTMLParser):
        def __init__(self):
            super().__init__(); self.links=[]; self.anchor=None
        def handle_starttag(self, tag, attrs):
            if tag == "a":
                a = dict(attrs); self.anchor = {"href": a.get("href", ""), "text": ""}
        def handle_data(self, data):
            if self.anchor is not None:
                self.anchor["text"] += " " + " ".join(data.split())
        def handle_endtag(self, tag):
            if tag == "a" and self.anchor is not None:
                if "TenderPage.aspx" in self.anchor["href"] and "تفاصيل" in self.anchor["text"]:
                    self.links.append(self.anchor["href"])
                self.anchor = None

    parser = DetailLinks(); parser.feed(html)
    links = parser.links
    if len(links) != len(numbers):
        raise RuntimeError("NEPCO card/link mismatch: " + str(len(numbers)) + "/" + str(len(links)))

    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date().isoformat()
    out = {}
    for index, href in zip(sorted(numbers), links):
        def field(name):
            pattern = r'<span id="ContentPlaceHolder1_tenders_' + re.escape(name) + "_" + str(index) + r'">([\s\S]*?)</span>'
            m = re.search(pattern, html, re.I)
            return re.sub(r"<[^>]+>", " ", m.group(1)).strip() if m else ""
        number = field("tenderNo")
        listing_title = field("tenderDesc")
        listing_deadline = nepco_date(field("closeDate"))
        if not (re.fullmatch(r"\d{1,4}/\d{4}", number) and listing_title and listing_deadline):
            raise RuntimeError("Incomplete NEPCO listing card " + str(index))
        detail_url = urljoin(NEPCO_LIST, href)
        detail_html = get(detail_url)
        def detail_field(name):
            m = re.search(r'<span id="ContentPlaceHolder1_' + re.escape(name) + r'">([\s\S]*?)</span>', detail_html, re.I)
            return re.sub(r"<[^>]+>", " ", m.group(1)).strip() if m else ""
        title = detail_field("tenderTitle")
        published = nepco_date(detail_field("drawDate"))
        deadline = nepco_date(detail_field("closingDate"))
        if not title or deadline != listing_deadline:
            raise RuntimeError("NEPCO detail/listing mismatch for " + number)
        if deadline < today:
            continue
        joneps_ref = re.search(r"\b(?:رقم\s*)?(20\d{8})\b", title)
        key = "NEPCO-" + number.replace("/", "-")
        record = {"id": key, "s": "nepco", "c": "الأردن", "k": joneps_sector(title),
                  "t": title[:220], "a": "", "b": "شركة الكهرباء الوطنية (NEPCO)",
                  "p": published, "e": deadline, "u": detail_url, "n": number,
                  "z": "المصدر: الموقع الرسمي لشركة الكهرباء الوطنية؛ راجع صفحة العطاء الأصلية للشروط والوثائق والتعديلات.",
                  "ze": "Source: official NEPCO website; check the original tender page for terms, documents and amendments."}
        if joneps_ref:
            record["j"] = joneps_ref.group(1)
        if key in out and out[key] != record:
            raise RuntimeError("Conflicting NEPCO tender " + number)
        out[key] = record
    if not out:
        raise RuntimeError("NEPCO returned no current, verified tenders")
    return list(out.values())


# Arab Potash Company official active-tenders portal (ASP.NET WebForms).
APC_BASE = "https://www.arabpotash.com"
APC_LIST = APC_BASE + "/EN/Modules/Tenders"

class APCLinks(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.anchor=None
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            a=dict(attrs); self.anchor={"href":a.get("href",""),"text":""}
    def handle_data(self, data):
        if self.anchor is not None:
            self.anchor["text"] += " " + " ".join(data.split())
    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            self.links.append(self.anchor); self.anchor=None

def apc_date(value):
    return datetime.datetime.strptime(value.strip(), "%d/%m/%Y").date().isoformat()

def arab_potash():
    from http.cookiejar import CookieJar
    from urllib.request import Request, build_opener, HTTPCookieProcessor
    from urllib.parse import urlencode, urljoin
    import html as html_module

    opener=build_opener(HTTPCookieProcessor(CookieJar()))
    headers={"User-Agent":"Mozilla/5.0 TenderHub/1.0","Accept-Language":"en,ar;q=0.8"}

    def get(url):
        req=urllib.request.Request(url,headers=headers)
        with opener.open(req,timeout=15) as response:
            if response.status != 200:
                raise RuntimeError("APC HTTP " + str(response.status))
            return response.read().decode("utf-8","replace")

    def hidden_fields(body):
        fields={}
        for tag in re.findall(r'<input\b[^>]*>',body,re.I):
            if not re.search(r'type=["\']hidden["\']',tag,re.I):
                continue
            name=re.search(r'name=["\']([^"\']+)["\']',tag,re.I)
            value=re.search(r'value=["\']([^"\']*)["\']',tag,re.I)
            if name:
                fields[name.group(1)] = html_module.unescape(value.group(1)) if value else ""
        return fields

    def plain(body):
        return re.sub(r"\s+"," ",html_module.unescape(re.sub(r"<[^>]+>"," ",body))).strip()

    def page_cards(body):
        parser=APCLinks(); parser.feed(body)
        return [x for x in parser.links if "TendersDetails?PID=" in x["href"]], parser.links

    def next_page(body, target_page):
        _, links=page_cards(body)
        candidates=[x for x in links if x['text'].strip() == str(target_page)]
        # ASP.NET hides the next page behind an ellipsis at pager-window boundaries.
        if not candidates:
            # The pager can render both backward and forward ellipses; use the last one.
            ellipses=[x for x in links if x['text'].strip() == '...']
            candidates=ellipses[-1:]
            # Forward ellipsis advances the visible page-number window before page 13 is selected.
        for link in candidates:
            m=re.search(r"__doPostBack\('([^']+)','([^']*)'\)",link['href'])
            if m:
                return m.group(1),m.group(2)
        return None

    body=get(APC_LIST)
    page_text=plain(body)
    total_match=re.search(r"Page\s+1\s+of\s+(\d+)",page_text,re.I)
    if not total_match:
        excerpt=(page_text[:220] + " ... " + page_text[-220:]) if page_text else "<empty response>"
        raise RuntimeError("APC pagination total missing; response text: " + excerpt)
    total_pages=int(total_match.group(1))
    if total_pages < 1 or total_pages > 100:
        raise RuntimeError("Unexpected APC page count " + str(total_pages))

    today=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=3)).date()
    records={}
    for page_no in range(1,total_pages+1):
        cards,_=page_cards(body)
        if not cards or len(cards)>30:
            raise RuntimeError("Unexpected APC card count on page " + str(page_no) + ": " + str(len(cards)))
        for card in cards:
            text=plain(card["text"])
            purchase_match=re.search(r"Purchase Date:\s*(\d{2}/\d{2}/\d{4})",text,re.I)
            close_match=re.search(r"Closing date:\s*(\d{2}/\d{2}/\d{4})",text,re.I)
            if not (purchase_match and close_match):
                raise RuntimeError("APC listing dates missing: " + text[:180])
            purchase=apc_date(purchase_match.group(1))
            deadline=apc_date(close_match.group(1))
            # Skip old closed notices before validating current tender fields.
            if datetime.date.fromisoformat(deadline) <= today:
                continue
            number_match=re.search(r"\b(\d{6,12}(?:/[A-Z]{2,4})?)\b",text)
            if not number_match:
                raise RuntimeError("APC current tender reference missing: " + text[:180])
            number=number_match.group(1)
            title=text.split("Purchase Date:",1)[0].strip()
            title=re.sub(r"^IFB\.?\s*(?:No\.?)?\s*:?\s*"+re.escape(number)+r"\s*[-:]?\s*","",title,flags=re.I).strip()
            if not title:
                raise RuntimeError("APC tender title missing for " + number)
            detail_url=urljoin(APC_LIST,card["href"])
            if not detail_url.startswith(APC_BASE + "/En/TendersDetails?PID="):
                raise RuntimeError("Unexpected APC detail URL")
            detail_body=get(detail_url)
            detail_text=plain(detail_body)
            detail_match=re.search(
                r"Tender title and number:\s*(.*?)\s*Purchase Date:\s*(\d{2}/\d{2}/\d{4})\s*Closing date:\s*(\d{2}/\d{2}/\d{4})",
                detail_text,re.I)
            if not detail_match:
                raise RuntimeError("APC detail fields missing for " + number)
            detail_title,detail_purchase,detail_deadline=detail_match.groups()
            detail_number=re.search(r"\b(\d{6,12}(?:/[A-Z]{2,4})?)\b",detail_title)
            if not detail_number or detail_number.group(1) != number:
                raise RuntimeError("APC listing/detail tender number mismatch for " + number)
            if apc_date(detail_purchase) != purchase or apc_date(detail_deadline) != deadline:
                raise RuntimeError("APC listing/detail date mismatch for " + number)

            key="APC-" + number.replace("/","-")
            record={"id":key,"s":"apc","c":"الأردن","k":joneps_sector(title),
                    "t":title[:220],"a":"","b":"شركة البوتاس العربية (Arab Potash Company)",
                    "p":purchase,"e":deadline,"u":detail_url,
                    "n":number,
                    "z":"المصدر: الموقع الرسمي لشركة البوتاس العربية؛ راجع صفحة العطاء الأصلية للإعلان والوثائق وأي تعديلات.",
                    "ze":"Source: official Arab Potash Company website; check the original tender page for the invitation, documents and amendments."}
            if key in records and records[key] != record:
                raise RuntimeError("Conflicting APC tender " + number)
            records[key]=record

        if page_no < total_pages:
            target=next_page(body,page_no+1)
            if target is None:
                raise RuntimeError('APC next-page control missing after page ' + str(page_no))
            advanced=False
            for attempt in range(2):
                fields=hidden_fields(body)
                fields['__EVENTTARGET'],fields['__EVENTARGUMENT']=target
                req=urllib.request.Request(APC_LIST,data=urlencode(fields).encode('utf-8'),
                    headers={**headers,'Content-Type':'application/x-www-form-urlencoded','Referer':APC_LIST})
                with opener.open(req,timeout=15) as response:
                    if response.status != 200:
                        raise RuntimeError('APC page ' + str(page_no+1) + ' HTTP ' + str(response.status))
                    body=response.read().decode('utf-8','replace')
                next_text=plain(body)
                expected=re.search(r'Page\s+'+str(page_no+1)+r'\s+of\s+(\d+)',next_text,re.I)
                if expected:
                    advanced=True
                    break
                target=next_page(body,page_no+1)
                if target is None:
                    break
            if not advanced:
                raise RuntimeError('APC pagination did not advance to page ' + str(page_no+1) + '; page marker: ' + plain(body)[-320:])

    if not records:
        raise RuntimeError("APC returned no current, verified tenders")
    return list(records.values())




# Jordan Phosphate Mines Company: currently offered tenders on its official Arabic register.
JPMC_LIST = "https://www.jpmc.com.jo/ar/tender"

def jpmc_date(value):
    return datetime.datetime.strptime(value.strip(), "%d-%m-%Y").date().isoformat()

def jordan_phosphate():
    headers={"User-Agent":"Mozilla/5.0 TenderHub/1.0","Accept-Language":"en,ar;q=0.8"}
    req=urllib.request.Request(JPMC_LIST,headers=headers)
    with urllib.request.urlopen(req,timeout=15) as response:
        if response.status != 200:
            raise RuntimeError("JPMC HTTP " + str(response.status))
        body=response.read().decode("utf-8","replace")
    parser=APCLinks(); parser.feed(body)
    links=[]
    seen_urls=set()
    for item in parser.links:
        href=item.get("href","")
        path=urllib.parse.urlparse(href).path
        if not re.search(r"/(?:ar/)?tender/[^?#]+",href,re.I):
            continue
        if re.search(r"/(?:completed|ended|expired)/?$",path,re.I):
            continue
        url=urllib.parse.urljoin(JPMC_LIST,href)
        if url not in seen_urls:
            seen_urls.add(url); links.append(url)
    if not links:
        raise RuntimeError("JPMC official current-tenders page exposed no detail links")
    today=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=3)).date()
    records={}
    for url in links:
        detail_url=url.replace("https://www.jpmc.com.jo/ar/tender/","https://www.jpmc.com.jo/en/tender/")
        detail_req=urllib.request.Request(detail_url,headers=headers)
        with urllib.request.urlopen(detail_req,timeout=15) as response:
            if response.status != 200:
                raise RuntimeError("JPMC detail HTTP " + str(response.status) + " for " + url[:160])
            detail=response.read().decode("utf-8","replace")
        plain_text=__import__("html").unescape(re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",detail)))
        start_match=re.search(r"تاريخ بدء العطاء\s*:\s*(\d{2}-\d{2}-\d{4})",plain_text)
        end_match=re.search(r"تاريخ انتهاء العطاء\s*:\s*(\d{2}-\d{2}-\d{4})",plain_text)
        if not (start_match and end_match):
            start_match=re.search(r"Starting Date\s*:\s*(\d{2}-\d{2}-\d{4})",plain_text,re.I)
            end_match=re.search(r"End Date\s*:\s*(\d{2}-\d{2}-\d{4})",plain_text,re.I)
        if not (start_match and end_match):
            # Extension announcements may use the original tender page for its
            # current deadline. Do not fail the entire source on an archive/notice card.
            number_hint=re.search(r"\bT\d{4}/\d+\s*[A-Z]{1,5}\b",plain_text,re.I)
            if not number_hint:
                continue
            raise RuntimeError("JPMC dates missing for tender " + number_hint.group(0) + " at " + url[:160])
        start=jpmc_date(start_match.group(1)); end=jpmc_date(end_match.group(1))
        headings=re.findall(r"<h[1-4]\b[^>]*>(.*?)</h[1-4]>",detail,re.I|re.S)
        title=__import__("html").unescape(re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",headings[0])).strip()) if headings else ""
        number_match=re.search(r"\bT\d{4}/\d+\s*[A-Z]{1,5}\b",title+" "+plain_text,re.I)
        if not number_match:
            raise RuntimeError("JPMC tender number missing on official detail page " + url[:180])
        number=re.sub(r"\s+"," ",number_match.group(0)).upper()
        if re.search(r"مزاد|مزايدة|auction|sale of used|بيع سيارات",title+" "+plain_text,re.I):
            continue
        if datetime.date.fromisoformat(end) < today:
            continue
        if not title:
            raise RuntimeError("JPMC title missing for " + number)
        key="JPMC-"+number.replace("/","-").replace(" ","-")
        record={"id":key,"s":"jpmc","c":"الأردن","k":joneps_sector(title),
                "t":title[:220],"a":"","b":"شركة مناجم الفوسفات الأردنية",
                "p":start,"e":end,"u":url,"n":number,
                "z":"المصدر: سجل العطاءات المطروحة حالياً على الموقع الرسمي لشركة مناجم الفوسفات الأردنية.",
                "ze":"Source: currently offered tenders on the official Jordan Phosphate Mines Company register."}
        if key in records and records[key] != record:
            raise RuntimeError("Conflicting JPMC tender " + number)
        records[key]=record
    if not records:
        raise RuntimeError("JPMC returned no current verified tender notices")
    return list(records.values())


# Greater Amman Municipality local tenders. Detail deadlines are read through
# the portal's ASP.NET postback; never confuse document-sale dates with bid deadlines.
GAM_URL = "https://www.gamtenders.gov.jo/adlocaltenders.aspx"

def gam_async_postback_config(html):
    """Read the actual ScriptManager and UpdatePanel unique IDs emitted by WebForms."""
    match = re.search(
        r"""(?:Sys\.)?WebForms\.PageRequestManager\._initialize\(\s*['"]([^'"]+)['"]\s*,\s*['"]([^'"]+)['"]""",
        html,
        re.S,
    )
    if not match:
        # The current GAM listing may use ordinary WebForms postbacks without
        # an ASP.NET AJAX UpdatePanel. In that case callers must submit the
        # original __EVENTTARGET/__EVENTARGUMENT as a full form postback.
        return None
    manager_id = match.group(1)
    init_tail = html[match.end():match.end() + 12000]
    panel_match = re.search(r"""['"]t([^'"]*UpdatePanel[^'"]*)['"]""", init_tail, re.I)
    if not panel_match:
        return None
    return manager_id, panel_match.group(1)

class GAMPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {}
        self.links = []
        self.rows = []
        self.row = None
        self.row_links = None
        self.cell = None
        self.anchor = None
        self.text = []
        self.form_action = ""
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "form":
            self.form_action = a.get("action", "")
        if tag == "input" and a.get("name"):
            # A browser submits only the activated submit control. Sending every
            # submit input alongside __EVENTTARGET can make ASP.NET dispatch the
            # search/reset button instead of the requested GridView LinkButton.
            input_type = (a.get("type") or "text").lower()
            if input_type not in {"submit", "button", "reset", "image"}:
                self.fields[a["name"]] = a.get("value", "")
        if tag == "tr":
            self.row = []
            self.row_links = []
        if tag in ("td", "th") and self.row is not None:
            self.cell = ""
        if tag == "a":
            self.anchor = {"href": a.get("href", ""), "onclick": a.get("onclick", ""),
                           "id": a.get("id", ""), "text": ""}
    def handle_data(self, data):
        value = " ".join(data.split())
        if not value:
            return
        self.text.append(value)
        if self.cell is not None:
            self.cell = (self.cell + " " + value).strip()
        if self.anchor is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + value).strip()
    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None and self.row is not None:
            self.row.append(self.cell)
            self.cell = None
        if tag == "a" and self.anchor is not None:
            if self.anchor["href"] or self.anchor["onclick"]:
                self.links.append(self.anchor)
                if self.row_links is not None:
                    self.row_links.append(self.anchor)
            self.anchor = None
        if tag == "tr" and self.row is not None:
            if self.row:
                self.rows.append({"cells": self.row, "links": self.row_links or []})
            self.row = None
            self.row_links = None

def gam_delta_summary(delta):
    tokens = []
    position = 0
    for _ in range(40):
        length_end = delta.find("|", position)
        if length_end < 0 or not delta[position:length_end].isdigit():
            break
        length = int(delta[position:length_end])
        type_end = delta.find("|", length_end + 1)
        id_end = delta.find("|", type_end + 1) if type_end >= 0 else -1
        if type_end < 0 or id_end < 0:
            break
        item_type = delta[length_end + 1:type_end]
        item_id = delta[type_end + 1:id_end]
        content_start = id_end + 1
        content_end = content_start + length
        tokens.append({"type": item_type, "id": item_id, "length": length})
        if content_end > len(delta):
            tokens.append({"error": "content_length_exceeds_response", "remaining": len(delta) - content_start})
            break
        position = content_end + 1
    return {"tokens": tokens, "parsed_chars": position, "response_chars": len(delta),
            "has_update_panel_marker": "|updatePanel|" in delta}

def gam_extract_update_panels(delta):
    """Extract HTML payloads from ASP.NET AJAX length-prefixed delta responses."""
    panels = []
    position = 0
    while position < len(delta):
        length_end = delta.find("|", position)
        if length_end < 0:
            break
        length_text = delta[position:length_end]
        if not length_text.isdigit():
            break
        content_length = int(length_text)
        type_end = delta.find("|", length_end + 1)
        if type_end < 0:
            break
        item_type = delta[length_end + 1:type_end]
        id_end = delta.find("|", type_end + 1)
        if id_end < 0:
            break
        content_start = id_end + 1
        content_end = content_start + content_length
        if content_end > len(delta):
            break
        content = delta[content_start:content_end]
        if item_type == "updatePanel":
            panels.append(content)
        position = content_end + 1
    return "\n".join(panels) if panels else delta

def gam_sector(title):
    value = (title or "").lower()
    if any(word in value for word in ("ذرة", "حبوب", "بذور", "أعلاف")):
        return "الزراعة"
    if any(word in value for word in ("كوابل", "كهرباء", "طاقة")):
        return "الطاقة"
    if any(word in value for word in ("طرق", "إنارة", "انارة", "إنشاء", "انشاء", "بنية تحتية", "حديد", "مظلات")):
        return "البناء"
    if any(word in value for word in ("كاميرات", "مراقبة", "برامج", "plotter", "gis", "شاشة", "خوادم", "مكيفات")):
        return "التقنية"
    return "التجهيزات"

def greater_ammam():
    from urllib.request import Request, build_opener, HTTPCookieProcessor
    from http.cookiejar import CookieJar
    opener = build_opener(HTTPCookieProcessor(CookieJar()))
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "ar,en-US;q=0.8,en;q=0.7",
        "Referer": GAM_URL,
    }
    def request(url, fields=None, async_target=None, referer=None, async_config=None):
        h = dict(headers)
        # ASP.NET postbacks must identify the page actually displayed after
        # redirects, not merely the original navigation URL.
        if referer:
            h["Referer"] = referer
        body = urllib.parse.urlencode(fields).encode("utf-8") if fields is not None else None
        if body is not None:
            h["Content-Type"] = "application/x-www-form-urlencoded"
        if async_target:
            fields = dict(fields or {})
            if not async_config:
                raise RuntimeError("GAM async postback configuration unavailable")
            manager_id, panel_id = async_config
            fields[manager_id] = panel_id + "|" + async_target
            fields["__ASYNCPOST"] = "true"
            body = urllib.parse.urlencode(fields).encode("utf-8")
            h["X-MicrosoftAjax"] = "Delta=true"
            h["X-Requested-With"] = "XMLHttpRequest"
            h["Accept"] = "*/*"
        req = urllib.request.Request(url, data=body, headers=h)
        last_error = None
        for attempt in range(1, 3):
            try:
                with opener.open(req, timeout=10) as response:
                    if response.status != 200:
                        raise RuntimeError("GAM HTTP " + str(response.status))
                    return response.geturl(), response.read(5_000_000).decode("utf-8", "replace")
            except urllib.error.HTTPError:
                raise
            except (urllib.error.URLError, TimeoutError) as exc:
                last_error = exc
                print(f"[GAM] temporary request failure ({attempt}/2): {exc}", flush=True)
                if attempt < 2:
                    time.sleep(1)
        raise RuntimeError("GAM request failed after 2 attempts: " + str(last_error))
    final_url, html = request(GAM_URL)
    page = GAMPage()
    page.feed(html)
    async_config = gam_async_postback_config(html)
    # Submit WebForms postbacks to the actual form action, not merely the
    # navigation URL; the official portal may redirect its listing page.
    postback_url = urllib.parse.urljoin(final_url, page.form_action) if page.form_action else final_url
    candidates = []
    seen_targets = set()
    for row in page.rows:
        cells = row.get("cells", [])
        if not cells or not re.fullmatch(r"\d{1,4}/\d{1,4}/20\d{2}", cells[0].strip()):
            continue
        number = cells[0].strip()
        title = cells[1].strip() if len(cells) > 1 else ""
        detail_link = next((link for link in row.get("links", [])
                            if re.search(r"GVtenders(?:\$|_)ctl\d+(?:\$|_)lnkdetails", link.get("id", ""), re.I)), None)
        if not detail_link:
            detail_link = next((link for link in row.get("links", [])
                                if re.search(r"__doPostBack\('GVtenders(?:\$|_)ctl\d+(?:\$|_)lnkdetails','[^']*'\)",
                                             link.get("href", "") or link.get("onclick", ""), re.I)), None)
        if not detail_link:
            raise RuntimeError("GAM detail control missing for tender " + number)
        postback = detail_link.get("href", "") or detail_link.get("onclick", "")
        match = re.search(r"__doPostBack\('([^']+)','([^']*)'\)", postback)
        if match:
            target, argument = match.group(1), match.group(2)
        else:
            target = detail_link.get("id", "").replace("_", "$")
            argument = ""
        if not re.fullmatch(r"GVtenders\$ctl\d+\$lnkdetails", target, re.I):
            raise RuntimeError("Unexpected GAM detail target for " + number + ": " + target)
        if target not in seen_targets:
            seen_targets.add(target)
            candidates.append({"target": target, "argument": argument,
                               "number": number, "title": title})
    if not candidates:
        raise RuntimeError("GAM local tender detail rows missing")
    if len(candidates) > 30:
        raise RuntimeError("Unexpected GAM local tender card count: " + str(len(candidates)))
    from zoneinfo import ZoneInfo
    today = datetime.datetime.now(ZoneInfo("Asia/Amman")).date()
    output = {}
    for card in candidates:
        fields = dict(page.fields)
        fields.update({"__EVENTTARGET": card["target"], "__EVENTARGUMENT": card["argument"]})
        # Use the page's own ScriptManager/UpdatePanel contract when present.
        # A raw ASP.NET AJAX delta is protocol data, not the rendered detail page.
        detail_url, detail_html = request(
            postback_url, fields, async_target=card["target"] if async_config else None,
            referer=final_url, async_config=async_config,
        )
        if async_config and "|updatePanel|" not in detail_html:
            raise RuntimeError("GAM AJAX detail response contained no updatePanel for " + card["number"])
        detail_html = gam_extract_update_panels(detail_html)
        detail = GAMPage()
        detail.feed(detail_html)
        body_text = normalize_arabic_digits(" ".join(detail.text))
        number_match = re.search(r"رقم\s*(?:المناقصة|العطاء)\s*[:：]?\s*(\d{1,4}/\d{1,4}/\d{4})", body_text)
        if not number_match:
            diagnostic = body_text[:900].replace("\\n", " ")
            delta_summary = gam_delta_summary(detail_html)
            field_summary = {key: (len(value) if key in {"__VIEWSTATE", "__VIEWSTATEGENERATOR", "__EVENTVALIDATION"} else value[:100]) for key, value in fields.items()}
            raise RuntimeError("GAM tender number missing from detail; target=" + card["target"] + "; argument=" + card["argument"] + "; title=" + card["title"][:100] + "; response_url=" + detail_url + "; form_fields=" + json.dumps(field_summary, ensure_ascii=False)[:1200] + "; delta_summary=" + json.dumps(delta_summary, ensure_ascii=False)[:1800] + "; detail_text=" + diagnostic)
        number = number_match.group(1)
        if number != card["number"]:
            raise RuntimeError("GAM detail number mismatch: requested " + card["number"] + " but received " + number)
        number_pos = body_text.rfind(number)
        if number_pos < 0:
            raise RuntimeError("GAM tender number missing from detail text for " + number)
        detail_text = body_text[number_pos:number_pos + 3000]
        deadline_match = re.search(
            r"آخر موعد لإيداع العروض\s*[:：]?\s*(\d{1,2}/\d{1,2}/\d{4})(?:\s*الساعة\s*(\d{1,2}:\d{2}:\d{2}))?",
            detail_text,
        )
        if not deadline_match:
            raise RuntimeError("GAM submission deadline missing for " + number)
        try:
            closing = datetime.datetime.strptime(deadline_match.group(1), "%d/%m/%Y").date()
        except ValueError:
            raise RuntimeError("GAM invalid submission deadline for " + number)
        if closing < today:
            continue
        title = card["title"]
        if not title or len(title) < 5 or title == "التفاصيل...":
            raise RuntimeError("GAM tender row title missing for " + number)
        key = "GAM-" + number.replace("/", "-")
        deadline_time = deadline_match.group(2)
        deadline_note = ("آخر موعد لإيداع العروض الساعة " + deadline_time +
                         " ظهراً بتوقيت عمّان.") if deadline_time else (
                         "تاريخ آخر موعد لإيداع العروض مثبت، لكن وقت الإيداع غير ظاهر في صفحة المصدر.")
        # The tender-specific detail text includes the document-sale deadline.
        purchase_match = re.search(
            r"آخر موعد لبيع النسخ\s*[:：]?\s*(\d{1,2}/\d{1,2}/\d{4})",
            detail_text,
        )
        if not purchase_match:
            raise RuntimeError("GAM document-sale deadline missing for " + number)
        try:
            purchase_date = datetime.datetime.strptime(purchase_match.group(1), "%d/%m/%Y").date()
        except ValueError:
            raise RuntimeError("GAM invalid document-sale deadline for " + number)
        if purchase_date > closing:
            raise RuntimeError("GAM document-sale deadline follows submission deadline for " + number)
        record = {
            "id": key, "s": "gam", "c": "الأردن",
            "k": gam_sector(title), "t": title[:220], "a": "",
            "b": "أمانة عمّان الكبرى", "p": "", "e": closing.isoformat(),
            "u": "https://www.gamtenders.gov.jo/adlocaltenders.aspx",
            "n": number, "q": purchase_date.isoformat(),
            "z": deadline_note + " تاريخ النشر غير ظاهر في صفحة المصدر." + ((" آخر موعد لشراء الوثائق كان " + purchase_date.strftime("%d/%m/%Y") + " وقد انقضى؛ تحقق من أمانة عمّان من إمكانية المشاركة أو وجود تمديد.") if purchase_date < today else ""),
        }
        if deadline_time:
            record["ct"] = deadline_time[:5]  # Exact Amman-local submission cutoff (HH:MM).
        if key in output and output[key] != record:
            raise RuntimeError("Conflicting GAM tender " + number)
        output[key] = record
    if not output:
        raise RuntimeError("GAM returned no current local tenders with verified submission deadlines")
    return list(output.values())



def prefer_official_nepco_records(items):
    """Keep NEPCO's official notice when a secondary JONEPS index has the same ref."""
    official_refs = {
        str(item.get("j")).strip()
        for item in items
        if item.get("s") == "nepco" and item.get("j")
    }

    def indexed_reference(item):
        for value in (item.get("n"), item.get("id")):
            match = re.search(r"(?<!\d)(20\d{8})(?!\d)", str(value or ""))
            if match:
                return match.group(1)
        return ""

    return [
        item for item in items
        if not (
            item.get("s") == "joneps-index"
            and indexed_reference(item) in official_refs
        )
    ]

def main():
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes")
    try:
        old = json.load(open("data.json"))["items"]
    except Exception:
        old = []
    items, status = [], {"at": now}
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    from zoneinfo import ZoneInfo
    amman_now = now_utc.astimezone(ZoneInfo("Asia/Amman"))
    managed = {"ted", "wb", "bh", "ae", "adgpg", "joneps-index", "aseza-index", "aseza", "nepco", "apc", "gam", "jopetrol", "jpmc", "ywc", "dewa", "esupply", "digitaldubai", "ajman", "sharjah"}
    for source, fetch in (("ted", ted), ("wb", worldbank), ("bh", bahrain), ("ae", uae), ("dewa", dewa), ("esupply", esupply), ("digitaldubai", digital_dubai), ("adgpg", adgpg), ("ajman", ajman), ("sharjah", sharjah), ("joneps-index", joneps_index), ("aseza-index", aseza_index), ("nepco", nepco), ("apc", arab_potash), ("gam", greater_ammam), ("jopetrol", jopetrol), ("jpmc", jordan_phosphate)):
        source_started = time.monotonic()
        print(f"[source] START {source}", flush=True)
        try:
            got = fetch()
            status[source] = len(got)
            if source == "ae":
                status["ae-coverage"] = "complete: all public DPP pages enumerated; undated and expired records excluded"
            print(f"[source] DONE {source}: {len(got)} records in {time.monotonic() - source_started:.1f}s", flush=True)
        except Exception as e:
            detail = e.read().decode(errors="replace")[:500] if isinstance(e, urllib.error.HTTPError) else ""
            status[source] = f"{e} {detail}"
            print(f"[source] ERROR {source}: {e} after {time.monotonic() - source_started:.1f}s", flush=True)
            if source == "aseza-index":
                status["aseza-index-error"] = str(e)[:500]
            # Never publish a partial UAE snapshot when an official source that
            # was previously integrated becomes unavailable or its parser breaks.
            # A source outage is not evidence that its current tenders have closed.
            if source == "ae":
                # A failed official fetch must never be mistaken for a complete snapshot.
                status["ae-coverage"] = "incomplete: official DPP pagination or validation failed; federal records withheld"
            elif source in {"dewa", "esupply", "adgpg", "ajman", "sharjah"}:
                raise RuntimeError(
                    "Refusing to publish partial tender data: critical UAE source "
                    + source + " failed: " + str(e)[:700]
                ) from e
            got = fallback_source_items(source, old, amman_now=amman_now, now_utc=now_utc)
        items += got

    joneps_numbers = {str(x.get("n")).split("-")[0] for x in items if x.get("s") == "joneps-index" and x.get("n")}
    aseza_numbers = {str(x.get("n")) for x in items if x.get("s") == "aseza-index" and x.get("n")}
    status["aseza-index"] = sum(1 for x in items if x.get("s") == "aseza-index")
    # Capture every current NEPCO identity before removing notices already
    # represented by JONEPS, so curated snapshots are replaced as well.
    nepco_all_ids = {x.get("id") for x in items if x.get("s") == "nepco"}
    nepco_all_numbers = {x.get("n") for x in items if x.get("s") == "nepco" and x.get("n")}
    # NEPCO's own listing and detail page are authoritative for NEPCO notices.
    # When the same reference also appears in the unverified JONEPS secondary
    # index, keep the official NEPCO record and drop only that secondary copy.
    items = prefer_official_nepco_records(items)
    status["nepco"] = sum(1 for x in items if x.get("s") == "nepco")
    apc_ids = {x.get("id") for x in items if x.get("s") == "apc"}
    apc_numbers = {str(x.get("n", "")).replace("IFB ", "") for x in items if x.get("s") == "apc"}
    nepco_ids = nepco_all_ids
    nepco_numbers = nepco_all_numbers
    jopetrol_ids = {x.get("id") for x in items if x.get("s") == "jopetrol"}
    jopetrol_numbers = {x.get("n") for x in items if x.get("s") == "jopetrol" and x.get("n")}
    jpmc_ids = {x.get("id") for x in items if x.get("s") == "jpmc"}
    jpmc_numbers = {x.get("n") for x in items if x.get("s") == "jpmc" and x.get("n")}

    # Load the maintained Jordan source pack independently of generated data.json.
    # Verified GAM international notices are kept here when their closing date is
    # published in the invitation but not exposed in the local-card postback feed.
    try:
        curated_jordan = json.load(open("jordan-data.json", encoding="utf-8")).get("items", [])
    except FileNotFoundError:
        curated_jordan = []
    if not isinstance(curated_jordan, list):
        raise RuntimeError("jordan-data.json must contain an items list")
    # Replace manually maintained JONEPS snapshots with the automatically refreshed
    # index records when the same tender reference is available.
    curated_jordan = [x for x in curated_jordan
                      if tender_is_current(x, amman_now=amman_now, now_utc=now_utc)
                      and not (x.get("s") == "jo" and str(x.get("n", "")).split("-")[0] in joneps_numbers)
                      and not (x.get("s") == "nepco" and (x.get("id") in nepco_ids or x.get("n") in nepco_numbers))
                      and not (x.get("s") == "apc" and (x.get("id") in apc_ids or str(x.get("n", "")).replace("IFB ", "") in apc_numbers))
                      and not (x.get("s") == "aseza" and str(x.get("n", "")) in aseza_numbers)
                      and not (x.get("s") == "jopetrol" and (x.get("id") in jopetrol_ids or x.get("n") in jopetrol_numbers))
                      and not (x.get("s") == "jpmc" and (x.get("id") in jpmc_ids or x.get("n") in jpmc_numbers))]
    status["jordan_curated"] = len(curated_jordan)
    curated_ids = {x.get("id") for x in curated_jordan}
    items += curated_jordan

    # Preserve other manually sourced records only when the maintained Jordan
    # pack does not already contain the same ID. This prevents stale copies
    # from conflicting with the curated record when an automatic source fails.
    preserved = [
        x for x in old
        if x.get("s", "ted") not in managed
        and x.get("id") not in curated_ids
        and not (x.get("s") == "jo" and str(x.get("n", "")).split("-")[0] in joneps_numbers)
        and tender_is_current(x, amman_now=amman_now, now_utc=now_utc)
    ]
    items += preserved

    # Apply the same fail-closed expiry policy to fresh records from every source.
    items = [x for x in items if tender_is_current(x, amman_now=amman_now, now_utc=now_utc)]

    # Collapse exact repeated records, but stop rather than silently choose
    # between two records that reuse an ID with conflicting details.
    unique = {}
    for item in items:
        key = item.get("id")
        if not key:
            raise RuntimeError("Tender record missing ID; refusing to publish feed")
        if key in unique:
            if unique[key] != item:
                raise RuntimeError("Conflicting duplicate tender ID: " + str(key))
            continue
        unique[key] = item
    items = list(unique.values())

    # Final fail-closed expiry gate covers every source and every fallback path.
    # Date-only deadlines remain visible until the end of their stated date;
    # missing/invalid deadlines and passed verified cutoffs are never published.
    expiry_counts = {}
    current_items = []
    for item in items:
        reason = tender_expiry_reason(item, amman_now=amman_now, now_utc=now_utc)
        if reason:
            expiry_counts[reason] = expiry_counts.get(reason, 0) + 1
        else:
            current_items.append(item)
    items = current_items
    # Stop the update if Dubai public portals expose the same exact buyer/title/deadline.
    # Do not silently discard either official record when identity is ambiguous.
    assert_no_dubai_duplicate_tenders(items)
    for reason, count in sorted(expiry_counts.items()):
        status["filtered_" + reason] = count
    # Status counts describe what is actually published, not raw cards scraped
    # from a source (which may include closed or undated notices).
    for source in ("ted", "wb", "bh", "ae", "adgpg", "joneps-index", "aseza-index",
                   "nepco", "apc", "jopetrol", "jpmc", "dewa", "esupply", "digitaldubai", "ajman", "sharjah"):
        if isinstance(status.get(source), int):
            if source == "ted":
                status[source] = sum(1 for x in items if x.get("s", "ted") == "ted")
            else:
                status[source] = sum(1 for x in items if x.get("s") == source)
    if isinstance(status.get("gam"), int):
        status["gam"] = sum(
            1 for x in items
            if x.get("s") == "gam"
            and str(x.get("u", "")).rstrip("/").endswith("adlocaltenders.aspx")
        )
    status["jordan_curated"] = sum(1 for x in items if x.get("id") in curated_ids)
    status["published_active_total"] = len(items)

    items.sort(key=lambda x: x.get("p", ""), reverse=True)
    # Always replace the feed, including with an empty list, so an all-expired old file cannot survive.
    json.dump({"updated": now, "items": items}, open("data.json", "w"), ensure_ascii=False, separators=(",", ":"))
    json.dump(status, open("status.json", "w"), ensure_ascii=False)

if __name__ == "__main__":
    main()
