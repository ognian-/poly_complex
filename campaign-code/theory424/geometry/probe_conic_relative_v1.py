from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];d=json.load(open('campaign-code/theory421/root/pencil-relative-extension-output-v3.json'));P=PolynomialRing(QQ,'w');w=P.gen();K=NumberField(P(cat[49]['coefficient_field']['g_polynomial']),'g',check=False);g=K.gen();S=PolynomialRing(K,'T');T=S.gen()
rows={}
for label,f in [('cube_g',T**3-g*g),('i',T*T+1),('zeta3',T*T+T+1)]:
 fac=list(f.factor());rows[label]=[dict(polynomial=str(a),multiplicity=int(b),degree=int(a.degree()))for a,b in fac];print(label,rows[label],time.time()-start,flush=True)
(D/'conic-relative-base-output-v1.json').write_text(json.dumps(dict(schema='Theory424ConicRelativeBase-v1',status='PASS',factors=rows,seconds=time.time()-start),indent=2)+'\n')
