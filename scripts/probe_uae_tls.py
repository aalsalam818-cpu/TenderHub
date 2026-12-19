"""Read-only TLS diagnostics for UAE official procurement endpoints.

All requests keep certificate verification enabled. This script never disables
TLS verification and does not modify tender data.
"""
import json
import socket
import ssl
import subprocess
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlsplit

URLS = [
    "https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/",
    "https://www.mof.gov.ae/",
    "https://procurement.gov.ae/",
]
UA = "Mozilla/5.0 TenderHub public-source TLS diagnostic/1.0"

def urllib_check(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=20) as response:
            sample = response.read(2048)
            return {
                "ok": True,
                "status": response.status,
                "final_url": response.geturl(),
                "bytes_sampled": len(sample),
            }
    except Exception as exc:
        return {"ok": False, "error": type(exc).__name__, "message": str(exc)[:400]}

def curl_check(url):
    try:
        proc = subprocess.run([
            "curl", "-4", "-L", "--connect-timeout", "10", "--max-time", "20",
            "-sS", "-o", "/dev/null", "-w", "%{http_code} %{remote_ip} %{url_effective}",
            "-A", UA, url,
        ], capture_output=True, text=True, timeout=25)
        return {
            "ok": proc.returncode == 0,
            "exit_code": proc.returncode,
            "result": proc.stdout.strip(),
            "stderr": proc.stderr[:400],
        }
    except Exception as exc:
        return {"ok": False, "error": type(exc).__name__, "message": str(exc)[:400]}

def openssl_check(host):
    try:
        proc = subprocess.run([
            "openssl", "s_client", "-connect", host + ":443",
            "-servername", host, "-showcerts", "-verify_return_error",
        ], input="", capture_output=True, text=True, timeout=20)
        lines = [
            line.strip() for line in (proc.stdout + "\\n" + proc.stderr).splitlines()
            if any(token in line.lower() for token in (
                "verify return", "verify error", "verification", "issuer:",
                "subject=", "notbefore", "notafter", "connect:"
            ))
        ]
        return {"exit_code": proc.returncode, "diagnostics": lines[-30:]}
    except Exception as exc:
        return {"error": type(exc).__name__, "message": str(exc)[:400]}

def main():
    results = []
    for url in URLS:
        host = urlsplit(url).hostname
        results.append({
            "url": url,
            "host": host,
            "urllib": urllib_check(url),
            "curl": curl_check(url),
        })
    host = "mof.gov.ae"
    try:
        addresses = sorted({item[4][0] for item in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)})
    except Exception as exc:
        addresses = [type(exc).__name__ + ": " + str(exc)[:250]]
    print(json.dumps({
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "default_verify_paths": ssl.get_default_verify_paths()._asdict(),
        "dns_mof_gov_ae": addresses,
        "openssl_mof_gov_ae": openssl_check(host),
        "results": results,
    }, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
