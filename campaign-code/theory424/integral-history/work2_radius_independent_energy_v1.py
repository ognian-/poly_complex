from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);G=(B*B.T).inverse();old=json.load(open(D/'work2-next-dual-v1.json'));P=PolynomialRing(QQ,'s');s=P.gen();period=vector(P,old['full85_periods']);lo,hi=map(QQ,old['globally_certified_interval']);E=P(old['energy']);current=old['integer_periods'];out=[]
for j,row in enumerate(old['all_sector_duals']):
 nn=row['integer_periods']
 if nn==current:continue
 rhs=vector(P,[period[i]-nn[i]for i in rows]);gap=rhs*G*rhs-E;points=[lo,hi]
 if gap.degree()==2 and gap[2]>0:
  vertex=-gap[1]/(2*gap[2])
  if lo<vertex<hi:points.append(vertex)
 minimum=min(gap(x)for x in points);out.append(dict(sector_index=j,gap=str(gap),minimum=str(minimum),positive=minimum>0))
assert len(out)==80 and all(r['positive']for r in out)
z=dict(schema='Theory424Work2RadiusIndependentEnergy-v1',status='PASS',rows=out,proof='For every competing integersector, unconstrained minimum of||u||² underB u=period-sector is rhs^T(BB^T)^-1rhs. Thislowerbound is independent ofthechangedLinf radius; exact quadratic minima onthefull interval remainaboveactualcurrentenergy.',radius_dependent_old_support_not_needed=True,automatic_promotions=0);(D/'work2-independent-energy-v1.json').write_text(json.dumps(z,indent=2)+'\n');print('PASS80 independentoriginalenergy gaps')
