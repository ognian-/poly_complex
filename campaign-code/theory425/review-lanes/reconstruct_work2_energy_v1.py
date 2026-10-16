from sage.all import *
from pathlib import Path
import json,time,os
os.chdir(Path(__file__).resolve().parents[3]);D=Path(__file__).resolve().parent;start=time.time()
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('def metric')],ns);A=ns['A'];ix=list(A.T.pivots());w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=A.matrix_from_rows(ix)*diagonal_matrix(w);G=(B*B.T).inverse();a=json.load(open('campaign-code/theory425/integral-history/work2-degeneracy-v1.json'));R=PolynomialRing(QQ,'s');s=R.gen();period=vector(R,a['full85_periods']);E=R(a['energy']);lo,hi=map(QQ,a['globally_certified_interval']);rows=[]
for j,sector in enumerate(a['all_sector_duals']):
 n=sector['integer_periods']
 if n==a['integer_periods']:continue
 rhs=vector(R,[period[i]-n[i]for i in ix]);gap=rhs*G*rhs-E;pts=[lo,hi]
 if gap.degree()==2 and gap[2]>0 and lo<-gap[1]/(2*gap[2])<hi:pts.append(-gap[1]/(2*gap[2]))
 v=min(gap(x)for x in pts);assert v>0
 rows.append({'sector_index':j,'integer_periods':n,'radius_independent_gap':str(gap),'exact_minimum':str(v),'interior_vertex_checked':len(pts)==3})
assert len(rows)==80
out={'schema':'Theory425IndependentWork2RadiusFreeEnergy-v1','status':'PASS','rows':rows,'interval':[str(lo),str(hi)],'proof':'Unconstrained minimum of norm squared under B u=period-n is rhs^T(BB^T)^-1 rhs, globally in s and independently of every Linfinity radius branch. Each exact quadratic gap against actual current energy is strictly positive at its endpoints and interior convex vertex if present.','qualification':'Use this radius-independent certificate for new global secondary optimality. The producer carried old all80_secondary_gaps rather than the explicitly corrected Theory424 radius-independent-energy packet; their positivity alone should not waive their inherited bound-scope audit.','seconds':time.time()-start,'automatic_promotions':0}
(D/'independent-work2-energy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS80 radius-independent gaps over new interval',time.time()-start,flush=True)
