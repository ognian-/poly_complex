"""Serialize root-reviewed inputs; requires prior explicit mathematical admission."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]; D='campaign-code/theory385/'; O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
s=read(O+'selected-records-input-v1.json');assert s['root_adjudicated'] and s['automatic_promotions']==0
rs=s['records'];assert len(rs)==37
values=[
 dict(ambient_shape=[14400,470],rank=240,multidegree=[3,3],integer_coordinate_right_inverse=True,saturated_all_primes=True,all_powers=False),
 dict(ambient_shape=[91125,1950],rank=1205,multidegree=[2,2,2],integer_coordinate_right_inverse=True,saturated_all_primes=True,all_powers=False),
 dict(actual_X3=True,powers=[2,3,4],edges_each=324,nonzero_H2_counts=[6,10,10],first_weight2_bilinear=True,opposite_prism=True,twisted_bilinear=False,all_arity=False),
 dict(actual_surface_pullback_effective=True,exceptional_fibre_dimension=2,exceptional_points_finite=True,retained_incidence='2g-s',polar_surface_incidence='4g',outside_old_span=False),
 dict(surface='eight general 3L divisors in E times B19',q=10,H1_B19_factor=True,nonproduct=True,K2='64 H10',c2='36 H10',six_mixed_coordinates=[0]*6,primitive_target_obtained=False),
 dict(actual_metric='regular hyperbolic genus2 octagon',character=['zeta6',1,-1,1],cover_genus=7,cover_H1_rank=14,character_H1_dimension=2,harmonic_representative_defined=True,periods_computed=False,Hermitian_F4_lines=27,Hermitian_lattice_rank=7,Hermitian_unit_Smith=True,Laurent_pairing_det=1),
 dict(independent_scaling=['s2','t3'],central_fibre='P2',flat=False,aligned_old_pullback=True,resolved_elliptic_support_H1=True,contracted_cusp_H1=False),
 dict(local_row=[4,0],conductor_lengths=[1,2],global_Cartier_descent=False,swapped_polarizations_same_chamber=True),
 dict(source_curve_genera=[10,2],deck_orders=[6,2],integral_cup_determinants=[1,1],actual_curve_markings=True,K3_graph_marking=False),
 dict(Clifford_generators=18,multiplicity_dimension=512,H1_dimension=1024,constructed_parameter_dimension=19,full_source_kernel_requires_written_argument=True,controlled_complex=False),
 dict(split_external_summands_minimum=18,Ext2_lower_bound=2354706,source_bound=523779,all_perfect_complexes_excluded=False),
 dict(pure_algebraic_cap_kernel_upper=2,cap_rank_lower=523796,source_Ext2_bound=523779,conditional_contradiction=17,Todd_and_source_factorization_required=True,actual_Ext_map=False),
 dict(curvature_class='nonzero T2',homology_injection_dichotomy=True,required_same_energy_compensation=True,MC_solution=False),
 dict(neighbor_triangle='b>a',radius='(a+b)/14',weighted_wall='69/151',admissible_sectors=162,minimizers=105,changed_weight_radii=['9/166','27/550'],full84_phase=False,signed_circuit_count=6),
 dict(arity=7,defect_degree=5,filler_degree=6,triple_cancellations=15,power2_witness_zero=True,power3_nonzero_witness='bounded resource stop',integral_signed_descent=False),
 dict(character=[-1,1,1,1],source_character='chi^m',target_character='chi',H3_X3_rank=81,compact_H3='Z/2',compact_H4=0,relative_image_rank=81,relative_index=2,Fox_commutator=['1-g1','g0-1']),
 dict(stabilizer='C3 times C2',minimizer_count=8,orbit_sizes=[2,6],optimal_radius='1/2',fixed_radius=1,sharp_loss=2,global_selector=False),
 dict(weight10_inputs=3990,nonzero_boundaries=720,zero_boundaries=3270,kernel_rank=300,integral_right_inverse=True,old300_subgroup_index=8,full_image_quotient=0,weight11_matrix=[28986,3822],weight11_status='bounded resource stop'),
 dict(exterior_coefficients=[4,6,10,2],quotient_degree1=['Z2','Z2','Z120'],quotient_degree2=['Z2']*3,quotient_degree3=['Z2'],X3_target_t_order=2,parity_conditions='a,b,c(2+q) even',primitive_H1_map=False),
 dict(initialized_source_atoms=2,checked_steps=12,all_finite_cylinders_consistent=True,stationary=False,local_Hamiltonian_routes=True,all_branch_source_forcing=False,distinct_tag_source_DAG_nodes=161,tag_minimal_encoding=4,discarded_bit_needed=True),
 dict(full_ordered_third_partials=8,external_projective_pairs=True,original_scalar_extraction=False,HSI_counterexample='X~2 but 2^X=3^X=infinity and4 not~9',charp_recursion_fields=[4,9],charp_order=7,Milnor_K1_mod3_fields=[4,16],Frobenius_quotient_action=2),
 dict(scalar_coefficient_map='7:Z/n to Z/n',Z14_kernel_order=7,Z14_image_order=2,full_building_coinvariants_computed=False,framing_field='C((t))',required=['cocharacter','punctured frame','reference lattice'],Q2_functor=False),
 dict(actual_carrier='N_H times Q times X3',point_shear='(z,y)->(z*y,y)',nilmanifold_Betti=[1,2,2,1],history_factor_preserved=True,original_homomorphism_obstruction_persists=True,star_clique_group='Z times F2',quarter_translation_quotients=['Z/1','Z/2']),
 dict(singular_prism_dimension=3,Stokes_form_degree=2,planar_3current_zero=True,signed_chain_boundary_retained=True,changed_weight='1+x',weighted_divergence='v_x/(1+x)',original_global_forcing=False),
 dict(rational_shapes=['1/8',1],components=[2,4],unconditional_fallback=True,Fisher_error=True,physical_bit_law_certified=False,original_native_port=False),
 dict(q49_second_variation='positive',q5_second_variation='negative',q495='unresolved',q5_descent_amplitude='1/10000',noncommuting_corner='ascent',E81_M3_tensor_M3_rank=9,centered_rank=72,global_optimum=False),
 dict(refining_finite_Dirac=True,relative_kernel='diagonal',normal_CP_maps=True,norm_errors_vanish=True,heat_displacement_modulus_required=True,N2_deck_commutator='-1/9',aligned_N3_commutes=True,full_Clifford_contractivity=False),
 dict(CIR_joint_duration_inverse_clock=True,indicial_k='m+A-1',whole_excursion_clock='infinite at endpoints',finite_average_substitution=False),
 dict(whole_contact_spectral_mass=True,toral_and_central_retained=True,original_E81_generator_map=False,Ric_diagonal=['-k2/2','-k2/2','k2/2'],grad_Ric_squared='k6',grad2_Ric_squared='3k8/2',a2_per_volume='7k4/480',full_a3_a4=False),
 dict(u4_positive_convolution=True,original_negative_moment_boundary='p<2',inverseGamma_half_candidate_rejected_on_negative_boundary=True,all_FoxH_lists_rejected=False,positive_Thorin_approximation_atoms=192,MSDE_Hessian=False),
 dict(infinite_bounded_Stein_series_identifies=True,tail_bound='2^-m',finite_feature_competitors=[3,4,6],local_ObjectRegistry_rules=2,raw_intermediate_forbidden=True,public_dependency_pins=532,global_native_rules_added=0,physical_source_law=False),
 dict(initialized_two_atom_law=True,independent_uniform_adjoined=True,selection='U<eta',Gamma_history_normal_state_map=True,deterministic_generator_on_exp_minusY=0,CIR_generator='(2Y-1) exp(-Y)',intertwining=False),
 dict(changed_clock='sqrt(A)',full_algebra_weakstar_sector='abs(arg z)<pi/4',predual_domain_resolvent=True,original_clock_bindings_pending=97),
 dict(jump_production='lambda avg((h-1)log h)',local_square_root_chain_identity=False,boundary_sequence=['3-2/n','1/n','1/n'],time_integrated_UI=True,unrestricted_diffuse_bindings_pending=68),
 dict(actual_group='G_Q3',retained_curve='y2=x3-x',outside_coset='a_tau=r+i,r2=-2,r=1 mod3',Tate_image_square='-Id',finite_order_Galois_lift_claimed=False,cohomology_character='conjugate(a_g)^-1',target_twist='q_g^r',Ainf_extension_faithfully_flat=False),
 dict(actual_reduced_solid_ring='O_C3^flat with valuation topology',H0='R2',H1='Q_top',uniform_compact_annihilation=True,derived_residue_H0='k2',derived_residue_H1='Q_top',basechanged_finite_tower_limit=0,infinite_defect_nonzero=True,full_Witt_bridge=False),
 dict(CM11_wedge2_charpoly='(X5-243)^5(X10-90X5+59049)^2',NS_F3=5,NS_F243=25,char0_NS_rank=5,char0_fixed_rank=1,new_quotient_F3n='4 if5 does not divide n;20 otherwise',cycle_composition='N2=5N',projector_denominator=5,Z3_integral=True,H1_bridge=False)
]
groups=[
 (42004,'CM11 integral product blocks and coefficient-sensitive X3 coherence',[0,1,2,15]),
 (42005,'Geometric compiler surfaces, source markings and K3 object obstructions',[3,4,8,9,10,11]),
 (42006,'Smooth character response and guarded categorical geometry',[5,6,7,12]),
 (42007,'Work2 wall fibres, full integral boundaries and seven-input coherence',[13,14,16,17,18]),
 (42008,'Initialized laws, literal tag compiler and full projective jets',[19,20,23]),
 (42009,'Valued framing and changed group carriers with retained history',[21,22]),
 (42010,'Rational Gamma, positive Thorin and growing typed Stein constructions',[24,29,30,31]),
 (42011,'Refining spectral response, CIR clocks and full-algebra analytic comparisons',[25,26,27,28,32,33]),
 (42012,'Full CM descent, actual solid specialization and higher cycle bridges',[34,35,36])]

assert len(values)==len(rs)
freeze(O+'coordinate-specs-v1.json',dict(root_adjudicated=True,automatic_promotions=0,coordinates=[[r['id'][5:],r['id'],v]for r,v in zip(rs,values)]))
families={r['id']:r.get('canonical_family',r['id'][5:])for r in rs}
for a,b in [(1,0),(15,2),(10,9),(11,9),(23,19),(31,19),(30,29)]:families[rs[a]['id']]=families[rs[b]['id']]
phasepaths=['geometry/before-search-v1.json','geometry/search-feedback-v1.json',
 'geometry/source-read-receipts-v1.json',
 'integral-history/before-construction-question-freeze-v1.json','integral-history/question-proposal-probe-feedback-v1.json',
 'analytic/questions-frozen-v1.json','analytic/question-proposal-probe-feedback-v1.json','analytic/source-exposure-v1.json',
 'root/prismatic/prospective-questions-v1.json','root/prismatic/search-feedback-v1.json']
freeze(O+'record-assembly-input-v2.json',dict(root_adjudicated=True,automatic_promotions=0,
 work_groups=[dict(number=n,title=t,record_ids=[rs[i]['id']for i in ix])for n,t,ix in groups],families=families,
 source_context=dict(phase_evidence=[pin(D+p)for p in phasepaths],source_before_constructor_qualification='Fresh blind freeze precedes conditioned readers. Prospective atlas queries and actual source reads precede constructors; later source-card reopening retains its real chronology. Corpus-card and reviewed searches retain explicit source authority; matches remain advisory.',after_feedback_retained=True,literal_source_actions=46,paper_execution_effort_receipt=O+'paper-execution-effort-reconciliation-v1.json'),
 halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,original_ASTs_unchanged=True,
 conditioned=[pin(D+p)for p in ['geometry/trajectory-and-halo-v1.json','analytic/conditioned-halo-v1.json','integral-history/coverage-receipt-v1.json','review-geometry/review-v1.json','review-integral/review-v1.json','review-analytic/review-v1.json','review-prismatic/review-v1.json']],
 root_conclusions=[
 'Hodge: CM11 product blocks(3,3) and(2,2,2) have integral coordinate retractions. Cubic surface incidence is effective but stays in the old span. CM19 has an actual nonproduct q10 surface with B19 H1 factor, whose six mixed target coordinates vanish. K3 Clifford matrices execute; split external objects and pure algebraic cap classes face separate scoped obstructions. CM15 global common-cover cups and the controlled perfect complex remain absent.',
 'Categorical Kahler: actual smooth hyperbolic character and Laurent pairing are constructed. Independent two-parameter scaling is nonflat; local nodal transverse multiplicities give no global Cartier descent. Swapped separating polarizations lie in the same chamber. Brane injection exposes the missing same-energy contribution without constructing an MC/quilt map.',
 'Discrete Lie: scalar7 coefficient torsion is distinct from full building coinvariants. The valued framing retains cocharacter, punctured frame and reference lattice over C((t)). A changed nilmanifold-product correspondence preserves history while supplying orientation. Literal circuit, Tietze and quarter-translation tests are bounded inputs; original group/metric maps remain open.',
 'Condensed perfectoid: full G_Q3 normalizer descent is constructed with retained cyclotomic target twist. The actual reduced solid Roos source has nonzero derived specialization defect, while the specialized finite tower limit vanishes. Full Witt/Ainf comparison remains pending. CM11 special divisor quotient has4/20 fixed dimensions depending on extension degree; the actual H2 cycle projector has denominator5 and gives no H1 bridge.'
 ],blind_native_no_path_bound='Fresh four-client blind sentinels; native427/439 and15 original AST gates unchanged. No-path is bounded by frozen atlas, grammar, visible slice, policy and search budget.')))
services=read('atlas-deltas/theory385/checked-source-services-v1.json');assert services['inherited_services']==70
freeze(O+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,record_count=len(rs),coordinate_count=len(rs),work_count=len(groups),first_work_number=42004,new_checked_services=services['new_services'],new_native_rules=0,new_native_interfaces=0))
freeze(O+'continuity-change-reason-v1.txt','Theory385 advances the complete Theory384 frontier with37 qualified receiver-local clauses and independently checked finite services. All63 parents,557 facets,2298 bindings,46 source actions,5307 contexts and86 completed whole inputs persist. New completed clauses become inputs; every remaining producer and guard enters Theory385. No broad closure or automatic promotion.\n')
print(json.dumps(dict(status='ROOT-ASSEMBLY-INPUTS-FROZEN',coordinates=len(rs),works=len(groups),mathematical_families=len(set(families.values())))))
