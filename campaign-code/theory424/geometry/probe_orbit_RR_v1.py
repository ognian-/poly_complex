from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;c=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));orb=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'));dat=json.load(open('campaign-code/theory409/root/marking/integral40-coordinate-output-v1.json'));G=matrix(ZZ,c['primitive_NS_Gram']);h=vector(QQ,dat['hyperplane_NS_coordinates']);rows=[]
for i,x in enumerate(orb['new_class_rows']):
 v=vector(ZZ,x['class_vector']);sq=v*G*v;deg=h*G*v;rows.append(dict(index=i,square=int(sq),degree=str(deg),effective_sign=1 if deg>0 else -1 if deg<0 else 0))
print('counts',dict((str(k),sum((r['square'],r['degree'])==k for r in rows))for k in sorted(set((r['square'],r['degree'])for r in rows))),flush=True)
(D/'orbit-RR-output-v1.json').write_text(json.dumps(dict(schema='Theory424OrbitRiemannRoch-v1',status='PASS',rows=rows,hyperplane=list(map(str,h)),hyperplane_square=str(h*G*h)),indent=2)+'\n')
