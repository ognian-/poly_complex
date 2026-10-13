from pathlib import Path
from sage.all import matrix,vector,QQ,PolynomialRing
import gzip,json
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in['A','Ar','rows']];w=[QQ(1)+QQ(i%3)/5 for i in range(324)];B=Ar*matrix.diagonal(w);P=PolynomialRing(QQ,'t');t=P.gen()
r=json.load(gzip.open(D/'work2-all1170-v1.json.gz','rt'));allr=json.load(gzip.open('campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz','rt'));z=r['all_secondary_results'][r['winner_indices'][0]];n=z['integer_periods'];primary=next(x for x in allr['solved_sectors']if x['integer_periods']==n);y=vector(QQ,primary['dual']);assert sum(abs(x)*a for x,a in zip(y*A,w))==1
p0=vector(QQ,allr['periods']);r355=json.load(gzip.open('campaign-code/theory393/integral-history/work2-primary-wall-355-v1.json.gz','rt'));r356=json.load(gzip.open('campaign-code/theory393/integral-history/work2-primary-wall-356-v1.json.gz','rt'));dp=vector(QQ,r356['periods'])-vector(QQ,r355['periods']);period=vector(P,p0)+(t-1170)*vector(P,dp);R=sum((period[i]-n[i])*y[i]for i in range(85));assert R(1170)==QQ(allr['feasible_radius'])
act=[tuple(x)for x in z['active_bounds']];free=[i for i in range(324)if i not in{i for i,sg in act}];BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);inv=(T*T.transpose()).inverse();db=vector(QQ,[dp[i]for i in rows])-sum((B.column(i)*sg*R[1]for i,sg in act),vector(QQ,B.nrows()));du=vector(QQ,324);dl=vector(QQ,B.nrows())
for i,sg in act:du[i]=sg*R[1]
for i,v in zip(free,T.transpose()*inv*vector(QQ,[db[i]for i in ind])):du[i]=v
for i,v in zip(ind,-2*inv*vector(QQ,[db[i]for i in ind])):dl[i]=v
u=vector(P,vector(QQ,z['scaled_minimizer']))+(t-1170)*vector(P,du);lam=vector(P,vector(QQ,z['equality_multipliers']))+(t-1170)*vector(P,dl);grad=2*u+B.transpose()*lam;assert B*u==vector(P,[period[i]-n[i]for i in rows])and all(grad[i]==0 for i in free)
lo=QQ(209200)/179;hi=QQ(2000);constraints=[]
for i in free:
 for sg in[-1,1]:constraints.append((R-sg*u[i],['inactive',i,sg]))
for i,sg in act:constraints.append((-sg*grad[i],['multiplier',i,sg]))
for q,tag in constraints:
 assert q(1170)>=0
 if q[1]>0:lo=max(lo,-q[0]/q[1])
 if q[1]<0:hi=min(hi,-q[0]/q[1])
assert lo<=1170<=hi
# Newprimarydualbranch meets old at the genuine event; retain all original rows.
oldR=(54800-t)/980000;cross=(R-oldR).roots();assert cross==[(QQ(209200)/179,1)]
# Correct multiplier degeneracy by solving exact KKT independently at both new endpoints.
from sage.numerical.mip import MixedIntegerLinearProgram
def multiplier_at(q):
 uv=vector(QQ,[x(q)for x in u]); assert max(abs(x)for x in uv)<=R(q)
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');ll=lp.new_variable(nonnegative=False)
 for i in free:lp.add_constraint(sum(B[j,i]*ll[j]for j in range(B.nrows()))==-2*uv[i])
 for i,sg in act:lp.add_constraint(sg*(2*uv[i]+sum(B[j,i]*ll[j]for j in range(B.nrows())))<=0)
 lp.set_objective(0);lp.solve();vv=lp.get_values(ll);return vector(QQ,[vv.get(j,0)for j in range(B.nrows())])
start=QQ(209200)/179;end=QQ(1171);l0=multiplier_at(start);l1=multiplier_at(end)
lamnew=vector(P,l0)+(t-start)/(end-start)*vector(P,l1-l0);gn=2*u+B.transpose()*lamnew
assert all(gn[i]==0 for i in free) and all(-sg*gn[i](q)>=0 for i,sg in act for q in[start,end])
E=u*u;gaps=[]
for j,b in enumerate(r['all_secondary_results']):
 if j==z['index']:continue
 uv=vector(QQ,b['scaled_minimizer']);lm=vector(QQ,b['equality_multipliers']);gr=2*uv+B.transpose()*lm;mus=[-sg*gr[i]for i,sg in b['active_bounds']];assert all(v>=0 for v in mus)
 lower=P(QQ(b['energy']))-(t-1170)*(sum(lm[k]*dp[i]for k,i in enumerate(rows))+sum(mus)*R[1]);gap=lower-E;vals=[gap(start),gap(end)];assert min(vals)>0;gaps.append(dict(index=j,lower=str(lower),gap_min_endpoints=str(min(vals))))
glob=json.load(gzip.open('campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz','rt'));ys=list({tuple(x['dual'])for x in allr['solved_sectors']});ys=[vector(QQ,y)for y in ys]+[vector(QQ,y)for y in glob['dual_vectors']];rights={tuple(x['integer_periods'])for x in r['all_secondary_results']};excluded=[]
for rec in glob['all_sector_lower_bound_cover']:
 nn=rec['integer_periods']
 if tuple(nn)in rights:continue
 cert=[]
 for yy in ys:
  q=sum((period[i]-nn[i])*yy[i]for i in range(85))-R
  if min(q(start),q(end))>0:cert.append(str(q));break
 assert cert;excluded.append(dict(integer_periods=nn,strict_dual_gap=cert[0]))
from math import ceil,floor
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
for i,box in enumerate(glob['integer_boxes']):assert list(range(ceil(min(period[i](355),period[i](end))-norms[i]/18),floor(max(period[i](355),period[i](end))+norms[i]/18)+1))==box
out=dict(schema='Theory395Work2NewPrimaryChamber-v1',tests=[1,55],new_radius=str(R),old_radius=str(oldR),primary_crossing=str(cross[0][0]),full_KKT_primal_interval=[str(lo),str(hi)],global_unique_secondary_certified_interval=[str(start),str(end)],all80_energy_gaps=gaps,all162_primary_exclusions=excluded,winner_full324=[str(u[i]*w[i])for i in range(324)],winner_energy=str(E),active_bounds=act,endpoint_equality_multipliers=[list(map(str,l0)),list(map(str,l1))],guard='Newprimarypiece is established with exactdual lowerbound and original85row feasible primal. All81secondaryoptima at1170 are exact; the separate stated successor interval has global gapcertificates. Do not claim unsupplied intervals between the oldevent andstart without a valid multiplier choice.',next='Remove any multiplier-only gap between209200/179and1170, continue to next actual primal wall, and extend beyond this one-dimensional period ray.',automatic_promotions=0)
(D/'work2-new-chamber-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('newradius',R,'KKT',lo,hi,'global',start,end)
