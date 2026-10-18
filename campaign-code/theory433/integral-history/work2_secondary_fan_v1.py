"""Exact fixed-radius parametric secondary active regions on the original receiver."""
from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
import json,os,numpy as np
from scipy.optimize import linprog
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R);O=R/'campaign-code/theory432/integral-history'
assert json.load(open(R/'campaign-code/theory433/root/opening-completion-v1.json'))['status']=='OPEN-RESEARCH'
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows,metric=[ns[k]for k in['A','Ar','rows','metric']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
old=json.load(open(O/'work2-successor-output-v1.json'));wall=json.load(open(O/'work2-wall-output-v2.json'));point=json.load(open(O/'work2-secondary-output-v1.json'))
P=PolynomialRing(QQ,'s');s=P.gen();period=vector(P,wall['full85_periods']);r=QQ(old['radius']);lo=QQ(wall['first_primary_crossing']);hi=QQ(3)/5;nn=vector(ZZ,point['winner']['integer_periods']);b=vector(P,[period[i]-nn[i]for i in rows]);G=(B*B.T).inverse();regions=[]
def exact_region(active,anchor):
 active=[tuple(x)for x in active];ai={i for i,_ in active};free=[i for i in range(324)if i not in ai];BF=B.matrix_from_columns(free);ba=b-sum((B.column(i)*(sg*r)for i,sg in active),vector(P,len(rows)));ind=list(BF.T.pivots());T=BF.matrix_from_rows(ind);bb=vector(P,[ba[i]for i in ind]);uf=T.T*(T*T.T).inverse()*bb
 u=vector(P,324)
 for i,sg in active:u[i]=sg*r
 for i,x in zip(free,uf):u[i]=x
 assert B*u==b
 # Build exact affine particular multipliers; nullspace is kept explicit.
 la=[]
 for degree in[0,1]:la.append(BF.T.solve_right(vector(QQ,[-2*x[degree]for x in uf])))
 N=BF.T.right_kernel().basis_matrix().T;lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False);sp=v[0]
 lp.add_constraint(sp>=lo);lp.add_constraint(sp<=QQ(1))
 for x in u:
  lp.add_constraint(x[0]+x[1]*sp<=r);lp.add_constraint(x[0]+x[1]*sp>=-r)
 for i,sg in active:
  z=sg*(2*u[i]+B.column(i)*vector(P,[la[0][j]+s*la[1][j]for j in range(len(rows))]));ns0=sg*(B.column(i)*N)
  lp.add_constraint(z[0]+z[1]*sp+sum(ns0[j]*v[j+1]for j in range(N.ncols()))<=0)
 ends=[];mult=[]
 for direction in[1,-1]:
  lp.set_objective(direction*sp);lp.solve();vals=lp.get_values(v);ep=QQ(vals.get(0,0));lm=la[0]+ep*la[1]+N*vector(QQ,[vals.get(j+1,0)for j in range(N.ncols())]);uv=vector(QQ,[x(ep)for x in u]);grad=2*uv+B.T*lm
  assert all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in active)
  assert A*vector(QQ,[w[i]*uv[i]for i in range(324)])==vector(QQ,[x(ep)for x in period])-nn
  ends.append(ep);mult.append(list(map(str,lm)))
 assert ends[0]<=anchor<=ends[1],(ends,anchor)
 E=u*u;mins=[];bad=[];primary_missing=[]
 a=max(lo,ends[0]);c=min(hi,ends[1])
 for sec in old['sector_certificates']:
  n=vector(ZZ,sec['integer_periods']);pg=P(sec['gap'])
  if n==nn:continue
  if min(pg(a),pg(c))>=0 and pg!=0 and (pg(a)>0 or a==lo) and pg(c)>0:continue
  # Nonnegative primary gap permits equality but excludes strict improvement.
  if min(pg(a),pg(c))<0:primary_missing.append(list(n));continue
  rr=vector(P,[period[i]-n[i]for i in rows]);gap=rr*G*rr-E;pts=[a,c]
  if gap.degree()==2 and gap[2]>0 and a<-gap[1]/(2*gap[2])<c:pts.append(-gap[1]/(2*gap[2]))
  z=min(gap(t)for t in pts);row=dict(integer_periods=list(n),energy_gap=str(gap),minimum=str(z));(mins if z>0 else bad).append(row)
 return dict(interval=list(map(str,ends)),anchor=str(anchor),active_bounds=active,scaled324=list(map(str,u)),energy=str(E),endpoint_multipliers=mult,free_stationarity_rank=int(BF.rank()),nullity=int(N.ncols()),all85_affine_periods=True,exact_KKT_all_interval=True,global_secondary_interval=[str(a),str(c)],left_endpoint_open=(a==lo),strict_competitor_energy_gaps=mins,unresolved_energy_competitors=bad,unresolved_primary=primary_missing,global_secondary_certified=not bad and not primary_missing,scope='Own-sector KKT interval may extend beyond3/5; global sector coverage is only inherited [s*,3/5].')
def gaps():
 cur=lo;gg=[]
 for a,b0 in sorted((max(lo,QQ(z['interval'][0])),min(hi,QQ(z['interval'][1])))for z in regions):
  if a>cur:gg.append((cur,a))
  cur=max(cur,b0)
 if cur<hi:gg.append((cur,hi))
 return gg
active=point['winner']['active_bounds'];anchor=hi
for k in range(16):
 z=exact_region(active,anchor);regions.append(z);print('REGION',k,[float(QQ(a))for a in z['interval']],'active',len(active),'global',z['global_secondary_certified'],'bad',len(z['unresolved_energy_competitors']),flush=True)
 (D/'work2-secondary-fan-checkpoint-v1.json').write_text(json.dumps(regions,indent=2,default=int)+'\n');gg=gaps()
 if not gg:break
 a,c=max(gg,key=lambda x:x[1]-x[0]);anchor=(a+c)/2;rhs=vector(QQ,[x(anchor)for x in period])-nn;bv=vector(QQ,[rhs[i]for i in rows]);prop=linprog(np.zeros(324),A_eq=np.array(B,dtype=float),b_eq=np.array(bv,dtype=float),bounds=[(-float(r),float(r))]*324,method='highs');assert prop.success
 q=metric(rhs,w,r,{i:QQ(float(x))*w[i]for i,x in enumerate(prop.x)});active=q['active_bounds']
out=dict(schema='Theory433ActualWork2SecondaryFan-v1',status='PASS'if not gaps()and all(x['global_secondary_certified']for x in regions)else'PARTIAL',original_interval=[str(lo),str(hi)],radius=str(r),integer_periods=list(nn),regions=regions,uncovered_intervals=[list(map(str,x))for x in gaps()],whole_postwall_secondary_covered=not gaps(),at_first_wall_old_lexicographic_winner_retained=True,hostile='Arbitrary inherited primary affine primal is not used as secondary certificate; exact KKT and strict competitor lower bounds decide.',later_wall_scope='Exact own-sector secondary active boundaries up to1; no global phase fan beyond3/5 without new complete sector boxes.',automatic_promotions=0)
(D/'work2-secondary-fan-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('FINAL',out['status'],len(regions),flush=True)
