"""Пълна проверка преди push:  python3 tools/check.py
JS грешки и счупени файлове по всички страници, препълване на 360 px, нечетим текст в двете теми, игрите за 7 дни, бъдещи дати, данни.
Нужни: Google Chrome и playwright (pip install playwright --break-system-packages)."""
import asyncio, re, os, subprocess
from playwright.async_api import async_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U = "file://" + R + "/index.html"
S = open(R + "/index.html", encoding="utf8").read(); V = list(dict.fromkeys(re.findall(r'<section[^>]*data-view="([^"]*)"', S)))
fail = []
def bad(*a): fail.append(a); print("  ✗", *a)
CON = r'''()=>{const P=c=>{const k=c.startsWith('color(srgb')?255:1;const m=c.match(/[\d.]+/g).map(Number);const v=m.slice(0,3).map(x=>x*k);return [...v,m[3]??1]};const L=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
const out={};for(const e of document.querySelectorAll('body *')){if(![...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim().length>1))continue;const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;const cs=getComputedStyle(e);if(cs.visibility=='hidden'||+cs.opacity<.1)continue;
let b=null,x=e,g=false;while(x){const c=getComputedStyle(x);if(c.backgroundImage!='none'){g=true;break}const p=P(c.backgroundColor);if(p[3]>.9){b=p;break}x=x.parentElement}if(g||!b)continue;const a=L(P(cs.color)),d=L(b),k=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);if(k<2.4){const key=(e.tagName+'.'+e.className).slice(0,40);out[key]??=k.toFixed(1)+' '+e.textContent.trim().slice(0,30)}}return out}'''
DATA = r'''const fs=require("fs"),s=fs.readFileSync("index.html","utf8");const A=k=>eval(s.match(new RegExp("const "+k+" = (?:inSeason\\()?(\\[[\\s\\S]*?\\n\\])\\)?;"))[1]),O=k=>JSON.parse(s.match(new RegExp("const "+k+" = (\\{.*?\\});\\n"))[1]);
const P=A("PLACES"),E=A("EVENTS"),PX=O("PX"),C=O("COORDS"),d=a=>[...new Set(a.filter((x,i)=>a.indexOf(x)!==i))],r=(t,a)=>a.length&&console.log(t+": "+JSON.stringify(a).slice(0,400));
r("дублирани места",d(P.map(p=>p.n)));r("PX без място",Object.keys(PX).filter(n=>!P.some(p=>p.n===n)));r("без координати",P.filter(p=>!C[p.n]).map(p=>p.n));
r("липсващи снимки",[...new Set(s.match(/img\/[\w.\-]+\.(?:jpe?g|png|webp|svg)/g))].filter(i=>!fs.existsSync(i)));r("неползвани снимки",fs.readdirSync("img").filter(f=>!s.includes("img/"+f)));r("тежки снимки >400KB",fs.readdirSync("img").filter(f=>fs.statSync("img/"+f).size>400000));
r("снимка без кредит",Object.keys(PX).filter(n=>PX[n].img&&!PX[n].credit));r("телефон",Object.keys(PX).filter(n=>PX[n].tel&&PX[n].tel.split(";").some(t=>{const x=t.replace(/\D/g,"").replace(/^359/,"0").length;return x<9||x>10})));
r("събитие с грешка",E.filter(e=>isNaN(new Date(e.from))||(e.to&&e.to<e.from)||!e.place||!e.info).map(e=>e.t));r("дублирани събития",d(E.map(e=>e.t.replace(/[^а-яa-z0-9]/gi,"").toLowerCase()+e.from)));
for(const k of["QUIZ","TF","EMO","FACTS","HIST"]){const a=A(k);if(a.some(x=>!x)||a.length!==Object.keys(a).length)console.log(k+": празен елемент (липсва запетая?)");r(k+" дубликати",d(a.map(x=>k=="FACTS"?x[1]:k=="HIST"?x[4]:x[0])));if(k=="QUIZ"||k=="EMO")r(k+" отговори",a.filter(q=>new Set(q[1]).size!==q[1].length||!q[1][q[2]]).map(q=>q[0]))}
r("PHOTO без място/снимка",A("PHOTO").filter(q=>!P.some(p=>p.n===q[0])||!PX[q[0]]?.img||new Set(q[1]).size!==2||q[1].some(w=>q[0].startsWith(w))).map(q=>q[0]));r("PHOTO дубликати",d(A("PHOTO").map(q=>q[0])));
const used=fs.existsSync("tools/used-questions.txt")?fs.readFileSync("tools/used-questions.txt","utf8"):"";r("вече използван въпрос",["QUIZ","TF","PHOTO","EMO"].flatMap(k=>A(k).filter(q=>used.includes(k+" | "+q[0]+"\n")).map(q=>q[0])));'''
async def main():
    print("Данни"); o = subprocess.run(["node", "-e", DATA], cwd=R, capture_output=True, text=True)
    for l in (o.stdout + o.stderr[:600]).splitlines(): bad(l)
    async with async_playwright() as p:
        ch = "/usr/bin/google-chrome"; b = await p.chromium.launch(executable_path=ch if os.path.exists(ch) else None, args=["--no-sandbox"])
        async def page(date=None, scheme="light"):
            c = await b.new_context(viewport={"width": 360, "height": 800}, color_scheme=scheme); g = await c.new_page(); g.set_default_timeout(8000)
            g.on("pageerror", lambda e: bad("JS", str(e)[:160])); g.on("requestfailed", lambda r: bad("файл", r.url[-60:]) if r.url.startswith("file:") else None)
            if date: await g.clock.install(time=date + "T10:00:00")
            return g
        for sch in ("light", "dark"):
            print("Страници,", sch); g = await page(None, sch); seen = set()
            for v in V:
                await g.goto(U + "#" + v); await g.wait_for_timeout(450)
                if (w := await g.evaluate("document.documentElement.scrollWidth")) > 360: bad(v, "препълва", w)
                for k, t in (await g.evaluate(CON)).items():
                    if k not in seen: seen.add(k); bad(sch, v, "нечетим текст", k, t)
        print("Отделни страници"); g = await page(); await g.goto(U); await g.wait_for_timeout(1200)
        ids = await g.evaluate("[...new Set([...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href').slice(1)))].filter(x=>/^[nep][0-9a-z]{4,}$/.test(x)&&!['news','events','places'].includes(x))")
        for i in ids:
            await g.evaluate(f"location.hash='#{i}'"); await g.wait_for_timeout(90)
            if await g.evaluate("(document.getElementById('rBody')||{}).innerText?.length||0") < 80: bad("празна страница", i)
        print("  ", len(ids), "страници"); print("Игри")
        import datetime as dt; t0 = dt.date.today(); qs = []
        for k in range(14):
            d = str(t0 + dt.timedelta(k)); g = await page(d); await g.goto(U); await g.wait_for_timeout(700); title = await g.inner_text("#quiz h3")
            if "Въпрос 1" in await g.inner_text("#quiz"):
                for r in range(5):
                    qs.append(await g.evaluate("(document.querySelector('#quiz .qph')||{}).src||document.querySelector('#quiz .qq').innerText")); await g.locator("#quiz button").first.click(); await g.locator("#quiz .qn").click(); await g.wait_for_timeout(80)
                if "Верни отговори" not in await g.inner_text("#quiz"): bad(d, "играта не свърши")
            print("  ", d, title); await g.close()
        if len(set(qs)) != len(qs): bad("повторени въпроси за 14 дни", [q for q in qs if qs.count(q) > 1][:3])
        print("Бъдещи дати")
        for d in (str(t0 + dt.timedelta(n)) for n in (30, 90, 400)):
            g = await page(d)
            for v in ("", "events", "news"):
                await g.goto(U + "#" + v); await g.wait_for_timeout(400)
                if re.search(r"undefined|NaN|Invalid", await g.inner_text("body")): bad(d, v, "undefined/NaN")
            await g.close()
        await b.close()
    print("\n✅ Всичко е наред" if not fail else f"\n❌ {len(fail)} проблема"); raise SystemExit(bool(fail))
asyncio.run(main())
