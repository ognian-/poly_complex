"""Global primary successor branch, using the actual wall primal and0.60 primal."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R)
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)])
old=json.load(open(R/'campaign-code/theory431/integral-history/work2-extension-output-v1.json'));wall=json.load(open(D/'work2-wall-output-v2.json'));host=json.load(open(R/'campaign-code/theory431/integral-history/work2-hostile-output-v1.json'))
P=PolynomialRing(QQ,'s');s=P.gen();period=vector(P,wall['full85_periods']);lo=QQ(wall['first_primary_crossing']);hi=QQ(3)/5;r=QQ(host['attained_radius']);c=wall['crossing_candidates'][0];nn=vector(ZZ,c['integer_periods']);assert list(nn)==host['integer_periods']
ul=vector(QQ,c['scaled324_at_crossing']);uh=vector(QQ,host['scaled324']);u=ul+(s-lo)/(hi-lo)*(uh-ul)
assert A*vector(P,[w[i]*u[i]for i in range(324)])==period-nn
assert all(abs(u[i](z))<=r for i in range(324)for z in[lo,hi])
y=vector(QQ,c['primary_dual']);assert y*(period-nn)==r and sum(abs(v)*w[i]for i,v in enumerate(A.T*y))==1
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*r)(lo),(period[i]-norms[i]*r)(hi))),floor(max((period[i]+norms[i]*r)(lo),(period[i]+norms[i]*r)(hi)))+1)for i in range(85)]
sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0]
pool=list({tuple(z['dual']):vector(QQ,z['dual'])for z in old['all_sector_duals']+wall['excluded_through_three_fifths']}.values())+[y]
cert=[];missing=[]
for n in sectors:
 found=next((q for q in pool if min((q*(period-vector(ZZ,n))-r)(lo),(q*(period-vector(ZZ,n))-r)(hi))>=0),None)
 if found is None:missing.append(n);continue
 cert.append(dict(integer_periods=n,dual=list(map(str,found)),gap=str(found*(period-vector(ZZ,n))-r)))
out=dict(schema='Theory432ActualWork2SuccessorPrimary-v1',status='PASS'if not missing else'PARTIAL',interval=[str(lo),str(hi)],radius=str(r),integer_periods=list(nn),scaled324=list(map(str,u)),exact_primal_all_interval=True,own_sector_dual_exact=True,global_primary_certificate=not missing,sector_count=len(sectors),sector_certificates=cert,unexcluded_sectors=missing,secondary_optimizer_supplied=False,guard='Literal primary optimal branch; exact secondary winner after wall and complete further fan remain separate.',automatic_promotions=0)
(D/'work2-successor-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('SUCCESSOR',out['status'],'sectors',len(sectors),'missing',len(missing),flush=True)
