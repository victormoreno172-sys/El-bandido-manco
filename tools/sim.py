import json, random, sys, time
from playwright.sync_api import sync_playwright

INIT = r"""
(()=>{let q=[],now=0,id=1;window.__errs=[];
const ST=window.setTimeout;
window.setTimeout=(f,d,...a)=>{const i=id++;q.push({i,t:now+(+d||0),f,a});return i};
window.clearTimeout=i=>{q=q.filter(x=>x.i!==i)};
window.setInterval=(f,d)=>{const i=id++;q.push({i,t:now+(+d||16),f,iv:+d||16});return i};
window.clearInterval=window.clearTimeout;
window.__adv=ms=>{const end=now+ms;for(let k=0;k<20000;k++){let b=null;for(const x of q)if(!b||x.t<b.t)b=x;if(!b||b.t>end)break;now=b.t;if(b.iv)b.t+=b.iv;else q=q.filter(x=>x!==b);try{typeof b.f==='function'&&b.f(...(b.a||[]))}catch(e){if(window.__errs.length<5)window.__errs.push(String(e.stack||e).slice(0,300))}}now=end};
window.requestAnimationFrame=()=>0;
try{localStorage.clear()}catch(e){}
})();
"""

STEP = r"""
(cfg)=>{const G=__G,S=G.S,$=id=>document.getElementById(id);__adv(1500);
 const out={st:'go'};
 const res=$('res');const S2=G.S;
 const fin=s=>({st:'end',won:!!s.won,wave:s.wave,waves:s.M.waves,lives:s.lives,runes:s.amus||[],items:s.items||[],spins:s.total||0,units:s.units.map(u=>[u.c,u.g,u.lvl,u.star]),gold:s.gold,sk:(s.skD||0)*3+(s.skB||0)*6,lost:s.lives0-s.lives});
 if(S2&&S2.won)return fin(S2);
 if(res&&res.classList.contains('on')){const bs=[...res.querySelectorAll('#rsBt button')];const lab=bs.map(b=>b.textContent);
   if(lab.some(t=>/Volver/.test(t)))return fin(G.S);
   const nb=bs.filter(b=>!/anuncio/i.test(b.textContent));(nb[nb.length-1]||bs[bs.length-1]).click();return out}
 const pk=$('pick');
 if(pk&&pk.classList.contains('on')){
   if(pk.classList.contains('shopm')){const o=[...document.querySelectorAll('#pickO .offer:not([disabled])')];if(o.length){o[Math.floor(Math.random()*o.length)].click();return out}pk.classList.remove('on');return out}
   const df=$('doFuse');if(pk.classList.contains('fzm')&&df){df.click();return out}
   const o=[...document.querySelectorAll('#pickO [data-i], #pickO .offer, #pickO button')].filter(b=>!b.disabled);
   if(o.length){const b=o[Math.floor(Math.random()*o.length)];b.click();return out}
   pk.classList.remove('on');return out}
 if(!S)return {st:'nos'};
 if(S.phase==='prep'&&!S.spinning){
   if(G.over()){const us=S.units.slice().sort((a,b)=>(b.g*10+b.lvl)-(a.g*10+a.lvl));
     // fusiona el más flojo en el mejor de su clase, o en el mejor en general
     const weak=us[us.length-1];const tgt=us.find(u=>u!==weak&&u.c===weak.c)||us[0];G.absorb(tgt,weak);return out}
   if(S.silver>=3&&(S.shopItems||[]).some(o=>!o.sold&&S.silver>=o.p)&&!S._shopW){S._shopW=S.wave;G.shop();return out}
   const c=(()=>{try{return G.canPull()}catch(e){return false}})();
   const keep=cfg.keep||0;
   if(S.nud>0&&S.spins>0&&cfg.nud){G.nudge(Math.floor(Math.random()*3));return out}
   if(c&&S.spins<cfg.maxSpins&&(S.gold-keep>=0)){G.pull();return out}
   G.fight();
   if(S.phase==='battle'){let n=0;while(S.phase==='battle'&&n<6000){G.upd(1/30);n++;if(n%30===0)__adv(33*30)}out.bt=n}
   return out}
 return out}
"""

def run(pg, cfg):
    pg.evaluate("""(c)=>{const P=__G.PP();P.test=1;P.tips=new Proxy({}, {get:()=>1,set:()=>true});P.unl=c.unl;P.tut=1;P.t2={};const TG=__G.TG();for(const b in TG){const L=TG[b];L.forEach((n,i)=>{if(i<Math.floor(c.tree*L.length))P.t2[n.u]=1})}P.fk={};
      document.querySelectorAll('.on').forEach(e=>{if(['title','load','hub','lv'].includes(e.id))e.classList.remove('on')});
      const r=document.getElementById('res');r.classList.remove('go','on');__G.start(c.map,c.sel,c.lv)}""", cfg)
    for i in range(1500):
        r = pg.evaluate(STEP, cfg)
        if r['st'] == 'end':
            r['steps'] = i
            return r
    s = pg.evaluate("()=>{const s=__G.S;const r=document.getElementById('res');return {wave:s.wave,phase:s.phase,gold:s.gold,over:__G.over(),won:s.won,res:r?r.className+'|'+r.innerText.slice(0,300):'',pick:document.getElementById('pick').className,msg:document.getElementById('msg').className}}")
    return {'st': 'stuck', **s}

def treef(m,lv):
    if TREE0 is not None: return TREE0
    return {1:[0,0,.1,.12,.15,.2,.22,.25,.28,.3],2:[.35,.38,.4,.43,.46,.5,.53,.56,.6,.65],3:[.7,.72,.75,.78,.8,.82,.85,.88,.9,.95]}[m][lv-1]
TREE0=None
def main():
    n = int(sys.argv[1]); out = sys.argv[2]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    random.seed(seed)
    base = ['ayudante', 'jinete', 'pistolero', 'dinamitero', 'navajero', 'cazabufalos']
    plan = json.loads(sys.argv[4]) if len(sys.argv) > 4 else [[1, lv] for lv in range(1, 11)]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 844, 'height': 390})
        pg.add_init_script(INIT)
        pg.goto('file:///home/claude/manco/dev.html'); pg.evaluate("__adv(3000)")
        f = open(out, 'a')
        for k in range(n):
            m, lv = random.choice(plan)
            unl = base + (['doctor', 'escopetero', 'pugil'] if m >= 2 else [])
            sel = random.sample(unl, random.choice([4, 5, 6]))
            cfg = {'map': m, 'lv': lv, 'sel': sel, 'unl': unl, 'maxSpins': random.choice([3, 4, 5, 6, 8]), 'keep': random.choice([0, 0, 50, 100]), 'nud': 1, 'tree': treef(m, lv)}
            t = time.time()
            try:
                r = run(pg, cfg)
            except Exception as e:
                r = {'st': 'exc', 'e': str(e)[:200]}
                pg.reload(); pg.evaluate("__adv(3000)")
            r.update(cfg); r['secs'] = round(time.time() - t, 1); r['errs'] = pg.evaluate('__errs.splice(0)')
            f.write(json.dumps(r) + '\n'); f.flush()
        b.close()

main()
