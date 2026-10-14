from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;t0=time.time()
base=json.load(open('campaign-code/theory409/root/marking/second-field-output-v1.json'))
cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves']
R=PolynomialRing(QQ,'x');K=NumberField(R(base['Kpoly']),'k');T=PolynomialRing(K,'w');w=T.gen()
p=T(cat[0]['field']['g_polynomial']);print('factoring degree16 first conic polynomial over degree64 current field',flush=True)
fac=p.factor();print('factor degrees',[(int(f.degree()),int(e))for f,e in fac],time.time()-t0,flush=True)
out=dict(schema='Theory410CommonConicFieldProbe-v1',automatic_promotions=0,status='PASS',base_degree=int(K.degree()),factor_degrees=[int(f.degree())for f,e in fac],linear_roots=[str(-f[0]/f[1])for f,e in fac if f.degree()==1],elapsed_seconds=time.time()-t0,guard='Algebraic roots alone do not fix their common complex place or original marked classes.')
(D/'common-conic-field-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
