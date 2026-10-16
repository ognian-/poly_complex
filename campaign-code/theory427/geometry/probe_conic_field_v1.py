from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];P=PolynomialRing(QQ,'w');gp=P(cat[49]['coefficient_field']['g_polynomial']);K=NumberField(gp,'g');g=K.gen();print('field16',time.time()-start,flush=True)
roots=gp.change_ring(K).roots(multiplicities=False);print('internal roots',len(roots),time.time()-start,flush=True)
CC=ComplexField(160);embs=K.embeddings(CC);emb=min(embs,key=lambda f:abs(f(g)-CC(-2.235733251083804,-.169832578735426)));target=emb(g).conjugate();bar=min(roots,key=lambda x:abs(emb(x)-target));print('conjugate error',abs(emb(bar)-target),time.time()-start,flush=True)
rows=[]
for x in [-1,2,-2,-3]:
 rootsx=(P.gen()**2-x).change_ring(K).roots(multiplicities=False);rows.append(dict(square=x,roots=list(map(str,rootsx))))
out=dict(schema='Theory427ConicSmallField-v1',status='FIELD-STAGE',field_polynomial=str(gp),gbar=str(bar),conjugate_in_field=bool(abs(emb(bar)-target)<CC(2)**(-120)),internal_root_count=len(roots),quadratic_roots=rows,seconds=time.time()-start,automatic_promotions=0)
(D/'conic-field-stage-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
