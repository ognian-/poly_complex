from sage.all import *
from pathlib import Path
import json
R=PolynomialRing(QQ,'ell');ell=R.gen();F=R.fraction_field()
data=json.loads(Path('campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json').read_text())
p={k:F(sage_eval(v,locals={'ell':ell})) for k,v in data['parameters'].items()}
u,ut,L=p['u'],p['target_u'],p['lambda2']
a=4/(u*u-1);b=4/(ut*ut-1)
out={k:str(v.factor()) for k,v in dict(u=u,ut=ut,lambda2=L,ds8=a,dt8=b,ratio=b/a,lambda8ratio=L**4*b/a).items()}
Path('campaign-code/theory438/moving/kummer-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
