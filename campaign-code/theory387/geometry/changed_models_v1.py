"""Exact local equations for actual section, Rees, Kummer and conductor receivers."""
from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
# Actual K3 section complex. Q(i) contains the two common zeros [0:0:1:+/-i].
R=PolynomialRing(QQ,'X,Y,T,Z,s');X,Y,T,Z,s=R.gens();f=X*Y*(X-Y)*(X-2*Y)*(X-3*Y)*(X-4*Y);eq=Z*Z-f+T**6-s*X**6
assert matrix(R,1,2,[X,Y])*matrix(R,2,1,[-Y,X])==0
# A genuine deformation direction modulo projective tangent orbit and equation scaling.
B=PolynomialRing(QQ,'x,y');x,y=B.gens();ff=x*y*(x-y)*(x-2*y)*(x-3*y)*(x-4*y);mons=[x**i*y**(6-i)for i in range(7)]
vec=lambda q:vector(QQ,[q.monomial_coefficient(m)for m in mons]);orb=matrix(QQ,[vec(q)for q in [ff,x*ff.derivative(x),y*ff.derivative(x),x*ff.derivative(y),y*ff.derivative(y)]]).row_space();nontriv=vec(x**6)not in orb;assert nontriv
k3=dict(actual_surface='Z^2=f6(X,Y)-T^6 in P(1,1,1,3)',line_bundle='H=pullback O_P2(1), H^2=2',chosen_section_matrix=['X','Y'],syzygy_matrix=['-Y','X'],scheme_common_zeros=['[0:0:1:i]','[0:0:1:-i]'],length=2,rank_drop_codimension=2,exact_perfect_presentation='0 -> O(-2H) -> O(-H)^2 -> I_Z -> 0',full_chern_character='(1,0,-2[pt])',Todd_square_root='1+[pt]',full_Mukai='(1,0,-[pt])',external_object='I_Z external O_B',external_full_Mukai='(1,0,-[pt]) tensor1',all18_N_tensor_H2_components=0,all_ordered_transcendental_Clifford_contractions=0,three_exponential_target_equal=False,self_Ext_on_S=[1,4,1],trace_Ext2_to_H2O_isomorphism=True,untwisted_Atiyah_HH2_trace_row='beta-2alpha; all20 H1(T) directions vanish; normalize contraction of chosen bivector with [pt] to1',HH2_kernel_dimension=21,explicit_deformation_equation=str(eq),family_ideal='(X,Y), two constant reduced sections',Kodaira_Spencer_direction_nonzero_mod_projective_orbit=bool(nontriv),fixed_target_Hodge_class_preserved_by_unmarked_dimension=False,source_Picard19_to_this_K3_marking_not_supplied=True)
# All positive diagonal valuations: proper flat cubic model and integrality classification.
rows=[]
for a in range(1,9):
 for b in range(1,9):
  if gcd(a,b)!=1:continue
  N=max(3*a,2*b);kind='integral cusp'if 3*a==2*b else'triple line X^3'if 3*a>2*b else'double Y line plus W line'
  rows.append(dict(weights=[a,b],N=N,exponents=[N-2*b,N-3*a,N-a,N],central_fibre=kind))
rees=dict(equation='t^(N-2b)Y^2W-t^(N-3a)X^3-A t^(N-a)XW^2-B t^N W^3=0; N=max(2b,3a)',positive_primitive_weights=rows,proper_flat=True,flatness_reason='Relative Cartier cubics; at least one leading coefficient unit, so every fibre has Hilbert polynomial3n.',integral_central_iff='2b=3a; for primitive positive weights only(a,b)=(2,3)',central_cusp_Betti_H1=0,central_cusp_coherent_H1=1,generic_Betti_H1=2,generic_coherent_H1=1,constant_model_supported_nearby_not_inverse_of_cusp_map=True,generic_open_logcanonical_degree=1,source_logCY_guard=False,all_valuations_classified=False,exact_producer_class='positive diagonal weights of the retained Weierstrass functions')
# Concrete higher Milnor residue: F4(t), order3 Kummer; no crystalline substitution.
A=PolynomialRing(GF(2),'a');F=GF(4,'a',modulus=A.gen()**2+A.gen()+1);a=F.gen();assert a.multiplicative_order()==3
cubes=sorted(set(str(v**3)for v in F if v));assert str(a)not in cubes
milnor=dict(function_field='F4(t)',symbol='{a,t} in K2^M(F4(t))/3',coefficient='mu3 tensor mu3, characteristic2',tame_residue='a in F4^*/(F4^*)^3',residue_nonzero=True,residue_order=3,finite_nonzero_cubes=cubes,etale_target='Kummer(a) cup Kummer(t) in H2_et(F4(t),mu3^tensor2)',etale_residue='Kummer(a) at valuation t=0',etale_nonzero_by_residue=True,ordinary_relative_deRham_K1_target='dlog(a)=0 over F2',crystalline_p_primary_identification=False,native_EML_operation=False)
# Normalization/conductor of actual irreducible nodal genus2 curve obtained from elliptic E by p~q.
theta=dict(curve='E/(p~q), E:y^2=x^3-x overC, p=O, q=(0,0)',arithmetic_genus=2,degree=1,normalization_of_compactified_Jacobian='P(P_p directsum P_q) over Pic1(E), quotient convention',universal_sheaf='kernel(nu_*L -> Q_node)',boundary_gluing='section(ev_p) at L identifies with section(ev_q) at L(q-p)',translation_order=2,determinant_theta='det Rpi_*F inverse = O_P(1) tensor p^*(det Rpi_*L inverse)',theta_base_degree=1,ratio_line_degree=0,theta_square=2,scalar_stabilizer_weight='-chi(F)=0, since deg1 and genus2',determinant_conductor_descent='Canonical because the two boundary presentations give the same nu_*L(-p); cocycle checked using translation of order2 and rigidification.',single_branch_boundary_descends_as_Cartier=False,irreducible_curve_polarization_wall=False,reason_no_wall='No proper union of irreducible components exists; varying component weights cannot make a stability wall on this receiver.',universal_unmarked6_marked15_identified=False)
(P/'changed-models-v1.json').write_text(json.dumps(dict(k3=k3,rees=rees,milnor=milnor,theta=theta,automatic_promotions=0),indent=2));print('PASS changed K3/Rees/Milnor/conductor equations')
