from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(ZZ,'x');x=R.gen();d0=R(2);d1=x
for n in range(2,20):d0,d1=d1,x*d1-d0
f=(x-2)*(d1+6);rows=[]
for p in [191,229]:
 fp=f.change_ring(GF(p));assert fp.gcd(fp.derivative())==1
 print('begin',p,time.time()-start,flush=True)
 pol=pari(fp).hyperellcharpoly();P=R(pol);print(p,P,time.time()-start,flush=True)
 rows.append(dict(prime=p,Frobenius_polynomial=str(P),irreducible=P.is_irreducible(),ordinary=ZZ(P[9])%p!=0,discriminant=str(P.discriminant())))
(D/'cm19-frobenius-split-output-v1.json').write_text(json.dumps(dict(status='PASS',rows=rows,automatic_promotions=0),indent=2)+'\n')
