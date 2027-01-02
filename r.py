import asyncio
from playwright.async_api import async_playwright
U=["","us/","chollos/","tiendas-mas-baratas/","vpn/","antivirus/","sin-anuncios/","tarjetas-regalo/","guia/grand-theft-auto-vi/","juego/elden-ring/","quienes-somos/","de/","legal.html","estudio/gta-vi-gasolina/","juegos/"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for u in U:
            c=await b.new_context(viewport={"width":1280,"height":900}); g=await c.new_page()
            try:
                await g.goto("https://pillaojuegos.com/"+u,wait_until="load",timeout=60000); await g.wait_for_timeout(2500)
                r=await g.evaluate("""()=>{const i=[...document.images];const f=e=>{let q=e.closest('[class]:not(img)');return e.outerHTML.slice(0,150)+' «'+(q?q.className:'')+'»'};return {t:document.title.length,n:i.length,sin:i.filter(e=>!e.hasAttribute('alt')).map(f).slice(0,4),nsin:i.filter(e=>!e.hasAttribute('alt')).length,vac:i.filter(e=>e.getAttribute('alt')==='').length,ev:i.filter(e=>e.getAttribute('alt')==='').map(f).slice(0,2)}}""")
                print(u or '/',r)
            except Exception as e: print(u,'ERR',str(e)[:150])
            await c.close()
        await b.close()
asyncio.run(main())
