from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
import json,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R);src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);data=json.load(open(D/'work2-extension-output-v1.json'));P=PolynomialRing(QQ,'s');s=P.gen();sv=QQ(3)/5;per=vector(QQ,[P(x)(sv)for x in data['full85_periods']]);nn=vector(ZZ,data['certification_attempts'][-1]['failure']['integer_periods']);rad=P(data['radius'])(sv)
lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False);t=v[324]
for i in range(324):lp.add_constraint(v[i]<=t);lp.add_constraint(v[i]>=-t)
for j,i in enumerate(rows):lp.add_constraint(sum(B[j,k]*v[k]for k in range(324))==per[i]-nn[i])
lp.set_objective(t);val=QQ(lp.solve());sol=lp.get_values(v);u=vector(QQ,[sol.get(i,0)for i in range(324)]);assert max(abs(x)for x in u)==val and A*vector(QQ,[w[i]*u[i]for i in range(324)])==per-nn
out=dict(schema='Theory431Work2ChangedSectorHostile-v1',status='PASS',parameter=str(sv),integer_periods=list(nn),scaled324=list(map(str,u)),attained_radius=str(val),retained_branch_radius=str(rad),strictly_better_radius=bool(val<rad),exact_difference=str(rad-val),old_global_interval_unchanged=data['globally_certified_interval'],guard='One explicit contender at0.60; does not locate first global wall or establish the global winner at0.60.',automatic_promotions=0)
(D/'work2-hostile-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS strict',val<rad,'radii',float(val),float(rad),flush=True)
