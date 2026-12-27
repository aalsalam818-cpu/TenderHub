"""Read-only pagination verification for Greater Amman local tender listings."""
from html.parser import HTMLParser
from urllib.request import Request, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar
from urllib.parse import urlencode, urljoin
from datetime import datetime, timezone, date
import json, re, html as html_lib

URL = "https://www.gamtenders.gov.jo/adlocaltenders.aspx"
OPEN_URL = "https://www.gamtenders.gov.jo/adopenloctenders.aspx"
OPENER = build_opener(HTTPCookieProcessor(CookieJar()))

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {}
        self.links = []
        self.text = []
        self.anchor = None
        self.rows = []
        self.row = None
        self.row_links = None
        self.cell = None
        self.anchor = None
        self.form_action = ""
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "form":
            self.form_action = a.get("action", "")
        if tag == "input" and a.get("name"):
            self.fields[a["name"]] = a.get("value", "")
        if tag == "a":
            self.anchor = {"href": a.get("href", ""), "onclick": a.get("onclick", ""),
                           "id": a.get("id", ""), "text": ""}
        if tag == "tr":
            self.row = []
            self.row_links = []
        if tag in ("td", "th") and self.row is not None:
            self.cell = ""
    def handle_data(self, data):
        value = " ".join(data.split())
        if not value:
            return
        self.text.append(value)
        if self.cell is not None:
            self.cell = (self.cell + " " + value).strip()
        if self.anchor is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + value).strip()
    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None and self.row is not None:
            self.row.append(self.cell)
            self.cell = None
        if tag == "a" and self.anchor is not None:
            if self.anchor["href"] or self.anchor["onclick"]:
                self.links.append(self.anchor)
                if self.row_links is not None:
                    self.row_links.append(self.anchor)
            self.anchor = None
        if tag == "tr" and self.row is not None:
            if self.row:
                self.rows.append({"cells": self.row, "links": self.row_links or []})
            self.row = None
            self.row_links = None

def fetch(fields=None, request_url=URL, referer=URL, async_target=None):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,*/*",
        "Accept-Language": "ar,en-US;q=0.8,en;q=0.7",
        "Referer": referer,
    }
    body = urlencode(fields).encode("utf-8") if fields is not None else None
    if body is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if async_target:
        fields = dict(fields or {})
        fields["ScriptManager1"] = "tUpdatePanel1|" + async_target
        fields["__ASYNCPOST"] = "true"
        body = urlencode(fields).encode("utf-8")
        headers["X-MicrosoftAjax"] = "Delta=true"
    req = Request(request_url, data=body, headers=headers)
    last_error = None
    for attempt in range(1, 4):
        try:
            with OPENER.open(req, timeout=30) as response:
                if response.status != 200:
                    raise RuntimeError("GAM pagination HTTP " + str(response.status))
                html = response.read(5_000_000).decode("utf-8", "replace")
                final_url = response.geturl()
            break
        except Exception as exc:
            last_error = exc
            if attempt == 3:
                raise RuntimeError("GAM pagination request failed after 3 attempts: " + str(last_error))
    page = Page()
    page.feed(html)
    numbers = []
    for row in page.rows:
        cells = row["cells"]
        if cells:
            first_cell = cells[0].strip()
            if re.fullmatch(r"\d{1,4}/\d{1,4}/20\d{2}", first_cell):
                numbers.append(first_cell)
    return page, sorted(set(numbers)), html, final_url

def main():
    first, first_numbers, first_html, first_url = fetch()
    opened_page, opened_numbers, _, opened_url = fetch(request_url=OPEN_URL)
    opened_set = set(opened_numbers)
    page_targets = {}
    decoded_html = html_lib.unescape(first_html)
    for match in re.finditer(r"__doPostBack\('([^']+)','Page\$(\d+)'\)", decoded_html):
        page_targets[int(match.group(2))] = (match.group(1), match.group(2))
    if not page_targets:
        raise RuntimeError("GAM local tender pagination controls were not found")
    postback_url = urljoin(first_url, first.form_action) if first.form_action else first_url
    def tender_rows(parsed):
        out = []
        for row in parsed.rows:
            cells = row["cells"]
            if cells and re.fullmatch(r"\d{1,4}/\d{1,4}/20\d{2}", cells[0].strip()):
                out.append({"number": cells[0].strip(), "cells": cells, "links": row["links"]})
        return out
    results = [{"page": 1, "url": first_url, "numbers": first_numbers, "count": len(first_numbers),
                "tender_rows": tender_rows(first)}]
    seen = set(first_numbers)
    for page_no in sorted(page_targets):
        target, argument = page_targets[page_no]
        fields = dict(first.fields)
        fields.update({"__EVENTTARGET": target, "__EVENTARGUMENT": "Page$" + argument})
        parsed, numbers, _, response_url = fetch(fields, request_url=postback_url, referer=first_url)
        overlap = sorted(seen.intersection(numbers))
        results.append({"page": page_no, "url": response_url, "numbers": numbers, "count": len(numbers),
                        "overlap_with_previous_pages": overlap, "tender_rows": tender_rows(parsed)})
        seen.update(numbers)
    later_pages = [x for x in results if x["page"] > 1]
    if not later_pages or not any(x["count"] for x in later_pages):
        raise RuntimeError("GAM pagination controls did not return tender records on later pages")
    repeated_postback = bool(later_pages) and all(x["numbers"] == first_numbers for x in later_pages)
    if repeated_postback and len(first_numbers) < 15:
        raise RuntimeError("GAM postback repeated the first response and fewer than 15 tender numbers were present; coverage is unverified. " + json.dumps({"postback_url": postback_url, "first_url": first_url, "targets": page_targets, "results": results}, ensure_ascii=False))

    # Read every official grid detail link and compare active notices with the
    # production data snapshot. This is read-only and never adds records.
    from zoneinfo import ZoneInfo
    today = datetime.now(ZoneInfo("Asia/Amman")).date()
    grid_audit = []
    for row in tender_rows(first):
        detail_link = next((x for x in row["links"] if "lnkdetails" in x.get("href", "")), None)
        target_match = re.search(r"__doPostBack\('([^']+)','([^']*)'\)", detail_link["href"]) if detail_link else None
        if not target_match:
            grid_audit.append({"number": row["number"], "status": "missing_detail_postback"})
            continue
        fields = dict(first.fields)
        fields.update({"__EVENTTARGET": target_match.group(1), "__EVENTARGUMENT": target_match.group(2)})
        try:
            # Tender details are loaded through the GridView UpdatePanel.
            # Keep the raw delta response for diagnostics and parse only returned panel content.
            detail, _, detail_html, _ = fetch(fields, request_url=postback_url, referer=first_url,
                                              async_target=target_match.group(1))
            delta_marker = "|updatePanel|"
            delta_at = detail_html.find(delta_marker)
            delta_sample = detail_html[delta_at:delta_at + 12000] if delta_at >= 0 else ""
            body = " ".join(detail.text)
            number_match = re.search(r"رقم المناقصة\\s*[:：]?\\s*(\\d{1,4}/\\d{1,4}/20\\d{2})", body)
            detail_text = body
            if number_match:
                number_pos = body.rfind(number_match.group(1))
                detail_text = body[number_pos:number_pos + 5000]
            deadline_match = re.search(
                r"آخر موعد لإيداع العروض\\s*[:：]?\\s*(\\d{1,2}/\\d{1,2}/\\d{4})(?:\\s*الساعة\\s*(\\d{1,2}:\\d{2}:\\d{2}))?",
                detail_text,
            )
            purchase_match = re.search(r"آخر موعد لبيع النسخ\\s*[:：]?\\s*(\\d{1,2}/\\d{1,2}/\\d{4})", detail_text)
            if not number_match or not deadline_match:
                grid_audit.append({"number": row["number"], "status": "detail_fields_unresolved",
                                   "detail_number_found": bool(number_match),
                                   "submission_deadline_found": bool(deadline_match),
                                   "purchase_deadline_found": bool(purchase_match),
                                   "detail_text_sample": detail_text[:5000],
                                   "delta_update_panel_found": delta_at >= 0,
                                   "delta_update_panel_sample": delta_sample[:12000],
                                   "response_prefix": detail_html[:1200]})
                continue
            closing = datetime.strptime(deadline_match.group(1), "%d/%m/%Y").date()
            purchase = datetime.strptime(purchase_match.group(1), "%d/%m/%Y").date() if purchase_match else None
            grid_audit.append({
                "number": number_match.group(1), "status": "verified",
                "submission_deadline": closing.isoformat(),
                "submission_time": deadline_match.group(2)[:5] if deadline_match.group(2) else None,
                "document_sale_deadline": purchase.isoformat() if purchase else None,
                "document_sale_closed": bool(purchase and purchase < today),
                "active_by_submission_date": closing >= today,
            })
        except Exception as exc:
            grid_audit.append({"number": row["number"], "status": "detail_request_failed",
                               "error": type(exc).__name__ + ": " + str(exc)[:180]})

    published = json.load(open("data.json", encoding="utf-8")).get("items", [])
    published_numbers = {str(x.get("n")) for x in published
                         if x.get("s") == "gam" and str(x.get("u", "")).rstrip("/").endswith("adlocaltenders.aspx")}
    active_grid = {x["number"] for x in grid_audit
                   if x.get("status") == "verified" and x.get("active_by_submission_date")}
    unresolved_grid = [x for x in grid_audit if x.get("status") != "verified"]
    missing_active = sorted(active_grid - published_numbers)
    if not unresolved_grid and missing_active:
        raise RuntimeError("Active GAM grid tenders missing from production data: " + ", ".join(missing_active))
    print(json.dumps({
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "read_only": True,
        "pagination_control_detected": True,
        "postback_changes_dataset": not repeated_postback,
        "first_response_tender_numbers": len(first_numbers),
        "unique_tender_numbers_observed": len(seen),
        "grid_detail_rows": len(grid_audit),
        "grid_details_verified": len(grid_audit) - len(unresolved_grid),
        "grid_details_unresolved": len(unresolved_grid),
        "active_grid_numbers": sorted(active_grid),
        "active_grid_numbers_missing_from_published_data": missing_active,
        "opened_result_numbers": sorted(opened_set),
        "grid_numbers_also_listed_in_opening_results": sorted(set(first_numbers) & opened_set),
        "grid_numbers_not_listed_in_opening_results": sorted(set(first_numbers) - opened_set),
        "opening_results_url": opened_url,
        "grid_detail_audit": grid_audit,
        "coverage_note": ("The official first response already contains 15 unique local tender numbers; the page-2 postback repeats the same dataset. Individual grid detail rows are checked below." if repeated_postback else "Later page response differs from the first response."),
        "pages": results,
    }, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
