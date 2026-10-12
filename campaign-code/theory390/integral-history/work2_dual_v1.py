"""Exact box dual bounds avoid requiring a stable numerical active set."""
from pathlib import Path
from fractions import Fraction as Q
from sage.all import matrix,vector,QQ,PolynomialRing
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in('A','Ar','rows')];w=[QQ(1)+QQ(i%3)/5 for i in range(324)];B=Ar*matrix.diagonal(QQ,w)
p0=json.load(gzip.open('campaign-code/theory387/integral-history/work2-segment-samples-v1.json.gz','rt'))['points'][1]
p1=json.load(gzip.open('campaign-code/theory388/integral-history/work2-neighbourhood-samples-v2.json.gz','rt'))['points'][4]
maps=[{tuple(v['integer_periods']):v for v in p['sector_metrics']}for p in [p0,p1]]
r=json.load(gzip.open(D/'work2-primary-t14-v1.json.gz','rt'));R=QQ(r['feasible_radius']);mins=[v for v in r['solved_sectors']if QQ(v['radius'])==R];winner=tuple(p0['sector_metrics'][p0['best_indices'][0]]['integer_periods'])
assert {tuple(v['integer_periods'])for v in mins}==set(maps[0])==set(maps[1]) and r['status']=='EXACT_GLOBAL_OPTIMUM'
def at(n,key):
 a=vector(QQ,maps[0][n][key]);b=vector(QQ,maps[1][n][key]);return a+14*(b-a)
uw=at(winner,'scaled_minimizer');lw=at(winner,'equality_multipliers');bw=vector(QQ,[QQ(r['periods'][i])-winner[i]for i in rows]);gw=2*uw+B.transpose()*lw
assert B*uw==bw and max(abs(x)for x in uw)<=R
assert all((g==0 if abs(u)<R else (g<=0 if u==R else g>=0))for u,g in zip(uw,gw))
energy=uw*uw;bounds=[]
for z in mins:
 n=tuple(z['integer_periods']);lv=at(n,'equality_multipliers');bp=vector(QQ,[QQ(r['periods'][i])-n[i]for i in rows]);g=B.transpose()*lv
 clipped=vector(QQ,[max(-R,min(R,-gi/2))for gi in g]);lb=-(lv*bp)+clipped*clipped+g*clipped
 extrapolated=at(n,'scaled_minimizer')
 bounds.append(dict(period=n,dual_lower_bound=str(lb),winner_gap_lower_bound=str(lb-energy),clipped_coordinates=sum(clipped[i]!=extrapolated[i]for i in range(324))))
 assert lb>=energy if n==winner else lb>energy
print('all105 dual bounds accepted, winner',energy,flush=True)
old=json.load(open('campaign-code/theory389/integral-history/work2-active-continuation-v1.json'));n=tuple(old['first_losing_certificate']['period']);bp=vector(QQ,[QQ(r['periods'][i])-n[i]for i in rows]);prior=maps[1][n]
# Remove precisely the first failing upper constraint and solve the equality
# problem, then certify the resulting full box optimum with an exact dual LP.
active=[(int(i),int(sg))for i,sg in prior['active_bounds']if i!=220];free=[i for i in range(324)if i not in {i for i,_ in active}]
BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind)
ba=bp-sum((B.column(i)*sg*R for i,sg in active),vector(QQ,B.nrows()));uf=T.transpose()*(T*T.transpose()).solve_right(vector(QQ,[ba[i]for i in ind]));u=vector(QQ,324)
for i,sg in active:u[i]=sg*R
for i,v in zip(free,uf):u[i]=v
assert B*u==bp and max(abs(v)for v in u)<=R
from sage.numerical.mip import MixedIntegerLinearProgram
lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');lam=lp.new_variable(nonnegative=False)
for i in free:lp.add_constraint(sum(B[j,i]*lam[j]for j in range(B.nrows()))==-2*u[i])
for i,sg in active:lp.add_constraint(sg*(2*u[i]+sum(B[j,i]*lam[j]for j in range(B.nrows())))<=0)
lp.set_objective(0);lp.solve();vals=lp.get_values(lam);lv=vector(QQ,[vals.get(i,0)for i in range(B.nrows())]);grad=2*u+B.transpose()*lv
assert all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in active)and u[220]<R
P=PolynomialRing(QQ,'t');t=P.gen();profiles=json.load(gzip.open('campaign-code/theory388/integral-history/work2-wall-full-profiles-v1.json.gz','rt'))['marked_parametric_profiles'][1];cm=P(profiles['Cayley_Menger_polynomial']);gram=P(profiles['Gram_determinant_polynomial']);assert cm==-4*gram and gram(14)>0
out=dict(schema='Theory390Work2ExactPivotAndDual-v1',tests=[1,55],parameter_t=14,a='22607/50000',b=str((QQ(83)-48*(QQ(113)/250+QQ(14)/100000))/131),primary_radius=str(R),primary_enumeration_status=r['status'],all_primary_sectors=len(mins),new_primary_sectors=0,all_original85_period_rows_verified=A*vector(QQ,[uw[i]*w[i]for i in range(324)])==vector(QQ,[QQ(p)-nn for p,nn in zip(r['periods'],winner)]),winner_periods=winner,winner_energy=str(energy),winner_u=list(map(str,uw)),winner_lambda=list(map(str,lw)),dual_bounds=bounds,strict_global_secondary_winner=True,first_actual_pivot=dict(period=n,released_coordinate=220,old_bound='upper',new_coordinate=str(u[220]),upper_bound=str(R),new_energy=str(u*u),new_u=list(map(str,u)),new_lambda=list(map(str,lv)),retained_active_bounds=active,exact_KKT=True),marked_cayley_menger=str(cm(14)),marked_gram=str(gram(14)),marked_factorization=str(gram.factor()),full_period_jump=profiles['all85_marked_period_jump'],compact_attachment_jump=0,dual_proof='For any multiplier lambda, min_{|v_i|<=R}(v_i²+(B^Tlambda)_iv_i)-lambda^Tb is a rigorous lower bound. Coordinate clipping computes it exactly even when extrapolated old active sets fail. Every competing primary sector bound is strictly above the winner. The released-coordinate equality solution separately has a feasible full KKT certificate.',limits='This new rational point and its strict certificates do not yet certify a whole parameter interval or arbitrary original95 target attachment. The same105 primary sectors remain complete at t14; no new sector is invented from a failed active certificate.',automatic_promotions=0)
(D/'work2-exact-pivot-dual-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('pivot220',u[220],'<',R,flush=True)
