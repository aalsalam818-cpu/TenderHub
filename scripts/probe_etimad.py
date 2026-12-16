"""Read-only discovery probe for Saudi Etimad public tender pages.
This script never writes tender records or changes data.json.
"""
import re
import urllib.request
from html.parser import HTMLParser

URLS = [
    "https://portal.etimad.sa/en-us/home/gettenderssection",
    "https://portal.etimad.sa/ar-sa/home/gettenderssection",
    "https://etimad.sa/",
]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = False
        self.title_text = []
        self.links = []
        self.scripts = []
        self.forms = []
        self.inputs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.title = True
        if tag == "a" and a.get("href"):
            self.links.append((a.get("href"), a.get("aria-label", "")))
        if tag == "script" and a.get("src"): self.scripts.append(a["src"])
        if tag == "form": self.forms.append({k:a.get(k,"") for k in ("action","method","id","class")})
        if tag in ("input","select"):
            self.inputs.append({k:a.get(k,"") for k in ("type","name","id","value")})
    def handle_endtag(self, tag):
        if tag == "title": self.title = False
    def handle_data(self, data):
        if self.title and data.strip(): self.title_text.append(data.strip())

def main():
    headers = {"User-Agent":"Mozilla/5.0 (compatible; TenderHub public-source verification/1.0)",
               "Accept":"text/html,application/xhtml+xml"}
    failures = 0
    for url in URLS:
        print("\n=== URL", url, "===")
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=35) as response:
                body = response.read(3_000_000).decode("utf-8", "replace")
                print("HTTP", response.status, "FINAL_URL", response.geturl(), "BYTES", len(body))
            p = PageParser(); p.feed(body)
            print("TITLE", " ".join(p.title_text)[:250])
            print("FORMS", p.forms[:15])
            print("INPUTS", p.inputs[:30])
            print("LINKS", p.links[:50])
            print("SCRIPTS", p.scripts[:50])
            # Show only endpoint-like strings found in page source, not arbitrary page content.
            candidates = sorted(set(re.findall(r"""(?i)(?:https?://[^\\"'\s<>]+|/[^\\"'\s<>]*(?:api|tender|competition|search)[^\\"'\s<>]*)""", body)))
            print("ENDPOINT_CANDIDATES", candidates[:80])
        except Exception as e:
            failures += 1
            print("ERROR", type(e).__name__, str(e)[:500])
    if failures == len(URLS):
        raise SystemExit("All official Etimad page probes failed")
    print("\nPROBE_FINISHED failures=", failures, "of", len(URLS))

if __name__ == "__main__":
    main()
