from sage.all import *
import json
from pathlib import Path
D=Path(__file__).parent
Q=PolynomialRing(QQ,'a');K=NumberField(Q.gen()**4+2,'a');a=K.gen();R=PolynomialRing(K,'z');E=K.extension(R.gen()**2-a*a*R.gen()-1,'z');z=E.gen();a=E(a)
raw=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'));p=[{tuple(e):E(c)for e,c in r['full_primitive_polynomial']}for r in raw['cycle_equations']];rr=sorted(set(e for q in p for e in q));M=matrix(E,[[q.get(e,0)for q in p]for e in rr]);dat=json.load(open(D/'octic-higher-jets-output-v1.json'));B=matrix(QQ,[[QQ(t)for t in r]for r in dat['bivariate_kernel']]);V=M*B.T;print('support',sum(bool(r)for r in V.rows()))
for e,r in zip(rr,V.rows()):
 if r:
  al=[u+1 for u in e];be=[(al[0]+al[1])%8,(al[3]+al[4])%8,al[2],al[5]];print(al,be)
for tc in raw['tangent_checks']:
 if tc['k']in['1','2']:
  vv=matrix(QQ,[[QQ(c)for c in tc[k]]for k in['v0_weights','v1_weights']]);print('k',tc['k'],'constant+Vk coefficientdim',B.stack(vv).rank(),'classdim',B.stack(vv).rank()-28)
