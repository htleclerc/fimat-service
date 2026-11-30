import asyncio
from playwright.async_api import async_playwright
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "captures"); os.makedirs(OUT, exist_ok=True)
URL="file://" + __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/preview2.html"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        errs=[]
        # interactions on desktop
        pg = await b.new_page(viewport={"width":1440,"height":900}); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(3400)
        await pg.mouse.move(900,200)
        for y in range(110,900,50):
            await pg.mouse.move(20,y,steps=12); await pg.mouse.move(1420,y+25,steps=12)
        await pg.wait_for_timeout(600)
        print("pct after full wipe", await pg.evaluate("window.__comp.state.pct"))
        await pg.mouse.move(1000,300); await pg.wait_for_timeout(700)
        await pg.screenshot(path=OUT+"/i_clean.png")
        await pg.click("text=Réembuer"); await pg.wait_for_timeout(400); print("pct after refog", await pg.evaluate("window.__comp.state.pct"))
        await pg.wait_for_timeout(2600); print("pct after auto", await pg.evaluate("window.__comp.state.pct"))
        await pg.mouse.move(1000,420,steps=8); await pg.wait_for_timeout(500)
        await pg.screenshot(path=OUT+"/i_hero.png")
        await pg.evaluate("document.querySelector('#devis').scrollIntoView({behavior:'instant'})"); await pg.wait_for_timeout(600)
        await pg.click("text=Un syndic"); await pg.click("button:has-text('Copropriété')"); await pg.click("text=Chaque semaine"); await pg.wait_for_timeout(700)
        await pg.screenshot(path=OUT+"/i_devis.png")
        await pg.evaluate("document.querySelector('#engagements').scrollIntoView({behavior:'instant'})"); await pg.wait_for_timeout(500)
        await pg.mouse.move(980,420,steps=6); await pg.wait_for_timeout(900)
        await pg.screenshot(path=OUT+"/i_eng.png")
        # flat (overview-like) tall viewport
        tl = await b.new_page(viewport={"width":1440,"height":6400}); tl.on("pageerror", lambda e: errs.append(str(e)))
        await tl.goto(URL); await tl.wait_for_timeout(3600)
        print("flat", await tl.evaluate("({sh:document.documentElement.scrollHeight, cls:document.querySelector('.rt').className, rt:document.querySelector('.rt').offsetHeight})"))
        await tl.screenshot(path=OUT+"/tall.png")
        # phone
        m = await b.new_page(viewport={"width":390,"height":844}, device_scale_factor=2, has_touch=True); m.on("pageerror", lambda e: errs.append(str(e)))
        await m.goto(URL); await m.wait_for_timeout(3600)
        await m.screenshot(path=OUT+"/m0.png")
        info = await m.evaluate("({sh:document.documentElement.scrollHeight, travel:window.__comp.travel, top:document.querySelector('#prestations').getBoundingClientRect().top+scrollY, h:document.querySelector('#prestations').offsetHeight})"); print("phone", info)
        ys=[info['top'], info['top']+info['travel']*0.5, info['top']+info['h']+200, info['top']+info['h']+1500, info['top']+info['h']+3300]
        for i,y in enumerate(ys):
            await m.evaluate(f"window.scrollTo({{top:{int(y)},behavior:'instant'}})"); await m.wait_for_timeout(700); await m.screenshot(path=OUT+f"/m{i+1}.png")
        print("errors", errs); await b.close()
asyncio.run(main())
