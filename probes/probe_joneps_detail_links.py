#!/usr/bin/env python3
"""Read-only inspection of official JONEPS row-level links for known fallback records."""
from html.parser import HTMLParser
from urllib.request import Request, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar
from urllib.error import URLError
import socket
socket.setdefaulttimeout(3)
from urllib.parse import urljoin, urlsplit
import http.client, ssl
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


def fetch_pinned_ip(candidate_url, headers):
    """Try the same public HTTPS endpoint through each DNS-resolved IP, preserving TLS SNI and Host."""
    parts = urlsplit(candidate_url)
    host = parts.hostname
    if not host or parts.scheme != "https":
        raise RuntimeError("Pinned-IP fallback requires an HTTPS hostname")
    target = parts.path or "/"
    if parts.query:
        target += "?" + parts.query
    addresses = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
    errors = []
    for family, socktype, proto, _, sockaddr in addresses[:2]:
        raw = socket.socket(family, socktype, proto)
        try:
            raw.settimeout(2)
            raw.connect(sockaddr)
            tls = ssl.create_default_context().wrap_socket(raw, server_hostname=host)
            request_headers = {
                **headers,
                "Host": host,
                "Connection": "close",
                "Accept-Encoding": "identity",
            }
            request = "GET " + target + " HTTP/1.1\r\n" + "".join(
                key + ": " + value + "\r\n" for key, value in request_headers.items()
            ) + "\r\n"
            tls.sendall(request.encode("ascii"))
            response = http.client.HTTPResponse(tls)
            response.begin()
            status = response.status
            location = response.getheader("Location", "")
            body = response.read(8_000_000).decode("utf-8", "replace")
            response.close()
            if status == 200 and body:
                return candidate_url, status, body, {
                    "transport": "direct_tls_to_resolved_ip",
                    "ip": sockaddr[0],
                    "host": host,
                }
            errors.append({"ip": sockaddr[0], "status": status, "location": location[:240]})
        except Exception as exc:
            errors.append({"ip": sockaddr[0], "error_type": type(exc).__name__, "error": str(exc)[:180]})
            try:
                raw.close()
            except Exception:
                pass
    raise RuntimeError("Pinned-IP HTTPS attempts failed: " + json.dumps(errors, ensure_ascii=False)[:1200])

def main():
    opener=build_opener(HTTPCookieProcessor(CookieJar()))
    headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36","Accept":"text/html,application/xhtml+xml","Accept-Language":"ar,en-US;q=0.8,en;q=0.7","Accept-Encoding":"identity","Connection":"close"}
    last_error = None
    final = ""
    body = ""
    # Some JONEPS routes establish a session before the tender list can be read.
    # Bootstrap is best-effort only: a failed homepage must not block direct list probes.
    bootstrap = {"status":"not_attempted"}
    bootstrap_errors = []
    for bootstrap_url in ("https://www.joneps.gov.jo/pt/main.do", "https://www.joneps.gov.jo/"):
        try:
            req=Request(bootstrap_url,headers={**headers,"Referer":"https://www.joneps.gov.jo/"})
            with opener.open(req,timeout=2) as response:
                bootstrap={"url":bootstrap_url,"status":response.status,"final_url":response.geturl(),
                           "content_type":response.headers.get("Content-Type","")}
                response.read(256_000)
            break
        except Exception as exc:
            bootstrap_errors.append({"url":bootstrap_url,"error_type":type(exc).__name__,"error":str(exc)[:180]})
    if bootstrap_errors:
        bootstrap["attempt_errors"]=bootstrap_errors
    request_urls = [
        # Public listing routes independently visible on the official JONEPS site.
        "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=CM10000000",
        "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y&subMenuId=EP03010100&upperMenuId=EP03010000",
        URL,
        "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50",
        FALLBACK_URL,
        "https://joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y",
        "https://joneps.gov.jo/ep/invt/selectListTendInvitAL.do",
    ]
    endpoint_errors = []
    for candidate_url in request_urls:
        req=Request(candidate_url,headers={**headers,"Referer":"https://www.joneps.gov.jo/"})
        try:
            with opener.open(req,timeout=2) as response:
                if response.status!=200:
                    raise RuntimeError("JONEPS HTTP "+str(response.status))
                final=response.geturl()
                body=response.read(8_000_000).decode("utf-8","replace")
            last_error = None
            break
        except Exception as exc:
            last_error = exc
            endpoint_errors.append({"url":candidate_url,"error_type":type(exc).__name__,"error":str(exc)[:240]})
    transport = "urllib"
    pinned_ip_attempts = []
    if not body:
        # Alternate transport only: connect to DNS-resolved official host IPs while
        # preserving HTTPS certificate validation, SNI, and the original Host header.
        # This is a normal direct request; it does not use a proxy or bypass site controls.
        for candidate_url in (URL, "https://joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y"):
            try:
                final, status, body, diagnostic = fetch_pinned_ip(candidate_url, headers)
                pinned_ip_attempts.append(diagnostic)
                if status == 200 and body:
                    transport = diagnostic["transport"]
                    break
            except Exception as exc:
                pinned_ip_attempts.append({"url": candidate_url, "error_type": type(exc).__name__, "error": str(exc)[:900]})
    if not body:
        exc = last_error or RuntimeError("No JONEPS response body")
        print(json.dumps({
            "checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "read_only":True,"bootstrap":bootstrap,"requested_urls":request_urls,"probe_status":"inconclusive_network_or_http_error",
            "error_type":type(exc).__name__,"error":str(exc)[:400],"endpoint_errors":endpoint_errors,
            "pinned_ip_attempts":pinned_ip_attempts,
            "note":"Official JONEPS listing could not be reached after standard and direct-IP HTTPS attempts. Keep only the official list URL; do not fabricate detail URLs."
        },ensure_ascii=False,indent=2), flush=True)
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
            "requested_url":URL,"final_url":final,"http_status":200,"transport":transport,"bytes":len(body.encode("utf-8")),
            "form_action":urljoin(final,p.form_action) if p.form_action else "",
            "hidden_field_names":sorted(p.hidden),"target_rows":found,"missing_target_rows":missing,
            "target_rows_missing_detail_links":missing_detail_links}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if missing:raise SystemExit("Official JONEPS listing did not expose all target rows: "+", ".join(missing))
    if missing_detail_links:
        raise SystemExit("Official JONEPS target rows have no actionable detail link: "+", ".join(missing_detail_links))

if __name__=="__main__":main()
