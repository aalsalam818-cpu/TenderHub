"""Read-only discovery probe for Dubai eSupply's public current-opportunities endpoint.

This does not parse, save, or publish tenders. It records only HTTP metadata and
a bounded response sample so the endpoint contract can be inspected before
building a production parser.
"""
import json
import urllib.error
import urllib.request

URL = "https://esupply.dubai.gov.ae/esop/toolkit/opportunity/current/list.si"
HEADERS = {
    "User-Agent": "TenderHub-read-only-source-probe/1.0",
    "Accept": "text/html,application/xhtml+xml,application/json,*/*",
}

def main():
    request = urllib.request.Request(URL, headers=HEADERS, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read(100_001)
            report = {
                "status": response.status,
                "final_url": response.geturl(),
                "content_type": response.headers.get("Content-Type", ""),
                "content_length_header": response.headers.get("Content-Length", ""),
                "sample_truncated": len(body) > 100_000,
                "body_sample": body[:8_000].decode("utf-8", "replace"),
            }
    except urllib.error.HTTPError as exc:
        body = exc.read(8_000)
        report = {
            "status": exc.code,
            "final_url": exc.geturl(),
            "content_type": exc.headers.get("Content-Type", ""),
            "error": str(exc),
            "body_sample": body.decode("utf-8", "replace"),
        }
        print(json.dumps(report, ensure_ascii=False, indent=2))
        raise SystemExit("eSupply endpoint returned HTTP error; discovery only, no data accepted")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not body:
        raise SystemExit("eSupply endpoint returned an empty body; no data accepted")

if __name__ == "__main__":
    main()
