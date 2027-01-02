import asyncio,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"],proxy={"server":os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")} if (os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")) else None)
        g=await b.new_page(); 
        try:
            r=await g.goto("https://pillaojuegos.com/quienes-somos/",timeout=40000); print(r.status if r else None)
        except Exception as e: print(str(e)[:300])
        print(await g.title(), (await g.inner_text("body"))[:300]); await b.close()
asyncio.run(main())
