from pathlib import Path
from fractions import Fraction as Q
import json,gzip,runpy
D=Path(__file__).resolve().parent;s=(D/'work2_offdiagonal_v1.py').read_text();ns={'__file__':str(D/'work2_offdiagonal_v1.py')};exec(s[:s.index('rows=[]')],ns);C,cycles,cochain=[ns[k]for k in('C','cycles','cochain')];old=json.load(gzip.open('campaign-code/theory383/integral-history/work2-diagonal-v1.json.gz','rt'));t=Q(47,100);x,y=old['anisotropic_probes'][1:];a,b=Q(x['t']),Q(y['t']);q=(t-a)/(b-a);w=list(map(Q,old['anisotropic_weights']));radii=[]
for i in(0,1):
 u,v=x['two_declared_sectors'][i],y['two_declared_sectors'][i];assert u['integer_periods']==v['integer_periods'];z=C.add(({int(j):Q(c)for j,c in u['residual']},1-q),({int(j):Q(c)for j,c in v['residual']},q));R=(1-q)*Q(u['radius'])+q*Q(v['radius']);n=u['integer_periods'];p=[C.evaluate(cochain(t,t),c)-nj for c,nj in zip(cycles,n)];assert all(C.evaluate(z,c)==pj for c,pj in zip(cycles,p));assert all(abs(c)<=R*w[j]for j,c in z.items());d=list(map(Q,u['dual']));assert sum(di*pi for di,pi in zip(d,p))==R;radii.append(str(R))
new=json.load(gzip.open(D/'work2-chambers-v1.json.gz','rt'))['rows'][-1];assert Q(new['a'])==t
(D/'trajectory-budget-check-v1.json').write_text(json.dumps(dict(t=str(t),old_two_sector_radii=radii,new_two_sector_radii=[radii[0],new['radius']],exact_primal_interpolation_and_dual_checked=True,in_sample=True,automatic_promotions=0),indent=2));print(radii,new['radius'])
