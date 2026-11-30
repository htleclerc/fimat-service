import asyncio
from playwright.async_api import async_playwright
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "captures"); os.makedirs(OUT, exist_ok=True)
B="file://" + __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        errs=[]
        m = await b.new_page(viewport={"width":390,"height":844}, device_scale_factor=2, has_touch=True); m.on("pageerror", lambda e: errs.append(str(e)))
        await m.goto(B+"preview2.html"); await m.wait_for_timeout(3600)
        await m.screenshot(path=OUT+"/n0.png")
        info = await m.evaluate("({sh:document.documentElement.scrollHeight, cls:document.querySelector('.rt').className, hero:document.querySelector('#haut').offsetHeight, ids:['prestations','methode','engagements','questions','devis'].map(i=>Math.round(document.getElementById(i).getBoundingClientRect().top+scrollY))})"); print("phone", info)
        ys=[info['hero']-200]+[y-70 for y in info['ids']]+[info['ids'][2]+700, info['ids'][4]+600, info['sh']]
        for i,y in enumerate(ys):
            await m.evaluate(f"window.scrollTo({{top:{int(y)},behavior:'instant'}})"); await m.wait_for_timeout(700); await m.screenshot(path=OUT+f"/n{i+1}.png")
        # carousel swipe
        await m.evaluate(f"window.scrollTo({{top:{info['ids'][0]-70},behavior:'instant'}})")
        await m.evaluate("document.querySelector('.pt').scrollTo({left:700,behavior:'instant'})"); await m.wait_for_timeout(700)
        print("si", await m.evaluate("window.__comp.state.si")); await m.screenshot(path=OUT+"/n_car.png")
        # full flat long capture
        L = await b.new_page(viewport={"width":390,"height":8000}, device_scale_factor=1); L.on("pageerror", lambda e: errs.append(str(e)))
        await L.goto(B+"preview2.html"); await L.wait_for_timeout(3600)
        print("flat390", await L.evaluate("document.querySelector('.rt').offsetHeight"))
        # phone-frame variant inside a larger window
        f = await b.new_page(viewport={"width":900,"height":1000}); f.on("pageerror", lambda e: errs.append(str(e)))
        await f.goto(B+"preview2m.html"); await f.wait_for_timeout(3600)
        await f.screenshot(path=OUT+"/f0.png", clip={"x":0,"y":0,"width":390,"height":844})
        await f.evaluate("document.querySelector('.ns').scrollTo({top:2600,behavior:'instant'})"); await f.wait_for_timeout(800)
        await f.screenshot(path=OUT+"/f1.png", clip={"x":0,"y":0,"width":390,"height":844})
        print("frame", await f.evaluate("({cls:document.querySelector('.rt').className, nav:document.querySelector('.nv').className, vh:getComputedStyle(document.querySelector('.rt')).getPropertyValue('--vh'), sp:document.querySelector('.sp').style.transform})"))
        # desktop regression
        d = await b.new_page(viewport={"width":1440,"height":900}); d.on("pageerror", lambda e: errs.append(str(e)))
        await d.goto(B+"preview2.html"); await d.wait_for_timeout(3600)
        di = await d.evaluate("({cls:document.querySelector('.rt').className, travel:window.__comp.travel, top:document.querySelector('#prestations').getBoundingClientRect().top+scrollY})"); print("desktop", di)
        await d.screenshot(path=OUT+"/r0.png")
        await d.evaluate(f"window.scrollTo({{top:{int(di['top']+508)},behavior:'instant'}})"); await d.wait_for_timeout(700); await d.screenshot(path=OUT+"/r1.png")
        print("si desktop", await d.evaluate("window.__comp.state.si"))
        t = await b.new_page(viewport={"width":820,"height":1100}); await t.goto(B+"preview2.html"); await t.wait_for_timeout(3600); await t.screenshot(path=OUT+"/t0.png")
        print("errors", errs); await b.close()
asyncio.run(main())
