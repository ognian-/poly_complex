from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;t0=time.time();b=json.load(open('campaign-code/theory409/root/marking/second-field-output-v1.json'));Q=PolynomialRing(QQ,'x');K0=NumberField(Q(b['Kpoly']),'k');k=K0.gen();R=PolynomialRing(K0,'r');r=R.gen();L=K0.extension(r**3-3,'r');print('tower constructed',time.time()-t0,flush=True)
models=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'));T=PolynomialRing(L,'w');w=T.gen();out=[]
for i in [0,1]:
 f=T(models[i]['g_polynomial']);fs=f.factor();print('model',i,'degrees',[(a.degree(),e)for a,e in fs],time.time()-t0,flush=True)
 out.append({'model':i,'factor_degrees':[int(a.degree())for a,e in fs],'linear_roots':[str(-a[0]/a[1])for a,e in fs if a.degree()==1]})
(D/'common-complex-factor-output-v1.json').write_text(json.dumps({'schema':'Theory410CommonComplexTowerProbe-v1','base_degree':64,'tower_degree':192,'base_field':b['Kpoly'],'tower_relation':'r^3-3','rows':out,'elapsed':time.time()-t0,'automatic_promotions':0},indent=2)+'\n')
