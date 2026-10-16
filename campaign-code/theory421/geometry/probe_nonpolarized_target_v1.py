from sage.all import *
from pathlib import Path
import json,importlib.util,time
D=Path(__file__).parent;start=time.time();spec=importlib.util.spec_from_file_location('svc','campaign-code/theory420/geometry/hyperelliptic_cech_service_v1.py');svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc);print([x for x in dir(svc)if not x.startswith('_')][:30],flush=True)
# Exact actualcurvepointcounts pinWeilpolynomials, notcharacteristiczeroCM.
rows=[]
for d in [5,7,11]:
 g=(d-1)//2;counts=[];power=[]
 for n in range(1,2*g+1):
  k=GF(3**n,'a');N=1+sum(1 if x**d-1==0 else 2 if (x**d-1).is_square()else 0 for x in k);counts.append(int(N));power.append(3**n+1-N)
 E=[QQ(1)]
 for k in range(1,2*g+1):E.append(sum((-1)**(i-1)*E[k-i]*power[i-1]for i in range(1,k+1))/k)
 R=PolynomialRing(QQ,'u');u=R.gen();f=sum((-1)**i*E[i]*u**(2*g-i)for i in range(2*g+1));rows.append(dict(d=d,pointcounts=counts,Weil_polynomial=str(f)));print(rows[-1],flush=True)
(D/'target-Weil-output-v1.json').write_text(json.dumps(dict(rows=rows,automatic_promotions=0),indent=2)+'\n')
