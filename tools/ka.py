import json,glob
R=[json.loads(l) for f in ['k1.jsonl','k2.jsonl'] for l in open(f)]
for r in R:
  h=r['hist'];fin=lambda m:next((i+1 for i,x in enumerate(h) if x[0]==m and x[1]==10 and x[2]),'-')
  print(f"{r['arq']:24s} partidas {len(h)} ganadas {sum(x[2] for x in h):3d} niveles {r['P']['lv']} nodos árbol {r['P']['t2']}  mundos acabados en partida: {fin(1)},{fin(2)},{fin(3)}")
import collections as C
L=C.Counter();T=C.Counter()
for r in R:
  for m,lv,w in r['hist']:T[(m,lv)]+=1;L[(m,lv)]+=w
print('intentos por nivel (ganados/jugados):')
for k in sorted(T):print(' ',k,L[k],'/',T[k])
