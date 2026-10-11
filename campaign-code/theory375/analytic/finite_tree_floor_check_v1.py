"""Independent exact finite tree Gram test across the density threshold."""
from pathlib import Path
from sage.all import AA,QQ,matrix
import json,itertools
q=2;R=3;r=QQ(4)/5;a=AA(2).sqrt();parent=('p',);nodes=[parent]
for k in range(R):nodes.extend(itertools.product(range(q),repeat=k))
y={v:(AA(0) if v==parent else (-1)**len(v)*a**(-len(v))) for v in nodes}
def childsum(v):
 if v==parent:return y[()]
 return sum((y.get(v+(i,),AA(0)) for i in range(q)),AA(0))
x={v:y[v]-r*childsum(v) for v in nodes}
def dist(v,w):
 if v==w:return 0
 if v==parent:return len(w)+1
 if w==parent:return len(v)+1
 l=0
 for z,t in zip(v,w):
  if z!=t:break
  l+=1
 return len(v)+len(w)-2*l
G=matrix(AA,[[r**dist(v,w) for w in nodes] for v in nodes]);beta=(1-r*r)/(1+r*a)**2
form=sum((x[v]*G[i,j]*x[w] for i,v in enumerate(nodes) for j,w in enumerate(nodes)),AA(0))
xnorm=sum((z*z for z in x.values()),AA(0));ynorm=sum((z*z for z in y.values()),AA(0))
assert form==(1-r*r)*R and ynorm==R
assert xnorm==R+2*r*a*(R-1)+r*r*(q*(R-1)+1)
minors=[(G-beta*matrix.identity(AA,len(nodes)))[:k,:k].det() for k in range(1,len(nodes)+1)]
assert all(d>0 for d in minors) and r>1/a
obj=dict(status='PASS',q=q,R=R,r=str(r),above_reduced_density_threshold=True,nodes=[list(v) for v in nodes],direct_distance_Gram_quadratic_value=str(form),ancestor_y_norm_square=str(ynorm),direct_x_norm_square=str(xnorm),sharp_floor_beta=str(beta),all_shifted_Gram_leading_minors_exactly_positive=True,arithmetic='Exact Sage real algebraic field AA; displayed decimals are isolating approximations, signs/equalities are exact.',automatic_promotions=0)
Path('campaign-code/theory375/analytic/finite-tree-floor-check-v1.json').write_text(json.dumps(obj,indent=2)+'\n');print(json.dumps(obj))
