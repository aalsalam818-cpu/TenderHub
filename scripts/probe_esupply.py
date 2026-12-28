"""Read-only discovery probe for Dubai eSupply.

Checks the anonymous portal session, tests the known current-opportunities
route, and scans a bounded set of public portal JavaScript assets for public
tender/opportunity endpoints. It never logs in or publishes records.
"""
import http.cookiejar
import json
import re
import urllib.parse
import urllib.request

BASE = "https://esupply.dubai.gov.ae"
PORTAL = BASE + "/esupply/web/index.html"
LISTING = BASE + "/esop/toolkit/opportunity/current/list.si"
PUBLIC_OPPORTUNITIES = BASE + "/esop/guest/go/public/opportunity/current?customLoginPage=%2Fesupply%2Fweb%2Findex.html&locale=en_GB"
PUBLIC_LIST_VIEW = BASE + "/esop/guest/go/public/opportunity/opportunityList"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; TenderHub-read-only-source-probe/1.0)",
    "Accept": "text/html,application/xhtml+xml,application/json,*/*",
}

def get(opener, url, limit=1_000_000):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with opener.open(req, timeout=20) as response:
            body = response.read(limit + 1)
            return response.status, response.geturl(), response.headers.get("Content-Type", ""), body[:limit]
    except Exception as exc:
        code = getattr(exc, "code", None)
        body = exc.read(5000) if hasattr(exc, "read") else b""
        return code or 0, getattr(exc, "url", url), "", body

def main():
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    p_status, p_url, p_type, p_body = get(opener, PORTAL)
    l_status, l_url, l_type, l_body = get(opener, LISTING)
    public_status, public_url, public_type, public_body = get(opener, PUBLIC_OPPORTUNITIES)
    view_status, view_url, view_type, view_body = get(opener, PUBLIC_LIST_VIEW)
    html = p_body.decode("utf-8", "replace")
    script_paths = re.findall(r"""<script[^>]+src=["']([^"']+)""", html, re.I)
    scripts = []
    candidates = set()
    for src in script_paths[:20]:
        url = urllib.parse.urljoin(PORTAL, src)
        status, final_url, content_type, body = get(opener, url, 2_000_000)
        sample = body.decode("utf-8", "replace")
        hits = re.findall(r"""[^"']{0,100}(?:/esop/|opportunit|tender|list\\.si)[^"']{0,160}""", sample, re.I)
        for hit in hits[:40]:
            candidates.add(hit.strip())
        scripts.append({"url": final_url, "status": status, "type": content_type, "bytes": len(body), "hits": hits[:12]})
    report = {
        "portal": {"status": p_status, "url": p_url, "content_type": p_type, "title": re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S).group(1).strip() if re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S) else ""},
        "anonymous_cookie_names": sorted({c.name for c in jar}),
        "known_listing_endpoint": {"status": l_status, "url": l_url, "content_type": l_type},
        "official_guest_opportunities_page": {"status": public_status, "url": public_url, "content_type": public_type, "bytes": len(public_body), "body_sample": public_body[:5000].decode("utf-8", "replace")},
        "public_list_view": {"status": view_status, "url": view_url, "content_type": view_type, "bytes": len(view_body), "body_sample": view_body[:5000].decode("utf-8", "replace")},
        "public_script_count": len(script_paths),
        "scanned_scripts": scripts,
        "candidate_endpoint_fragments": sorted(candidates)[:100],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if p_status != 200:
        raise SystemExit("Official portal landing page did not return HTTP 200")

if __name__ == "__main__":
    main()
