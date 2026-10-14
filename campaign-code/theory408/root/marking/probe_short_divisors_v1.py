from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
r=json.load(open(D/'integral-gluing-output-v1.json'));p=json.load(open(D/'polarized-product-output-v1.json'))
N=matrix(QQ,r['primitive_NS_original22']);G=matrix(QQ,r['primitive_NS_Gram']);J=matrix(QQ,r['known_geometric_lattice_original22']);M=matrix(ZZ,p['NS_positive_metric']);h=vector(QQ,[0]*20+[1,1]);hc=N.solve_left(h)
C=N.solve_left(J);print('geometric quotient Smith',C.change_ring(ZZ).elementary_divisors(),flush=True)
v=pari(M).qfminim(6)[2].sage();print('short count',v.ncols(),flush=True)
rows=[]
for x in v.columns():
 x=vector(QQ,x);deg=x*G*hc;sq=x*G*x
 if deg<0:x=-x;deg=-deg
 coord=C.solve_left(x);missing=any(y not in ZZ for y in coord)
 if deg>0 and sq==-2:
  rows.append(dict(NScoords=[str(y)for y in x],original22=[str(y)for y in x*N],degree=str(deg),square=str(sq),outside_known_lattice=missing,known_coefficients=[str(y)for y in coord]))
out=dict(schema='Theory408ShortPrimitiveDivisorCandidates-v1',status='COMPUTED',automatic_promotions=0,quotient_smith=[int(y)for y in C.change_ring(ZZ).elementary_divisors()],bound=6,method='Exact PARI qfminim on positive geometric metric',rows=rows,root_count=len(rows),degree1=sum(x['degree']=='1'for x in rows),degree2=sum(x['degree']=='2'for x in rows),outside_known=sum(x['outside_known_lattice']for x in rows),guard='Integral (1,1) root class plus positive ample degree gives effective divisor by K3 RR; no equations yet.')
(D/'short-divisor-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:out[k]for k in ['root_count','degree1','degree2','outside_known']})
