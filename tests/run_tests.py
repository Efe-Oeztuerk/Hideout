"""PROJECT: HIDEOUT – automatische Tests.
Start:  pip install playwright && playwright install chromium && python tests/run_tests.py

Kennzeichnung:
  [SIM]    Spiellogik im Browser mit Zeitraffer bzw. direkten Aufrufen, ohne Netzwerk.
  [LOKAL]  Echte Browser-Tabs mit echtem WebRTC (Daten + Fake-Mikrofon), Supabase durch tests/supabase-mock.js ersetzt.
  Echte Online-Tests gegen Supabase und über das Internet laufen NICHT automatisch (siehe README)."""
import asyncio, subprocess, time, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
MOCK = (ROOT/'tests'/'supabase-mock.js').read_text()
EXTRA = {}  # optionale Überschreibungen (z. B. lokale three.min.js)
res = []
def check(tag, name, cond):
    res.append(bool(cond)); print(f"{'OK  ' if cond else 'FAIL'} [{tag}] {name}")

async def mkctx(b, vp=(640,360), glb404=False):
    ctx = await b.new_context(viewport={'width':vp[0],'height':vp[1]}, permissions=['microphone'])
    async def route(r):
        u = r.request.url
        for k,v in EXTRA.items():
            if k in u: return await r.fulfill(body=v, content_type='application/javascript')
        if 'supabase' in u: return await r.fulfill(body=MOCK, content_type='application/javascript')
        if glb404 and u.endswith('.glb'): return await r.fulfill(status=404, body='')
        if 'fonts.g' in u: return await r.abort()
        await r.continue_()
    await ctx.route('**/*', route); return ctx

async def page(ctx, errs, nid=None):
    pg = await ctx.new_page()
    if nid: await pg.add_init_script(f"sessionStorage.setItem('hideout.nid','{nid}')")
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto('http://127.0.0.1:8799/?test'); return pg

async def main(launch_args):
    srv = subprocess.Popen([sys.executable,'-m','http.server','8799','--directory',str(ROOT)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
      async with async_playwright() as p:
        b = await p.chromium.launch(**launch_args)
        errs = []
        # ---------- [SIM] Einzelspieler-Logik ----------
        ctx = await mkctx(b); S = await page(ctx, errs); await asyncio.sleep(5)
        check('SIM','Charaktermodell geladen', await S.evaluate("!!__H.HUM()"))
        v = await S.evaluate("()=>{const V=__H.voiceGain,a={dead:false,side:'surv'},d={dead:true,side:'dead'};return [V({...a,vm:0},a,5,true),V({...a,vm:1},a,13,true),V({...a,vm:2},a,20,true)>0,V(d,a,1,true),V(a,d,1,true),V(d,d,50,false)]}")
        check('SIM','Flüstern endet bei 4 m', v[0]==0); check('SIM','Normal endet bei 12 m', v[1]==0); check('SIM','Schreien reicht 20 m', v[2])
        check('SIM','Lebende hören Tote nicht', v[3]==0); check('SIM','Tote hören Lebende nicht', v[4]==0); check('SIM','Toten-Chat überall hörbar', v[5]==1)
        await S.evaluate("__H.P.role='surv';__H.P.gm='classic';__H.offlineStart()")
        r = await S.evaluate("""()=>{const h=__H.chars().find(c=>c.orig),t=__H.chars().find(c=>!c.orig&&!c.isMe);__H.G2.t=30;h.pos.copy(t.pos);
          const out=[];__H.grab(h,t);out.push(__H.hpOf(t));h.freeze=0;t.freeze=0;__H.grab(h,t);out.push(__H.hpOf(t));h.freeze=0;t.freeze=0;__H.grab(h,t);__H.step(45,1/30);out.push(t.dead===true);return out}""")
        check('SIM','1. Treffer: verletzt', r[0]==1); check('SIM','2. Treffer: am Boden', r[1]==0); check('SIM','Fang am Boden: ausgeschieden (Classic)', r[2])
        r = await S.evaluate("""()=>{const t=__H.chars().find(c=>!c.orig&&!c.isMe&&!c.dead);t.hp=0;t.downT=40;const r2=__H.chars().find(c=>!c.orig&&!c.isMe&&!c.dead&&c!==t);__H.fx({a:'revive',v:t.id,by:r2.id});return __H.hpOf(t)}""")
        check('SIM','Rettung: am Boden → verletzt', r==1)
        r = await S.evaluate("""()=>{const t=__H.chars().find(c=>!c.orig&&!c.isMe&&!c.dead);t.hp=0;t.downT=.05;__H.step(10,1/30);return t.dead===true}""")
        check('SIM','Verbluten führt zum Ausscheiden', r)
        await S.evaluate("__H.P.gm='inf';__H.offlineStart()")
        r = await S.evaluate("""()=>{const h=__H.chars().find(c=>c.orig),t=__H.chars().find(c=>!c.orig&&!c.isMe);__H.G2.t=30;h.pos.copy(t.pos);t.hp=0;__H.grab(h,t);__H.step(45,1/30);return t.kind}""")
        check('SIM','Infection: Fang am Boden infiziert', r=='inf')
        for _ in range(30):
            await S.evaluate("__H.step(600,1/30)")
            if await S.evaluate("__H.G2.mode")!='play': break
        check('SIM','Bot-Runde endet regulär', await S.evaluate("__H.G2.mode")=='end')
        await ctx.close()
        # ---------- [SIM] GLB-Ladefehler ----------
        ctx = await mkctx(b, glb404=True); e2=[]; S = await page(ctx, e2); await asyncio.sleep(5)
        await S.evaluate("__H.offlineStart()"); await S.evaluate("__H.step(60,1/30)")
        check('SIM','GLB fehlt: Ersatzfiguren, Spiel läuft', (await S.evaluate("!__H.HUM()&&__H.G2.mode==='play'&&__H.chars().length===9")) and not e2)
        await ctx.close()
        # ---------- [SIM] Bildschirmgrößen ----------
        for vp in [(360,640),(844,390),(1280,720),(1920,1080)]:
            ctx = await mkctx(b, vp); S = await page(ctx, errs); await asyncio.sleep(4)
            ok1 = await S.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
            await S.evaluate("__H.offlineStart()"); await asyncio.sleep(1)
            ok2 = await S.evaluate("()=>[...document.querySelectorAll('#tmr,#role,#pausebtn')].every(e=>{const r=e.getBoundingClientRect();return r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight})")
            check('SIM',f'Layout {vp[0]}×{vp[1]} ohne Überlauf', ok1 and ok2); await ctx.close()
        # ---------- [LOKAL] Mehrspieler ----------
        ctx = await mkctx(b); A = await page(ctx, errs, 'aaaa1111'); B = await page(ctx, errs, 'bbbb2222'); C = await page(ctx, errs, 'cccc3333'); await asyncio.sleep(6)
        await A.evaluate("__H.P.name='A';__H.enterRoom('TESTX',true,false)"); await asyncio.sleep(1)
        await B.evaluate("__H.P.name='B';__H.enterRoom('TESTX',false,false)"); await asyncio.sleep(.5)
        await C.evaluate("__H.P.name='C';__H.enterRoom('TESTX',false,false)"); await asyncio.sleep(7)
        check('LOKAL','3 Spieler, WebRTC-Datenkanäle offen', await A.evaluate("__H.NET.members.length===3&&Object.values(__H.NET.peers).filter(p=>p.dc&&p.dc.readyState==='open').length===2"))
        # Sprachchat mit echten Browsern (Fake-Mikrofon)
        for pg in (A,B): await pg.evaluate("__H.micToggle()")
        await asyncio.sleep(4)
        check('LOKAL','Audio-Spur kommt bei B von A an', await B.evaluate("!!(__H.NET.peers['aaaa1111']&&__H.NET.peers['aaaa1111'].vg)"))
        await A.evaluate("__H.NET.lobby.gm='classic';__H.hostStart()"); await asyncio.sleep(5)
        check('LOKAL','Match läuft bei allen', all([await pg.evaluate("__H.G2.mode==='play'") for pg in (A,B,C)]))
        await B.evaluate("()=>{const a=__H.byId('aaaa1111'),m=__H.me();m.pos.copy(a.pos);m.pos.x+=1}"); await asyncio.sleep(1.5)
        near = await B.evaluate("__H.NET.peers['aaaa1111'].vg.gain.value")
        await B.evaluate("()=>{const a=__H.byId('aaaa1111'),m=__H.me();m.pos.set(a.pos.x+60,0,a.pos.z)}"); await asyncio.sleep(1.5)
        far = await B.evaluate("__H.NET.peers['aaaa1111'].vg.gain.value")
        check('LOKAL',f'Proximity-Voice: nah hörbar ({near:.2f}), fern stumm ({far:.2f})', near>0.3 and far<0.05)
        # echte Fangreichweite (Host prüft)
        await A.bring_to_front()
        r = await A.evaluate("""()=>{const h=__H.chars().find(c=>c.orig),t=__H.byId('cccc3333');__H.G2.t=30;h.pos.set(t.pos.x+6,0,t.pos.z);h.freeze=0;t.freeze=0;
          __H.onMsg({t:'grabReq',h:h.id,v:t.id,u:'x1'},'zz');const far=__H.hpOf(t);h.pos.set(t.pos.x+1.2,0,t.pos.z);__H.onMsg({t:'grabReq',h:h.id,v:t.id,u:'x2'},'zz');return [far,__H.hpOf(t)]}""")
        check('LOKAL','Fang aus 6 m abgelehnt', r[0]==2); check('LOKAL','Fang aus 1,2 m angenommen (Treffer)', r[1]==1)
        await asyncio.sleep(2)
        check('LOKAL','Treffer bei C synchron', await C.evaluate("__H.hpOf(__H.me())===1"))
        # Spielerabbruch + Wiederverbindung
        await C.close(); await asyncio.sleep(8)
        check('LOKAL','Abbruch: Bot übernimmt C', await A.evaluate("__H.byId('cccc3333').bot===true"))
        C = await page(ctx, errs, 'cccc3333'); await asyncio.sleep(5)
        await C.evaluate("__H.P.name='C';__H.enterRoom('TESTX',false,false)"); await asyncio.sleep(7)
        hpA = await A.evaluate("__H.hpOf(__H.byId('cccc3333'))")
        check('LOKAL','Wiederverbindung: C wieder im Match, Zustand vom Host übernommen', await C.evaluate(f"__H.G2.mode==='play'&&__H.me().id==='cccc3333'&&__H.hpOf(__H.me())==={hpA}"))
        check('LOKAL','Host sieht C wieder als Spieler', await A.evaluate("__H.byId('cccc3333').bot===false"))
        # Host-Ausfall
        tB = await B.evaluate("__H.G2.t"); await A.close(); await asyncio.sleep(7)
        await B.bring_to_front(); await asyncio.sleep(3)
        check('LOKAL','Host-Ausfall: B wird neuer Host', await B.evaluate("__H.NET.host===true"))
        check('LOKAL','Kein zweiter Host (C bleibt Client)', await C.evaluate("__H.NET.host===false"))
        check('LOKAL','Spiel läuft weiter, Timer zählt', await B.evaluate(f"__H.G2.mode==='play'&&__H.G2.t>{tB}+1"))
        check('LOKAL','Alter Host wird zum Bot', await B.evaluate("__H.byId('aaaa1111').bot===true&&__H.byId('aaaa1111').remote===false"))
        await B.evaluate("()=>{__H.G2.t=__H.G2.prep+__H.G2.len+1}"); await asyncio.sleep(4)
        check('LOKAL','Rundenende nach Host-Wechsel bei allen', await B.evaluate("__H.G2.mode==='end'") and await C.evaluate("__H.G2.mode==='end'"))
        check('SIM','Keine JavaScript-Fehler', not errs)
        if errs: print('  ', errs[:3])
        await b.close()
    finally:
        srv.terminate()
    print(f"\n{sum(res)}/{len(res)} Tests bestanden"); return all(res)

if __name__ == '__main__':
    sys.exit(0 if asyncio.run(main({'args':['--disable-features=WebRtcHideLocalIpsWithMdns','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required']})) else 1)
