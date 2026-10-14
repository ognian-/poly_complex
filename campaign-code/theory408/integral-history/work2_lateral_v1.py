from sage.all import *
from pathlib import Path
from fractions import Fraction
from itertools import product
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in['A','Ar','rows']];metric=ns['metric'];w=[QQ(1)+QQ(i%3)/5 for i in range(324)];old=json.load(open(D/'work2-next-branch-v1.json'));P=PolynomialRing(QQ,'t');mid=sum(map(QQ,old['global_interval']))/2;p0=vector(QQ,[P(s)(mid)for s in old['full85_periods']]);n=vector(ZZ,old['integer_periods']);dual=[vector(QQ,z['dual'])for z in old['all_sector_duals']];raw=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'));p2800=vector(QQ,[P(s)(2800)for s in old['full85_periods']]);R2800=P(old['radius'])(2800);out=[]
for j,eps in[(17,QQ(1)/1000),(89,-QQ(1)/1000)]:
 p=p0+eps*A.column(j);rhs=p-n;sol=ns['M']['exact_sector']([Fraction(str(v))for v in rhs],[Fraction(str(v))for v in w],True);R=QQ(sol['radius']);prim={i:QQ(q)for i,q in sol['primal'].items()};mm=metric(rhs,w,R,prim);E=QQ(mm['energy']);norms=[sum(abs(A[i,k])*w[k]for k in range(324))for i in range(85)];boxes=[range(ceil(p[i]-norms[i]*R),floor(p[i]+norms[i]*R)+1)for i in range(85)];secs=[vector(ZZ,z)for z in product(*boxes)if sum(z[:81])==0];mins=[]
 for nn in secs:
  gap=max(y*(p-nn)-R for y in dual);mins.append(gap)
 assert min(mins)>=0
 B=Ar*matrix.diagonal(w);gaps=[]
 for zz in raw['all_secondary_results']:
  if vector(ZZ,zz['integer_periods'])==n:continue
  vv=vector(QQ,zz['scaled_minimizer']);ll=vector(QQ,zz['equality_multipliers']);gg=2*vv+B.T*ll;mu=sum(-sg*gg[i]for i,sg in zz['active_bounds']);lower=QQ(zz['energy'])-ll*vector(QQ,[(p-p2800)[i]for i in rows])-mu*(R-R2800);gaps.append(lower-E)
 assert min(gaps)>0
 out.append({'perturbed_face_address':j,'face_cochain_increment':str(eps),'all85_periods':list(map(str,p)),'radius':str(R),'actual_sector':list(map(int,n)),'global_sector_count':len(secs),'all_sector_min_dual_gap':str(min(mins)),'all80_secondary_min_gap':str(min(gaps)),'metric':mm,'authority':'Exact LP,KKT,complete integersectorbounds andsecondarysupportinggaps'});print('lateral',j,'sectors',len(secs),'radius',float(R),'gap',float(min(gaps)),flush=True)
(D/'work2-lateral-v1.json').write_text(json.dumps({'schema':'Theory408ActualWork2OffRayInputs-v1','rows':out,'remaining':'These two off-ray changes do not classify arbitrary84phasefan, mixed-starcones or globallyequivariantselectors.','automatic_promotions':0},indent=2)+'\n')
