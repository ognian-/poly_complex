from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;t0=time.time();p=json.load(open(D/'second-field-output-v1.json'));Q=PolynomialRing(QQ,'x');K=NumberField(Q(p['Kpoly']),'k');k=K.gen();g=sage_eval(p['g'],locals=dict(k=k));z12=sage_eval(p['z12'],locals=dict(k=k));R=PolynomialRing(K,'d');d=R.gen()
for a in [3,9]:
 fs=(d**3-a*g*g).factor();print(a,[(f.degree(),e)for f,e in fs],time.time()-t0,flush=True)
 if all(f.degree()==1 for f,e in fs):
  (D/'second-field-kummer-relation-v1.json').write_text(json.dumps(dict(multiplier=a,roots=[str(-f[0]/f[1])for f,e in fs]),indent=2)+'\n')
