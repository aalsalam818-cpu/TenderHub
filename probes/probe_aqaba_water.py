# Included in Jordan source-coverage acceptance checks.
#!/usr/bin/env python3
"""Read-only audit of Aqaba Water's official tender posts and linked notices."""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urljoin, unquote, urlsplit
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json, re

URL = "https://aw.jo/category/%D8%A7%D9%84%D8%B9%D8%B7%D8%A7%D8%A1%D8%A7%D8%AA/"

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
            self.anchor = {"href": a.get("href", ""), "text": "", "title": self.last_heading}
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

def get(url):
    req = Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; TenderHub Jordan official-source audit/1.0)",
        "Accept": "text/html,application/xhtml+xml,application/pdf,*/*",
        "Accept-Language": "ar,en;q=0.8",
    })
    with urlopen(req, timeout=18) as response:
        raw = response.read(5_000_000)
        return response.geturl(), response.status, response.headers.get("Content-Type", ""), raw

def inspect_post(link):
    try:
        final, status, ctype, raw = get(link["url"])
        p = Parser()
        p.feed(raw.decode("utf-8", "replace"))
        body = " ".join(p.text)
        normalized_body = body.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789"))
        keywords = re.compile(r"آخر موعد|موعد الإيداع|موعد تقديم|تمديد|تاريخ|deadline|closing|تقديم العروض|بيع العطاء", re.I)
        snippets = []
        for m in keywords.finditer(body):
            snippets.append(body[max(0, m.start()-140):m.start()+340])
            if len(snippets) >= 18:
                break
        pdfs = [urljoin(final, a["href"]) for a in p.links
                if urlsplit(urljoin(final, a["href"])).netloc.lower() in {"aw.jo", "www.aw.jo"}
                and ".pdf" in a["href"].lower()]
        return {
            "title": link["text"], "url": link["url"], "final_url": final,
            "http_status": status, "content_type": ctype, "bytes": len(raw),
            "page_title": p.title, "pdf_links": pdfs[:12],
            "deadline_snippets": snippets,
            "dates_found": sorted(set(re.findall(r"\d{1,2}[/-]\d{1,2}[/-]20\d{2}|20\d{2}[/-]\d{1,2}[/-]\d{1,2}", normalized_body))),
            "arabic_date_words": sorted(set(re.findall(r"\d{1,2}\s+(?:يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر)\s*[،,]?\s*20\d{2}", normalized_body))),
        }
    except Exception as exc:
        return {"title": link["text"], "url": link["url"],
                "error": type(exc).__name__ + ": " + str(exc)[:220]}

def main():
    listing_pages = [URL]
    listing_results = []
    candidates, seen = [], set()
    page_index = 0
    while page_index < len(listing_pages) and page_index < 5:
        listing_url = listing_pages[page_index]
        final, status, _, raw = get(listing_url)
        p = Parser()
        p.feed(raw.decode("utf-8", "replace"))
        listing_results.append({"url": listing_url, "final_url": final, "http_status": status})
        for a in p.links:
            href = urljoin(final, a["href"])
            path = unquote(urlsplit(href).path).lower()
            label = (a.get("title", "") + " " + a["text"]).strip()
            if (urlsplit(href).netloc.lower() in {"aw.jo", "www.aw.jo"}
                    and "/category/" in path and re.search(r"/page/\d+/?$", path)
                    and href not in listing_pages and len(listing_pages) < 5):
                listing_pages.append(href)
            # Accept only WordPress announcement slugs, never navigation, category,
            # homepage, or informational pages that inherit a stale heading label.
            is_announcement = ("/category/" not in path and
                               re.search(r"(تعلن|عطاء|مناقصة)", path) is not None)
            if (urlsplit(href).netloc.lower() in {"aw.jo", "www.aw.jo"}
                    and is_announcement and href.rstrip("/") != "https://aw.jo"
                    and href not in seen):
                seen.add(href)
                candidates.append({"text": label, "url": href})
        page_index += 1
    results = []
    with ThreadPoolExecutor(max_workers=5) as pool:
        futures = [pool.submit(inspect_post, x) for x in candidates[:40]]
        for future in as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda x: x.get("url", ""))
    print(json.dumps({
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "read_only": True, "listing_url": URL, "listing_pages": listing_results,
        "listing_page_count": len(listing_results), "candidate_post_count": len(candidates),
        "post_count": len(results), "posts": results,
    }, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
