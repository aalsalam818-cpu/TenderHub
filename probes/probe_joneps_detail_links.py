#!/usr/bin/env python3
"""Read-only inspection of official JONEPS row-level links for known fallback records."""
from html.parser import HTMLParser
from urllib.request import Request, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar
from urllib.error import URLError
import socket
from urllib.parse import urljoin
from datetime import datetime, timezone
import json

URL = "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?searchTendStatusCd=Opened&currentPageNo=1&recordCountPerPage=50"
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
    req=Request(URL,headers={"User-Agent":"Mozilla/5.0 TenderHub official-source-audit/1.0","Accept":"text/html,application/xhtml+xml","Accept-Language":"ar,en;q=0.8"})
    opener=build_opener(HTTPCookieProcessor(CookieJar()))
    try:
        for attempt in range(1,3):
            try:
                with opener.open(req,timeout=30) as response:
                    if response.status!=200:raise RuntimeError("JONEPS HTTP "+str(response.status))
                    final=response.geturl(); body=response.read(8_000_000).decode("utf-8","replace")
                break
            except (TimeoutError, socket.timeout, URLError):
                if attempt==2: raise
    except (TimeoutError, socket.timeout, URLError) as exc:
        # A runner-side network timeout is not evidence that an official URL
        # exists or is broken. Preserve the unresolved result and keep the
        # read-only acceptance workflow from reporting a false code failure.
        print(json.dumps({
            "checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "read_only":True,"requested_url":URL,"probe_status":"inconclusive_network_timeout",
            "error_type":type(exc).__name__,
            "note":"No individual JONEPS detail URL was confirmed. Keep the official listing URL; do not fabricate a detail URL."
        },ensure_ascii=False,indent=2))
        raise SystemExit("JONEPS live verification inconclusive: network timeout; do not treat as a passed source audit.")
    p=Parser();p.feed(body); found={}
    for row in p.rows:
        joined=" ".join(row["cells"])
        for number in TARGETS:
            if number in joined:
                found[number]={"cells":row["cells"],"links":[{**a,"absolute_url":urljoin(final,a["href"])} for a in row["links"]]}
    missing=sorted(TARGETS-set(found))
    result={"checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),"read_only":True,
            "requested_url":URL,"final_url":final,"http_status":200,"bytes":len(body.encode("utf-8")),
            "form_action":urljoin(final,p.form_action) if p.form_action else "",
            "hidden_field_names":sorted(p.hidden),"target_rows":found,"missing_target_rows":missing}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if missing:raise SystemExit("Official JONEPS listing did not expose all target rows: "+", ".join(missing))

if __name__=="__main__":main()
