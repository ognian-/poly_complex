"""Exact full two-parameter Work2 critical region with all integer sectors."""
from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);p=json.load(open(D/'work2-next-v1.json'));PS=PolynomialRing(QQ,'s');PR=PolynomialRing(QQ,names=('a','b'));a,b=PR.gens();lo,hi=map(QQ,p['globally_certified_interval']);s0=(lo+hi)/2;ds=(hi-lo)/8;dt=QQ(1)/10**6;n=vector(ZZ,p['integer_periods']);act=[tuple(z)for z in p['active_bounds']];free=[i for i in range(324)if i not in dict(act)];y=vector(QQ,json.load(open(R/'campaign-code/theory424/integral-history/work2-next-dual-v1.json'))['new_radius_dual']);j=next(i for i in free if any(A[k,i]for k in range(81))and y*A.column(i)==0);period=vector(PR,[PS(f)(s0+a)+b*w[j]*A[k,j]for k,f in enumerate(p['full85_periods'])]);radius=PS(p['radius'])(s0+a);BF=B.matrix_from_columns(free);ind=list(BF.T.pivots());T=BF.matrix_from_rows(ind);G=T.T*(T*T.T).inverse();cc=sum((B.column(i)*sg for i,sg in act),vector(QQ,len(rows)));rhs=vector(PR,[period[i]-n[i]for i in rows])-cc*radius;u=vector(PR,324)
for i,v in zip(free,G*vector(PR,[rhs[k]for k in ind])):u[i]=v
for i,sg in act:u[i]=sg*radius
assert A*vector(PR,[w[i]*u[i]for i in range(324)])==period-n
slope=matrix(QQ,[[f.monomial_coefficient(a),f.monomial_coefficient(b)]for f in period]);assert slope.rank()==2
vertices=list(product([-ds,ds],[-dt,dt]));corners=[]
for av,bv in vertices:
 uu=vector(QQ,[f(av,bv)for f in u]);rr=radius(av,bv);assert max(map(abs,uu))==rr
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False)
 for i in free:lp.add_constraint(sum(B[k,i]*v[k]for k in range(len(rows)))==-2*uu[i])
 for i,sg in act:lp.add_constraint(sg*(2*uu[i]+sum(B[k,i]*v[k]for k in range(len(rows))))<=0)
 lp.set_objective(0);lp.solve();sol=lp.get_values(v);lm=vector(QQ,[sol.get(k,0)for k in range(len(rows))]);assert all((2*uu+B.T*lm)[i]==0 for i in free);corners.append(dict(a=str(av),b=str(bv),multipliers=list(map(str,lm))))
 print('corner',str(av),str(bv),'PASS',flush=True)
norms=[sum(abs(A[i,k])*w[k]for k in range(324))for i in range(85)];boxes=[range(ceil(min((period[i]-norms[i]*radius)(aa,bb)for aa,bb in vertices)),floor(max((period[i]+norms[i]*radius)(aa,bb)for aa,bb in vertices))+1)for i in range(85)];sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];assert len(sectors)==81
ys=[vector(QQ,r['dual'])for r in p['all_sector_duals']];GG=(B*B.T).inverse();E=u*u;cert=[]
for nn in sectors:
 yy=next((yy for yy in ys if all((yy*(period-vector(ZZ,nn))-radius)(aa,bb)>=0 for aa,bb in vertices)),None);assert yy is not None;assert sum(abs(v)*w[k]for k,v in enumerate(A.T*yy))<=1;row=dict(integer_periods=nn,primary_dual=list(map(str,yy)),primary_gap=str(yy*(period-vector(ZZ,nn))-radius))
 if nn!=list(n):
  rr=vector(PR,[period[i]-nn[i]for i in rows]);gap=rr*GG*rr-E;bound=gap(0,0)-sum(abs(c)*ds**e[0]*dt**e[1]for e,c in gap.dict().items()if tuple(e)!=(0,0));assert bound>0;row.update(energy_gap=str(gap),uniform_positive_lower_bound=str(bound),radius_independent=True)
 cert.append(row)
out=dict(schema='Theory428Work2TwoParameterPhase-v1',status='PASS',s_center=str(s0),a_halfwidth=str(ds),b_halfwidth=str(dt),changed_native_column=j,full85_affine_periods=list(map(str,period)),integer_periods=list(map(int,n)),radius=str(radius),scaled324=list(map(str,u)),energy=str(E),active_bounds=act,corner_KKT= corners,sector_certificates=cert,actual_parameter_rank=2,proof='All primal inequalities and primary bounds are affine, hence corners suffice. Convex interpolation of corner KKT multipliers proves secondary optimality throughout the box. Each of80 competing sectors has a strictly positive quadratic lower bound obtained by absolute coefficient bounds on the centered box.',guard='One actual2parameter box, not full84fan. Exact original weights and coordinate ordering. Public cochain/cable service evaluates this family only.',automatic_promotions=0)
(D/'work2-two-parameter-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS2parameter81sectors80gaps',flush=True)
