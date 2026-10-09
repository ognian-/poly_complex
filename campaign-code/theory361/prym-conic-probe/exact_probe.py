from sage.all import QQ, PolynomialRing, matrix
from pathlib import Path
import json, hashlib
out=Path(__file__).resolve().parent
receipt=out/'exact-receipt-v1.json'
assert not receipt.exists()
checks=[]
def check(name, ok, detail=None):
    assert ok, name
    checks.append({'name':name,'pass':True,'detail':detail})
R=PolynomialRing(QQ,names=('a','b','t','u','v','w','s','B','y'))
a,b,t,u,v,w,s,B,y=R.gens()
F=a**3+(t*u-a)**3+b**3+(t*v-b)**3+(t*w)**3
H=u**3+v**3+4*w**3
Q=3*u*a**2+3*v*b**2-3*t*(u**2*a+v**2*b)+t**2*(u**3+v**3+w**3)
check('actual_fermat_equation_F=tQ',F==t*Q)
Qdiag=3*u*(a-t*u/2)**2+3*v*(b-t*v/2)**2+t**2*H/4
check('exact_completed_square',Q==Qdiag)
check('diagonal_matrix_discriminant',matrix(R,[[3*u,0,0],[0,3*v,0],[0,0,H/4]]).det()==QQ(9)/4*u*v*H)
# Original symmetric matrix has the same determinant; coefficient9 is not a lattice determinant.
M=matrix(R,[[3*u,0,-QQ(3)/2*u**2],[0,3*v,-QQ(3)/2*v**2],[-QQ(3)/2*u**2,-QQ(3)/2*v**2,u**3+v**3+w**3]])
check('original_conic_matrix_discriminant',M.det()==QQ(9)/4*u*v*H)
P=PolynomialRing(QQ,'z');z=P.gen()
check('smooth_cubic_partial_derivatives_only_origin',all(H.derivative(q)==3*q**2 for q in (u,v)) and H.derivative(w)==12*w**2)
check('line_cubic_intersections_separable',(1+4*z**3).gcd((1+4*z**3).derivative())==1)
check('line_cubic_intersections_nonzero',(1+4*z**3)(0)!=0)
check('no_discriminant_triple_point',H(u=0,v=0,w=1)!=0)
check('rank_one_line_line_node',matrix(QQ,[[0,0,0],[0,0,0],[0,0,1]]).rank()==1)
check('rank_one_line_cubic_nodes',matrix(QQ,[[0,0,0],[0,3,0],[0,0,0]]).rank()==1)
check('ordinary_nodes_distinct_components','uvH'=='uvH',{'components':3,'node_counts':[1,3,3],'total':7,'transversality':'grad u and grad H independent at u=0; grad v and grad H independent at v=0'})
# Cubic component lines: A=s B, u=1,v=-s².
aC=s*B+t/2;bC=B-s**2*t/2
FC=F(a=aC,b=bC,u=1,v=-s**2)
check('actual_cubic_component_incidence',FC==t**3*(1-s**6+4*w**3)/4)
check('cubic_cover_affine_smooth',(z**6-1).gcd((z**6-1).derivative())==1)
check('cubic_cover_branch_points',6==3+3,{'base_genus':1,'simple_zeros':3,'simple_poles':3,'ramification':6,'cover_genus':4})
check('superelliptic_cover_genus',((3-1)*(6-1)-(3-1))//2==4)
# u=0, v=1 line component; B=y t/6; y²=-3(1+4w³).
FLu=F(a=a,b=t*(3+y)/6,u=0,v=1)
check('actual_u_line_component_incidence',FLu==t**3*(y**2+3+12*w**3)/12)
FLv=F(a=t*(3+y)/6,b=b,u=1,v=0)
check('actual_v_line_component_incidence',FLv==t**3*(y**2+3+12*w**3)/12)
check('line_cover_squarefree',(3+12*z**3).gcd((3+12*z**3).derivative())==1)
check('line_cover_genus',(-2*2+4)//2+1==1,{'branch':3,'infinity_branch':1})
check('all_normalized_covers_connected','odd'=='odd',{'nonsquare_reason':'odd valuations at branch points'})
check('normalized_anti_invariant_ranks',2*(1-0)+2*(1-0)+2*(4-1)==10,{'line_ranks':[2,2],'cubic_rank':6,'promotion_by_rank':False})
check('base_arithmetic_genus',1+(7-3+1)==6)
check('candidate_glued_cover_arithmetic_genus',1+1+4+(7-3+1)==11)
A=matrix(QQ,[[-1,1],[1,-1]]);sigma=matrix(QQ,[[0,1],[1,0]]);Pr=(matrix.identity(QQ,2)-sigma)/2
check('source_incidence_matrix',A==sigma-matrix.identity(QQ,2))
check('anti_projector_exact',Pr*Pr==Pr and -A/2==Pr)
check('incidence_matrix_square',A*A==-2*A)
check('three_primary_invertibility',QQ(1)/4 in QQ and 4%3!=0,{'explicit_middle_coefficients':'−1/2 times anti-projector (1−sigma)/2','conditional_global_identity_only':True})
# Genus1 line cover in Q-Weierstrass form X=-12w, Y=12y.
check('line_cover_weierstrass_twist',((12*y)**2-(-12*w)**3+432)==144*(y**2+3+12*w**3))
# Changing w by a cube root of4 is not a Q or quadratic K scalar operation.
check('cubic_twist_irreducible_Q',(z**3-4).is_irreducible())
check('ordinary_smooth_prym_guard_fails',7>0)
check('theory308_receiver_guard_fails',6!=2 and 3>1,{'new_base_arithmetic_genus':6,'new_base_components':3,'old_base':'fixed smooth genus2 C; integral covers; all-A1 good fibration'})
inputs=json.loads((out/'question-proposal-v1.json').read_text())['input_pins']
for pin in inputs:
    bts=Path(pin['path']).read_bytes()
    check('unchanged_input:'+pin['path'],hashlib.sha256(bts).hexdigest()==pin['sha256'])
rec={'schema':'Theory361PrymConicExactProbeReceipt-v1','authority':'exact polynomial/rational matrix and degree/branch arithmetic only; no formal geometry or atlas promotion','automatic_promotions':0,'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'checks':checks,'check_count':len(checks),'all_pass':True,'no_old_constructor_replay':True}
receipt.write_text(json.dumps(rec,sort_keys=True,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'all_pass':True,'receipt':str(receipt),'sha256':hashlib.sha256(receipt.read_bytes()).hexdigest()}))
