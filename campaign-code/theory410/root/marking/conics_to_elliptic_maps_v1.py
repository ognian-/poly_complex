from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;OLD=Path('campaign-code/theory409/root/marking');t0=time.time()
cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves'];base=json.load(open(OLD/'second-field-output-v1.json'));old=json.load(open(OLD/'second-conic-inverse-output-v6.json'))
Q=PolynomialRing(QQ,'x');Kb=NumberField(Q(base['Kpoly']),'k');k=Kb.gen();T=PolynomialRing(Kb,'rr');rr=T.gen();K=T.quotient(rr**3-3,'r');r=K.gen();env0=dict(k=K(k),r=r)
gB=sage_eval(old['g_in_absolute'],locals=env0);cB=sage_eval(old['c_in_absolute'],locals=env0);z12=sage_eval(old['base_generator_in_absolute'],locals=env0)
a=next(q for q in json.load(open(D/'common-conic-embedding-output-v1.json'))['linear_roots']if q['root_index']==2);gA=K(sage_eval(a['exact'],locals=dict(k=k)));cA=-sage_eval(cat[24]['field']['c_equation'],locals=dict(g=gA,c=K(0)))
R=PolynomialRing(K,'x');x=R.gen();P=x*(x*x-1)*(x*x-4);maps=[];vectors=[]
for idx in [24,25,26,27,28,29,48,49,50,51,52,53]:
 g,c=(gA,cA)if idx<36 else(gB,cB);env=dict(g=g,c=c,ii=z12**3,zz3=z12**4,rt2=z12+1/z12,t=x,u=R(0),z=R(1),V=R(0))
 q=R(sage_eval(cat[idx]['ideal_generators'][0],locals=env));B=-R(sage_eval(cat[idx]['ideal_generators'][1],locals=env))
 assert B*B-q**3==P and q.degree()==2 and B.degree()==3
 assert q.gcd(P).degree()==0 and B.gcd(P).degree()==0
 h=B*q.derivative()-QQ(2)/3*q*B.derivative();assert h.degree()<=3
 assert (3*P*q.derivative()-q*P.derivative())==3*B*h
 v=vector(K,[h[j]for j in range(4)]);vectors.append(v)
 maps.append(dict(catalog_index=idx,Q2=str(q),B3=str(B),elliptic_X='Q2(x)/v^2',elliptic_Y='B3(x)/v^3',target='Y^2=X^3+1',pullback_dX_over_Y_numerator=str(h),pullback_differential='h(x)dx/v^5',branch_pole_orders=[2]*5,infinity_pole_order=2,map_degree=6,identity_verified=True,basepoint_gcd_verified=True))
 print('map',idx,'rank',matrix(K,vectors).rank(),time.time()-t0,flush=True)
M=matrix(K,vectors);rank=M.rank();inds=list(M.pivot_rows());assert rank==4
out=dict(schema='Theory410ConicToEllipticMap-v1',status='PASS',automatic_promotions=0,field_polynomial=base['Kpoly'],field_degree=192,field_tower_relation='r^3-3',embedding='Same shared K192 as the retainedconictargets; cA literalroot2 relation,cB principalroot at secondfamilyroot0,r positive realcube3,zeta12 positiveexp(pi*i/6)',source_curve='C6:v^6=x(x^2-1)(x^2-4)',maps=maps,primitive_holomorphic_dimension=4,pullback_rank=rank,independent_catalog_indices=[maps[i]['catalog_index']for i in inds],pullback_matrix=[list(map(str,v))for v in vectors],full_primitive_six_H1_rank=8,algebraic_Jacobian_quotient='The four independent degree6 maps give a surjection Jac(C6)→Eomega^4 up to the finite-index integral marking, with positive-dimensional connected component of kernel.',compiler_combination='Pair any nonconstant map here with the actual degree8 Eplus map; disjoint even/primitive-six sectors give Jac(C6)→Eplus×Eomega rationalH1rank4.',limits=['These maps are explicit but not yet identified with the two particular original P-marked ellipticquotients.','Integral Betti matrices, imageindices, kernelcomponents and full pullbackpolarization of the4factor map remain uncomputed.','OriginalWork2/geometrichighercup, familytransport and allCM15/CM19exceptionalsupportguards remain.'],elapsed_seconds=time.time()-t0)
(D/'conic-elliptic-maps-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS four independent explicit degree6 maps',out['independent_catalog_indices'],flush=True)
