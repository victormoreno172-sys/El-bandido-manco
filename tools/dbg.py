import json,sys
exec(open('sim.py').read().split('def main')[0])
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':844,'height':390});pg.add_init_script(INIT)
    pg.goto('file:///home/claude/manco/dev.html');pg.evaluate("__adv(3000)")
    cfg={'map':int(sys.argv[1]),'lv':int(sys.argv[2]),'sel':['ayudante','pistolero','dinamitero','cazabufalos'],'unl':['ayudante','jinete','pistolero','dinamitero','navajero','cazabufalos','doctor','escopetero','pugil'],'maxSpins':5,'keep':0}
    pg.evaluate("""(c)=>{const P=__G.PP();P.test=1;P.tips=new Proxy({}, {get:()=>1,set:()=>true});P.unl=c.unl;P.tut=1;const r=document.getElementById('res');r.classList.remove('go','on');__G.start(c.map,c.sel,c.lv)}""",cfg)
    for i in range(40):
        r=pg.evaluate(STEP,cfg)
        s=pg.evaluate("()=>{const s=__G.S;return [s.wave,s.M.waves,s.phase,s.gold,s.en.length,s.units.length,s.lives,s.inf||0,document.getElementById('pick').className,document.getElementById('res').className]}")
        print(i,r.get('st'),r.get('bt'),s)
        if r['st']=='end':break
    print(pg.evaluate('__errs'))
