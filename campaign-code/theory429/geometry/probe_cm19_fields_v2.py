from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,'x');rows=[]
for r in json.load(open(D/'cm19-frobenius-split-output-v1.json'))['rows']:
 p=r['prime'];P=R(r['Frobenius_polynomial']);K=NumberField(P,'pi');a=K.gen();disc=K.discriminant();powerdegrees={str(m):int((a**m).minpoly().degree())for m in[2,3,6,9,18]};print(p,disc,powerdegrees,time.time()-start,flush=True)
 rows.append(dict(prime=p,field_discriminant=str(disc),ramified_primes=list(map(str,disc.prime_divisors())),power_minpoly_degrees=powerdegrees,ordinary=r['ordinary'],irreducible=r['irreducible']))
out=dict(schema='Theory429CM19TwoSplitFrobeniusFields-v1',status='PASS-BOUNDED-FIELD-COMPARISON',rows=rows,nonisomorphic_fields=rows[0]['field_discriminant']!=rows[1]['field_discriminant'],guard='Absolute simplicity/endommorphism stabilization not yet certified by these finitely many powers. Thus distinct fields do not yet prove the characteristiczero Jacobian is nonCM. They give an exact trigger for a full root-of-unity ratio and specialization test.',automatic_promotions=0)
(D/'cm19-fields-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
