import asyncio, json
from playwright.async_api import async_playwright

URL = "https://supplier.adgpg.gov.ae/pages/tender-list.html"
ASSETS = [
    "https://supplier.adgpg.gov.ae/assets/js/page.tenderlist.js",
    "https://supplier.adgpg.gov.ae/assets/js/common.store.js",
    "https://supplier.adgpg.gov.ae/assets/js/helper.js",
]

async def main():
    events, console_errors = [], []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, args=['--disable-blink-features=AutomationControlled'])
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/161.0.0.0 Safari/537.36",
            locale="en-US",
            extra_http_headers={
                "sec-ch-ua": '"Google Chrome";v="161", "Chromium";v="161", "Not A(Brand";v="99"',
                "sec-ch-ua-mobile": "?0",
                "sec-ch-ua-platform": '"Linux"',
            },
        )
        await context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
        page = await context.new_page()
        page.on("console", lambda msg: console_errors.append({"type": msg.type, "text": msg.text[:2000]}) if msg.type == "error" else None)
        page.on("pageerror", lambda err: console_errors.append({"type":"pageerror","text":str(err)[:2000]}))
        page.on("request", lambda req: events.append({
            "kind":"request","method":req.method,"url":req.url,
            "resource_type":req.resource_type,"post_data":(req.post_data or "")[:4000],
            "headers":{k:v for k,v in req.headers.items() if k.lower() in ("origin","referer","content-type","accept","sec-fetch-site","sec-fetch-mode","sec-fetch-dest","user-agent","sec-ch-ua")}
        }) if "adgpg.gov.ae" in req.url else None)
        page.on("requestfinished", lambda req: events.append({
            "kind":"requestfinished","method":req.method,"url":req.url
        }) if "adgpg.gov.ae" in req.url else None)
        page.on("requestfailed", lambda req: events.append({
            "kind":"requestfailed","method":req.method,"url":req.url,
            "failure":req.failure
        }) if "adgpg.gov.ae" in req.url else None)

        async def capture_response(res):
            if "adgpg.gov.ae" not in res.url:
                return
            item={"kind":"response","status":res.status,"url":res.url,
                  "content_type":res.headers.get("content-type",""),
                  "headers":{k:v for k,v in res.headers.items() if k.lower() in ("access-control-allow-origin","server","via","content-type","location")}}
            if "/SCAPI/" in res.url or "/assets/js/" in res.url:
                try: item["body"]=(await res.text())[:180000]
                except Exception as e: item["body_error"]=str(e)
            events.append(item)
        page.on("response", lambda res: asyncio.create_task(capture_response(res)))

        response=await page.goto(URL,wait_until="domcontentloaded",timeout=90000)
        await page.wait_for_timeout(60000)
        asset_findings=[]
        tokens=["SCAPI","Tender/List","Tender/Details","fetch(","axios","XMLHttpRequest","POST","status","offset","limit","TenderCount","TenderList"]
        for event in events:
            if event.get("kind") != "response" or "/assets/js/" not in event.get("url","") or "body" not in event:
                continue
            txt=event["body"]
            snippets=[]
            for token in tokens:
                start=0
                while len(snippets)<80:
                    i=txt.lower().find(token.lower(),start)
                    if i<0: break
                    snippets.append({"token":token,"snippet":txt[max(0,i-220):min(len(txt),i+420)]})
                    start=i+len(token)
            asset_findings.append({"url":event["url"],"status":event["status"],"length":len(txt),"snippets":snippets})
        title=await page.title()
        body=await page.locator("body").inner_text(timeout=20000)
        compact_assets = [
            {
                "url": item["url"], "status": item["status"], "length": item["length"],
                "snippets": [
                    {"token": hit["token"], "snippet": hit["snippet"][:320]}
                    for hit in item["snippets"][:14]
                ],
            }
            for item in asset_findings
        ]
        api_events = []
        for event in events:
            if "/SCAPI/" in event.get("url", ""):
                clean = {k: v for k, v in event.items() if k != "body"}
                if event.get("body"):
                    clean["body_excerpt"] = event["body"][:3000]
                api_events.append(clean)
        network_summary = [
            {k: v for k, v in event.items() if k != "body"}
            for event in events[:120]
        ]
        print("BROWSER_RESULT="+json.dumps({
            "navigation_status":response.status if response else None,
            "final_url":page.url,"title":title,"body_excerpt":body[:4000],
            "api_events":api_events,"network_events":network_summary,
            "console_errors":console_errors[:20],"asset_findings":compact_assets
        },ensure_ascii=False), flush=True)
        await browser.close()

asyncio.run(main())
