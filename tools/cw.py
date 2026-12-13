import json
exec(open('sim.py').read().split('def run')[0])
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':844,'height':390});pg.add_init_script(INIT)
    pg.goto('file:///home/claude/manco/dev.html');pg.evaluate("__adv(3000)")
    print(pg.evaluate("""()=>{const P=__G.PP();P.test=1;P.tips=new Proxy({}, {get:()=>1,set:()=>true});P.tut=1;
      __G.start(1,['ayudante','jinete','pistolero','dinamitero'],3);const S=__G.S;const w0=S.wild;
      // fuerza rejilla con bote del comodín
      S.gold=999;__G.pull();__adv(50);S.grid;return [w0,S.wave]}"""))
    # reemplazar resultado: interceptar sym para devolver wild
    print(pg.evaluate("""()=>{const S=__G.S;__adv(3000);document.getElementById('pick').classList.remove('on');
      const o=Math.random;Math.random=()=>0.001;__G.pull();Math.random=o;__adv(3000);document.getElementById('pick').classList.remove('on');
      const g=S.grid.map(c=>c.join(',')).join(' | ');const cw=S.cWin;const en0=S.en.length;__G.fight();let n=0;while(S.phase==='battle'&&n<3000){__G.upd(1/30);n++}__adv(4000);return {g,cw,en0,n,phase:S.phase,wave:S.wave,errs:__errs}}"""))
    pg.evaluate("()=>{const P=__G.PP();P.sk=500;P.lv={1:5};tree&&tree()}") if False else None
    b.close()
