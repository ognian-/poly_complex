from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];B='campaign-code/theory389/root/'
def read(p):return json.loads((R/p).read_bytes())
def put(p,x):
 b=(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
rows=read(B+'selected-records-input-v2.json')['records'];byid={r['id']:r for r in rows};bytest={r['test_ordinals'][0]:r['id'] for r in rows if len(r['test_ordinals'])==1}
def rid(x):return bytest[x] if isinstance(x,int) else 't389-'+x
spec=[
 ('Work2 first active constraint, two-parameter stabilizers and higher integral relations',[1,4,5,55]),
 ('Signed higher cells, actual bar coherence and retained augmentation',[2,3,16,37,38,46]),
 ('Original history, physical markings, native machine and disclosure maps',[6,7,30,36,40,44,52,53]),
 ('Heisenberg geometric orientation, covers and normalized heat',[28,58,59]),
 ('Valued building flags, arithmetic Hodge forms and perfectoid specialization',[25,26,27,39,42]),
 ('CM11 full integral producers and universal invariant degree obstruction',[15,31,43,50,51,54,57]),
 ('Geometric compiler: CM15 phase chart, CM19 family and actual K3 objects',[17,18,19,23,24,29,32,33,47]),
 ('Kähler disks, genus-two descent, nearby integral choices and critical recurrence',[20,21,22,48]),
 ('Gamma law extraction, finite Thorin factors and guarded Stein constructions',[8,13,14,41,49]),
 ('Original Psi Fourier obstruction, angular sign, Robin and conditional entropy',[9,10,11,12,34,35,45]),
 ('Cantor chain, integral Haar choices and orbit-norm divisibility',[60,'haar-integral-smith-retained-choice',66,67,'retained-scale-formal-kernels','orbit-norm-integral-pairing-mechanism']),
 ('Nonproduct metric coupling and globally corrected chain composition',['homogeneous-tangent-composition-correction','actual-torus-scale-metric-defect','actual-gasket-retained-retraction','source-riesz-ordered-adjoint-guard']),
 ('Scale heat asymptotics, matrix conditioning, nonlinear fold and carry',[62,64,65,'walsh-haar-distinct-integral-lattices','conditional-kl-nonlinear-fold','weighted-bit-carry-entropy'])]
groups=[dict(number=42044+i,title=t,record_ids=[rid(v) for v in ids]) for i,(t,ids) in enumerate(spec)]
assert sorted(v for g in groups for v in g['record_ids'])==sorted(byid)
# Shared clauses in a computation are one trajectory reference family.
families={r['id']:r['id'].removeprefix('t389-') for r in rows}
for f,ids in [('original-correlated-physical-marking',[7,30,52]),('original-Psi-Fourier-nonclosure',[10,34]),('weighted-iid-law-extraction',[8,65]),('original-positive-Thorin',[13,41]),('CM11-full-order-integral-pairing',[31,50,57]),('actual-K3-object-versus-source-target',[23,24,32,33]),('retained-Cantor-lattice',[60,'haar-integral-smith-retained-choice','retained-scale-formal-kernels']),('retained-Walsh-and-nonlinear-fold',['walsh-haar-distinct-integral-lattices','conditional-kl-nonlinear-fold'])]:
 for k in ids:families[rid(k)]=f
vals={
 1:dict(inherited_KKT_sectors=105,first_active_constraint_coordinate=220,new_primary_sectors_enumerated=False),
 4:dict(new_weight=12,blocks=[[8,4],[9,3]],ambient_comparison_weight=11,cross_block_coefficient=1),
 5:dict(degree=4,quotient_free_rank=1,quotient_torsion=[2,10,20],Smith_units=11,field_to_integral_automatic=False),
 6:dict(corrected_conditionals='See independent cylinder-probability-correction-v1.json; old first two conditional fields superseded',event_mass='20/81'),
 8:dict(iid_p='4/9',expected_bits_per_fair_output='81/20',exhaustion_probability='(41/81)^J',new_Gamma_shapes=['3/521','5/997'],physical_access=False),
 9:dict(q='991/200',kappa_lower='0.881599634734746',comparison_threshold='0.8815965255859924',global_optimum=False),
 11:dict(A='3/2',b=0,killed_kernel='(w/z) k_D',lower_exit_h='a(b-z)/(z(b-a))',positive_stopped_endpoints=True),
 12:dict(alpha='pi/2',domain='[0,1]',h='cos(pi(x-1/2)/2)',shift='pi^2/4',weighted_state='h^2 dx'),
 15:dict(coefficient='Z',ordinary_product_terms=34,ambient_vector_dimension=54000,changed_divisor_products=6,char0_NS_rank=5,Chow_relation=False),
 16:dict(signed_bar_cells=3402,full_F3_cells=21324,changed_degree4_checks=243),
 17:dict(chart_coefficients=72,chart_denominator=17874600,common_native_level=42302600347200,rational_H1_map=False),
 18:dict(nonproduct_surface='f1+f2+f3=c',mixed_cups=[0]*6,authority='written geometric proof',prescribed_nonzero_cycle=False),
 19:dict(linkage_degree=9,residual_class='4h^2-S',escapes_current_V=False),
 20:dict(degree=2,normal_cokernel_dimension=2,global_count=False,source_retraction='obstructed; no inference of pi1 failure'),
 22:dict(branch_base='E:y^2=x^3-x',central_multiplicities=[2,2],base_change='t=tau^2',H1_extension='0 -> Z^2_triv -> Z^4_swap -> Z^2_sign -> 0',Prym_index=4,original_84_95_receiver=False),
 23:dict(D_square=-6,H_dot_D=0,h1_minus2D=10,mixed='-D tensor ell',full18_source_target=False),
 25:dict(Q2_star=[15,35,21],rank3_boundary_shapes=[[45,105],[105,63]],old_frames_same_lattice=True),
 27:dict(nonperfect_exchange='c0(Z3)/directsum Z3',nonzero_witness='3^j',original_solid_Ainf=False),
 29:dict(cover_degree=6,genus=7,primitive_order=6,u='2+3tau',u_rosati_norm=19,isogeny_degree=361,old_centering='3/u^dagger'),
 31:dict(End_rank=50,full_reduced_trace_discriminant='3^40*11^25',NS_rank=25,old_order_index='11^10',old_divisor_index='11^6',new_Rosati_discriminant='3^20*11^10'),
 32:dict(finite_difference_degree=512,nonzero_coefficients_including_j0=513,positive_j_coefficients=512,actual_full18_commutant_computed=False,source_implication='written'),
 33:dict(actual_trace_deformations=2,remaining_Ext_gap=17,joint_target_and_low_Ext_object=False),
 38:dict(nerve='C5 action on Delta4',invariant_augmentation_image='5Z',invariant_integral_vertex_section=False),
 40:dict(literal_M1_universal=False,sweep_halting_steps=[1,3],q0_halt_unreachable=True),
 42:dict(Artin_Schreier_genus=3,Hodge_forms=['dy','y dy','v dy'],commuting_deck_generators=2,invariant_Hodge_dimension=1,Tate_H1_marking=False),
 45:dict(source='M9 pinching times classical C2',fixed_algebra_dimension=27,complete_lower_constant='min(Psi(3q),r)',original_joint_Psi_map=False),
 46:dict(H3_rank=84,blocks=[10,30,20,24],torsor_parameters=2540,block_convention='strictly lower',new_cells=0),
 47:dict(characteristic=2,Hermitian_lines=27,Picard_rank=7,char3_original_target=False),
 50:dict(F3_invariant_integral_theta_degree='5Z',actual_divisor='2Theta-(1+zeta^5)^*Theta',five_conjugate_norm='Theta',F243_signed_degree1='5[C]-(1+zeta+pi)_*[C]',rational_degree1='C/5',Chow_descent=False),
 55:dict(actual_Work2_dimension=486,parameter_q=['49/100','51/100'],parameter_r=['-1/100','1/100'],radius='1/2',fibers=[4,2048,4],reflection_only='r=0'),
 58:dict(bar_terms=10,geometric_integral=1,orientation='dx dy dz',unchanged_Z4_map_H3_image=0),
 59:dict(cover_degree='n^4',normalized_fiber_average='n^-4',TU='identity',UT='conditional expectation',energy_pullback_multiplier='n^2',nonnormal_subgroup=True),
 60:dict(cylinder_dimension='2^N',eigenvalues='16^k',detail_multiplicity='2^(k-1)',H0_rank='2^N',incidence_laplacian='2I',weighted_refinement_adjoint='R^t/2'),
 62:dict(classical_detail='2^(k-1)',matrix_detail='3*4^(k-1)',PB_comparison='L=(120/31)A_PB+(16/31)(I-E0)',finite_unital_M81_to_M2N=False),
 64:dict(Mellin='Gamma(s)*16^-s/(1-2*16^-s)',half_plane='Re(s)>1/4',leading_heat='t^-1/4 P(log16(1/t))',Fourier_coefficients='Gamma(1/4+2pi i m/log16)/(2log16)',Psi_classical_trace='t>1/2',Psi_matrix_trace='t>1'),
 'haar-integral-smith-retained-choice':dict(Smith='2^j repeated2^(N-j-1), j<N; one2^N',index='2^(2^N-1)',anchored_determinant=1,symmetric_integral_section=False),
 'homogeneous-tangent-composition-correction':dict(tangent='pZ=0,DZ=Zd',objective='Tr(Q^-1 T^t G T)',correction='T-Z H^-1 b',gap='b^t H^-1 b',actual_cells=[27,25,23,21],positive_minimizer_guaranteed=False),
 'actual-torus-scale-metric-defect':dict(cell_counts=[81,324,486,324,81],pair_average_defect_ranks=[54,162,162,54],full_translation_boundary_commutator=0,metric_variance='cochain',metric_Laplacian_commutator_nonzero=True),
 'actual-gasket-retained-retraction':dict(checked_coarse_levels=[0,1,2],kernel_H0=0,kernel_H1=[3,9,27],nearest_owner_choice=['first','last'],arbitrary_depth_theorem=False),
 'walsh-haar-distinct-integral-lattices':dict(Walsh_Smith='2^j with multiplicity binomial(N,j)',Walsh_in_Haar_index='2^(N*2^(N-1)-(2^N-1))',depth3_index=32,depth4_index=131072,spectral_level='maximum prefix, not Hamming weight'),
 'conditional-kl-nonlinear-fold':dict(entropy='F(a)+(1+a)/2 F(b/(1+a))',child_Hessian='1/[2(1+a)]',Dirichlet_energy='16a^2+128b^2'),
 'weighted-bit-carry-entropy':dict(p='4/9',xor='40/81',carry='16/81',carry_given_xor0='16/41',oriented_event='20/81'),
 'source-riesz-ordered-adjoint-guard':dict(R='Pi T J',adjoint='-E T Pi',Rstar_R='I',wrong_order='-E Pi T = 0',algebra_embedding_supplied=False),
 'orbit-norm-integral-pairing-mechanism':dict(Nb='-mu(n)theta',m='phi(n)/2',divisibility='m for squarefree primitive polarized arithmetic receiver',CM11_m=5,whole_C15_factor_actions=[4,2,-1],squareful9_norm=0,CM15_CM19_realized=False)
}
coordinates=[[rid(k).removeprefix('t389-'),rid(k),v] for k,v in vals.items()]
assert all(v[1] in byid for v in coordinates)
put(B+'coordinate-specs-v1.json',dict(coordinates=coordinates,root_adjudicated=True,automatic_promotions=0))
put(B+'work-groups-families-v1.json',dict(work_groups=groups,families=families,root_adjudicated=True,automatic_promotions=0))
print(json.dumps(dict(works=len(groups),records=len(byid),coordinates=len(coordinates),families=len(set(families.values())))))
