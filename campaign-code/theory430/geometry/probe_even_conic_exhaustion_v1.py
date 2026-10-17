from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;S=PolynomialRing(QQ,names=('t','z'));t,z=S.gens();factors=[t+2*z,t+z,t,t-z,t-2*z,z];G=prod(factors);mons=[t*t,t*z,z*z];rows=[];rejected=[]
for pair in combinations(range(6),2):
 q=prod(factors[i]for i in pair);left=[i for i in range(6)if i not in pair]
 for j in left[1:]:
  aa=[left[0],j];bb=[i for i in left if i not in aa];A=prod(factors[i]for i in aa);B=-prod(factors[i]for i in bb);assert A*B==-G/q
  M=matrix(QQ,[[A.monomial_coefficient(m),B.monomial_coefficient(m)]for m in mons]);v=vector(QQ,[q.monomial_coefficient(m)for m in mons])
  if M.augment(v.column()).rank()!=M.rank():rejected.append(dict(q_roots=pair,A_roots=aa,reason='q outside complementaryquadraticspan'));continue
  sol=M.solve_right(v);a,b=sol;assert a*b;d=1/(4*a*b);P=a*A-b*B;assert -G/q-d*q*q==-d*P*P
  rows.append(dict(q_roots=pair,A_roots=aa,B_roots=bb,q0=str(q),P0=str(P),c_cubed=str(d),Q='u²+c*('+str(q)+')',B='sign*i*c*u*('+str(P)+')',branches=6,identity='B²+u6-G6 isdivisiblebyQ for everyc³=d andsign±1'))
# New explicit coefficient system admits all noninvariant conics; retained parity cases separated.
R=PolynomialRing(QQ,names=('u','L','q','P','B','G'));u,L,q,P,B,g=R.gens();rem=(u**6+(u*P+B)**2-g).mod(u*u+L*u+q);expected=u*(-L**5+4*L**3*q-3*L*q*q-L*P*P+2*P*B)+(-L**4*q+3*L*L*q*q-q**3-q*P*P+B*B-g);assert rem==expected
cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));gram=matrix(ZZ,cat['primitive_NS_Gram']);cr=[]
for pair in [(49,65),(54,72),(69,80)]:
 w=sum((vector(ZZ,list(map(ZZ,cat['generators'][i]['NS_coordinates'])))for i in pair),zero_vector(ZZ,18));hits=[]
 for i,c in enumerate(cat['generators']):
  vv=vector(ZZ,list(map(ZZ,c['NS_coordinates'])));d0=w*gram*vv
  if d0==2:hits.append(dict(index=i,id=c['id'],actual_ideal=c['ideal_generators'],field=c['coefficient_field'],intersection=2))
 assert hits and gcd(w*gram)==2
 cr.append(dict(fiber_pair=list(pair),actual_bisections=hits[:2],index=2,period=2,proof='Actual irreduciblecatalogcurvepairs2 withnefF, hence degree2multisection. NSdivisibility2excludesdegree1. A torsorwithdegree2zero-cyclehasorderdividing2, andabsenceofsectionexcludesorder1.'))
(D/'support-even-conic-output-v1.json').write_text(json.dumps(dict(schema='Theory430EvenConicFiniteClassification-v1',status='PASS',actual_sextic='V²+u6=t*z*(t²-z²)*(t²-4z²)',quadratic_factor_pairs=15,complementary_partitions=45,accepted_configurations=len(rows),total_equations_with_cuberoots_and_signs=6*len(rows),rows=rows,rejected=rejected,general_noninvariant_remainder=str(rem),guards=['Exhaustion concernsnormalizedu-evenQ withoddB=uP2. EvenB anti-conics remain separate; mixedQ withuL remains open.','NoNSclassidentification ornewmissing132completion fromunmarkedpolynomialsolutionalone.'],remaining='Join eachacceptedliteralrootplacewithoriginalNSmarking, solvegeneralLnonzero13coefficientconditions, preserve120remaining supports.',automatic_promotions=0,root_adjudicated=False),indent=2)+'\n')
(D/'conic-bisection-output-v1.json').write_text(json.dumps(dict(schema='Theory430ActualGenusOneBisections-v1',status='PASS',rows=cr,remaining='Fullrelativepencil/Jacobian equations andoriginalperiodmarking remain.',automatic_promotions=0,root_adjudicated=False),indent=2)+'\n');print('PASS finiteevenconicclassification',len(rows),'and3actualindex2bisections')
