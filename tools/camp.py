import json, random, sys, time
src = open('/tmp/sim/sim.py').read()
exec(src[:src.index('def run(')])
exec(src[src.index('ARQ = {'):src.index('TREE0=None')])
TREE0 = None
from playwright.sync_api import sync_playwright
PREF = {'Guerrero': 'cuadrilla', 'Ahorrador': 'banco', 'Avaricioso': 'banco', 'Platero': 'tienda', 'Ludópata de la suerte': 'maquina',
        'Fanático de una clase': 'cuadrilla', 'Coleccionista de rarezas': 'maquina', 'Listo': None, 'Novato': None, 'Prisas': None}
BUY = r"""(pref)=>{const P=__G.PP(),TG=__G.TG();let bought=0;
 for(let k=0;k<60;k++){const ok=[];for(const b in TG)for(const n of TG[b])if(__G.t2st(n)==='ok'&&P.sk>=n.c)ok.push([b,n]);
  if(!ok.length)break;ok.sort((x,y)=>(x[1].c-(x[0]===pref?999:0))-(y[1].c-(y[0]===pref?999:0)));const [b,n]=ok[0];
  P.sk-=n.c;P.t2[n.u]=1;if(n.fork&&!P.fk[b])P.fk[b]=n.fork;bought++}return bought}"""
def main():
    nb = int(sys.argv[1]); out = sys.argv[2]; seed = int(sys.argv[3]); maxr = int(sys.argv[4])
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 844, 'height': 390})
        pg.add_init_script(INIT); pg.goto('file:///home/claude/manco/dev.html'); pg.evaluate("__adv(3000)")
        f = open(out, 'a')
        for i in range(nb):
            pid = seed * 1000 + i; rp = random.Random(pid); arq = list(ARQ)[pid % len(ARQ)]
            pg.evaluate("""()=>{const P=__G.PP();Object.assign(P,{test:0,lv:{},sk:0,t2:{},fk:{},fc:{},mast:{},unl:['ayudante','jinete','pistolero','dinamitero','navajero','cazabufalos'],tut:1,beat:{'0_0':1},ownR:[],ownI:[],eqR:null,eqI:null,ct:{}});P.tips=new Proxy({}, {get:()=>1,set:()=>true})}""")
            hist = []; fails = {}; t0 = time.time()
            for r in range(maxr):
                pg.evaluate(BUY, PREF[arq])
                st = pg.evaluate("()=>{const P=__G.PP();const fr=[];for(const m of [1,2,3]){const d=(P.lv[m]||0);if(d<10&&__G.lvU(m,d+1))fr.push([m,d+1])}return {fr,unl:P.unl,sk:P.sk,lv:P.lv}}")
                if not st['fr']: break
                fr = st['fr']; pick = fr[0]
                # si se atasca 3 veces en un nivel, prueba otro mundo disponible
                if fails.get(tuple(pick), 0) >= 3 and len(fr) > 1: pick = min(fr[1:], key=lambda x: fails.get(tuple(x), 0))
                m, lv = pick
                cfg = persona(rp, pid, m, lv, st['unl']); cfg['sel'] = rp.sample(st['unl'], 4); cfg['tree'] = 0
                pg.evaluate("""(c)=>{const r=document.getElementById('res');r.classList.remove('go','on');document.getElementById('pick').classList.remove('on');__G.spOff();__G.start(c.map,c.sel,c.lv)}""", cfg)
                res = None
                for k in range(1500):
                    if k % 5 == 0: pg.evaluate("__G.spOff()")
                    res = pg.evaluate(STEP, cfg)
                    if res['st'] == 'end': break
                won = bool(res and res.get('won'))
                if not won: fails[(m, lv)] = fails.get((m, lv), 0) + 1
                hist.append([m, lv, int(won)])
            P = pg.evaluate("()=>{const P=__G.PP();return {lv:P.lv,sk:P.sk,t2:Object.keys(P.t2).length,unl:P.unl}}")
            f.write(json.dumps({'bot': pid, 'arq': arq, 'hist': hist, 'P': P, 'secs': round(time.time() - t0), 'errs': pg.evaluate('__errs.splice(0)')}) + '\n'); f.flush()
        b.close()
main()
