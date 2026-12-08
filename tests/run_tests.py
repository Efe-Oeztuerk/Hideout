"""Automatische Tests für PROJECT: HIDEOUT.
Start: pip install playwright && playwright install chromium && python tests/run_tests.py
Supabase wird durch tests/supabase-mock.js ersetzt (BroadcastChannel), WebRTC läuft echt zwischen drei Tabs."""
import asyncio, subprocess, time, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
MOCK = (ROOT/'tests'/'supabase-mock.js').read_text()
ok = True
def check(name, cond):
    global ok; ok &= bool(cond); print(('OK   ' if cond else 'FAIL ') + name)
async def main():
    srv = subprocess.Popen([sys.executable,'-m','http.server','8799','--directory',str(ROOT)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=['--disable-features=WebRtcHideLocalIpsWithMdns'])
            ctx = await b.new_context(viewport={'width':640,'height':360})
            async def route(r):
                if 'supabase' in r.request.url: await r.fulfill(body=MOCK, content_type='application/javascript')
                else: await r.continue_()
            await ctx.route('**/*', route)
            pages = []
            for _ in range(3):
                pg = await ctx.new_page(); await pg.goto('http://127.0.0.1:8799/?test'); pages.append(pg)
            await asyncio.sleep(6)
            A, B, C = pages
            # Sprachkanäle
            v = await A.evaluate("()=>{const V=__H.voiceGain,a={dead:false,side:'surv'},d={dead:true,side:'dead'};return [V({...a,vm:0},a,5,true),V({...a,vm:1},a,13,true),V({...a,vm:2},a,20,true)>0,V(d,a,1,true),V(a,d,1,true),V(d,d,50,false)]}")
            check('Flüstern endet bei 4 m', v[0]==0); check('Normal endet bei 12 m', v[1]==0); check('Schreien reicht 20 m', v[2])
            check('Tote hören Lebende nicht', v[4]==0); check('Lebende hören Tote nicht', v[3]==0); check('Toten-Chat überall', v[5]==1)
            # Online Classic: Fang, Eliminierung, Sync
            await A.evaluate("__H.P.name='A';__H.enterRoom('TESTX',true,false)"); await asyncio.sleep(1)
            for pg,n in ((B,'B'),(C,'C')): await pg.evaluate(f"__H.P.name='{n}';__H.enterRoom('TESTX',false,false)")
            await asyncio.sleep(6)
            check('3 Spieler im Raum', await A.evaluate("__H.NET.members.length")==3)
            await A.evaluate("__H.NET.lobby.gm='classic';__H.hostStart()"); await asyncio.sleep(4)
            check('Match läuft bei allen', all([await pg.evaluate("__H.G2.mode==='play'&&__H.G2.gm==='classic'") for pg in pages]))
            bid = await B.evaluate("__H.me().id")
            await A.bring_to_front()
            await A.evaluate(f"()=>{{const h=__H.chars().find(c=>c.orig),t=__H.byId('{bid}');h.pos.copy(t.pos);__H.G2.t=25;__H.grab(h,t)}}")
            await A.evaluate("__H.step(45,1/30)"); await asyncio.sleep(3)
            check('Gefangener ist bei sich ausgeschieden', await B.evaluate("__H.me().dead===true"))
            check('Alle sehen die Eliminierung', all([await pg.evaluate(f"__H.byId('{bid}').dead===true") for pg in pages]))
            check('Kein Wiedereinstieg (bleibt Zuschauer)', await B.evaluate("__H.me().side==='dead'"))
            await A.evaluate("()=>{__H.G2.t=__H.G2.prep+__H.G2.len+1}"); await asyncio.sleep(4)
            check('Rundenende bei allen', all([await pg.evaluate("__H.G2.mode==='end'") for pg in pages]))
            await b.close()
    finally:
        srv.terminate()
    print('ALLE TESTS OK' if ok else 'FEHLER'); sys.exit(0 if ok else 1)
asyncio.run(main())
