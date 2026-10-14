"""Differentiate the emitted family and test its actual retained base points."""
from sage.all import *
from pathlib import Path
import json,sys,time
sys.path.insert(0,'campaign-code/theory409/root/marking')
from tower_polynomial_v1 import divide
D=Path(__file__).parent;Mdir=Path('campaign-code/theory411/root/marking');O=Path('campaign-code/theory410/root/marking');start=time.time()
base=json.load(open(O/'retained-target-0-actual-output-v1.json'))
Q=PolynomialRing(QQ,'x');Kb=NumberField(Q(base['field_polynomial']),'k');k=Kb.gen();S=PolynomialRing(Kb,'rr');rr=S.gen();K=S.quotient(rr**3-3,'r');r=K.gen()
R=PolynomialRing(K,names=('t','u','z'));t,u,z=R.gens();env=dict(k=K(k),r=r,t=t,u=u,z=z)
family=json.load(open(Mdir/'joint-conic-family-output-v1.json'));C=PolynomialRing(QQ,names=family['coefficient_variables']);vars=C.gens();Cenv=dict(zip(family['coefficient_variables'],vars));eqs=[C(sage_eval(s,locals=Cenv))for s in family['universal_equations']]
qm=[R(sage_eval(s,locals=env))for s in family['quadratic_monomials']];bm=[R(sage_eval(s,locals=env))for s in family['sheet_monomials']];test=[R(sage_eval(s,locals=env))for s in family['normal_test_monomials']]
qs=[];bs=[];vals=list(map(K,family['initial_P_coefficients']))
for i in range(2):
 row=json.load(open(O/f'retained-target-{i}-actual-output-v1.json'));qs.append(R(sage_eval(row['quad'],locals=env)));bs.append(R(sage_eval(row['sheet_polynomial'],locals=env)))
vals.extend(q.monomial_coefficient(m)for q in qs for m in qm);vals.extend(b.monomial_coefficient(m)for b in bs for m in bm)
assert len(vals)==31
ev=C.hom(vals,K);assert all(ev(f)==0 for f in eqs)
J=matrix(K,[[ev(f.derivative(v))for v in vars]for f in eqs]);print('literal26equations vanish; full26x31Jacobian evaluated',time.time()-start,flush=True)
P=t*z*(t*t-z*z)*(t*t-4*z*z);jets=json.load(open(Mdir/'retained-conic-deformation-output-v2.json'))['targets'];rows=[];obstructions=[]
for i in range(2):
 q,b=qs[i],bs[i];red=lambda p:divide(p,q)[1]
 H,rem=divide(P-u**6-b*b,q);assert rem==0
 cols=[red(H*m)for m in qm]+[red(2*b*m)for m in bm];N=matrix(K,[[f.monomial_coefficient(m)for f in cols]for m in test])
 # The actual equation derivative has sign -N, including the remainder basis variation.
 colids=list(range(7+5*i,12+5*i))+list(range(17+7*i,24+7*i))
 assert J.matrix_from_rows_and_columns(list(range(13*i,13*i+13)),colids)==-N
 ell=N.left_kernel().basis_matrix();assert ell.nrows()==1;assert N.rank()==12
 PP=J.matrix_from_rows_and_columns(list(range(13*i,13*i+13)),list(range(7)))
 obs=ell*PP;obstructions.append(obs[0])
 sourceobs=vector(K,[sage_eval(s,locals=env)for s in jets[i]['binary_sextic_obstruction_coefficients']]);assert vector(K,obs[0])==sourceobs
 print('target',i,'rank12 and actual universal derivative identified',time.time()-start,flush=True)
 dq=R(sage_eval(jets[i]['first_order_solution']['delta_q'],locals=env));db=R(sage_eval(jets[i]['first_order_solution']['delta_B'],locals=env))
 dp=-4*t*z**3*(t*t-z*z);h1,remainder=divide(dp-2*b*db-dq*H,q);assert remainder==0
 q2=R(sage_eval(jets[i]['second_order_solution']['q2'],locals=env));b2=R(sage_eval(jets[i]['second_order_solution']['B2'],locals=env));p2=-t*z**3*(t*t-z*z)
 assert red(p2-db*db-dq*h1-2*b*b2-q2*H)==0
 rows.append({'target':i,'normal_rank':12,'literal_universal_Jacobian_equals_negative_normal_matrix':True,'source_obstruction_equal':True,'both_a_jets_exact':True})
 print('target',i,'both a jets verified',time.time()-start,flush=True)
B=matrix(K,obstructions);piv=list(B.pivots());assert B.rank()==2 and piv==family['dependent_P_coefficient_indices']
assert B.matrix_from_columns(piv).det()!=0
out={'schema':'Theory411IndependentRetainedJacobianReview-v1','automatic_promotions':0,'rows':rows,'actual_equations':26,'variables':31,'literal_base_point_vanishes':True,'actual_augmented_rank':26,'rank_proof':'Each disjoint conic-variable block has rank12. Its explicit one-dimensional cokernel applied to actual P columns gives two independent rows. Two pivot P columns therefore raise the direct sum rank24 to26.','P_pivots':piv,'actual_etale_local_dimension':5,'qualified_conclusion':'Invertible Jacobian gives etale projection on open neighborhood over remaining five raw coefficient coordinates. Smooth surface/conic open gives locally flat cycle classes.','nonclaim':'Original a-family membership beyond 2jets, five-dimensional moduli, global marking, global monodromy, or W Ext groups.','elapsed_seconds':time.time()-start}
(D/'retained-jacobian-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual joint etale Jacobian',time.time()-start,flush=True)
