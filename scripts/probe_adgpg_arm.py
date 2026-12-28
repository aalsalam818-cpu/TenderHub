import json, urllib.request, urllib.error, time

url = "https://www.adgpg.gov.ae/SCAPI/ADGEs/AlMaqtaa/Tender/List"
body = b"status=OPEN&offset=0&limit=10&Category=&Entity=&Sorting=LAST_CREATED&DueDate=&Name="
headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/161.0.0.0 Safari/537.36",
    "Accept": "*/*",
    "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
    "Origin": "https://supplier.adgpg.gov.ae",
    "Referer": "https://supplier.adgpg.gov.ae/",
    "Sec-Fetch-Site": "cross-site",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Dest": "empty",
    "sec-ch-ua": '"Google Chrome";v="161", "Chromium";v="161", "Not A(Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Linux"',
}
req = urllib.request.Request(url, data=body, headers=headers, method="POST")
started = time.monotonic()
try:
    with urllib.request.urlopen(req, timeout=25) as response:
        raw = response.read(1_000_000).decode("utf-8", "replace")
        try: payload = json.loads(raw)
        except Exception: payload = raw[:2000]
        print("ARM_API_RESULT="+json.dumps({
            "status": response.status, "content_type": response.headers.get("Content-Type"),
            "elapsed": round(time.monotonic()-started,2), "payload": payload
        },ensure_ascii=False), flush=True)
except Exception as exc:
    print("ARM_API_RESULT="+json.dumps({
        "error": type(exc).__name__, "message": str(exc),
        "elapsed": round(time.monotonic()-started,2)
    },ensure_ascii=False), flush=True)
    raise
