#!/usr/bin/env python3
"""Read-only inspection of official JONEPS row-level links for known fallback records."""
from html.parser import HTMLParser
from urllib.request import Request, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar
from urllib.error import URLError
import socket
socket.setdefaulttimeout(12)
from urllib.parse import urljoin
from datetime import datetime, timezone
import json, time

URL = "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y"
FALLBACK_URL = "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do"
TARGETS = {"2026005156-00", "2026005120-00", "2026005146-00", "2026004729-01"}

class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows=[]; self.row=None; self.cell=None; self.anchor=None
        self.form_action=""; self.hidden={}
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="form": self.form_action=a.get("action","")
        elif tag=="input" and a.get("name") and a.get("type","").lower()=="hidden":
            self.hidden[a["name"]]=a.get("value","")
        elif tag=="tr":
            self.row={"cells":[],"links":[]}; self.rows.append(self.row)
        elif tag in ("td","th") and self.row is not None: self.cell=""
        elif tag=="a":
            self.anchor={k:a.get(k,"") for k in ("href","onclick","id","class","title")}
            self.anchor["text"]=""
    def handle_data(self,data):
        v=" ".join(data.split())
        if not v:return
        if self.cell is not None:self.cell=(self.cell+" "+v).strip()
        if self.anchor is not None:self.anchor["text"]=(self.anchor["text"]+" "+v).strip()
    def handle_endtag(self,tag):
        if tag in ("td","th") and self.cell is not None and self.row is not None:
            self.row["cells"].append(self.cell); self.cell=None
        elif tag=="a" and self.anchor is not None:
            if self.row is not None:self.row["links"].append(self.anchor)
            self.anchor=None
        elif tag=="tr": self.row=None

def main():
    opener=build_opener(HTTPCookieProcessor(CookieJar()))
    headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36","Accept":"text/html,application/xhtml+xml","Accept-Language":"ar,en-US;q=0.8,en;q=0.7","Accept-Encoding":"identity","Connection":"close"}
    last_error = None
    final = ""
    body = ""
    # Do not make the homepage a prerequisite: the previous live probe timed out
    # before creating a session. Try the official listing route directly on both
    # canonical hostnames, with and without its menu query parameters.
    bootstrap = {"url":"https://www.joneps.gov.jo/","status":"skipped",
                 "reason":"direct official listing endpoints are probed independently"}
    request_urls = [
        # Public listing routes independently visible on the official JONEPS site.
        "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=CM10000000",
        "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y&subMenuId=EP03010100&upperMenuId=EP03010000",
        URL,
        FALLBACK_URL,
        "https://joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y",
        "https://joneps.gov.jo/ep/invt/selectListTendInvitAL.do",
    ]
    endpoint_errors = []
    for candidate_url in request_urls:
        req=Request(candidate_url,headers={**headers,"Referer":"https://www.joneps.gov.jo/"})
        try:
            with opener.open(req,timeout=5) as response:
                if response.status!=200:
                    raise RuntimeError("JONEPS HTTP "+str(response.status))
                final=response.geturl()
                body=response.read(8_000_000).decode("utf-8","replace")
            last_error = None
            break
        except Exception as exc:
            last_error = exc
            endpoint_errors.append({"url":candidate_url,"error_type":type(exc).__name__,"error":str(exc)[:240]})
    if not body:
        exc = last_error or RuntimeError("No JONEPS response body")
        print(json.dumps({
            "checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "read_only":True,"bootstrap":bootstrap,"requested_urls":request_urls,"probe_status":"inconclusive_network_or_http_error",
            "error_type":type(exc).__name__,"error":str(exc)[:400],"endpoint_errors":endpoint_errors,
            "note":"Official JONEPS listing could not be reached after bounded retries. Keep only the official list URL; do not fabricate detail URLs."
        },ensure_ascii=False,indent=2))
        raise SystemExit("JONEPS live verification inconclusive: "+type(exc).__name__+".")
    p=Parser();p.feed(body); found={}
    for row in p.rows:
        joined=" ".join(row["cells"])
        for number in TARGETS:
            if number in joined:
                found[number]={"cells":row["cells"],"links":[{**a,"absolute_url":urljoin(final,a["href"])} for a in row["links"]]}
    missing=sorted(TARGETS-set(found))
    missing_detail_links=sorted(
        number for number,row in found.items()
        if not any((link.get("href") and link.get("href") not in {"#", "javascript:void(0)"})
                   or link.get("onclick") for link in row.get("links", []))
    )
    result={"checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),"read_only":True,
            "requested_url":URL,"final_url":final,"http_status":200,"bytes":len(body.encode("utf-8")),
            "form_action":urljoin(final,p.form_action) if p.form_action else "",
            "hidden_field_names":sorted(p.hidden),"target_rows":found,"missing_target_rows":missing,
            "target_rows_missing_detail_links":missing_detail_links}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if missing:raise SystemExit("Official JONEPS listing did not expose all target rows: "+", ".join(missing))
    if missing_detail_links:
        raise SystemExit("Official JONEPS target rows have no actionable detail link: "+", ".join(missing_detail_links))

if __name__=="__main__":main()
