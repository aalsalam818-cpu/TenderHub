import asyncio, json, re
from playwright.async_api import async_playwright

URL = "https://supplier.adgpg.gov.ae/pages/tender-list.html"

async def main():
    events = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
            locale="en-US",
        )
        page.on("request", lambda req: events.append({
            "kind":"request", "method":req.method, "url":req.url,
            "resource_type":req.resource_type
        }) if "adgpg.gov.ae" in req.url else None)
        page.on("response", lambda res: events.append({
            "kind":"response", "status":res.status, "url":res.url,
            "content_type":res.headers.get("content-type","")
        }) if "adgpg.gov.ae" in res.url else None)
        response = await page.goto(URL, wait_until="domcontentloaded", timeout=90000)
        await page.wait_for_timeout(12000)
        title = await page.title()
        body = await page.locator("body").inner_text(timeout=20000)
        links = await page.locator("a[href]").evaluate_all(
            "(els) => els.map(a => ({text:(a.innerText||'').trim(), href:a.href})).filter(x => x.text || /tender/i.test(x.href)).slice(0,100)"
        )
        cards = await page.locator("body").evaluate("""el => {
          const text = el.innerText || '';
          return text.split('\\n').map(x=>x.trim()).filter(Boolean)
            .filter(x=>/RFQ|RFI|Closing in|Tender Details|View details/i.test(x)).slice(0,160);
        }""")
        print("BROWSER_RESULT="+json.dumps({
            "navigation_status": response.status if response else None,
            "final_url": page.url, "title": title,
            "body_excerpt": body[:12000], "tender_related_lines": cards,
            "links": links, "network_events": events[:300],
        }, ensure_ascii=False))
        await browser.close()

asyncio.run(main())
