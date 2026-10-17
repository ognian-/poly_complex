from sage.all import *
from pathlib import Path
from collections import deque
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,'a');K=NumberField(R.gen()**4+2,'a');a=K.gen();R=PolynomialRing(K,'z');E=K.extension(R.gen()**2-a*a*R.gen()-1,'z');z=E.gen();a=E(a)
old=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'));P=[{tuple(e):E(c)for e,c in r['full_primitive_polynomial']}for r in old['cycle_equations']];rows=json.load(open(D/'octic-moving-planes-output-v1.json'))['basis'];basis=[{tuple(e):E(c)for e,c in r['primitive_polynomial']}for r in rows]
def act(p,j):
 if j in[0,2]:
  k=0 if j==0 else 3;return {e:c*z**(-2*(e[k]+1))for e,c in p.items()}
 k=0 if j==1 else 3;out={}
 for e,c in p.items():ee=list(e);ee[k],ee[k+1]=ee[k+1],ee[k];out[tuple(ee)]=-c
 return out
allmons=sorted(set(e for p in P for e in p)|set(e for p in basis for e in p)|set(tuple(list(e[:k])+[e[k+1],e[k]]+list(e[k+2:]))for p in basis for e in p for k in[0,3]));seen={};queue=deque(basis)
while queue:
 p=queue.popleft();key=tuple(sorted((e,str(c))for e,c in p.items()))
 if key in seen:continue
 seen[key]=p
 for j in range(4):queue.append(act(p,j))
polys=list(seen.values());mons=sorted(set(e for p in P+polys for e in p));M=matrix(E,[[p.get(e,0)for p in P]for e in mons]);N=matrix(E,[[p.get(e,0)for p in polys]for e in mons]);rM=M.rank();rN=N.rank();rBoth=M.augment(N).rank();assert (rM,rN,rBoth)==(36,20,50)
inds=N.pivots();out=dict(schema='Theory429OcticAutomorphismProducerSpan-v1',status='PASS',old64_class_rank=int(rM),new_algebraic_automorphism_span_rank=int(rN),combined_class_rank=int(rBoth),intersection_rank=int(rM+rN-rBoth),new_independent_directions_beyond_old36=int(rBoth-rM),literal_orbit_polynomials=len(polys),basis=[[[list(e),str(c)]for e,c in polys[j].items()]for j in inds],actions=['image x0→i*x0: coefficient z^(-2(alpha0))','image x0↔x1: swapexponents andminusvolume','image x3→i*x3: coefficient z^(-2(alpha3))','image x3↔x4: swapexponents andminusvolume'],guard='Actualfiberautomorphisms preserving the entire s,t family. These actions are not identified with basedparameterloops. All20 are flat algebraicclasses locally; oldconstant10withinold36 unchanged, with intersection6. TheotherfouroldconstantCMclasses areoutside theplane orbit.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'plane-automorphism-span-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS ranks36,20,union50,intersection6,new14',time.time()-start)
