import json,collections as C,sys
R=[json.loads(l) for f in sys.argv[1:] for l in open(f)]
st=C.Counter(r['st'] for r in R);print('estados',dict(st))
E=[r for r in R if r['st']=='end']
print('\nVICTORIA por mundo/nivel (bot sin árbol de mejoras):')
g=C.defaultdict(list)
for r in E:g[(r['map'],r['lv'])].append(r)
for k in sorted(g):
  L=g[k];w=sum(r['won'] for r in L);print(f"  M{k[0]} N{k[1]:>2}: {w}/{len(L)} = {100*w//len(L)}%  oleada media al perder {sum(r['wave'] for r in L if not r['won'])/max(1,len(L)-w):.1f}/{L[0]['waves']}")
base=sum(r['won'] for r in E)/len(E)
def tab(key,name,mn=8):
  d=C.defaultdict(lambda:[0,0])
  for r in E:
    for x in set(key(r)):d[x][0]+=r['won'];d[x][1]+=1
  # ajustar por dificultad: comparar con tasa esperada del nivel
  exp={k:sum(r['won'] for r in L)/len(L) for k,L in g.items()}
  d2=C.defaultdict(lambda:[0,0.0,0])
  for r in E:
    for x in set(key(r)):d2[x][0]+=r['won'];d2[x][1]+=exp[(r['map'],r['lv'])];d2[x][2]+=1
  rows=[(x,v[0],v[1],v[2]) for x,v in d2.items() if v[2]>=mn]
  rows.sort(key=lambda t:-(t[1]-t[2])/t[3])
  print(f'\n{name}: (ganadas reales − esperadas por nivel), n')
  for x,w,e,n in rows:print(f"  {x:28s} {100*(w-e)/n:+6.1f}%  n={n}")
tab(lambda r:r['runes'],'RUNAS')
tab(lambda r:r['items'],'OBJETOS')
tab(lambda r:r['sel'],'CLASES ELEGIDAS')
tab(lambda r:[f"tiradas≤{r['maxSpins']}"],'TOPE DE TIRADAS POR RONDA',3)
tab(lambda r:[f"ahorra {r['keep']}"],'AHORRO',3)
dur=[r['secs'] for r in E];print('\nerrores JS:',[r['errs'] for r in R if r.get('errs')][:3])
