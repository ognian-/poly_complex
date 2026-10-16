from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;raw=json.loads((D/'physical-polynomial-certificate-output-v1.json').read_text());R=PolynomialRing(QQ,names=('b0','b1','b2','e'),order='degrevlex');b0,b1,b2,e=R.gens();ps=list(map(R,raw['input_polynomials']));h=R(raw['eliminants'][0]);I=R.ideal(ps)
print('lift started',flush=True);v=h.lift(I);assert sum(v[i]*ps[i]for i in range(4))==h
out=dict(schema='Theory425GaussianEliminantMembership-v1',ring=str(R),eliminant=str(h),multipliers=list(map(str,v)),input_polynomials=list(map(str,ps)),exact_identity_verified=True,identity='sum(multiplier_i * input_polynomial_i)=eliminant',automatic_promotions=0,root_adjudicated=False)
with gzip.GzipFile(filename='',mode='wb',fileobj=open(D/'physical-membership-output-v1.json.gz','wb'),mtime=0)as f:f.write((json.dumps(out,indent=2)+'\n').encode())
print('PASS exact polynomial identity',len(str(v)),flush=True)
