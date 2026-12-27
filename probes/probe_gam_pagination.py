"""Read-only pagination verification for Greater Amman local tender listings."""
from html.parser import HTMLParser
from urllib.request import Request, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar
from urllib.parse import urlencode, urljoin
from datetime import datetime, timezone, date
import json, re, html as html_lib

URL = "https://www.gamtenders.gov.jo/adlocaltenders.aspx"
OPEN_URL = "https://www.gamtenders.gov.jo/adopenloctenders.aspx"

def async_postback_config(html):
    match = re.search(
        r"""(?:Sys\.)?WebForms\.PageRequestManager\._initialize\(\s*['"]([^'"]+)['"]\s*,\s*['"]([^'"]+)['"]""",
        html,
        re.S,
    )
    if not match:
        # GAM can render a classic WebForms form with no UpdatePanel.
        # Return None so pagination uses a normal __EVENTTARGET postback.
        return None
    manager_id = match.group(1)
    init_tail = html[match.end():match.end() + 12000]
    panel_match = re.search(r"""['"]t([^'"]*UpdatePanel[^'"]*)['"]""", init_tail, re.I)
    if not panel_match:
        return None
    return manager_id, panel_match.group(1)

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
            # Match browser form submission: do not submit every inactive
            # submit/button/reset/image control with the GridView postback.
            input_type = (a.get("type") or "text").lower()
            if input_type not in {"submit", "button", "reset", "image"}:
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

def fetch(fields=None, request_url=URL, referer=URL, async_target=None, async_config=None):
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
        if not async_config:
            raise RuntimeError("GAM pagination: async postback configuration unavailable")
        manager_id, panel_id = async_config
        fields[manager_id] = panel_id + "|" + async_target
        fields["__ASYNCPOST"] = "true"
        body = urlencode(fields).encode("utf-8")
        headers["X-MicrosoftAjax"] = "Delta=true"
        headers["X-Requested-With"] = "XMLHttpRequest"
        headers["Accept"] = "*/*"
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
    async_config = async_postback_config(first_html)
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
        parsed, numbers, _, response_url = fetch(fields, request_url=postback_url, referer=first_url, async_target=(target if async_config else None), async_config=async_config)
        overlap = sorted(seen.intersection(numbers))
        results.append({"page": page_no, "url": response_url, "numbers": numbers, "count": len(numbers),
                        "overlap_with_previous_pages": overlap, "tender_rows": tender_rows(parsed)})
        seen.update(numbers)
    later_pages = [x for x in results if x["page"] > 1]
    if not later_pages or not any(x["count"] for x in later_pages):
        raise RuntimeError("GAM pagination controls did not return tender records on later pages")
    repeated_postback = bool(later_pages) and all(x["numbers"] == first_numbers for x in later_pages)
    if repeated_postback:
        raise RuntimeError("GAM pagination postback repeated the first page; later-page coverage is unverified. " + json.dumps({"postback_url": postback_url, "first_url": first_url, "targets": page_targets, "results": results}, ensure_ascii=False))

    # Reconcile the official 15-row grid against the live production adapter
    # and the authority's official opening-results list. Do not infer deadlines
    # from document-sale dates or scrape ASP.NET hidden-field deltas as page text.
    import importlib.util
    spec = importlib.util.spec_from_file_location("tender_feed", "scripts/fetch_ted.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    live_records = module.greater_ammam()
    live_by_number = {str(x.get("n")): x for x in live_records}
    published = json.load(open("data.json", encoding="utf-8")).get("items", [])
    published_numbers = {str(x.get("n")) for x in published
                         if x.get("s") == "gam" and str(x.get("u", "")).rstrip("/").endswith("adlocaltenders.aspx")}
    grid_audit = []
    for row in tender_rows(first):
        number = row["number"]
        live = live_by_number.get(number)
        if live:
            grid_audit.append({
                "number": number, "status": "verified_by_live_production_adapter",
                "submission_deadline": live.get("e"),
                "submission_cutoff_amman": live.get("ct"),
                "document_sale_deadline": live.get("q"),
                "published_in_snapshot": number in published_numbers,
            })
        elif number in opened_set:
            grid_audit.append({
                "number": number, "status": "present_in_official_opening_results",
                "note": "Not in current live-adapter results; opening-results listing found. Do not republish as active without further status verification."
            })
        else:
            grid_audit.append({
                "number": number, "status": "unresolved",
                "note": "Not returned by the live production adapter and not found in the official opening-results list; deadline/status remains unverified."
            })
    active_grid = set(live_by_number)
    unresolved_grid = [x for x in grid_audit if x["status"] == "unresolved"]
    # Resolve grid-only rows through their own official WebForms detail postback.
    # The grid's document-sale date is not a submission deadline.
    unresolved_details = []
    row_by_number = {row["number"]: row for row in tender_rows(first)}
    for item in unresolved_grid:
        row = row_by_number.get(item["number"], {})
        detail_link = next((link for link in row.get("links", [])
                            if re.search(r"GVtenders(?:\$|_)ctl\d+(?:\$|_)lnkdetails", link.get("id", ""))), None)
        if not detail_link:
            unresolved_details.append({"number": item["number"], "status": "detail_link_missing"})
            continue
        target_match = re.search(r"__doPostBack\('([^']+)','([^']*)'\)", detail_link.get("href", ""))
        target = target_match.group(1) if target_match else detail_link.get("id", "").replace("_", "$")
        argument = target_match.group(2) if target_match else ""
        detail_fields = dict(first.fields)
        detail_fields.update({"__EVENTTARGET": target, "__EVENTARGUMENT": argument})
        try:
            detail_page, _, detail_html, detail_response_url = fetch(
                detail_fields, request_url=postback_url, referer=first_url,
                async_target=(target if async_config else None), async_config=async_config,
            )
            if async_config:
                if "|updatePanel|" not in detail_html:
                    raise RuntimeError("GAM AJAX detail response contained no UpdatePanel")
                detail_html = module.gam_extract_update_panels(detail_html)
                detail_page = Page()
                detail_page.feed(detail_html)
            detail_text = " ".join(detail_page.text)
            normalized = detail_text.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789"))
            pos = normalized.find(item["number"])
            excerpt = normalized[max(0, pos-250):pos+2600] if pos >= 0 else normalized[:1800]
            deadline = re.search(
                r"آخر\s*موعد\s*لإيداع\s*العروض\s*[:：]?\s*(\d{1,2}/\d{1,2}/20\d{2})(?:\s*الساعة\s*(\d{1,2}:\d{2}(?::\d{2})?))?",
                normalized,
            )
            unresolved_details.append({
                "number": item["number"],
                "status": "official_submission_deadline_verified" if deadline and pos >= 0 else "official_detail_opened_deadline_unverified",
                "response_url": detail_response_url,
                "submission_deadline": deadline.group(1) if deadline else None,
                "submission_time": deadline.group(2) if deadline else None,
                "detail_excerpt": excerpt[:2200],
            })
        except Exception as exc:
            unresolved_details.append({"number": item["number"], "status": "detail_postback_failed",
                                       "error": type(exc).__name__ + ": " + str(exc)[:250]})
    opening_result_grid = [x for x in grid_audit if x["status"] == "present_in_official_opening_results"]
    missing_active = sorted(active_grid - published_numbers)
    if missing_active:
        raise RuntimeError("Active GAM adapter tenders missing from production data: " + ", ".join(missing_active))
    audit_report = {
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "read_only": True,
        "pagination_control_detected": True,
        "postback_changes_dataset": not repeated_postback,
        "first_response_tender_numbers": len(first_numbers),
        "unique_tender_numbers_observed": len(seen),
        "grid_detail_rows": len(grid_audit),
        "grid_rows_matched_to_live_adapter": len(grid_audit) - len(opening_result_grid) - len(unresolved_grid),
        "grid_rows_found_in_opening_results": len(opening_result_grid),
        "grid_details_verified": sum(1 for x in grid_audit if x["status"] == "verified_by_live_production_adapter"),
        "grid_details_unresolved": len(unresolved_grid),
        "live_adapter_record_count": len(live_records),
        "active_grid_numbers": sorted(active_grid),
        "active_grid_numbers_missing_from_published_data": missing_active,
        "opened_result_numbers": sorted(opened_set),
        "grid_numbers_also_listed_in_opening_results": sorted(set(first_numbers) & opened_set),
        "grid_numbers_not_listed_in_opening_results": sorted(set(first_numbers) - opened_set),
        "opening_results_grid_numbers": sorted(x["number"] for x in opening_result_grid),
        "unresolved_grid_numbers": sorted(x["number"] for x in unresolved_grid),
        "opening_results_url": opened_url,
        "grid_detail_audit": grid_audit,
        "unresolved_detail_postbacks": unresolved_details,
        "coverage_note": "The official grid contains 15 tender numbers. Reconciled against live adapter records and the official opening-results list; unresolved numbers remain excluded from any inferred active status.",
        "pages": results,
    }
    print(json.dumps(audit_report, ensure_ascii=False, indent=2))
    if unresolved_grid or unresolved_details:
        raise RuntimeError(
            "GAM pagination acceptance blocked: grid rows remain outside the verified live adapter "
            "or official opening-results reconciliation; unresolved detail outcomes: "
            + json.dumps(unresolved_details, ensure_ascii=False)
        )

if __name__ == "__main__":
    main()
