from pathlib import Path
from sage.all import *
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w);r=json.load(open('campaign-code/theory398/integral-history/work2-next-wall-v1.json'));old={'active_bounds':json.load(open('campaign-code/theory398/integral-history/work2-postwall-release-v1.json'))['results'][0]['active']};P=PolynomialRing(QQ,'t');t=P.gen();x=vector(P,[P(q)for q in r['full324']]);u=vector(P,[x[i]/w[i]for i in range(324)]);lo,end=map(QQ,r['global_interval']);l0,l1=[vector(QQ,q)for q in r['endpoint_multipliers']];g0=2*vector(QQ,[q(lo)for q in u])+B.transpose()*l0;g1=2*vector(QQ,[q(end)for q in u])+B.transpose()*l1;act=list(map(tuple,old['active_bounds']));cand=[i for i,sg in act if not g1[i]and g0[i]];print('candidates',cand,flush=True)
qq=ceil(end);RR=P(r['radius'])(qq);rhs=Ar*vector(QQ,[q(qq)for q in x]);from sage.numerical.mip import MixedIntegerLinearProgram
out=[]
for removed in cand:
 ac=[(i,sg)for i,sg in act if i!=removed];free=[i for i in range(324)if i not in{i for i,sg in ac}];BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);b=rhs-sum((B.column(i)*sg*RR for i,sg in ac),vector(QQ,len(rows)));uv=vector(QQ,324);vals=T.transpose()*(T*T.transpose()).solve_right(vector(QQ,[b[i]for i in ind]))
 for i,v in zip(free,vals):uv[i]=v
 for i,sg in ac:uv[i]=sg*RR
 if B*uv!=rhs or max(map(abs,uv))>RR:continue
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False)
 for i in free:lp.add_constraint(sum(B[j,i]*v[j]for j in range(len(rows)))==-2*uv[i])
 for i,sg in ac:lp.add_constraint(sg*(2*uv[i]+sum(B[j,i]*v[j]for j in range(len(rows))))<=0)
 lp.set_objective(0)
 try:lp.solve()
 except Exception:continue
 lv=lp.get_values(v);lm=vector(QQ,[lv.get(j,0)for j in range(len(rows))]);out.append(dict(t=str(qq),removed=removed,radius=str(RR),full324_minimizer=list(map(str,[uv[i]*w[i]for i in range(324)])),energy=str(uv*uv),equality_multipliers=list(map(str,lm)),active=ac));print('successrelease',removed,flush=True);break
(D/'work2-postwall-release-v1.json').write_text(json.dumps(dict(schema='Theory399Work2ExactPostwallRelease-v1',candidates=cand,results=out,status='actualretainedsectorpivot'if out else'exactsingle-releaseprobeinsufficient',guard='AllKKTandoriginalperiodrowscheckedforeachsuccess; completeallsectorcontinuationbeyondthewallrequiresseparatecomparisons.',automatic_promotions=0),indent=2)+'\n')
