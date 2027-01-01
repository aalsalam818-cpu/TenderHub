import json, re, time, urllib.parse, urllib.request, urllib.error, ssl, os, http.client
from html.parser import HTMLParser

# Match the system trust store used by the successful live TLS diagnostic.
TLS_CONTEXT = ssl.create_default_context()

PAGE = "https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/"
AJAX = "https://mof.gov.ae/wp-admin/admin-ajax.php"
HEADERS = {
    "User-Agent": "Mozilla/5.0 TenderHub public-source audit/1.0",
    "Accept": "text/html,application/xhtml+xml,application/json,*/*",
    "Accept-Language": "en-US,en;q=0.9,ar;q=0.8",
}

def request_with_retry(request, timeout=10, attempts=8):
    last = None
    for attempt in range(attempts):
        try:
            # Rebuild the verified system context on each retry: the MoF edge
            # intermittently presents different TLS chains across connections.
            context = ssl.create_default_context()
            with urllib.request.urlopen(request, timeout=timeout, context=context) as response:
                return response.status, response.geturl(), response.read(8_000_000).decode("utf-8", "replace")
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last = exc
            if attempt + 1 < attempts:
                time.sleep(1)
    raise RuntimeError(type(last).__name__ + ": " + str(last)[:400])

class PageAudit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.scripts, self.links, self.forms = [], [], []
        self.script = None
        self.form = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script":
            self.script = {"src": a.get("src", ""), "text": ""}
            self.scripts.append(self.script)
        elif tag == "a":
            self.links.append({"href": a.get("href", ""), "text": ""})
            self.anchor = self.links[-1]
        elif tag == "form":
            self.form = {"attrs": a, "inputs": []}
            self.forms.append(self.form)
        elif tag == "input" and self.form is not None:
            self.form["inputs"].append({k: a.get(k, "") for k in ("name", "value", "type")})
    def handle_data(self, data):
        if self.script is not None:
            self.script["text"] += data
        if getattr(self, "anchor", None) is not None:
            self.anchor["text"] += " " + " ".join(data.split())
    def handle_endtag(self, tag):
        if tag == "script":
            self.script = None
        elif tag == "a":
            self.anchor = None
        elif tag == "form":
            self.form = None

class Cards(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.cards, self.card, self.depth = [], None, 0
        self.capture, self.li, self.anchor = None, None, None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); classes = set((a.get("class") or "").split())
        if tag == "div" and "mof-dpp-list__item" in classes:
            self.card = {"title":"","number":"","entity":"","open":"","close":"","url":""}
            self.depth = 1
            return
        if self.card is None: return
        if tag == "div": self.depth += 1
        if tag == "p" and "mof-dpp-list__item__title" in classes: self.capture = "title"
        elif tag == "p" and not classes and not self.card["number"]: self.capture = "number"
        elif tag == "span" and "mof-button" in classes: self.capture = "entity"
        if tag == "li": self.li = {"text":"","href":""}
        elif tag == "a" and self.li is not None: self.anchor = a.get("href","")
    def handle_data(self, data):
        value = " ".join(data.split())
        if not value or self.card is None: return
        if self.capture: self.card[self.capture] = (self.card[self.capture] + " " + value).strip()
        if self.li is not None: self.li["text"] = (self.li["text"] + " " + value).strip()
    def handle_endtag(self, tag):
        if self.card is None: return
        if tag == "a":
            if self.li is not None and self.anchor: self.li["href"] = self.anchor
            self.anchor = None
        elif tag == "li" and self.li is not None:
            value = self.li["text"]
            if value.startswith("Open Date"): self.card["open"] = value[len("Open Date"):].strip()
            elif value.startswith("Close Date"): self.card["close"] = value[len("Close Date"):].strip()
            elif value.startswith("Link"): self.card["url"] = self.li["href"]
            self.li = None
        elif tag in ("p","span"): self.capture = None
        elif tag == "div":
            self.depth -= 1
            if self.depth <= 0:
                self.cards.append(self.card)
                self.card = None
                self.capture = self.li = self.anchor = None

def main():
    if os.path.exists("mof-page1.html"):
        with open("mof-page1.html", encoding="utf-8") as source:
            html = source.read()
        status, final_url = 200, PAGE
    else:
        req = urllib.request.Request(PAGE, headers=HEADERS)
        status, final_url, html = request_with_retry(req)
    audit = PageAudit(); audit.feed(html)
    scripts = []
    for item in audit.scripts:
        text = item["text"]
        if any(term in (item["src"] + text).lower() for term in ("mof", "dpp", "admin-ajax", "opportunity")):
            scripts.append({"src":item["src"],"matches":re.findall(r".{0,180}(?:mof_dpp|admin-ajax|ajaxurl|dpp|pagination|page=).{0,240}",text,re.I)[:30]})
    print("MOF_PAGE_DISCOVERY " + json.dumps({
        "status":status,"final_url":final_url,"bytes":len(html),
        "pagination_links":[x for x in audit.links if re.search(r"page|next|last",x["href"]+" "+x["text"],re.I)],
        "forms":audit.forms[:8],"scripts":scripts,
        "ajax_contexts":re.findall(r".{0,180}(?:admin-ajax\.php|mof_dpp_[A-Za-z0-9_]+|ajaxurl).{0,240}",html,re.I)[:40]
    },ensure_ascii=False))
    # Inspect public JavaScript bundles referenced by the official page to find
    # the real pagination contract rather than guessing an AJAX action.
    for item in audit.scripts:
        if not item["src"]:
            continue
        if "mof-dpp" not in item["src"].lower():
            continue
        script_url = urllib.parse.urljoin(PAGE, item["src"])
        try:
            js_status, js_final, js_body = request_with_retry(
                urllib.request.Request(script_url, headers=HEADERS), timeout=10, attempts=8
            )
            with open("mof-dpp-script.js", "w", encoding="utf-8") as output:
                output.write(js_body)
            markers = ("params.action", "_initPagination", "pageEl", "URLSearchParams", "params.set", "params.append", "fetch(")
            contexts = []
            for marker in markers:
                offset = 0
                while True:
                    pos = js_body.find(marker, offset)
                    if pos < 0: break
                    contexts.append({"marker":marker,"offset":pos,"context":js_body[max(0,pos-700):min(len(js_body),pos+1500)]})
                    offset = pos + len(marker)
            print("MOF_PUBLIC_JS " + json.dumps({"url":js_final,"status":js_status,"bytes":len(js_body),"contexts":contexts[:30]},ensure_ascii=False))
        except Exception as exc:
            print("MOF_PUBLIC_JS_ERROR " + json.dumps({"url":script_url,"error":str(exc)[:180]}))

    action = "mof_dpp_fetch"
    connection = None
    def fetch_ajax_page(page):
        nonlocal connection
        fields={"action":action,"page":page,"search":"","ministry":"","order":"","order_by":"","language":"en"}
        payload=urllib.parse.urlencode(fields)
        headers={
            "User-Agent":HEADERS["User-Agent"],
            "Accept":"text/html,application/xhtml+xml,application/json,*/*",
            "Accept-Language":"en-US,en;q=0.9,ar;q=0.8",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Referer":final_url,
            "Origin":"https://mof.gov.ae",
            "X-Requested-With":"XMLHttpRequest",
            "Connection":"keep-alive",
        }
        last_error=None
        for attempt in range(4):
            try:
                if connection is None:
                    connection=http.client.HTTPSConnection("mof.gov.ae",timeout=20,context=ssl.create_default_context())
                connection.request("POST","/wp-admin/admin-ajax.php",body=payload,headers=headers)
                response=connection.getresponse()
                body=response.read(8_000_000).decode("utf-8","replace")
                if response.status!=200:
                    raise RuntimeError("MoF AJAX HTTP "+str(response.status)+" on page "+str(page))
                return response.status,"https://mof.gov.ae/wp-admin/admin-ajax.php",body
            except (OSError,ssl.SSLError,http.client.HTTPException,RuntimeError) as exc:
                last_error=exc
                if connection is not None:
                    try: connection.close()
                    except Exception: pass
                    connection=None
                if attempt<3: time.sleep(attempt+1)
        raise RuntimeError("MoF persistent AJAX request failed on page "+str(page)+": "+str(last_error)[:350])
    try:
        status, final, first_body=fetch_ajax_page(1)
        with open("mof-ajax-page1.html","w",encoding="utf-8") as output: output.write(first_body)
        page_values=[int(value) for value in re.findall(r"""data-page=["'](\d+)""",first_body,re.I)]
        max_page=max(page_values or [1])
        print("MOF_AJAX_PAGINATION "+json.dumps({"max_page":max_page,"page_values":sorted(set(page_values)),"page_number_count":len(page_values)},ensure_ascii=False))
        if max_page<2:
            raise RuntimeError("No public pagination page numbers found in page-one AJAX response")
        if max_page>30:
            raise RuntimeError("Unexpected MoF public page count: "+str(max_page))
        seen=set()
        for page in range(1,max_page+1):
            if page==1:
                body=first_body; page_status=status
            else:
                page_status, final, body=fetch_ajax_page(page)
                with open("mof-ajax-page"+str(page)+".html","w",encoding="utf-8") as output: output.write(body)
            parser=Cards(); parser.feed(body)
            ids=[c["number"].strip() for c in parser.cards]
            repeated=sorted(set(x for x in ids if ids.count(x)>1))
            overlap=sorted(seen.intersection(ids))
            if repeated or overlap:
                raise RuntimeError("Duplicate MoF RFQ IDs across pages: "+json.dumps({"page":page,"repeated":repeated,"overlap":overlap}))
            seen.update(ids)
            print("MOF_AJAX "+json.dumps({"action":action,"page":page,"status":page_status,"bytes":len(body),"ids":ids,"card_count":len(parser.cards),"sample":parser.cards[0] if parser.cards else None},ensure_ascii=False))
            if not parser.cards:
                raise RuntimeError("MoF AJAX page "+str(page)+" returned no tender cards")
        print("MOF_AJAX_ALL_PAGES_PASS "+json.dumps({"pages":max_page,"unique_ids":len(seen)},ensure_ascii=False))
    except Exception as exc:
        print("MOF_AJAX_ERROR "+json.dumps({"action":action,"error":str(exc)[:500]},ensure_ascii=False))
    finally:
        if connection is not None:
            connection.close()

if __name__ == "__main__":
    main()
