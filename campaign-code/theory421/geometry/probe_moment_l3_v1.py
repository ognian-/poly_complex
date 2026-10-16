from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,'g');g=R.gen();K=R.fraction_field();T=matrix(K,[[1,g],[0,1]]);H=matrix(K,[[1,0],[0,-1]]);E=matrix(K,[[0,1],[0,0]]);F=matrix(K,[[0,0],[1,0]]);P=matrix(K,[[1,0],[0,0]]);bs=[H,E,F];zero=zero_matrix(K,2);ad=lambda a:T*a*T.inverse();delta=lambda a:ad(a)-a;pr=lambda a:a-a.trace()*P
br=lambda a,b,da,db: a*b-b*a if da==db==0 else pr(a*b-b*ad(a))if da==0 and db==1 else -pr(b*a-a*ad(b))if da==1 and db==0 else zero
# Target differential: dH=-2gE, dE=0, dF=gH-g²E. A right inverse on spanH,E.
def h(a):
 assert a[1,0]==0
 return (-(a[0,1]+g*a[0,0])/(2*g))*H+(a[0,0]/g)*F
# Jacobi convention J=[a,[b,c]]-[[a,b],c]-(-1)^ab[b,[a,c]].
def jac(a,b,c,da,db,dc):
 return br(a,br(b,c,db,dc),da,db+dc)-br(br(a,b,da,db),c,da+db,dc)-(-1)**(da*db)*br(b,br(a,c,da,dc),db,da+dc)
rows=[];cohom_bad=[]
for degs in [(0,0,1),(0,1,0),(1,0,0)]:
 for ids in product(range(3),repeat=3):
  abc=[bs[i]for i in ids];J=jac(*abc,*degs)
  if J[1,0]!=0:cohom_bad.append(dict(degrees=degs,ids=ids,Fcomponent=str(J[1,0])))
  elif J:
   hh=h(J);assert delta(hh)==J;rows.append(dict(degrees=degs,ids=ids,J=list(map(str,J.list())),homotopy=list(map(str,hh.list()))))
print('cohom_bad',len(cohom_bad),'rows',len(rows),flush=True)
# If J is imagevalued, define h3=hJ on totaldegree1 and0 otherwise;
# chainmap property of J and zeroJ000 imply h3*d_inputs=0 on000.
if not cohom_bad:
 def hom(abc,degs):return h(jac(*abc,*degs))if sum(degs)==1 else zero
 tests=0
 for degs in product([0,1],repeat=3):
  for ids in product(range(3),repeat=3):
   abc=[bs[i]for i in ids];Hh=hom(abc,degs);lhs=delta(Hh)if sum(degs)==1 else zero
   for i in range(3):
    if degs[i]==0:
     aa=list(abc);aa[i]=delta(aa[i]);dd=list(degs);dd[i]=1;lhs+=(-1)**sum(degs[:i])*hom(aa,dd)
   assert lhs==jac(*abc,*degs),(degs,ids,lhs,jac(*abc,*degs))
   tests+=1
else:tests=0
out=dict(schema='Theory421MomentTernaryHomotopy-v1',status='PASS'if not cohom_bad else'BOUNDED-OBSTRUCTION',field='Q(g),g!=0',actual_receiver='same tracefree cellular complex and same projected binarybracket',right_inverse='h(aH+bE)=-(b+ga)/(2g)H+(a/g)F',cohomology_obstructions=cohom_bad,nonzero_trilinear_values=rows,full_tensor_identity_tests=tests,identity='J=d h3+h3 d_tensor; h3=h_target J on totaldegree1 and0 otherwise',authority='Exact ternary chainhomotopy; fullL-infinity structure and alternating signnormalization not asserted',hostiles=['g=0 is outside the displayedrightinverse domain even if some finalcoefficients cancel.','Arity4 and higher coherence are separate; a solvedJacobi homotopy doesnot prove fullL-infinity transfer.','Integraldivisibility must be checked on finalvalues; sourcecharacteristiczero transfer doesnot imply integraloperations.'],remaining='Construct skew-normalized coherent higheroperations, integral/dividedrefinement and actualambientFloercomparison.',automatic_promotions=0)
(D/'moment-l3-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
