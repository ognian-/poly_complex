from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
for p in [31,151]:
 assert p%15==1 and p%4==3
 k=GF(p);R=PolynomialRing(k,'x');x=R.gen();f=(x**15-1)**((p-1)//2);H=matrix(k,7,7,lambda i,j:f[p*(i+1)-(j+1)])
 assert H.is_diagonal() and H.det()!=0
 E=EllipticCurve(k,[-1,0]);assert E.trace_of_frobenius()==0
 rows.append(dict(prime=p,C15_Hasse_Witt_diagonal=list(map(int,H.diagonal())),C15_p_rank=int(H.rank()),CM_i_elliptic_trace=0))
out=dict(schema='Theory428CM15RejectNewCMiH1Donor-v1',status='PASS',receiver='Actual C15:y²=x15−1 genus7 Jacobian, not just its primitivefourfold factor.',rows=rows,proof='At good primes p31 and151 the entire C15 Jacobian is ordinary, while a j1728 elliptic curve is supersingular. A nonzero characteristiczero H1 correspondence from a power of this CM-i elliptic curve would yield an elliptic isogeny factor after a finite field extension on good reduction, impossible because slopes0,1 and1/2 remain disjoint under finite extension. Thus the new octic CM-i donor supplies no nonzero H1 map to this actual J15.',scope='Excludes this new donor H1 route only. It does not exclude higher-codimension correspondences or arbitrary CM15 exceptional cycles, and does not erase the existing same-surface H1 maps.',remaining='A non-tautological matching CM15 producer with the actual nonzero ordered four-cup and exceptional markings.',automatic_promotions=0,root_adjudicated=False)
(D/'cm15-cm-i-receiver-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual CM15 versus new octic CM-i donor, two good primes')
