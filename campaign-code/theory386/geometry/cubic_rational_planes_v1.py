from sage.all import *
from itertools import combinations,product
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();d=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,'x',6);F=R(d['integral_cubic']);A=PolynomialRing(QQ,'u',3);u=A.gens();hits=[];count=0;by={}
for piv in combinations(range(6),3):
 free=[(i,j)for i in range(3)for j in range(piv[i]+1,6)if j not in piv];n=0
 for vals in product((-1,0,1),repeat=len(free)):
  M=matrix(QQ,3,6)
  for i,j in enumerate(piv):M[i,j]=1
  for ij,v in zip(free,vals):M[ij]=v
  forms=[sum(M[i,j]*u[i]for i in range(3))for j in range(6)];G=R.hom(forms,A)(F);n+=1;count+=1
  if not G:hits.append(dict(pivots=piv,rows=[list(map(int,r))for r in M.rows()]))
 by[str(piv)]=n;print(piv,n,len(hits),flush=True)
out=dict(receiver='literaltheory329integralcubic overQ',coefficient_set=[-1,0,1],search='AlluniqueRREF3planeswithentriesinset; all20pivotcharts',tested=count,by_pivots=by,hits=hits,full_restricted_polynomial_zero_required=True,outside_V_class_not_inferred_from_plane_existence=True,all_rational_planes_excluded=False,algebraic_number_field_planes_excluded=False,elapsed_seconds=time.time()-start,automatic_promotions=0)
(P/'cubic-rational-plane-census-v1.json').write_text(json.dumps(out,indent=2));print('DONE',count,len(hits),time.time()-start)
