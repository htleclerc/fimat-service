import asyncio, sys
from playwright.async_api import async_playwright
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "captures"); os.makedirs(OUT, exist_ok=True)
URL="file://" + __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/preview2.html"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":1440,"height":900})
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
        await pg.goto(URL); await pg.wait_for_timeout(3800)
        await pg.screenshot(path=OUT+"/d0.png")
        info = await pg.evaluate("({sh:document.documentElement.scrollHeight, pin:document.querySelector('.rt').className, travel:window.__comp.travel, pinTop:document.querySelector('#prestations').getBoundingClientRect().top+scrollY, pinH:document.querySelector('#prestations').offsetHeight, pct:window.__comp.state.pct})")
        print(info)
        top=info['pinTop']
        ys=[900, top-300, top, top+info['travel']*0.5, top+info['travel'], top+info['pinH']-300, top+info['pinH']+500, top+info['pinH']+1300, top+info['pinH']+2300, top+info['pinH']+3300, info['sh']]
        for i,y in enumerate(ys):
            await pg.evaluate(f"window.scrollTo({{top:{int(y)},behavior:'instant'}})"); await pg.wait_for_timeout(700)
            await pg.screenshot(path=OUT+f"/d{i+1}.png")
        print("errors", errs); await b.close()
asyncio.run(main())
