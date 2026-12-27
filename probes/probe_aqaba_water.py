# Included in Jordan source-coverage acceptance checks.
#!/usr/bin/env python3
"""Read-only audit of Aqaba Water's official tender posts and linked notices."""
from html.parser import HTMLParser
from urllib.request import Request, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar
from urllib.parse import urljoin, unquote, urlsplit, urlunsplit, quote
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json, re, shutil, html, subprocess, tempfile, os, time, hashlib

URL = "https://aw.jo/العطاءات/"
CATEGORY_URL = "https://aw.jo/category/العطاءات/"
# Audit both the dedicated tenders page and the official paginated WordPress category.

DIGIT_TRANSLATION = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
OPENER = build_opener(HTTPCookieProcessor(CookieJar()))

def normalize_digits(value):
    return value.translate(DIGIT_TRANSLATION)

def validate_date_candidates(values):
    valid, invalid = [], []
    months = {"يناير": 1, "فبراير": 2, "مارس": 3, "أبريل": 4, "ابريل": 4,
              "مايو": 5, "يونيو": 6, "يوليو": 7, "أغسطس": 8, "اغسطس": 8,
              "سبتمبر": 9, "أكتوبر": 10, "اكتوبر": 10, "نوفمبر": 11, "ديسمبر": 12}
    for value in values:
        candidate = normalize_digits(value.strip())
        parsed = None
        for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y/%m/%d", "%Y-%m-%d"):
            try:
                parsed = datetime.strptime(candidate, fmt).date()
                break
            except ValueError:
                continue
        if parsed is None:
            month_match = re.fullmatch(r"(\d{1,2})\s+(يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر)\s*[،,]?\s*(\d{4})", candidate)
            if month_match:
                try:
                    parsed = datetime(int(month_match.group(3)), months[month_match.group(2)], int(month_match.group(1))).date()
                except ValueError:
                    parsed = None
        if parsed is None or not 2025 <= parsed.year <= 2028:
            invalid.append(value)
        else:
            valid.append(parsed.isoformat())
    return sorted(set(valid)), sorted(set(invalid))

class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text, self.links = [], []
        self.anchor, self.title, self.in_title = None, "", False
        self.heading, self.last_heading, self.in_heading = "", "", False
        self.ignored = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"):
            self.ignored = True
        if tag == "title":
            self.in_title = True
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.heading = ""
            self.in_heading = True
        if tag == "a":
            self.anchor = {"href": a.get("href", ""), "text": "", "title": a.get("title", "")}
    def handle_data(self, data):
        if self.ignored:
            return
        v = " ".join(data.split())
        if not v:
            return
        self.text.append(v)
        if self.in_title:
            self.title = (self.title + " " + v).strip()
        if self.in_heading:
            self.heading = (self.heading + " " + v).strip()
        if self.anchor is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + v).strip()
    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.ignored = False
        if tag == "title":
            self.in_title = False
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            if self.heading:
                self.last_heading = self.heading
            self.heading = ""
            self.in_heading = False
        if tag == "a" and self.anchor is not None:
            if self.anchor["href"]:
                self.links.append(self.anchor)
            self.anchor = None

def get(url, timeout=8):
    # urllib requires non-ASCII URL path characters to be percent-encoded.
    parts = urlsplit(url)
    safe_url = urlunsplit((parts.scheme, parts.netloc, quote(parts.path, safe="/%:@"), parts.query, parts.fragment))
    req = Request(safe_url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/pdf,*/*",
        "Accept-Language": "ar,en-US;q=0.8,en;q=0.7",
        "Referer": "https://aw.jo/",
    })
    with OPENER.open(req, timeout=timeout) as response:
        raw = response.read(15_000_000)
        return response.geturl(), response.status, response.headers.get("Content-Type", ""), raw


# Manual visual review of official Aqaba Water PDFs downloaded on 2026-12-27.
# A deadline is accepted only when the downloaded PDF's SHA-256 matches the
# reviewed original. If the authority replaces a file, this entry is ignored
# and the normal text/OCR pipeline must verify the new bytes independently.
MANUALLY_REVIEWED_PDF_DEADLINES = {
    "https://aw.jo/wp-content/uploads/2026/09/اعلان-المناقصة.pdf": {
        "sha256": "c85966addfff5bc58a78b2f8ecb30976ebb8c0f1c79bab3dde84402eee7c4511",
        "deadline": "2026-10-06", "tender_number": "114/م/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/11/اعلان-العطاء-13.pdf": {
        "sha256": "457c1417907e94540ae2388b8b6ebe17149b7ad72fe7fa4669762cb0e6affe9f",
        "deadline": "2026-11-17", "tender_number": "27/ع/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/10/اعلان-العطاء-7.pdf": {
        "sha256": "afcbca4a072e5da66660925b09596ac8145d158c31b5e1c0e35794534e8d95a8",
        "deadline": "2026-10-27", "tender_number": "62/ع/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/09/الاعلان.pdf": {
        "sha256": "1b930b6967441cbe417d9ced5a480dff4bdb273711d6b299b2e9329ee3a530c2",
        "deadline": "2026-10-20", "tender_number": "59/ع/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/09/مياه-العقبة-عطاء-50-ع-2026-10-3.pdf": {
        "sha256": "333c6e9858e7d6f84bf31f27f58c289f490f19362588608b1c769b65925cd49c",
        "deadline": "2026-10-11", "tender_number": "50/ع/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/09/اعلان-العطاء-2.pdf": {
        "sha256": "9d6a14f225f9c7ba01c7d4fe78bdbe1897d8d4d38a9bfd13b53a77239ebbe44d",
        "deadline": "2026-10-07", "tender_number": "54/4/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/07/اعلان-المشروع-للمرة-2.pdf": {
        "sha256": "5e32c174fc19c672167674bbeca2c9c8e59fd5e33701dbf00439be4207765965",
        "deadline": "2026-07-12", "tender_number": "2026/8/م",
    },
    "https://aw.jo/wp-content/uploads/2026/10/اعلان-العطاء-11.pdf": {
        "sha256": "a03993c323ef751c8e0af9f9e4a39e6c832f1c5bf215b4cec318a3096fd1252f",
        "deadline": "2026-11-16", "tender_number": "64/ع/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/10/اعلان-العطاء-6.pdf": {
        "sha256": "e98b95d7689fbb506e3c11e156c6155a1f967fac746b56651cab223ea9669172",
        "deadline": "2026-10-27", "tender_number": "60/ع/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/09/مياه-العقبة-عطاء-53-ع-2026-10-3.pdf": {
        "sha256": "e9784ec6b4168b26258c6aea5d9af8291d606dc167e0631203e0c8086bbf5c47",
        "deadline": "2026-10-11", "tender_number": "53/ع/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/09/اعلان-المناقصة-1.pdf": {
        "sha256": "f66831d46c6437a6b623f4393682213cd6a74eb078561e1e01061bea9495847d",
        "deadline": "2026-10-13", "tender_number": "114/م/2026 (extension)",
    },
    "https://aw.jo/wp-content/uploads/2026/10/اعلان-العطاء-8.pdf": {
        "sha256": "77671cecd26aa78adf5b24924f553af969dbcc23445beff2a73b2b890ecd005f",
        "deadline": "2026-11-16", "tender_number": "63/ع/2026",
    },
    "https://aw.jo/wp-content/uploads/2026/10/اعلان-العطاء-9.pdf": {
        "sha256": "7d5bd98a8aee6dd0aa84ac3c16e35f41afc310458e9e0f0b0dc4ff13848a0dd7",
        "deadline": "2026-11-09", "tender_number": "2026/4/64",
    },
    "https://aw.jo/wp-content/uploads/2026/10/اعلان-العطاء-12.pdf": {
        "sha256": "0b8078d3a3d4d6668ab540e7bee97668c281cdb8202cbdc64b58e87546706444",
        "deadline": "2026-11-18", "tender_number": "72/ع/2026",
    },
}


def inspect_pdf(url):
    # Aqaba Water's official announcement pages may expose attachment buttons
    # through Gmail's private attachment viewer rather than a public PDF URL.
    # Do not waste retries or mistake the HTML viewer for a tender document.
    attachment_host = (urlsplit(url).hostname or "").lower()
    if attachment_host == "mail.google.com":
        return {
            "url": url,
            "status": "external_mail_attachment_not_publicly_fetchable",
            "host": attachment_host,
            "note": "Official announcement links to a Gmail attachment viewer; no public PDF bytes were obtained, so its deadline remains unverified."
        }
    try:
        last_error = None
        for attempt in range(2):
            try:
                final, status, ctype, raw = get(url, timeout=20)
                last_error = None
                break
            except Exception as exc:
                last_error = exc
                if attempt == 0:
                    time.sleep(2)
        if last_error:
            raise last_error
        if b"%PDF" not in raw[:1024]:
            return {"url": url, "status": "blocked_or_not_pdf", "http_status": status, "content_type": ctype}
        pdf_sha256 = hashlib.sha256(raw).hexdigest()
        reviewed = MANUALLY_REVIEWED_PDF_DEADLINES.get(url)
        manual_deadline = (
            reviewed.get("deadline")
            if reviewed and reviewed.get("sha256") == pdf_sha256
            else None
        )
        manual_tender_number = reviewed.get("tender_number") if manual_deadline else None
        # Optional audit artifact: retain only publicly downloadable 2026 official
        # Aqaba Water PDFs so visually ambiguous OCR can be checked against the
        # original document without publishing or altering tender records.
        if os.getenv("TENDERHUB_SAVE_AQABA_PDFS") == "1" and "/2026/" in url:
            os.makedirs("aqaba-documents", exist_ok=True)
            digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]
            with open(os.path.join("aqaba-documents", digest + ".pdf"), "wb") as handle:
                handle.write(raw)
            with open(os.path.join("aqaba-documents", digest + ".url.txt"), "w", encoding="utf-8") as handle:
                handle.write(url)
        body = ""
        extraction_method = ""
        ocr_errors = []
        if shutil.which("pdftotext"):
            try:
                proc = subprocess.run(["pdftotext", "-layout", "-", "-"], input=raw, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=12, check=False)
            except subprocess.TimeoutExpired:
                ocr_errors.append("pdftotext_timeout")
                proc = None
            if proc is not None and proc.returncode == 0:
                body = normalize_digits(proc.stdout.decode("utf-8", "replace"))
                # Preserve readable embedded PDF text even when it contains no deadline.
                # Deadline semantics are checked later; lack of a deadline is not an OCR failure.
                if len(body.strip()) >= 80:
                    extraction_method = "pdftotext"
        # pdftotext can return many characters while silently losing Arabic glyphs and dates.
        # OCR the first two pages whenever embedded text lacks both a date and submission wording.
        date_signal = re.compile(
            r"\d{1,2}[/-]\d{1,2}[/-]20\d{2}|20\d{2}[/-]\d{1,2}[/-]\d{1,2}|"
            r"\d{1,2}\s+(?:يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر)\s*[،,]?\s*20\d{2}"
        )
        submission_signal = re.compile(
            r"آخر موعد|أخر موعد|اخر موعد|موعد.{0,60}(?:الإيداع|الايداع|إيداع|ايداع|إليداع|اليـداع|تقديم|تسليم)|"
            r"(?:الإيداع|الايداع|إيداع|ايداع|إليداع|اليـداع|تقديم|تسليم)\s+العروض|submission deadline|closing",
            re.I,
        )
        if (not date_signal.search(body) or not submission_signal.search(body)) and shutil.which("pdftoppm") and shutil.which("tesseract"):
            with tempfile.TemporaryDirectory() as tmp:
                pdf_path = os.path.join(tmp, "notice.pdf")
                with open(pdf_path, "wb") as handle:
                    handle.write(raw)
                try:
                    render = subprocess.run(["pdftoppm", "-f", "1", "-l", "2", "-r", "110", "-png", pdf_path, os.path.join(tmp, "page")],
                                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15, check=False)
                except subprocess.TimeoutExpired:
                    ocr_errors.append("pdftoppm_timeout")
                    render = None
                if render is not None and render.returncode == 0:
                    pages = sorted(os.path.join(tmp, name) for name in os.listdir(tmp) if name.endswith(".png"))
                    chunks = []
                    for page in pages:
                        try:
                            ocr = subprocess.run(["tesseract", page, "stdout", "-l", "ara+eng", "--psm", "6"],
                                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                                 timeout=60, check=False,
                                                 env={**os.environ, "OMP_THREAD_LIMIT": "1"})
                        except subprocess.TimeoutExpired:
                            ocr_errors.append("tesseract_timeout:" + os.path.basename(page))
                            continue
                        if ocr.returncode == 0:
                            chunks.append(ocr.stdout.decode("utf-8", "replace"))
                    ocr_body = normalize_digits("\n".join(chunks))
                    if ocr_body.strip():
                        # Merge both channels: pdftotext may recover the date while
                        # OCR recovers the Arabic deadline wording, or vice versa.
                        body = (body + "\n" + ocr_body).strip()
                        extraction_method = (
                            "pdftotext+tesseract_ara_eng"
                            if extraction_method == "pdftotext" else "tesseract_ara_eng"
                        )
        # Alternate OCR pass for Arabic PDFs whose first-pass OCR produced
        # implausible years (for example 2051) or no readable date at all.
        # Re-render at higher resolution and use two page-segmentation modes;
        # never repair a date by guessing from the tender's publication date.
        date_candidate_pattern = re.compile(
            r"\d{1,2}[/-]\d{1,2}[/-]20\d{2}|20\d{2}[/-]\d{1,2}[/-]\d{1,2}|"
            r"\d{1,2}\s+(?:يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر)\s*[،,]?\s*20\d{2}"
        )
        first_pass_candidates = date_candidate_pattern.findall(body)
        _, first_pass_invalid = validate_date_candidates(first_pass_candidates)
        if (not date_signal.search(body) or first_pass_invalid) and shutil.which("pdftoppm") and shutil.which("tesseract"):
            with tempfile.TemporaryDirectory() as tmp:
                pdf_path = os.path.join(tmp, "notice-highres.pdf")
                with open(pdf_path, "wb") as handle:
                    handle.write(raw)
                try:
                    render = subprocess.run(
                        ["pdftoppm", "-f", "1", "-l", "3", "-r", "300", "-png", pdf_path, os.path.join(tmp, "highres")],
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=35, check=False
                    )
                except subprocess.TimeoutExpired:
                    ocr_errors.append("pdftoppm_highres_timeout")
                    render = None
                if render is not None and render.returncode == 0:
                    advanced_chunks = []
                    pages = sorted(os.path.join(tmp, name) for name in os.listdir(tmp) if name.endswith(".png"))
                    for page in pages:
                        for psm in ("4", "6", "11"):
                            try:
                                ocr = subprocess.run(
                                    ["tesseract", page, "stdout", "-l", "ara+eng", "--oem", "1", "--psm", psm,
                                     "-c", "preserve_interword_spaces=1"],
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=75, check=False,
                                    env={**os.environ, "OMP_THREAD_LIMIT": "1"}
                                )
                            except subprocess.TimeoutExpired:
                                ocr_errors.append("tesseract_highres_timeout:" + os.path.basename(page) + ":psm" + psm)
                                continue
                            if ocr.returncode == 0:
                                advanced_chunks.append(ocr.stdout.decode("utf-8", "replace"))
                    advanced_body = normalize_digits("\\n".join(advanced_chunks))
                    if advanced_body.strip():
                        body = (body + "\\n" + advanced_body).strip()
                        extraction_method += "+highres_ocr"
        if not extraction_method:
            return {"url": url, "status": "pdf_downloaded_text_unavailable", "bytes": len(raw),
                    "ocr_errors": ocr_errors,
                    "note": "PDF downloaded but neither readable embedded text nor OCR output was available."}
        body = normalize_digits(body)
        words = re.compile(
            r"آخر موعد|أخر موعد|اخر موعد|موعد.{0,50}(?:الإيداع|الايداع|إيداع|ايداع|تقديم|تسليم)|"
            r"(?:الإيداع|الايداع|إيداع|ايداع|تقديم|تسليم)\s+العروض|deadline|closing|تمديد",
            re.I,
        )
        snippets = [body[max(0,m.start()-180):m.start()+520] for m in list(words.finditer(body))[:12]]
        if not snippets:
            date_pattern = re.compile(r"\d{1,2}[/-]\d{1,2}[/-]20\d{2}|20\d{2}[/-]\d{1,2}[/-]\d{1,2}")
            snippets = [body[max(0,m.start()-140):m.start()+220] for m in list(date_pattern.finditer(body))[:12]]
        date_candidates = sorted(set(re.findall(r"\d{1,2}[/-]\d{1,2}[/-]20\d{2}|20\d{2}[/-]\d{1,2}[/-]\d{1,2}|\d{1,2}\s+(?:يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر)\s*[،,]?\s*20\d{2}", body, re.I)))
        dates, invalid_dates = validate_date_candidates(date_candidates)
        return {"url": url, "status": "extracted", "extraction_method": extraction_method,
                "bytes": len(raw), "sha256": pdf_sha256, "text_chars": len(body), "ocr_errors": ocr_errors, "dates_found": dates,
                "date_candidates": date_candidates, "invalid_date_candidates": invalid_dates,
                "manual_review_deadline": manual_deadline,
                "manual_review_tender_number": manual_tender_number,
                "manual_review_method": "visual_review_sha256_match" if manual_deadline else None,
                "deadline_snippets": snippets}
    except Exception as exc:
        return {"url": url, "status": "pdf_error", "error": type(exc).__name__ + ": " + str(exc)[:180]}
def inspect_post(link):
    try:
        if link.get("rest_content") is not None:
            final, status, ctype = link["url"], 200, "application/json; WordPress REST content"
            raw = link["rest_content"].encode("utf-8")
            p = Parser()
            p.feed(link["rest_content"])
        else:
            last_error = None
            for attempt in range(2):
                try:
                    final, status, ctype, raw = get(link["url"])
                    last_error = None
                    break
                except Exception as exc:
                    last_error = exc
                    if attempt == 0:
                        time.sleep(1)
            if last_error:
                raise last_error
            p = Parser()
            p.feed(raw.decode("utf-8", "replace"))
        body = " ".join(p.text)
        normalized_body = body.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789"))
        keywords = re.compile(
            r"آخر موعد|أخر موعد|اخر موعد|موعد.{0,50}(?:الإيداع|الايداع|إيداع|ايداع|تقديم|تسليم)|"
            r"(?:الإيداع|الايداع|إيداع|ايداع|تقديم|تسليم)\s+العروض|تمديد|تاريخ|deadline|closing|بيع العطاء",
            re.I,
        )
        snippets = []
        for m in keywords.finditer(body):
            snippets.append(body[max(0, m.start()-140):m.start()+340])
            if len(snippets) >= 18:
                break
        attachment_label = re.compile(
            r"إعلان العطاء|اعلان العطاء|شروط العطاء|جدول الكميات|المواصفات|الوثائق|المرفقات|"
            r"تنزيل|تحميل|Tender Notice|Tender Addendum|Bill of Quantities|Specifications|Supplier Registration|\bTOR\b|\bDownload\b",
            re.I,
        )
        pdfs, attachment_links = [], []
        for anchor in p.links:
            href = anchor.get("href", "").strip()
            if not href:
                continue
            document_url = urljoin(final, href)
            parts = urlsplit(document_url)
            if parts.scheme != "https" or not parts.netloc:
                continue
            label = anchor.get("text", "") + " " + anchor.get("title", "")
            if ".pdf" in parts.path.lower() and (
                parts.netloc.lower() in {"aw.jo", "www.aw.jo"} or attachment_label.search(label)
            ):
                # Ignore unrelated third-party PDF links injected by site-wide footers.
                pdfs.append(document_url)
                attachment_links.append(document_url)
            elif attachment_label.search(label):
                # Official tender pages may link to files hosted off-domain or
                # through attachment IDs without a .pdf suffix. Follow only
                # HTTPS links explicitly labelled as tender documents; inspect_pdf
                # verifies the actual PDF signature before OCR.
                attachment_links.append(document_url)
        pdfs = list(dict.fromkeys(pdfs))
        attachment_links = list(dict.fromkeys(attachment_links))
        pdf_audit = [inspect_pdf(document_url) for document_url in attachment_links[:12]]
        return {
            "title": p.title.removesuffix(" – Aqaba Water").strip() or link["text"],
            "listing_title": link["text"], "url": link["url"], "final_url": final,
            "http_status": status, "content_type": ctype, "bytes": len(raw),
            "page_title": p.title, "pdf_links": pdfs[:12],
            "attachment_links": attachment_links[:12], "pdf_audit": pdf_audit,
            "deadline_snippets": snippets,
            "dates_found": sorted(set(re.findall(r"\d{1,2}[/-]\d{1,2}[/-]20\d{2}|20\d{2}[/-]\d{1,2}[/-]\d{1,2}", normalized_body))),
            "arabic_date_words": sorted(set(re.findall(r"\d{1,2}\s+(?:يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر)\s*[،,]?\s*20\d{2}", normalized_body))),
        }
    except Exception as exc:
        return {"title": link["text"], "url": link["url"],
                "error": type(exc).__name__ + ": " + str(exc)[:220]}

def submission_deadline_dates(post):
    """Return only calendar dates close to explicit bid-submission wording."""
    # Require wording that explicitly identifies bid submission. Generic
    # "آخر موعد" is unsafe because it also appears beside document-sale dates.
    deadline_terms = re.compile(
        r"(?:آخر|أخر|اخر)\s+موعد\s+ل?\s*(?:إيداع|ايداع|إليداع|اليـداع|تقديم|تسليم)\s+(?:العروض|العطاءات)|"
        r"موعد\s+(?:إيداع|ايداع|إليداع|اليـداع|تقديم|تسليم)\s+(?:العروض|العطاءات)|"
        r"(?:إيداع|ايداع|إليداع|اليـداع|تقديم|تسليم)\s+العروض|"
        r"(?:bid\s+submission|submission\s+deadline|closing\s+date)",
        re.I,
    )
    date_pattern = re.compile(
        r"\d{1,2}[/-]\d{1,2}[/-]20\d{2}|20\d{2}[/-]\d{1,2}[/-]\d{1,2}|"
        r"\d{1,2}\s+(?:يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر)\s*[،,]?\s*20\d{2}",
        re.I,
    )
    found = set()
    snippets = list(post.get("deadline_snippets", []))
    for audit in post.get("pdf_audit", []):
        if audit.get("status") == "extracted":
            snippets.extend(audit.get("deadline_snippets", []))
        if audit.get("manual_review_deadline"):
            valid_dates, _ = validate_date_candidates([audit["manual_review_deadline"]])
            found.update(valid_dates)
    for snippet in snippets:
        normalized = normalize_digits(snippet)
        deadlines = list(deadline_terms.finditer(normalized))
        dates = list(date_pattern.finditer(normalized))
        if not deadlines:
            continue
        for date_match in dates:
            if not any(abs(date_match.start() - term.start()) <= 120 for term in deadlines):
                continue
            valid_dates, _ = validate_date_candidates([date_match.group(0)])
            found.update(valid_dates)
    return sorted(found)


def _deadline_parser_self_test():
    assert len(MANUALLY_REVIEWED_PDF_DEADLINES) == 14, "unexpected Aqaba manual-review manifest size"
    for reviewed_url, reviewed in MANUALLY_REVIEWED_PDF_DEADLINES.items():
        assert re.fullmatch(r"[0-9a-f]{64}", reviewed.get("sha256", "")), "manual PDF review requires a SHA-256 digest"
        valid_dates, invalid_dates = validate_date_candidates([reviewed.get("deadline", "")])
        assert valid_dates and not invalid_dates, "manual PDF review contains an invalid deadline"
    manual_sample = {"deadline_snippets": [], "pdf_audit": [{"manual_review_deadline": "2026-11-17"}]}
    assert submission_deadline_dates(manual_sample) == ["2026-11-17"], "SHA-verified manual PDF deadline was not included"
    gmail_attachment = inspect_pdf("https://mail.google.com/mail/u/0?attid=0.1&disp=inline")
    assert gmail_attachment.get("status") == "external_mail_attachment_not_publicly_fetchable", "Gmail attachment viewer was treated as a public PDF"

    sale_only = {"deadline_snippets": [
        "أخر موعد بيع وثيقة العطاء هو يوم الخميس الموافق 2026/7/9"
    ]}
    submission = {"deadline_snippets": [
        "أخر موعد إليداع العروض الساعة الثانية ظهراً يوم الأحد الموافق 2026/7/12"
    ]}
    assert not submission_deadline_dates(sale_only), "Document-sale deadline was misclassified as bid submission"
    assert submission_deadline_dates(submission) == ["2026-07-12"], "Explicit bid-submission deadline was not detected"


def has_submission_deadline_evidence(post):
    return bool(submission_deadline_dates(post))

def fetch_wordpress_rest_candidates():
    """Cross-check the public official WordPress REST inventory with bounded retries."""
    diagnostics = {"attempted": True, "category_endpoints": [], "post_pages": [],
                   "category_ids": [], "complete_inventory": False}
    category_urls = [
        "https://aw.jo/wp-json/wp/v2/categories?search=%D8%A7%D9%84%D8%B9%D8%B7%D8%A7%D8%A1%D8%A7%D8%AA&per_page=100",
        "https://aw.jo/?rest_route=%2Fwp%2Fv2%2Fcategories&search=%D8%A7%D9%84%D8%B9%D8%B7%D8%A7%D8%A1%D8%A7%D8%AA&per_page=100",
    ]

    def is_challenge(decoded):
        lower = decoded.casefold()
        return any(term in lower for term in (
            "please wait while your request is being verified",
            "checking your browser", "cf-chl-", "cloudflare",
            "لحظة واحدة من فضلك", "window.location.reload"
        ))

    category_ids = []
    for endpoint in category_urls:
        for attempt in range(1, 4):
            try:
                final, status, ctype, raw = get(endpoint)
                decoded = raw.decode("utf-8", "replace")
                challenge = is_challenge(decoded)
                diagnostics["category_endpoints"].append({
                    "url": endpoint, "attempt": attempt, "final_url": final,
                    "http_status": status, "content_type": ctype,
                    "bytes": len(raw), "challenge_detected": challenge
                })
                if challenge:
                    if attempt < 3:
                        time.sleep(6)
                        continue
                    break
                payload = json.loads(decoded)
                if isinstance(payload, list):
                    category_ids = [str(item.get("id")) for item in payload
                                    if "العطاءات" in html.unescape(str(item.get("name", "")))
                                    or "tender" in str(item.get("slug", "")).casefold()]
                    if category_ids:
                        break
            except Exception as exc:
                diagnostics["category_endpoints"].append({
                    "url": endpoint, "attempt": attempt,
                    "error": type(exc).__name__ + ": " + str(exc)[:180]
                })
                if attempt < 3:
                    time.sleep(3)
        if category_ids:
            break

    diagnostics["category_ids"] = category_ids
    candidates, seen_urls = [], set()
    query_base = ("categories=" + ",".join(category_ids)
                  if category_ids else "search=%D8%B9%D8%B7%D8%A7%D8%A1")
    exhausted = False
    for page_no in range(1, 6):
        endpoint = ("https://aw.jo/wp-json/wp/v2/posts?" + query_base
                    + "&per_page=100&page=" + str(page_no))
        payload = None
        for attempt in range(1, 4):
            try:
                final, status, ctype, raw = get(endpoint)
                decoded = raw.decode("utf-8", "replace")
                challenge = is_challenge(decoded)
                if challenge:
                    diagnostics["post_pages"].append({
                        "page": page_no, "attempt": attempt, "url": endpoint,
                        "http_status": status, "challenge_detected": True
                    })
                    if attempt < 3:
                        time.sleep(6)
                        continue
                    break
                parsed = json.loads(decoded)
                if not isinstance(parsed, list):
                    diagnostics["post_pages"].append({
                        "page": page_no, "attempt": attempt, "url": endpoint,
                        "http_status": status, "error": "REST response was not a JSON list"
                    })
                    break
                payload = parsed
                diagnostics["post_pages"].append({
                    "page": page_no, "attempt": attempt, "url": endpoint,
                    "http_status": status, "post_count": len(payload)
                })
                break
            except Exception as exc:
                diagnostics["post_pages"].append({
                    "page": page_no, "attempt": attempt, "url": endpoint,
                    "error": type(exc).__name__ + ": " + str(exc)[:180]
                })
                if attempt < 3:
                    time.sleep(3)
        if payload is None:
            break
        if not payload:
            exhausted = True
            break
        for post in payload:
            title_html = str((post.get("title") or {}).get("rendered", ""))
            title_parser = Parser()
            title_parser.feed(title_html)
            title = html.unescape(" ".join(title_parser.text)).strip()
            if not re.search(r"عطاء|مناقصة|طرح|إعلان|اعلان|tender", title, re.I):
                continue
            post_url = str(post.get("link", ""))
            if urlsplit(post_url).netloc.lower() not in {"aw.jo", "www.aw.jo"}:
                continue
            if post_url in seen_urls:
                continue
            seen_urls.add(post_url)
            content = str((post.get("content") or {}).get("rendered", ""))
            candidates.append({"text": title, "url": post_url, "rest_content": content})
        if len(payload) < 100:
            exhausted = True
            break
    diagnostics["complete_inventory"] = bool(category_ids and exhausted)
    diagnostics["pagination_exhausted"] = exhausted
    diagnostics["candidate_count"] = len(candidates)
    return candidates, diagnostics

def canonical_listing_key(url):
    parts = urlsplit(url)
    path = unquote(parts.path).rstrip("/")
    path = re.sub(r"/page/1$", "", path, flags=re.I)
    return parts.netloc.lower(), path.casefold()

def main():
    _deadline_parser_self_test()
    # Start from the canonical paginated category; avoid counting the dedicated page and /page/1/ twice.
    max_listing_pages = 12
    listing_pages = [CATEGORY_URL]
    scheduled_listing_keys = {canonical_listing_key(CATEGORY_URL)}
    listing_results = []
    listing_fetch_errors = []
    candidates, seen = [], set()
    page_index = 0
    pagination_truncated = False
    while page_index < len(listing_pages) and page_index < max_listing_pages:
        listing_url = listing_pages[page_index]
        p = Parser()
        final, status, ctype, raw = "", 0, "", b""
        decoded = ""
        fetch_error = ""
        for attempt in range(2):
            try:
                final, status, ctype, raw = get(listing_url)
                fetch_error = ""
                p = Parser()
                decoded = raw.decode("utf-8", "replace")
                p.feed(decoded)
                if p.links:
                    break
                lower_response = decoded.casefold()
                is_js_reload_challenge = (
                    "لحظة واحدة من فضلك" in decoded
                    and "window.location.reload" in lower_response
                )
                if is_js_reload_challenge and attempt == 0:
                    # Mirror the official page's own five-second browser reload.
                    # Keep cookies from the first response; do not solve or bypass
                    # any CAPTCHA/anti-bot challenge.
                    time.sleep(6)
                    continue
                fetch_error = (
                    "official site returned its JavaScript reload challenge"
                    if is_js_reload_challenge else
                    "HTTP response contained no parseable links"
                )
            except Exception as exc:
                fetch_error = type(exc).__name__ + ": " + str(exc)[:180]
            if attempt == 0:
                time.sleep(2)
        if fetch_error and not raw:
            listing_fetch_errors.append({"url": listing_url, "error": fetch_error})
            listing_results.append({"url": listing_url, "final_url": final, "http_status": status,
                                    "content_type": ctype, "bytes": 0, "link_count": 0,
                                    "page_title": "", "fetch_error": fetch_error})
            break
        lower_body = decoded.casefold()
        challenge = any(term in lower_body for term in (
            "please wait while your request is being verified",
            "checking your browser", "cf-chl-", "cloudflare",
            "لحظة واحدة من فضلك", "window.location.reload"
        ))
        listing_results.append({"url": listing_url, "final_url": final, "http_status": status,
                                "content_type": ctype, "bytes": len(raw), "link_count": len(p.links),
                                "page_title": p.title, "challenge_detected": challenge,
                                "body_preview": " ".join(decoded.split())[:350]})
        for a in p.links:
            href = urljoin(final, a["href"])
            path = unquote(urlsplit(href).path).lower()
            label = (a.get("title", "") + " " + a["text"]).strip()
            if (urlsplit(href).netloc.lower() in {"aw.jo", "www.aw.jo"}
                    and re.search(r"/page/\d+/?$", path)):
                page_key = canonical_listing_key(href)
                if page_key not in scheduled_listing_keys:
                    if len(scheduled_listing_keys) < max_listing_pages:
                        scheduled_listing_keys.add(page_key)
                        listing_pages.append(href)
                    else:
                        pagination_truncated = True
            # Accept only WordPress announcement slugs, never navigation, category,
            # homepage, or informational pages that inherit a stale heading label.
            # WordPress may expose Arabic post slugs as percent-encoded paths,
            # so classify by the decoded slug and by the visible card label.
            decoded_path = unquote(urlsplit(href).path).casefold()
            is_announcement = (
                "/category/" not in decoded_path
                and "/tag/" not in decoded_path
                and "/wp-" not in decoded_path
                and "/wp-content/" not in decoded_path
                and not decoded_path.lower().endswith((".pdf", ".jpg", ".png", ".webp"))
                and len(decoded_path.strip("/")) > 18
                and re.search(r"(تعلن|عطاء|مناقصة|طرح|إعلان|اعلان)", decoded_path + " " + label) is not None
            )
            if (urlsplit(href).netloc.lower() in {"aw.jo", "www.aw.jo"}
                    and is_announcement and href.rstrip("/") != "https://aw.jo"
                    and href not in seen):
                seen.add(href)
                candidates.append({"text": label, "url": href})
        page_index += 1
    # Always cross-check the public official WordPress REST API, even when
    # HTML pagination returned posts. The HTML listing can be stale or incomplete
    # while still returning HTTP 200; REST is an independent discovery path.
    rest_candidates, rest_audit = fetch_wordpress_rest_candidates()
    for candidate in rest_candidates:
        if candidate["url"] not in seen:
            seen.add(candidate["url"])
            candidates.append(candidate)
    results = []
    # Bound the live audit so one slow notice cannot hold Jordan acceptance indefinitely.
    # HTML deadline evidence is accepted only when a submission phrase and date are both present.
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(inspect_post, x) for x in candidates[:80]]
        for future in as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda x: x.get("url", ""))
    report = {
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "read_only": True, "listing_url": URL, "listing_pages": listing_results,
        "listing_fetch_errors": listing_fetch_errors,
        "rest_fallback_audit": rest_audit,
        "listing_page_count": len(listing_results), "pagination_truncated_at_page_limit": pagination_truncated,
        "candidate_post_count": len(candidates),
        "post_count": len(results), "audited_post_limit": 80, "posts": results,
        "post_fetch_failure_count": sum(1 for post in results if post.get("error")),
        "deadline_verified_count": sum(1 for post in results if has_submission_deadline_evidence(post)),
        "manual_visual_pdf_review_count": sum(1 for post in results for audit in post.get("pdf_audit", []) if audit.get("manual_review_deadline")),
        "excluded_unverified_count": sum(1 for post in results if not has_submission_deadline_evidence(post)),
        "verified_deadline_records": [
            {"title": post.get("title", ""), "url": post.get("url", ""),
             "dates": submission_deadline_dates(post),
             "pdf_evidence": [
                 {"pdf_url": audit.get("url"), "tender_number": audit.get("manual_review_tender_number"),
                  "method": audit.get("manual_review_method")}
                 for audit in post.get("pdf_audit", []) if audit.get("manual_review_deadline")
             ],
             "deadline_status": (
                 "expired" if max(submission_deadline_dates(post)) < datetime.now(timezone.utc).date().isoformat()
                 else "same_day_requires_cutoff_time" if max(submission_deadline_dates(post)) == datetime.now(timezone.utc).date().isoformat()
                 else "future_deadline"
             )}
            for post in results if has_submission_deadline_evidence(post)
        ],
        "currently_open_deadline_count": sum(
            1 for post in results
            if submission_deadline_dates(post)
            and max(submission_deadline_dates(post)) > datetime.now(timezone.utc).date().isoformat()
        ),
        "expired_verified_deadline_count": sum(
            1 for post in results
            if submission_deadline_dates(post)
            and max(submission_deadline_dates(post)) < datetime.now(timezone.utc).date().isoformat()
        ),
        "same_day_deadline_count": sum(
            1 for post in results
            if submission_deadline_dates(post)
            and max(submission_deadline_dates(post)) == datetime.now(timezone.utc).date().isoformat()
        ),
        "unverified_posts": [
            {"title": post.get("title", ""), "url": post.get("url", ""),
             "reason": (
                 "post fetch failed: " + post.get("error", "") if post.get("error") else
                 "PDF extraction failed: " + "; ".join(
                     audit.get("error", audit.get("status", "unreadable PDF"))
                     for audit in post.get("pdf_audit", []) if audit.get("status") != "extracted"
                 ) if any(audit.get("status") != "extracted" for audit in post.get("pdf_audit", [])) else
                 "no explicit submission-deadline date found in readable post text or extracted PDF"
             )}
            for post in results if not has_submission_deadline_evidence(post)
        ],
        "source_audit_status": (
            "listing_unavailable_or_unparsed" if not candidates
            else "partial_inventory" if listing_fetch_errors or pagination_truncated or len(results) < len(candidates)
            or (any(page.get("challenge_detected") for page in listing_results) and not rest_audit.get("complete_inventory"))
            or any(post.get("error") for post in results)
            else "complete_inventory_with_exclusions" if any(
                not has_submission_deadline_evidence(post) for post in results
            ) else "complete_deadline_evidence"
        ),
    }
    if not candidates:
        report["diagnostic_link_count"] = len(p.links)
        report["listing_blocker"] = (
            "listing_network_or_read_timeout" if listing_fetch_errors
            else "anti_bot_challenge" if listing_results and listing_results[-1].get("challenge_detected")
            else "zero_announcement_links_on_official_listing"
        )
        report["sample_internal_links"] = [
            {"href": a["href"], "text": a["text"], "title": a["title"],
             "decoded_path": unquote(urlsplit(urljoin(final, a["href"])).path)}
            for a in p.links
            if urlsplit(urljoin(final, a["href"])).netloc.lower() in {"aw.jo", "www.aw.jo"}
        ][:30]
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report["source_audit_status"] == "partial_inventory":
        raise RuntimeError(
            "Aqaba Water source inventory is partial: listing errors, pagination cap, candidate audit cap, anti-bot challenge, "
            "or one or more announcement fetch failures; source coverage is not closed."
        )
    if not candidates:
        raise RuntimeError("Aqaba Water listing returned zero tender announcement links; source coverage is unverified.")

if __name__ == "__main__":
    main()
