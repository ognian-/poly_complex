from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent;src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
p=json.load(open(D/'work2-next-dual-v1.json'));old=json.load(open('campaign-code/theory409/integral-history/work2-chamber-v1.json'));R=PolynomialRing(QQ,names=('t','s','h'));t,s,h=R.gens();per0=vector(R,[R(f)for f in old['full85_periods']]);rad=R(old['radius']);n=vector(ZZ,p['integer_periods']);act=[tuple(a)for a in p['active_bounds']];free=[i for i in range(324)if i not in dict(act)];ys=[vector(QQ,z['dual'])for z in p['all_sector_duals']]
old_dirs=matrix(QQ,[[f.derivative(t)for f in per0],[f.derivative(s)for f in per0]])
j=next(j for j in free if all(y*A.column(j)==0 for y in ys) and old_dirs.stack(matrix([A.column(j)])).rank()==3)
per=per0+h*A.column(j);BF=B.matrix_from_columns(free);ind=list(BF.T.pivots());C=BF.matrix_from_rows(ind);pin=C.T*(C*C.T).inverse();rhs=vector(R,[per[i]-n[i]for i in rows])-sum((B.column(i)*sg*rad for i,sg in act),vector(R,len(rows)));u=vector(R,324)
for i,x in zip(free,pin*vector(R,[rhs[k]for k in ind])):u[i]=x
for i,sg in act:u[i]=sg*rad
assert A*diagonal_matrix(w)*u==per-n
center=[QQ(p['fixed_t']),QQ(1)/4,0];eps=QQ(1)/10**4;corners=list(product(*[[x-eps,x+eps]for x in center]));dual=[]
for v0 in corners:
 vals=vector(QQ,[f(*v0)for f in u]);rr=rad(*v0);assert max(map(abs,vals))<=rr
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False)
 for i in free:lp.add_constraint(sum(B[k,i]*v[k]for k in range(len(rows)))==-2*vals[i])
 for i,sg in act:lp.add_constraint(sg*(2*vals[i]+sum(B[k,i]*v[k]for k in range(len(rows))))<=0)
 lp.set_objective(0);lp.solve();z=lp.get_values(v);lm=vector(QQ,[z.get(k,0)for k in range(len(rows))]);assert all((2*vals+B.T*lm)[i]==0 for i in free);dual.append(list(map(str,lm)))
norms=[sum(abs(A[i,k])*w[k]for k in range(324))for i in range(85)];boxes=[range(ceil(min((per[i]-norms[i]*rad)(*c)for c in corners)),floor(max((per[i]+norms[i]*rad)(*c)for c in corners))+1)for i in range(85)];sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];cert=[];Ki=(B*B.T).inverse();E=u*u;gaps=[]
for nn in sectors:
 candidates=[(y,y*(per-vector(ZZ,nn))-rad)for y in ys];y,gap=next((y,gap)for y,gap in candidates if min(gap(*c)for c in corners)>=0);assert sum(abs(z)*w[i]for i,z in enumerate(A.T*y))<=1;cert.append({'sector':nn,'dual':list(map(str,y)),'gap':str(gap)})
 if vector(ZZ,nn)!=n:
  bb=vector(R,[per[i]-nn[i]for i in rows]);gap=bb*Ki*bb-E;H=matrix(QQ,[[gap.derivative(x).derivative(y)for y in[t,s,h]]for x in[t,s,h]]);assert (-H).is_positive_semidefinite();m=min(gap(*c)for c in corners);assert m>0;gaps.append({'sector':nn,'gap':str(gap),'minimum_corner_value':str(m)})
assert len(sectors)==81 and len(gaps)==80
out={'schema':'Theory416OriginalWork2ThreeIndependentPhaseDirections-v1','status':'PASS','automatic_promotions':0,'third_phase_A_column':j,'three_phase_directions_rank':3,'center':list(map(str,center)),'halfwidth':str(eps),'corners':[list(map(str,c))for c in corners],'periods85':list(map(str,per)),'radius':str(rad),'integer_periods':list(n),'active_bounds':act,'scaled324':list(map(str,u)),'corner_KKT_duals':dual,'all_sector_duals':cert,'all80_secondary_gaps':gaps,'proof':'Eight exact vertex KKT certificates interpolate on the box. Complete integer boxes give 81 sectors with exact primary supports; concave secondary gaps are positive at all eight vertices. The third phase is independent of the inherited two.','remaining':'Three-dimensional box only; full 84-dimensional fan remains. Coordinate 111 remains identically saturated; transverse next event on fixed line is20-positive.'}
(D/'work2-threephase-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',j,'81 sectors,80 strict gaps,3 independent directions',flush=True)
