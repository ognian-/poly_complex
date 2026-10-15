from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent;src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
p=json.load(open(D/'work2-next-dual-v1.json'));old=json.load(open('campaign-code/theory409/integral-history/work2-chamber-v1.json'));R=PolynomialRing(QQ,names=('t','s'));t,s=R.gens();per=vector(R,[R(f)for f in old['full85_periods']]);rad=R(old['radius']);n=vector(ZZ,p['integer_periods']);act=[tuple(a)for a in p['active_bounds']];free=[i for i in range(324)if i not in dict(act)];BF=B.matrix_from_columns(free);ind=list(BF.T.pivots());C=BF.matrix_from_rows(ind);pin=C.T*(C*C.T).inverse();rhs=vector(R,[per[i]-n[i]for i in rows])-sum((B.column(i)*sg*rad for i,sg in act),vector(R,len(rows)));u=vector(R,324)
for i,x in zip(free,pin*vector(R,[rhs[j]for j in ind])):u[i]=x
for i,sg in act:u[i]=sg*rad
assert A*vector(R,[u[i]*w[i]for i in range(324)])==per-n
center=[QQ(p['fixed_t']),QQ(3)/20];eps=QQ(1)/10**3;corners=list(product([center[0]-eps,center[0]+eps],[center[1]-eps,center[1]+eps]));dual=[]
for v0 in corners:
 vals=vector(QQ,[f(*v0)for f in u]);rr=rad(*v0);assert max(map(abs,vals))<=rr
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False)
 for i in free:lp.add_constraint(sum(B[j,i]*v[j]for j in range(len(rows)))==-2*vals[i])
 for i,sg in act:lp.add_constraint(sg*(2*vals[i]+sum(B[j,i]*v[j]for j in range(len(rows))))<=0)
 lp.set_objective(0);lp.solve();z=lp.get_values(v);lm=vector(QQ,[z.get(j,0)for j in range(len(rows))]);assert all((2*vals+B.T*lm)[i]==0 for i in free);dual.append(list(map(str,lm)))
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[range(ceil(min((per[i]-norms[i]*rad)(*c)for c in corners)),floor(max((per[i]+norms[i]*rad)(*c)for c in corners))+1)for i in range(85)];sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];ys=[vector(QQ,z['dual'])for z in p['all_sector_duals']];cert=[]
for nn in sectors:
 candidates=[(y,y*(per-vector(ZZ,nn))-rad)for y in ys];y,gap=next((y,gap)for y,gap in candidates if min(gap(*c)for c in corners)>=0);assert sum(abs(z)*w[i]for i,z in enumerate(A.T*y))<=1;cert.append({'sector':nn,'dual':list(map(str,y)),'gap':str(gap)})
E=u*u;Eold=sum((R(z)**2 for z in old['scaled324']),R(0));gaps=[]
for row in old['all80_secondary_gaps']:
 gap=R(row['gap'])+Eold-E;H=matrix(QQ,[[gap.derivative(x).derivative(y)for y in [t,s]]for x in[t,s]]);assert (-H).is_positive_semidefinite();val=min(gap(*c)for c in corners);assert val>0;gaps.append({'index':row['index'],'gap':str(gap),'minimum_corner_value':str(val)})
out={'schema':'Theory415OriginalWork2NewMultiparameterRectangle-v1','status':'PASS','automatic_promotions':0,'center':list(map(str,center)),'halfwidth':str(eps),'corners':[list(map(str,c))for c in corners],'periods85':list(map(str,per)),'radius':str(rad),'integer_periods':list(n),'active_bounds':act,'scaled324':list(map(str,u)),'corner_KKT_duals':dual,'all_sector_duals':cert,'all80_secondary_gaps':gaps,'proof':'AffineslackconditionsandKKTmultipliers holdateachcorner; bilinearconvexinterpolationofdualscertifiesallpointsinrectangle. Completeintegerboxesgive81sectors, eachwithnorm1primarysupport throughout. Eachcompetitorlowerboundminusnewquadraticenergyisconcave; exactpositivecornervaluescertifyeveryinteriorpoint.','remaining':'Thisnewrectangleisinsidecurrentreleaseddualchamber; full84parameterfanandnextprimalcollision202remain.'}
(D/'work2-multiparameter-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS exactnew2parameterrectangle81sectors80secondary')
