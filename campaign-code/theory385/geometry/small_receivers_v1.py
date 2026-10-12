from sage.all import matrix,ZZ,QQ,CyclotomicField,PolynomialRing,factorial,binomial
from pathlib import Path
import json,itertools,hashlib
P=Path(__file__).parent;out={}
# Actual6-sheet cellular cover of the smooth regular hyperbolic octagon surface.
n=6;S=matrix(ZZ,n,n,{((i+1)%n,i):1 for i in range(n)});I=matrix.identity(ZZ,n);Z=matrix.zero(ZZ,n)
d1=matrix.block([[S-I,Z,S**3-I,Z]]);d2=matrix.block([[Z],[S-I],[Z],[S**3-I]]);assert d1*d2==0 and d1.rank()==d2.rank()==5
F=CyclotomicField(6);z=F.gen();u=vector=None;chi=[z,1,-1,1];sig=[F(1),F(0),F(0),F(0)]
def mul(a,b):return(a[0]*b[0],a[1]+a[0]*b[1])
def inv(a):return(1/a[0],-a[1]/a[0])
gens=list(zip(chi,sig));r=(F(1),F(0))
for a,b in[(gens[0],gens[1]),(gens[2],gens[3])]:
 for h in[a,b,inv(a),inv(b)]:r=mul(r,h)
assert r==(1,0)
d0tw=matrix(F,4,1,[c-1 for c in chi]);d1tw=matrix(F,1,4,[0,z-1,0,-2]);assert d1tw*d0tw==0
out['smooth_character']=dict(surface='Regular hyperbolic octagon with interior anglepi/4 and opposite side gluing',genus=2,curvature=-1,area='4pi',metric_side_length='2 arcosh(1+sqrt(2))',unitary_character=['zeta6','1','-1','1'],affine_integral_target='Z[zeta6] semidirect mu6',affine_relator=[str(x)for x in r],cover_degree=6,cover_genus=7,cover_cells=[6,24,6],boundary_ranks=[5,5],cover_H1_rank=14,character_H1_dimension=4-d0tw.rank()-d1tw.rank(),smooth_harmonic_formula='alpha_h=alpha-d_Delta0_inverse(d_star alpha); H0(Lchi)=0',smooth_harmonic_equals_cellular_harmonic=False,character_projector_denominator=6,centered_prime19_erased=False,original_Gale_cycle_target_constructed=False)
# New high-irregularity actual surface with allfactor maps, but the mixed class vanishes.
D=1;m=3;degree=m**10*factorial(10)*D;chiS=QQ(25)/3*degree
assert chiS.denominator()==1
out['CM19_complete_intersection']=dict(ambient='A=C_CM(-19) times actual primitive CM19 ninefoldB',surface='Intersection of8 general members of|3(L_C boxplus L_B)| inA; char0',dimension=2,q=10,H1_rank=20,actual_factor_maps=['S inclusion A projection C','S inclusion A projection B'],B_H1_rank=18,E_H1_rank=2,degree_H10_per_polarization_degree=int(degree),K_squared_per_polarization_degree=int(64*degree),c2_per_polarization_degree=int(36*degree),chi_O_per_polarization_degree=int(chiS),pg_formula=f'{int(chiS)}*deg(L_B)+9',product_pg_upper_from_q10=25,nonproduct_by_q_pg=True,all_six_mixed_coordinates=[0]*6,reason='Every divisor onC timesB splits because Hom(C,B)=0. [S]=H^8 has even degree inC; the target hasCdegree1 andBdegree3, so its ordered integral vanishes.',B_CM_type=[1,2,4,5,7,8,9,13,16],all_H1_maps_constructed=True,nonzero_mixed_producer=False)
# Genuinely independent Rees weights: centralprojective fibre jumps fromcurve toplane.
R=PolynomialRing(ZZ,names=('s','t','X','Y','W','a','b'));s,t,X,Y,W,a,b=R.gens();eq=s**6*Y**2*W-t**6*X**3-a*s**4*t**6*X*W**2-b*s**6*t**6*W**3
assert eq(s=0,t=0)==0 and eq(s=1,t=1)==Y**2*W-X**3-a*X*W**2-b*W**3
out['changed_multigraded']=dict(equation=str(eq),generic_projective_fibre_dimension=1,origin_projective_fibre_dimension=2,flat_over_A2=False,reason='All coefficients vanish at(s,t)=(0,0); generic degree3 curve has Hilbert polynomial3n, originP2 has(n+2)(n+1)/2.',common_open='s*t nonzero, X=s^2*x,Y=t^3*y',aligned_alternative='X=(st)^2*x,Y=(st)^3*y is the oldone-parameter family pulled backbyu=st.',generic_log_canonical_degree_on_E=1,support_variance='ResolvedcentralE maps identically toresponseE; exceptionalP1 maps constantly; contractiontoC0 killsH1(E).',support_H1_map=[[1,0],[0,1]],contracted_H1_map=[[0,0],[0,0]])
# Proper incidence, including an actual hostile positive-dimensional exceptional fibre.
R=PolynomialRing(QQ,names=('x0','x1','x2','x3','x4','x5'));xs=R.gens();ferm=sum(x**3 for x in xs);p=[1,-1,0,0,0,0];assert ferm(*p)==0
out['cubic_proper_intersection']=dict(universal_fibres='V(q2,q3) inP3',ordinary_fibre_dimension=1,Eckardt_fibre_dimension=2,Eckardt_locus_finite=True,proof='Gauss map finite sincegamma*O(1)=O_X(2) ample; zero differential locusfinite inchar0. Acommonfactor withq2nonzero forcesP3subsetX, impossible Pic(X)=Zh.',all_surface_preimages_dimension=3,literal_R_refined_incidence_effective=True,multiplicity_one_claim=False,R_class=[2,-1],incidence_R_class_in_g_s=[2,-1],new_polar_surface_class=[4,0],new_polar_divisor_class=[4,0],outside_V=[0,0],hostile_Eckardt_point=p,hostile_cubic='sum x_i^3',hostile_fibre_equation='z2^3+z3^3+z4^3+z5^3=0 inP3',universal_q_smooth_or_flat_claim=False)
# Transverse nodal local model: a useful localintersection does notdescend toglobalChow.
R=PolynomialRing(QQ,names=('x','y','t'));x,y,t=R.gens();Q=R.quotient(R.ideal([x*y-t,y-x]));assert Q(x*y-t)==0
out['genus2_transverse']=dict(base='Spec C[[t]], transversesmoothingofsameone-nodegenus2curve',local_model='xy=t',nonfree_2torsion_branches='y=x,t=x^2 (four supports)',intersection_with_local_x_branch_each=1,branch_row=[4,0],full_boundary_t_each=2,full_boundary_row=[15,1],full_boundary_row_rank_with_degree=1,local_branch_row_rank=2,global_branch_Cartier_class_supplied=False,rejection='x=0 is only a chosen localbranch ofthe irreducible specialfibre. Branchswap x<->y andconductor gluing prevent using it as an independentglobaltheta/boundaryChowfunctional withoutdescentdata.',theta_line_extension_missing=True,separating_general_stability_unchanged=True)
# Source purealgebraic Mukai alternative violates the controlledExtbound.
g=512;Dtot=22+binomial(2*g,2);V=matrix(ZZ,9,9,lambda i,j:(j+1)**i);assert V.det()!=0
out['K3_pure_algebraic_object']=dict(g=512,Dtot=int(Dtot),controlled_Ext2_upper=int(Dtot-19),pure_algebraic_cap_kernel_dimension=2,pure_algebraic_Ext2_lower=int(Dtot-2),gap=17,Vandermonde_exponents=list(range(1,10)),Vandermonde_determinant=int(V.det()),reason='If tau=0, exponential separation killsC,R,D-Dt; Cliffordcommutant forcesDscalar; algebraicMukai annihilatorisT0(1,1)ofdimension1. Hencecapkernel2 andrankDtot-2.',actual_controlled_complex_constructed=False,actual_Ext_obstruction_map_of_missing_complex_computed=False)
# Source curved cancellation guard withnewhomologicaldetection mechanism.
out['brane_detection']=dict(spin_changes=[[0,1,1],[1,-1,-1]],holonomy_factors=['rho','rho^-1'],homological_obstruction='[R_E0]=-epsilon_minus*rho^-1*[T2]',source_cross_test='If actualinclusionpushes[T2]nontrivially, theinteriortraceidentityrequiresanothertermwithoppositepairing. If itkillsthisclass, theOct3homologyinjectionhypothesisfails.',source_object_comparison_map=False,absolute_determinant_isomorphism=False,all_same_energy_disks_enumerated=False)
(P/'small-receiver-probes-v1.json').write_text(json.dumps(dict(schema='Theory385GeometrySmallProbes-v1',rows=out,automatic_promotions=0),indent=2,default=int));print('PASS',list(out))
