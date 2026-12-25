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
        self.ignored = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"):
            self.ignored = True
        if tag == "title":
            self.in_title = True
        if tag == "a":
            self.anchor = {"href": a.get("href", ""), "text": ""}
    def handle_data(self, data):
        if self.ignored:
            return
        v = " ".join(data.split())
        if not v:
            return
        self.text.append(v)
        if self.in_title:
            self.title = (self.title + " " + v).strip()
        if self.anchor is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + v).strip()
    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.ignored = False
        if tag == "title":
            self.in_title = False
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
            "dates_found": sorted(set(re.findall(r"\d{1,2}[/-]\d{1,2}[/-]20\d{2}|20\d{2}[/-]\d{1,2}[/-]\d{1,2}", body))),
        }
    except Exception as exc:
        return {"title": link["text"], "url": link["url"],
                "error": type(exc).__name__ + ": " + str(exc)[:220]}

def main():
    final, status, _, raw = get(URL)
    p = Parser()
    p.feed(raw.decode("utf-8", "replace"))
    candidates, seen = [], set()
    for a in p.links:
        label = a["text"].strip()
        href = urljoin(final, a["href"])
        same_listing = unquote(urlsplit(href).path).rstrip("/") == unquote(urlsplit(final).path).rstrip("/")
        if (href.startswith("https://aw.jo/") and "/category/" not in unquote(href).lower()
                and not same_listing
                and re.search(r"عطاء|مناقصة|تمديد", label) and href not in seen):
            seen.add(href)
            candidates.append({"text": label, "url": href})
    results = []
    with ThreadPoolExecutor(max_workers=5) as pool:
        futures = [pool.submit(inspect_post, x) for x in candidates[:25]]
        for future in as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda x: x.get("url", ""))
    print(json.dumps({
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "read_only": True, "listing_url": URL, "http_status": status,
        "post_count": len(results), "posts": results,
    }, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
