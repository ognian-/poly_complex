"""Independent Sage coefficient/linear-algebra reconstruction of the new 2-adic obstruction."""
import json
from itertools import combinations, product
from pathlib import Path
from sage.all import PolynomialRing, ZZ, GF, matrix, vector
ROOT=Path(__file__).resolve().parents[3]
F=PolynomialRing(ZZ,names=tuple('x'+str(i) for i in range(6)))(json.loads((ROOT/'theory329-scroll-receiver.json').read_text())['integral_cubic'])
R=PolynomialRing(ZZ,names=('a','b','c'));a,b,c=R.gens();z=(a,b,c)
def coefficients(rows,mod):
 forms=[sum(z[i]*rows[i][j] for i in range(3)) for j in range(6)]
 return {tuple(m):int(v)%mod for m,v in F(*forms).dict().items() if int(v)%mod}
planes=[];count=0
for pivots in combinations(range(6),3):
 free=[(i,j) for i in range(3) for j in range(pivots[i]+1,6) if j not in pivots]
 for vals in product((0,1),repeat=len(free)):
  rows=[[0]*6 for _ in range(3)]
  for i,j in enumerate(pivots):rows[i][j]=1
  for (i,j),v in zip(free,vals):rows[i][j]=v
  count+=1
  if not coefficients(rows,2):planes.append((pivots,rows))
assert count==1395 and len(planes)==6
mons=sorted((i,j,3-i-j) for i in range(4) for j in range(4-i));levels=[len(planes)]
for e in range(1,5):
 q=2**e;new=[]
 for pivots,rows in planes:
  positions=[(i,j) for i in range(3) for j in range(6) if j not in pivots]
  base=coefficients(rows,2*q);columns=[]
  for i,j in positions:
   changed=[list(r) for r in rows];changed[i][j]+=q
   co=coefficients(changed,2*q)
   columns.append([((co.get(m,0)-base.get(m,0))//q)%2 for m in mons])
  A=matrix(GF(2),columns).transpose();rhs=vector(GF(2),[(-base.get(m,0)//q)%2 for m in mons])
  try:part=A.solve_right(rhs)
  except ValueError:continue
  kernel=A.right_kernel().basis()
  for cs in product((0,1),repeat=len(kernel)):
   cor=part+sum((cs[i]*kernel[i] for i in range(len(kernel))),vector(GF(2),[0]*9))
   rr=[list(r) for r in rows]
   for (i,j),v in zip(positions,cor):rr[i][j]+=q*int(v)
   assert not coefficients(rr,2*q)
   new.append((pivots,rr))
 planes=new;levels.append(len(planes))
assert levels==[6,8,7,2,0]
receipt={'schema':'Theory358IndependentSageCubicObstruction-v1','complete_Gr3_6_F2_points':count,'plane_lift_counts_mod_2_4_8_16_32':levels,'independent_polynomial_backend':'Sage multivariate ZZ polynomial evaluation','independent_linear_solver':'Sage finite-field solve_right/right_kernel','Q2_plane_obstruction':True,'geometric_plane_over_extension_obstruction':False,'automatic_promotions':0}
(ROOT/'campaign-code/theory358/geometry/independent-sage-cubic.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps(receipt,sort_keys=True))
