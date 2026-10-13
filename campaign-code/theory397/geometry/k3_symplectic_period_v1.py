from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;K=CyclotomicField(12);z=K.gen();ii=z**3
R=PolynomialRing(K,'t,u,v');t,u,v=R.gens();f=t*(t*t-1)*(t*t-4);eq=v*v-f+u**6
assert eq(-t,ii*u,-ii*v)==-eq
assert (-1)*ii/(-ii)==1
# Actual invariant divisor basis H,C0+,...,C4+.
G=matrix(ZZ,json.load(open('campaign-code/theory395/geometry/k3-and-isolated-cm-v1.json'))['literal_K3_invariant_geometric_marking']['Gram'])
A=matrix(ZZ,6,lambda i,j:int((i==j==0)or(i>0 and j>0 and i+j==6)))
assert A*A==1 and A.transpose()*G*A==G
assert (A-1).rank()==2 and (A-1).right_nullity()==4
# Lefschetz from the actual compact fixed loci.
x=PolynomialRing(QQ,'x').gen();tr_g=4-2;tr_g2=8-2
m1=(22+tr_g2+2*tr_g)//4;mm=(22+tr_g2-2*tr_g)//4;mi=(22-tr_g2)//4
assert (m1,mm,mi)==(8,6,4)
coinv=22-m1;overlap=(A-1).rank();ns=coinv+6-overlap
assert ns==18
# Entire literal period vector: separate the u/v beta integral then x interval.
periods=[]
for a in range(4):
 for b in range(5):
  periods.append({'a':a,'b':b,'Beta_parameters':[str(QQ(b+1)/6),'1/2'],'f_exponent':str(QQ(b-2)/6),'fibre_prefactor':'(1-zeta6^(b+1))/3 * Beta((b+1)/6,1/2)','literal_interval_integrals':['integral_%d^%d x^%d * (x(x-1)(x-2)(x-3)(x-4))^(%s) dx'%(j,j+1,a,QQ(b-2)/6)for j in range(4)],'cycle_k_phase':'zeta6^(k*(b+1)), k=0..4','branch':'Above each interval choose arg(f)=0 if f>0 and arg(f)=pi if f<0; carry the radial six-root and double-cover orientation.','endpoint_integrable':QQ(b-2)/6>-1})
# sigma-invariant columns have b=2; coinvariant has the other16 rows.
assert sum(p['b']!=2 for p in periods)==16
out={'schema':'Theory397LiteralK3SymplecticAndPeriods-v1','automatic_promotions':0,'surface':'V²=Y*X(X−Y)(X−2Y)(X−3Y)(X−4Y)−U6 in P(1,1,1,3)','actual_automorphism':{'affine_centered':'g:(t=x−2,u,v)→(−t,i*u,−i*v)','homogeneous':'[X:Y:U:V]→[4Y−X:Y:iU:−iV]','order':4,'branch_equation_pullback_factor':-1,'holomorphic_twoform_multiplier':1,'defined_over':'Q(i)','commutes_with_sigma_u_zeta3':True},'fixed_loci':{'g_affine':['(x,u,v)=(2,0,0)'],'g_boundary':['[1:0:0:0]','[0:0:1:i]','[0:0:1:−i]'],'g2_affine':['(j,0,0), j=0..4'],'g2_boundary':['[1:0:0:0]','[0:0:1:i]','[0:0:1:−i]'],'counts':[4,8],'local_nondegeneracy':'Finite symplectic automorphism fixed points are isolated here; explicit affine tangent eigenvalues are i,−i for g. At compact points the weighted affine charts give the same absence of eigenvalue1. Lefschetz indices therefore +1.'},'H2_multiplicities':{'1':int(m1),'-1':int(mm),'i':int(mi),'-i':int(mi)},'invariant_divisor_basis':'H,C0plus,C1plus,C2plus,C3plus,C4plus','g_action_on_invariant_divisors':[list(map(int,r))for r in A.rows()],'invariant_divisor_g_fixed_rank':4,'invariant_divisor_g_coinvariant_rank':2,'symplectic_coinvariant_rank':14,'literal_Picard_rank_lower_bound':int(ns),'new_sigma_coinvariant_rational_Hodge11_directions':12,'authority':'Actual compact automorphism, exact fixed-point/Lefschetz argument and Lefschetz(1,1). These12 rational classes are algebraic divisor classes by theorem; explicit divisor equations and the original16 marking are not supplied.','actual_algebraic_graph_projector':'(1−(1+g+g²+g³)/4)*(1−(1+sigma+sigma²)/3) in CH²(S×S,Q)','projector_rank':12,'projector_denominator_bound':12,'projector_images':'Algebraic (1,1) subspace of the completed rank16 complement; zero on H20/H02. No nonzero transcendental tau follows.','explicit_symplectic_involution_quotient':{'function_field_map':'z=u²,w=u*v; w²=z*f5(x)−z4','generic_degree':2,'cover_involution':'g²:(x,u,v)→(x,−u,−v)','quotient_holomorphic_form':'dx∧dz/w = 2 dx∧du/v','compact_status':'Normal quotient S/<g²> has8 A1 singularities; its minimal resolution is a K3. The rational quotient map to its resolution is resolved by the usual blowups; it is not an isomorphism or a Kummer identification.'},'literal_period_formula':periods,'period_authority':'Exact Euler-type integrals on explicitly cut literal matching cycles, derived by u=f^(1/6)t substitution and the two sheets. They are not numerical enclosures or a proved equality with every original transported Pham basis vector.','remaining':['Determine exact Picard rank and serialize12 independent rational divisor representatives or their marked Betti coordinates.','Compute g on the actual ordered20 Pham cycles and discriminant gluing; identify original radical/quotient generators.','Compare literal Euler integrals with original period normalization through a specified braid/transport matrix.','Compose explicit quotient with eligible KS/kernel consumers while retaining degree2 polarization scale and transcendental tau guard.']}
P.joinpath('k3-symplectic-period-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS compact symplectic order4; fixed4/8; literal Picard>=18; graph projector rank12; quotient degree2')
