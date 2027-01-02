import asyncio,subprocess,time
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8099','-d','/tmp/w/_site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for n,u,w in [('port','',390),('rank','tiendas-mas-baratas/',390),('rankd','tiendas-mas-baratas/',1280),('it','it/tiendas-mas-baratas/',390),('chol','chollos/',390)]:
            c=await b.new_context(viewport={"width":w,"height":844}); g=await c.new_page(); er=[]
            g.on('pageerror',lambda e:er.append(str(e)[:120]))
            await g.goto("http://127.0.0.1:8099/"+u,wait_until="load"); await g.wait_for_timeout(1500)
            r=await g.evaluate("()=>{const i=[...document.images];return [document.title,i.length,i.filter(e=>!e.hasAttribute('alt')).length,i.filter(e=>e.getAttribute('alt')==='').length,i.filter(e=>!e.getAttribute('alt')).slice(0,3).map(e=>e.outerHTML.slice(0,160))]}")
            print(n,r,er[:3]); await g.screenshot(path=f'{n}.png',full_page=False); 
            if n.startswith('rank'): 
                await g.evaluate("()=>document.querySelector('.rank').scrollIntoView()"); await g.wait_for_timeout(400); await g.screenshot(path=f'{n}2.png')
            await c.close()
        await b.close()
asyncio.run(main()); srv.kill()
