"""Read-only session-aware discovery probe for Dubai eSupply.

No login credentials are used. No records are parsed, saved, or published.
The probe visits the official portal landing page first, then checks whether
its anonymous session can access the documented current-opportunities route.
"""
import http.cookiejar
import json
import urllib.error
import urllib.request

PORTAL = "https://esupply.dubai.gov.ae/esupply/web/index.html"
LISTING = "https://esupply.dubai.gov.ae/esop/toolkit/opportunity/current/list.si"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; TenderHub-read-only-source-probe/1.0)",
    "Accept": "text/html,application/xhtml+xml,application/json,*/*",
}

def fetch(opener, url, limit=8_000):
    request = urllib.request.Request(url, headers=HEADERS, method="GET")
    try:
        with opener.open(request, timeout=30) as response:
            body = response.read(limit + 1)
            return {
                "status": response.status,
                "final_url": response.geturl(),
                "content_type": response.headers.get("Content-Type", ""),
                "content_length_header": response.headers.get("Content-Length", ""),
                "sample_truncated": len(body) > limit,
                "body_sample": body[:limit].decode("utf-8", "replace"),
            }
    except urllib.error.HTTPError as exc:
        body = exc.read(limit)
        return {
            "status": exc.code,
            "final_url": exc.geturl(),
            "content_type": exc.headers.get("Content-Type", ""),
            "error": str(exc),
            "body_sample": body.decode("utf-8", "replace"),
        }

def main():
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    portal = fetch(opener, PORTAL)
    cookies_after_portal = sorted({cookie.name for cookie in jar})
    listing = fetch(opener, LISTING)
    report = {
        "portal": {key: value for key, value in portal.items() if key != "body_sample"},
        "portal_title_sample": portal.get("body_sample", "")[:1200],
        "anonymous_cookie_names": cookies_after_portal,
        "listing": listing,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if portal.get("status") != 200:
        raise SystemExit("Official eSupply portal landing page did not return HTTP 200")
    if listing.get("status") != 200:
        raise SystemExit("Current-opportunities endpoint is not anonymously accessible; no data accepted")
    if not listing.get("body_sample", "").strip():
        raise SystemExit("Current-opportunities endpoint returned an empty body; no data accepted")

if __name__ == "__main__":
    main()
