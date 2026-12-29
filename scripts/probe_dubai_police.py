"""Read-only discovery of Dubai Police supplier/tender and iSupplier public endpoints."""
import json
import re
import urllib.request
import urllib.error
from html.parser import HTMLParser
from urllib.parse import urljoin

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36 TenderHub/1.0"

def get(url, referer=None, accept="text/html,application/xhtml+xml,*/*"):
    headers = {"User-Agent": UA, "Accept": accept, "Accept-Language": "en-US,en;q=0.9,ar;q=0.8"}
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            body = response.read(5_000_000).decode("utf-8", "replace")
            return {"status": response.status, "url": response.geturl(), "body": body}
    except urllib.error.HTTPError as exc:
        return {"status": exc.code, "url": exc.geturl(), "body": exc.read(3000).decode("utf-8", "replace")}
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return {"status": 0, "url": url, "body": "NETWORK_ERROR: " + repr(exc)}

class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.current = None
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.current = {"href": dict(attrs).get("href", ""), "text": ""}
    def handle_data(self, data):
        if self.current is not None:
            self.current["text"] += " " + " ".join(data.split())
    def handle_endtag(self, tag):
        if tag == "a" and self.current is not None:
            self.links.append(self.current)
            self.current = None

def compact(value, limit=500):
    return re.sub(r"\\s+", " ", value or "").strip()[:limit]

def main():
    police_url = "https://www.dubaipolice.gov.ae/app/services/"
    police = get(police_url)
    parser = Links()
    parser.feed(police["body"])
    supplier_context = []
    for match in list(re.finditer(r"supplier|tender|procure", police["body"], re.I))[:30]:
        supplier_context.append(compact(police["body"][max(0, match.start()-180):match.start()+420], 600))
    # Inspect only the public-facing Police tender route and public service catalogue.
    tender_page = get("https://www.dubaipolice.gov.ae/services/public-tender", police["url"])
    tender_text = compact(re.sub(r"<[^>]+>", " ", tender_page["body"]), 1600)
    services_api = get("https://www.dubaipolice.gov.ae/api/dp-services", police["url"], "application/json,*/*")
    print("DUBAI_POLICE_PUBLIC_TENDER_ROUTE", json.dumps({
        "status": tender_page["status"], "url": tender_page["url"],
        "bytes": len(tender_page["body"]), "text": tender_text,
        "api_status": services_api["status"],
        "api_sample": compact(services_api["body"], 1600)
    }, ensure_ascii=False))
    scripts = re.findall(r"""<script[^>]+src=["']([^"']+)""", police["body"], re.I)
    assets = []
    for src in scripts[:20]:
        url = urljoin(police["url"], src)
        try:
            item = get(url, police["url"], "application/javascript,*/*")
        except Exception as exc:
            assets.append({"url": url, "error": type(exc).__name__ + ": " + str(exc)[:240]})
            continue
        js = item["body"]
        routes = sorted(set(re.findall(r"""["']((?:https?://|/)[^"']*(?:supplier|tender|procure|api)[^"']*)["']""", js, re.I)))
        snippets = []
        for match in list(re.finditer(r"supplier|tender|procure|api/", js, re.I))[:8]:
            snippets.append(compact(js[max(0, match.start()-100):match.start()+220], 320))
        assets.append({"url": url, "status": item["status"], "bytes": len(js), "routes": routes[:50], "snippets": snippets[:12]})

    try:
        isupplier = get("https://isupplier.dubai.gov.ae/OA_HTML/AppsLocalLogin.jsp")
    except Exception as exc:
        isupplier = {"status": 0, "url": "https://isupplier.dubai.gov.ae/OA_HTML/AppsLocalLogin.jsp", "body": ""}
        isupplier["error"] = type(exc).__name__ + ": " + str(exc)[:240]
    isupplier_text = compact(re.sub(r"<[^>]+>", " ", isupplier["body"]), 1000)

    route_probes = {}
    for path in (
        "https://www.dubaipolice.gov.ae/services/public-tender",
        "https://www.dubaipolice.gov.ae/services/supplier-application",
        "https://www.dubaipolice.gov.ae/api/dp-services",
        "https://www.dubaipolice.gov.ae/api/dp-general-contents",
    ):
        try:
            result = get(path, police["url"])
            text_value = compact(re.sub(r"<[^>]+>", " ", result["body"]), 1600)
            route_probes[path] = {
                "status": result["status"], "final_url": result["url"],
                "bytes": len(result["body"]), "text": text_value,
                "tender_terms": len(re.findall(r"tender|closing|deadline|procurement", result["body"], re.I)),
                "date_patterns": re.findall(r"\\b\\d{1,2}[/-]\\d{1,2}[/-]\\d{4}\\b", result["body"])[:20],
            }
        except Exception as exc:
            route_probes[path] = {"error": type(exc).__name__ + ": " + str(exc)[:240]}

    print("DUBAI_POLICE_ROUTES", json.dumps(route_probes, ensure_ascii=False))
    print("DUBAI_POLICE_DISCOVERY", json.dumps({
        "status": police["status"], "url": police["url"], "bytes": len(police["body"]),
        "supplier_links": [x for x in parser.links if re.search(r"supplier|tender|procure", x["href"] + " " + x["text"], re.I)][:40],
        "supplier_context": supplier_context[:20], "script_count": len(scripts), "assets": assets[:15]
    }, ensure_ascii=False))
    print("ISUPPLIER_ACCESS", json.dumps({
        "status": isupplier["status"], "final_url": isupplier["url"],
        "title": (re.search(r"<title[^>]*>(.*?)</title>", isupplier["body"], re.I|re.S).group(1)
                  if re.search(r"<title[^>]*>(.*?)</title>", isupplier["body"], re.I|re.S) else ""),
        "login_fields": bool(re.search(r"username", isupplier_text, re.I) and re.search(r"password", isupplier_text, re.I)), "error": isupplier.get("error"),
        "text": isupplier_text
    }, ensure_ascii=False))
    print("DUBAI_POLICE_PROBE_DONE")

if __name__ == "__main__":
    main()
