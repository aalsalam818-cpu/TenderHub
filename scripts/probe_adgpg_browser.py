import asyncio, json, re
from playwright.async_api import async_playwright

URL = "https://supplier.adgpg.gov.ae/pages/tender-list.html"
ASSETS = [
    "https://supplier.adgpg.gov.ae/assets/js/page.tenderlist.js",
    "https://supplier.adgpg.gov.ae/assets/js/common.store.js",
    "https://supplier.adgpg.gov.ae/assets/js/helper.js",
]

async def main():
    events = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
            locale="en-US",
        )
        page = await context.new_page()
        page.on("request", lambda req: events.append({
            "kind": "request", "method": req.method, "url": req.url,
            "resource_type": req.resource_type,
            "post_data": (req.post_data or "")[:4000]
        }) if "adgpg.gov.ae" in req.url else None)
        page.on("requestfailed", lambda req: events.append({
            "kind": "requestfailed", "method": req.method, "url": req.url,
            "failure": req.failure, "post_data": (req.post_data or "")[:4000]
        }) if "adgpg.gov.ae" in req.url else None)

        async def capture_response(res):
            if "adgpg.gov.ae" not in res.url:
                return
            item = {"kind": "response", "status": res.status, "url": res.url,
                    "content_type": res.headers.get("content-type", "")}
            if "/SCAPI/" in res.url:
                try:
                    item["body"] = (await res.text())[:12000]
                except Exception as e:
                    item["body_error"] = str(e)
            events.append(item)
        page.on("response", lambda res: asyncio.create_task(capture_response(res)))

        response = await page.goto(URL, wait_until="domcontentloaded", timeout=90000)
        await page.wait_for_timeout(18000)

        asset_findings = []
        for asset in ASSETS:
            try:
                res = await context.request.get(asset, timeout=30000)
                txt = await res.text()
                matches = []
                for pat in [r".{0,180}(?:SCAPI|Tender/List|Tender/Details|fetch\\(|axios|XMLHttpRequest|POST).{0,260}"]:
                    matches += re.findall(pat, txt, flags=re.I | re.S)
                asset_findings.append({"url": asset, "status": res.status,
                                       "length": len(txt), "matches": matches[:50]})
            except Exception as e:
                asset_findings.append({"url": asset, "error": str(e)})

        title = await page.title()
        body = await page.locator("body").inner_text(timeout=20000)
        print("BROWSER_RESULT=" + json.dumps({
            "navigation_status": response.status if response else None,
            "final_url": page.url, "title": title, "body_excerpt": body[:12000],
            "network_events": events[:400], "asset_findings": asset_findings,
        }, ensure_ascii=False))
        await browser.close()

asyncio.run(main())
