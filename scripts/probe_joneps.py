"""Read-only probe of Jordan's official JONEPS public tender listing."""
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from datetime import datetime, timezone
import json
import re
import subprocess

URL = "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do"


class Probe(HTMLParser):
    def __init__(self, base_url=URL):
        super().__init__()
        self.base_url = base_url
        self.rows = []
        self.row = None
        self.cell = None
        self.anchor = None
        self.links = []
        self.forms = []
        self.controls = []
        self.scripts = []
        self.in_script = False
        self.script_text = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "tr":
            self.row = {"cells": []}
            self.rows.append(self.row)
        elif tag in ("td", "th") and self.row is not None:
            self.cell = {"text": "", "links": []}
            self.row["cells"].append(self.cell)
        elif tag == "a":
            self.anchor = {"href": a.get("href", ""), "text": ""}
        elif tag == "form":
            self.forms.append({
                "action": urljoin(self.base_url, a.get("action", "")),
                "method": a.get("method", "GET"),
            })
        elif tag in ("input", "select", "button"):
            self.controls.append({
                "tag": tag,
                **{k: a.get(k, "") for k in (
                    "name", "id", "type", "value", "onclick", "onchange"
                )},
            })
        elif tag == "script":
            self.in_script = True
            self.script_text = ""
            if a.get("src"):
                self.scripts.append(urljoin(self.base_url, a["src"]))

    def handle_data(self, data):
        value = " ".join(data.split())
        if self.in_script:
            self.script_text += data
        if value and self.cell is not None:
            self.cell["text"] = (self.cell["text"] + " " + value).strip()
        if value and self.anchor is not None:
            self.anchor["text"] = (self.anchor["text"] + " " + value).strip()

    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            if self.anchor["href"]:
                self.links.append(self.anchor)
                if self.cell is not None:
                    self.cell["links"].append(self.anchor)
            self.anchor = None
        elif tag in ("td", "th"):
            self.cell = None
        elif tag == "tr":
            self.row = None
        elif tag == "script":
            if self.script_text.strip():
                self.scripts.append({"inline": self.script_text[:20000]})
            self.in_script = False
            self.script_text = ""


def main():
    # Control request: determine whether the runner can reach an unrelated
    # public HTTPS host before attributing the JONEPS timeout to that host.
    baseline = subprocess.run([
        "curl", "-4", "-L", "--connect-timeout", "5", "--max-time", "8",
        "-sS", "-o", "/dev/null", "-w", "%{http_code} %{remote_ip}",
        "https://example.com",
    ], capture_output=True, text=True, timeout=10)
    runner_baseline = {
        "url": "https://example.com",
        "curl_exit_code": baseline.returncode,
        "http_status_and_remote_ip": baseline.stdout.strip(),
        "stderr": baseline.stderr[:300],
    }
    # Read-only transport diagnostics: test plain HTTP without following redirects
    # and IPv6 HTTPS separately, so a timeout can be localized by transport.
    transport_probes = []
    for label, command in [
        ("http_no_redirect", [
            "curl", "-4", "--max-redirs", "0", "--connect-timeout", "5",
            "--max-time", "8", "-sS", "-D", "-", "-o", "/dev/null",
            "-w", "\\nHTTP:%{http_code} REMOTE:%{remote_ip}",
            "http://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do",
        ]),
        ("https_ipv6", [
            "curl", "-6", "-I", "--connect-timeout", "5", "--max-time", "8",
            "-sS", "-o", "/dev/null", "-w", "HTTP:%{http_code} REMOTE:%{remote_ip}",
            URL,
        ]),
    ]:
        try:
            check = subprocess.run(command, capture_output=True, text=True, timeout=10)
            transport_probes.append({
                "label": label,
                "curl_exit_code": check.returncode,
                "stdout": check.stdout[:1000],
                "stderr": check.stderr[:300],
            })
        except Exception as exc:
            transport_probes.append({"label": label, "error": type(exc).__name__, "message": str(exc)[:200]})
    body = None
    status = 0
    final = ""
    attempts = []
    # Probe only the official JONEPS public listing.
    candidates = [
        # Government Tenders Department (GTD) publishes a separate public
        # central-tenders listing and downloadable notices. Test this official
        # alternative first; it is not a substitute for all JONEPS tenders.
        "https://www.gtd.gov.jo/AR/modules/TendersUnderOffering",
        "https://gtd.gov.jo/AR/Modules/TendersUnderOffering",
        URL + "?searchTendStatusCd=Opened",
        URL,
        "https://joneps.gov.jo/ep/invt/selectListTendInvitAL.do?searchTendStatusCd=Opened",
        "https://www.joneps.gov.jo/pt/main.do",
        "https://joneps.gov.jo/pt/main.do",
        "https://www.joneps.gov.jo/",
        "https://joneps.gov.jo/",
    ]
    for candidate in candidates:
        try:
            command = [
                "curl", "-4", "-L", "--connect-timeout", "8",
                "--max-time", "12", "-sS",
                "-A", "Mozilla/5.0 TenderHub public listing",
                "-H", "Accept: text/html,application/xhtml+xml",
                "-w",
                "\\n__STATUS__:%{http_code}\\n__FINAL__:%{url_effective}",
                candidate,
            ]
            proc = subprocess.run(
                command, capture_output=True, text=True, timeout=16
            )
            dns_fallback = None
            if proc.returncode in (6, 28):
                host = urlsplit(candidate).hostname
                doh_url = (
                    "https://cloudflare-dns.com/dns-query?name="
                    + host + "&type=A"
                )
                doh = subprocess.run([
                    "curl", "-4", "-sS", "--connect-timeout", "5",
                    "--max-time", "8",
                    "--resolve", "cloudflare-dns.com:443:1.1.1.1",
                    "-H", "accept: application/dns-json", doh_url,
                ], capture_output=True, text=True, timeout=10)
                addresses = []
                if doh.returncode == 0:
                    try:
                        answers = json.loads(doh.stdout).get("Answer", [])
                        addresses = [
                            item["data"] for item in answers
                            if item.get("type") == 1 and item.get("data")
                        ]
                    except (ValueError, TypeError, KeyError):
                        addresses = []
                for address in addresses[:1]:
                    retry = [
                        "curl", "-4", "-L", "--connect-timeout", "8",
                        "--max-time", "12", "-sS",
                        "--resolve", f"{host}:443:{address}",
                        "-A", "Mozilla/5.0 TenderHub public listing",
                        "-H", "Accept: text/html,application/xhtml+xml",
                        "-w",
                        "\\n__STATUS__:%{http_code}\\n__FINAL__:%{url_effective}",
                        candidate,
                    ]
                    retried = subprocess.run(
                        retry, capture_output=True, text=True, timeout=16
                    )
                    dns_fallback = {
                        "resolver": "Cloudflare DNS-over-HTTPS",
                        "resolved_ipv4": address,
                        "retry_forced_ipv4": True,
                        "curl_exit_code": retried.returncode,
                        "stderr": retried.stderr[:300],
                    }
                    if retried.returncode == 0:
                        proc = retried
                        break
                if dns_fallback is None:
                    dns_fallback = {
                        "resolver": "Cloudflare DNS-over-HTTPS",
                        "curl_exit_code": doh.returncode,
                        "stderr": doh.stderr[:300],
                        "error": "Could not resolve target using fallback DNS",
                    }
            raw = proc.stdout
            marker = re.search(
                r"\n__STATUS__:(\d+)\n__FINAL__:(.*)$", raw
            )
            diagnostic = {
                "url": candidate,
                "curl_exit_code": proc.returncode,
                "stderr": proc.stderr[:500],
                "dns_fallback": dns_fallback,
            }
            if marker:
                status = int(marker.group(1))
                final = marker.group(2).strip()
                body = raw[:marker.start()]
                diagnostic.update({
                    "status": status,
                    "bytes": len(body.encode("utf-8")),
                    "final_url": final,
                })
                attempts.append(diagnostic)
                if status == 200 and body:
                    candidate_parser = Probe(candidate)
                    candidate_parser.feed(body)
                    candidate_rows = [
                        row for row in candidate_parser.rows
                        if any(cell["text"] for cell in row["cells"])
                    ]
                    diagnostic["nonempty_table_rows"] = len(candidate_rows)
                    if candidate_rows:
                        break
            else:
                diagnostic["stdout_bytes"] = len(raw.encode("utf-8"))
                diagnostic["error"] = "No HTTP status marker"
                attempts.append(diagnostic)
        except Exception as exc:
            attempts.append({
                "url": candidate,
                "error": type(exc).__name__,
                "message": str(exc)[:250],
            })

    if not body:
        print(json.dumps({
            "source": "Jordan JONEPS",
            "runner_baseline": runner_baseline,
            "transport_probes": transport_probes,
            "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "attempts": attempts,
        }, ensure_ascii=False, indent=2))
        raise SystemExit("JONEPS unreachable from GitHub Actions runner after DNS fallback")

    parser = Probe(final)
    parser.feed(body)
    rows = [
        row for row in parser.rows
        if any(cell["text"] for cell in row["cells"])
    ]
    samples = []
    for row in rows:
        cells = [cell["text"] for cell in row["cells"]]
        if cells:
            samples.append({
                "cells": cells,
                "links": [
                    link for cell in row["cells"] for link in cell["links"]
                ],
            })
    pagination = [
        link for link in parser.links
        if re.search(
            r"page|paging|first|next|last|selectListTendInvit",
            link["href"], re.I
        )
    ]
    title_match = re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S)
    result = {
        "runner_baseline": runner_baseline,
        "transport_probes": transport_probes,
        "source": (
            "Jordan JONEPS official public tender list"
            if "joneps.gov.jo" in final
            else "Jordan Government Tenders Department official under-offering list"
        ),
        "url": final,
        "final_url": final,
        "http_status": status,
        "connection_attempts": attempts,
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "html_bytes": len(body.encode("utf-8")),
        "page_title": title_match.group(1).strip() if title_match else "",
        "nonempty_table_rows": len(rows),
        "sample_rows": samples[:15],
        "forms": parser.forms[:30],
        "controls": parser.controls[:120],
        "pagination_links": pagination[:60],
        "links": parser.links[:100],
        "scripts": parser.scripts[:50],
        "result_count_hints": re.findall(
            r".{0,50}(?:نتائج|results|الصفحة).{0,80}", body, re.I
        )[:20],
        "detail_link_candidates": [
            link for link in parser.links
            if any(
                token in (link["href"] + " " + link["text"]).lower()
                for token in ("tend", "invit", "detail", "view")
            )
        ][:80],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if status != 200 or not rows:
        raise SystemExit(
            "JONEPS public listing did not expose parseable table rows."
        )


if __name__ == "__main__":
    main()
