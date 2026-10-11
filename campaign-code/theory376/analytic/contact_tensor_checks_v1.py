from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json, math

D=Path(__file__).resolve().parent
ids=range(3)
C={(0,1,2):F(1),(1,0,2):F(-1)}
G={(i,j,k):(C.get((i,j,k),0)-C.get((j,k,i),0)+C.get((k,i,j),0))/2
   for i,j,k in product(ids,repeat=3)}
G={k:v for k,v in G.items() if v}
R={}
for i,j,k,l in product(ids,repeat=4):
 v=sum(G.get((j,k,m),0)*G.get((i,m,l),0)-G.get((i,k,m),0)*G.get((j,m,l),0)-C.get((i,j,m),0)*G.get((m,k,l),0)for m in ids)
 if v:R[i,j,k,l]=v
Ric={(j,k):sum(R.get((i,j,k,i),0)for i in ids)for j,k in product(ids,repeat=2)}
Ric={k:v for k,v in Ric.items()if v}
assert Ric=={(0,0):F(-1,2),(1,1):F(-1,2),(2,2):F(1,2)}
def deriv(T,rank):
 out={}
 for inds in product(ids,repeat=rank+1):
  p,*old=inds;v=F(0)
  for s,i in enumerate(old):
   for m in ids:
    rep=list(old);rep[s]=m
    v-=G.get((p,i,m),0)*T.get(tuple(rep),0)
  if v:out[inds]=v
 return out
def norm(T):return sum(v*v for v in T.values())
rows=[]
for name,T,rk in [('Riemann',R,4),('Ricci',Ric,2)]:
 for order in range(5):
  rows.append({'tensor':name,'derivative_order':order,'rank':rk+order,'homogeneous_a_degree':order+2,
   'norm_squared_coefficient':str(norm(T)),'entries':{','.join(str(i+1)for i in k):str(v)for k,v in sorted(T.items())}})
  if order<4:T=deriv(T,rk+order)
assert rows[0]['norm_squared_coefficient']=='11/4'
assert rows[5]['norm_squared_coefficient']=='3/4'
assert rows[6]['norm_squared_coefficient']=='1'
assert rows[7]['norm_squared_coefficient']=='3/2'
# New higher derivatives and generic polynomial contraction values.
trric3=sum(Ric.get((i,j),0)*Ric.get((j,k),0)*Ric.get((k,i),0)for i,j,k in product(ids,repeat=3))
trric4=sum(Ric.get((i,j),0)*Ric.get((j,k),0)*Ric.get((k,l),0)*Ric.get((l,i),0)for i,j,k,l in product(ids,repeat=4))
new_contractions={'tr_Ric_cubed_a6':str(trric3),'tr_Ric_fourth_a8':str(trric4)}
out={'automatic_promotions':0,'a':'2 h^(-3/2)','curvature_convention':'R(X,Y)Z=nabla_X nabla_Y Z-nabla_Y nabla_X Z-nabla_[X,Y]Z; array <R(e_i,e_j)e_k,e_l>',
 'index_base':1,'connection':{','.join(str(i+1)for i in k):str(v)for k,v in sorted(G.items())},
 'covariant_tensors':rows,'new_contractions':new_contractions,
 'source_constant_guard':'No universal P3/P4 coefficient imported or independently verified by arrays.'}
(D/'contact-tensor-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'norms':[{k:v for k,v in r.items()if k!='entries'}for r in rows],'new_contractions':new_contractions},indent=2))
