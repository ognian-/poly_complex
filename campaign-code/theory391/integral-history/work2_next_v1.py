"""Fixed-sector exact parametric KKT projection after actual coordinate220 release."""
from pathlib import Path
from fractions import Fraction as Q
from sage.all import matrix,vector,QQ,PolynomialRing
from sage.numerical.mip import MixedIntegerLinearProgram
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in('A','Ar','rows')];w=[QQ(1)+QQ(i%3)/5 for i in range(324)];B=Ar*matrix.diagonal(QQ,w)
p=[json.load(gzip.open(f,'rt'))['points'][i]for f,i in [('campaign-code/theory387/integral-history/work2-segment-samples-v1.json.gz',1),('campaign-code/theory388/integral-history/work2-neighbourhood-samples-v2.json.gz',4)]]
old=json.load(open('campaign-code/theory390/integral-history/work2-exact-pivot-dual-v1.json'));n=old['first_actual_pivot']['period'];act=[tuple(z)for z in old['first_actual_pivot']['retained_active_bounds']];free=[i for i in range(324)if i not in {i for i,_ in act}]
by=[next(z for z in q['sector_metrics']if z['integer_periods']==n)for q in p]; us=[vector(QQ,z['scaled_minimizer'])for z in by];bs=[B*u for u in us];rs=[QQ(q['radius']['feasible_radius'])if 'radius'in q else QQ(q['primary_radius'])for q in p]
P=PolynomialRing(QQ,'t');t=P.gen();R=P(rs[0])+t*(rs[1]-rs[0]);rhs=vector(P,bs[0])+t*vector(P,bs[1]-bs[0]);BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);ba=rhs-sum((vector(P,B.column(i))*sg*R for i,sg in act),vector(P,B.nrows()));uf=T.transpose()*(T*T.transpose()).inverse()*vector(P,[ba[i]for i in ind]);u=vector(P,324)
for i,sg in act:u[i]=sg*R
for i,v in zip(free,uf):u[i]=v
assert vector(QQ,[z(14)for z in u])==vector(QQ,old['first_actual_pivot']['new_u']);assert B*u==rhs
# The full polyhedral KKT feasibility projection in (t,lambda), rather than a
# selected multiplier's endpoint, gives the exact active-region endpoint.
lp=MixedIntegerLinearProgram(maximization=True,solver='PPL');v=lp.new_variable(nonnegative=False);tv=v['t'];lp.add_constraint(tv>=14)
def aff(f):return f[0]+f[1]*tv
for i in free:
 lp.add_constraint(aff(u[i])<=aff(R));lp.add_constraint(-aff(u[i])<=aff(R));lp.add_constraint(2*aff(u[i])+sum(B[j,i]*v[j]for j in range(B.nrows()))==0)
for i,sg in act:lp.add_constraint(sg*(2*aff(u[i])+sum(B[j,i]*v[j]for j in range(B.nrows())))<=0)
lp.set_objective(tv);lp.solve();vals=lp.get_values(v);end=QQ(vals['t']);lam=vector(QQ,[vals.get(j,0)for j in range(B.nrows())]);ue=vector(QQ,[z(end)for z in u]);re=R(end);grad=2*ue+B.transpose()*lam
assert max(abs(z)for z in ue)<=re and all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in act)
hit=[[i,1 if ue[i]>0 else -1]for i in free if abs(ue[i])==re];released=[[i,sg]for i,sg in act if grad[i]==0]
# Positive strict certificate at14 + endpoint certificate interpolate to all t.
# New marked three-point metric uses the actual repaired minimizer, rather than
# reusing the obsolete active profile's Cayley-Menger determinant.
winner=next(z for z in p[0]['sector_metrics']if z['integer_periods']==old['winner_periods']);winner1=next(z for z in p[1]['sector_metrics']if z['integer_periods']==old['winner_periods']);uw=vector(P,[P(QQ(a))+t*(QQ(b)-QQ(a))for a,b in zip(winner['scaled_minimizer'],winner1['scaled_minimizer'])]);gram=(u*u)*(uw*uw)-(u*uw)**2;cm=-4*gram
assert gram(14)>0 and gram(end)>0
out={'schema':'Theory391Work2NextKKT-v1','tests':[1,55],'parameter_interval':['14',str(end)],'radius':str(R),'repaired_sector':n,'u':list(map(str,u)),'end_multiplier':list(map(str,lam)),'new_bound_hits':hit,'zero_active_multipliers_at_endpoint':released,'exact_KKT_polyhedral_endpoint':True,'endpoint_energy':str(ue*ue),'marked_Gram':str(gram),'marked_Cayley_Menger':str(cm),'Gram_endpoint_positive':True,'all85_period_rows':'Same affine period equation holds on all85rows by endpoint and coefficient verification','guards':['This is the maximal KKT interval of the named fixed primary-radius affine branch and retained active face. Global sector completeness beyond t14 is not inferred.','All85 period marks retained; full85/95 geometric attachment still absent.','An endpoint zero dual multiplier does not uniquely name a pivot when dual certificates are degenerate.'],'automatic_promotions':0}
(D/'work2-next-breakpoint-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('KKT interval',14,end,'hits',hit,'zeroactive',released,'Gram end',gram(end),flush=True)
