"""Read-only probe for Bahrain Tender Board public tender listings and detail flow."""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from datetime import datetime, timezone
import json
import re

URL = "https://tenderboard.gov.bh/AR/Tenders/PublicTenders/"

class PageProbe(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables, self.scripts = [], []
        self.table = -1
        self.row = self.cell = self.anchor = None
        self.in_script = False
        self.script_text = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.row is not None:
            captured = {k:v for k,v in a.items() if k in ("id","class","onclick","title","role","href","name","value") or k.startswith("data-")}
            if captured:
                self.row["elements"].append({"tag":tag,"attrs":captured})
        if tag == "table":
            self.tables.append([])
            self.table = len(self.tables) - 1
        elif tag == "tr" and self.table >= 0:
            self.row = {"row_attrs": {k:v for k,v in a.items() if k in ("id","class","onclick","title","role") or k.startswith("data-")}, "cells": [], "elements": []}
            self.tables[self.table].append(self.row)
        elif tag in ("td", "th") and self.row is not None:
            self.cell = {"text":"", "links":[], "attrs":{k:v for k,v in a.items() if k in ("id","class","onclick","title","role") or k.startswith("data-")}}
            self.row["cells"].append(self.cell)
        elif tag == "a":
            self.anchor = {"href":a.get("href",""),"text":""}
        elif tag == "script":
            self.in_script = True
            self.script_text = ""
            if a.get("src"):
                self.scripts.append({"src":a["src"]})

    def handle_data(self, data):
        if self.in_script:
            self.script_text += data
        value = " ".join(data.split())
        if value and self.cell is not None:
            self.cell["text"] = (self.cell["text"] + " " + value).strip()
        if value and self.anchor is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + value).strip()

    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            if self.cell is not None and self.anchor["href"]:
                self.cell["links"].append(self.anchor)
            self.anchor = None
        elif tag in ("td","th"):
            self.cell = None
        elif tag == "tr":
            self.row = None
        elif tag == "table":
            self.table = -1
        elif tag == "script":
            if self.script_text.strip():
                self.scripts.append({"inline":self.script_text})
            self.in_script = False
            self.script_text = ""


class TenderCardParser(HTMLParser):
    """Parse the official AJAX cards (div.rows), not only table/tr markup."""
    def __init__(self):
        super().__init__()
        self.cards = []
        self.card = None
        self.depth = 0
        self.column = None
        self.anchor = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "div" and a.get("data-index"):
            self.card = {"index": a.get("data-index"), "type": a.get("data-type", ""), "status": a.get("data-status", ""), "fields": {}, "detail_url": ""}
            self.depth = 1
            self.column = None
            self.anchor = None
            return
        if self.card is None:
            return
        if tag == "div":
            self.depth += 1
            classes = (a.get("class") or "").split()
            if "column" in classes:
                self.column = a.get("data-label", "")
        elif tag == "a":
            self.anchor = {"href": a.get("href", ""), "text": ""}

    def handle_data(self, data):
        if self.card is None:
            return
        value = " ".join(data.split())
        if not value:
            return
        if self.column:
            old = self.card["fields"].get(self.column, "")
            self.card["fields"][self.column] = (old + " " + value).strip()
        if self.anchor is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + value).strip()

    def handle_endtag(self, tag):
        if self.card is None:
            return
        if tag == "a" and self.anchor is not None:
            href = self.anchor.get("href", "")
            if href:
                self.card["detail_url"] = href
            self.anchor = None
        elif tag == "div":
            self.depth -= 1
            if self.depth <= 0:
                self.cards.append(self.card)
                self.card = None
                self.column = None
                self.anchor = None


def main():
    req = Request(URL, headers={"User-Agent":"TenderHub-source-check/1.0","Accept":"text/html"})
    with urlopen(req, timeout=30) as response:
        html = response.read().decode("utf-8", errors="replace")
        status, final_url = response.status, response.geturl()
    parser = PageProbe()
    parser.feed(html)
    rows = [row for table in parser.tables for row in table if any(c["text"] for c in row["cells"])]
    # Tender detail logic may live in external JavaScript assets.
    from urllib.parse import urljoin
    js_sources = []
    for script in parser.scripts[:40]:
        src = script.get("src")
        if not src:
            continue
        js_url = urljoin(final_url, src)
        try:
            js_req = Request(js_url, headers={"User-Agent":"TenderHub-source-check/1.0"})
            with urlopen(js_req, timeout=15) as js_response:
                js_body = js_response.read(3000000).decode("utf-8", errors="replace")
                js_status = js_response.status
            js_sources.append({"url":js_url,"http_status":js_status,"body":js_body})
        except Exception as exc:
            js_sources.append({"url":js_url,"error":str(exc),"body":""})
    searchable = [("page", html)] + [(item["url"], item.get("body","")) for item in js_sources]
    detail, public_url_helpers, getnit_calls = [], [], set()
    for source_name, source_body in searchable:
        for match in re.finditer(r"function\s+openSelectedLiveTenderModal\s*\([^)]*\)\s*\{", source_body, re.I):
            detail.append({"source":source_name,"code":source_body[match.start():min(len(source_body), match.start()+7000)]})
        getnit_calls.update(re.findall(r"getNit\s*\(\s*([^)]{1,120})\s*\)", source_body, re.I))
        for match in re.finditer(r"function\s+getPublicFinalURL\s*\([^)]*\)\s*\{", source_body, re.I):
            public_url_helpers.append({"source":source_name,"code":source_body[match.start():min(len(source_body), match.start()+5000)]})
    getnit_calls = sorted(getnit_calls)
    # Discover the public AJAX listing endpoints used by the page's own JavaScript.
    ajax_endpoint_contexts = []
    pagination_contexts = []
    for source_name, source_body in searchable:
        for match in re.finditer(r"url\s*:\s*[\"']([^\"']+)[\"']", source_body, re.I):
            endpoint = match.group(1)
            if "TenderBoardWebService" in endpoint or "PublicTender" in endpoint:
                ajax_endpoint_contexts.append({
                    "source": source_name,
                    "endpoint": endpoint,
                    "context": source_body[max(0, match.start()-900):min(len(source_body), match.end()+2400)]
                })
        for match in re.finditer(r"function\s+(?:paginatePerPage|paginate)\s*\([^)]*\)\s*\{", source_body, re.I):
            pagination_contexts.append({
                "source": source_name,
                "code": source_body[match.start():min(len(source_body), match.start()+12000)]
            })
    form_inputs = re.findall(r"<input\b[^>]*>", html, re.I)
    form_controls = []
    for tag in re.findall(r"<(?:form|input|select|option|button)\b[^>]*>", html, re.I):
        attrs = {}
        for key, value in re.findall(r"""([\w:-]+)\s*=\s*["']([^"']*)["']""", tag):
            if key.lower() in ("id","name","type","value","action","method","onclick","onchange","class","selected"):
                attrs[key] = value[:180]
        form_controls.append({"tag":tag.split(None,1)[0][1:].rstrip(">"),"attrs":attrs})
    hints = []
    for script in parser.scripts:
        if "inline" in script:
            body = script["inline"]
            if any(term in body.lower() for term in ("tender", "nitparameterview", "openselected")):
                hints.append(body[:16000])
        else:
            hints.append(script)
    # Call the official site's own public AJAX service (read-only listing).
    ajax_count = None
    ajax_pages = []
    ajax_error = None
    ajax_rows = []
    ajax_fragment_preview = ""
    ajax_fragment_tags = {}
    base = "https://tenderboard.gov.bh"
    common = {
        "tenderNumber": "",
        "ministry": "0",
        "category": "0",
        "tendertype": "0",
        "closingDate_filter": "",
        "publicTenderOnly": "false",
        "prequalificationOnly": "false",
        "auctionOnly": "false",
        "sortingType": "0",
        "listPage": "mainList",
        "smeTendersOnly": "false",
        "sectionName": "0"
    }
    try:
        count_payload = dict(common, Page="-1")
        count_req = Request(
            base + "/AR/Templates/TenderBoardWebService.aspx/GetCurrentPublicTenderPageCount",
            data=json.dumps(count_payload).encode("utf-8"),
            headers={"User-Agent":"TenderHub-source-check/1.0","Accept":"application/json, text/javascript, */*",
                     "Content-Type":"application/json; charset=utf-8","Referer":final_url},
            method="POST")
        with urlopen(count_req, timeout=30) as response:
            count_body = json.loads(response.read().decode("utf-8", errors="replace"))
        ajax_count = int(count_body.get("d", 0))
        for page_no in range(1, min(ajax_count, 10) + 1):
            page_payload = dict(common, Page=str(page_no))
            page_req = Request(
                base + "/AR/Templates/TenderBoardWebService.aspx/GetCurrentPublicTenderByPage",
                data=json.dumps(page_payload).encode("utf-8"),
                headers={"User-Agent":"TenderHub-source-check/1.0","Accept":"application/json, text/javascript, */*",
                         "Content-Type":"application/json; charset=utf-8","Referer":final_url},
                method="POST")
            with urlopen(page_req, timeout=30) as response:
                page_body = json.loads(response.read().decode("utf-8", errors="replace"))
            fragment = page_body.get("d", "") or ""
            if page_no == 1:
                ajax_fragment_preview = fragment[:6000]
                ajax_fragment_tags = {tag: len(re.findall(r"<" + tag + r"\\b", fragment, re.I)) for tag in ("table","tr","td","div","li","a","article","section")}
            card_parser = TenderCardParser()
            card_parser.feed(fragment)
            page_rows = card_parser.cards
            ajax_rows.extend(page_rows)
            ajax_pages.append({"page":page_no,"html_bytes":len(fragment.encode("utf-8")),"rows":len(page_rows)})
    except Exception as exc:
        ajax_error = str(exc)[:500]
    if ajax_rows:
        rows = ajax_rows
    result = {
        "source":"Bahrain Tender Board",
        "url":URL,
        "final_url":final_url,
        "http_status":status,
        "checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "table_count":len(parser.tables),
        "nonempty_rows":len(rows),
        "sample_rows":rows[:20],
        "script_hints":hints[:20],
        "detail_function_snippets":detail[:5],
        "external_js_files":[{k:v for k,v in item.items() if k != "body"} for item in js_sources[:30]],
        "getNit_calls":getnit_calls[:50],
        "ajax_endpoint_contexts":ajax_endpoint_contexts[:30],
        "pagination_contexts":pagination_contexts[:10],
        "public_url_helpers":public_url_helpers[:5],
        "form_input_tags":form_inputs[:100],
        "form_controls":form_controls[:180],
        "html_bytes":len(html.encode("utf-8")),
        "ajax_page_count":ajax_count,
        "ajax_pages":ajax_pages,
        "ajax_error":ajax_error,
        "ajax_sample_rows":ajax_rows[:20],
        "ajax_fragment_preview":ajax_fragment_preview,
        "ajax_fragment_tags":ajax_fragment_tags,
        "adapter_status":"parsed_real_listing_cards_no_records_imported" if ajax_rows else "structure_probe_only_no_records_imported"
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if status != 200 or not rows:
        raise SystemExit("Bahrain public page did not expose parseable table rows.")

if __name__ == "__main__":
    main()
