"""Root-selected invariants, coherent work groups and recurrent-lane publication inputs."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=x.encode()if isinstance(x,str)else(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
rs=read(O+'selected-records-input-v3.json')['records'];assert len(rs)==48
values=[
 dict(multidegree=[4,2],ambient=[9450,350],rank=170,integral_coordinate_retraction=True,all_powers=False),
 dict(X3_edges=324,powers=[2,3,4,5],signed_bilinear=True,ordinary_third_coefficients=[0,1,4,10],full_signed_bar=False),
 dict(historical_even_even_theta_wedge=0,replacement_support_cosets=4,odd_odd=True,nonvanishing_certified=False,rational_H1_maps=False),
 dict(surface_q=10,ample_double_cover_H1_preserved=True,odd_mixed_periods=[0]*6,nonample_excluded=False),
 dict(rational_RREF_planes=33880,free_entry_alphabet=[-1,0,1],planes_found=0,all_planes_excluded=False),
 dict(actual_brane='T2 times S2',ambient_torus_column=[0,0,0,0],sphere_column=[0,1,0,1],H2_kernel_rank=1,MC_solution=False),
 dict(compact_type_curve='E union E',fine_Jacobian='E times E',theta_square=2,stability_wall='phi1=1/2',nonnodal_xy_t=False),
 dict(base_blowup=True,flat_projective=True,Hilbert_polynomial='3n',cusp_Betti_H1=0,cusp_coherent_h1_O=1,nonreduced_exceptional_directions=2),
 dict(graph_degree=6,noninvariant_rank=16,Smith_diagonal=[1]*12+[3]*4,cokernel='(Z/3)^4',entrywise_marking=False),
 dict(actual_ideal_point_Ext2=131841,source_bound=523779,ideal_point_tau=0,algebraic_mixed_components=18,full_controlled_Mukai_object=False),
 dict(cover_genus=7,H1_rank=14,projector_numerator_rank=4,least_denominator=6,abelian_image_dimension=2,harmonic_periods=False),
 dict(primes=[3,5,7],nilpotence_n=[2,12],parallel_homotopy_classes='p',same_endpoint_maps=True,full_native_diagram=False),
 dict(field_size=9,Hermitian_quartic_lines=112,NS_rank=22,NS_discriminant=-9,discriminant_group='(Z/3)^2',full_integral_NS=True),
 dict(coefficient_ring='F4[epsilon]/epsilon^2',recursion_order=12,Kummer_fields=[4,16],changed_control_field=64,etale_mu3=True,deRham_comparison=False),
 dict(weighted_wall='48a+131b=83',all_periods=85,optimal_sector_counts=[24,81,81],unique_metric_winners=[13,40,40],full84_phase=False),
 dict(arity=7,power=3,defect_terms=2862,filler_terms=189,source_character='(product chi_r)^m',quotient_contraction=False),
 dict(addressed_degrees=[0,1,2,3,4],powers=[1,2,3],relative_marks=81,source_intermediate_target=['chi^(mn)','chi^m','chi'],compact_odd_map='Id on Z/2',compact_even_map=0),
 dict(stabilizer_order=18,integer_minimizers=4,invariant_minimizers=2,radius='1/2',normalization_loss=1,old_order6_loss=2),
 dict(weight=11,boundary_shape=[28986,3822],rank=2880,kernel_rank=942,Lyndon_inputs=10410,nonzero_Moore_columns=2196,integral_image_quotient=0,all_weights=False),
 dict(derived_mod2_dimensions=[3,3],changed_Tor_map_ranks=[1,0],integral_left_module_guards=True,full_Schreyer=False),
 dict(initialized_product_law='Bernoulli(p)^Z',steps18_cylinders=40,steps20_event_cylinders=16,event_mass='6/25',stationary=False,full_history_retained=True),
 dict(simultaneous_local_routes=3,actual_ruled_surface=True,embedding='(x/8,y)',chart_upper='9/64',full_third_jets=True,global_S_automorphism=False),
 dict(building='closed star in SL3(Q2)',cells=[15,35,21],parabolic_order=24,signed_H0='R/(2)',higher_homology=0,Z14_scalar7_on_H0='identity',full_building=False),
 dict(Heisenberg_automorphism='(a+b,b,c+b(b+1)/2)',history_section=True,nontrivial_H1_monodromy=True,integral_H3_orientation_preimage=True,explicit_bar3_cycle=False),
 dict(spacetime_current_degree=3,faces=6,Stokes_form_degree=2,planar_pushforward=0,fixed_density='1+x',weighted_divergence='v_x/(1+x)',original_prescribed_force=False),
 dict(oriented_simple_circuits=12,triangles=6,quadrilaterals=6,native_map_degrees=[1,2],source_group='Z times F3',source_H3=0,retained_free_history=True),
 dict(legal_Tietze_relators=6,eliminated=['d','e','g'],presentation='Z(b) times F3(a,c,f)',commutation_a_c=False,augmentation_section=False),
 dict(affine_k=[2,3,5],k2_square_has_fixed_point=True,k3_k5_free=True,integral_period_guard='2u+kv divisible by4',principal_Log_erases_cocycle=False),
 dict(changed_productions=['1011','11'],DAG_nodes=176,integer_domain=[4,255],inverse_retains=['old_length','discarded_second_bit'],original_seven_rule_machine=False),
 dict(characteristic=3,cover_degree=9,genus=3,H1_Q2_dimension=6,integral_geometric_marking=False,norm_denominator=9),
 dict(HSI_quotient='X=Y=T',constant_reflection=True,macro_pair='M=x-y,f=x^3',double_inverse='ninthroot(x)',original_exp_log_refuted=False),
 dict(ideal_all_positive_rational_shapes=True,finite_component_range=['1/32',1],max_original_shape=16,max_components=64,bits=[64,192],physical_randomness=False),
 dict(original_Psi=True,positive_q='989/200',negative_q='124/25',unresolved_q=['99/20','991/200'],finite_descent_certified=True,global_optimum=False),
 dict(deck_actions=81,N_divisible_by3=True,heat_displacement='sqrt(6Ct)+2pi sqrt(C)Bt',limiting_Clifford_obstruction_factor_at_least=3,all_finite_returns_excluded=False),
 dict(CIR_parameters='0<A<1,b>0,lambda>=0,kappa>0',duration_clock_independent=True,domain='epsilon<x<R',whole_endpoint_clock='infinite'),
 dict(contact_systole='min(sqrt(h),2/sqrt(h))',h_at_least=1,full_a0_a4_source='Theory375',new_coefficient_discovery=False,Robin_map=False),
 dict(original_alpha_range=[1,2],strict_range=True,Mellin_strip='-alpha<Re(z)<1/2',specified_Beta_prime_candidate_rejected=True,all_FoxH_excluded=False),
 dict(local_rules=2,requested_tail='2^-m',feature_budget_partial=True,finite_identification=False,global_native_rules_added=0),
 dict(actual_initialized_law=True,independent_CIR_added=True,literal_event='6/25',primary_changed_eta='2/7',same_event_requires_equality=True,deterministic_intertwining=False),
 dict(original_clock='Psi(L)',bounded_remainder_norm='<=2(1+2/e)',actual_relative_fixed_algebra='C[C3^4]',full_weakstar_sector=True,numeric_Doeblin_pair_supplied=True,general_Hinfinity_calculus=False),
 dict(unbounded_density='1-log(2dist(theta1,Z))',all_finite_Lp=True,L1_time_log_production_UI=True,arbitrary_finite_entropy=False,normalized_trace_density_scale=9),
 dict(positive_dyadic_Thorin_refinement=True,uniform_compact_Laplace_error=True,damped_first_moment=True,declared_Hessian_positive=True,source_MSDE_Fisher_identified=False),
 dict(original_pinching_ranks=[27,54],separate_depolarizer_ranks=[9,72],coupled_Fourier_edges=[[0,4],[4,8]],same_reference=True,original_GKLS_inclusion=True,complete_optimum=False),
 dict(normalizer_revision=2,all_nodes_outward_grid_rounded=True,final_reciprocal_counted=True,exact_local_bindings_completed=8,operation_counts=[3119,6191],budgets=[10000,20000],native_lowering=False),
 dict(group='G_Q3',finite_Witt_layers=True,both_cosets=True,source_ideal_unit='q_xi^r',divided_target_unit='phi(q_xi)^r',Tate_image_tau_square='-Id',Galois_tau_order2=False),
 dict(ring='W_n(O_C3^flat)',finite_n=True,residue_H0='W_n(k)^2',residue_H1='B_n',successive_Q_top_layers='n',specialized_finite_stage_limit=0,analytic_Ainf_bridge=False),
 dict(F3_divisor_recipes=5,NS_F3_rank=5,geometric_NS_rank=25,new_F3_directions=4,maximal_order_at3=True,real_polynomial='t^5-15t^3+45t+24',remaining_geometric_directions=16),
 dict(curve_degrees=[5,9],Bezout='5a+9b=1',integral_Tate_H2_retraction=True,transport='1+P-Q',inverse='1-P+Q',retained_lattice_invariant_degrees='5Z',augmentation_H1='Z/5',F3_Chow_descent=False,H1_map=False)
]
assert len(values)==len(rs)
freeze(O+'coordinate-specs-v1.json',dict(root_adjudicated=True,automatic_promotions=0,coordinates=[[r['id'][5:],r['id'],v]for r,v in zip(rs,values)]))
groups=[(42013,'CM11 integral blocks and addressed signed cubical composition',[0,1,16]),(42014,'Geometric compiler parity, graph and controlled-object frontier',[2,3,4,8,9]),(42015,'Categorical response, proper characters and finite-field geometry',[5,6,7,10,11,12,13,29]),(42016,'Work2 chambers, integral Moore image and higher relations',[14,15,17,18,19]),(42017,'Initialized physical routes, ruled jets and retained expression compilation',[20,21,24,28,30]),(42018,'Actual building modules and group correspondences preserving history',[22,23,25,26,27]),(42019,'Gamma normalization, Thorin laws and typed Stein constructions',[31,36,37,38,41,43]),(42020,'Original RDIC analytic clock, metric response and entropy',[32,33,34,35,39,40,42]),(42021,'Finite solid Witt comparison and integral retained cycle choices',[44,45,46,47])]
assert sorted(i for _,_,ids in groups for i in ids)==list(range(48))
families={r['id']:r['id'][5:]for r in rs}
for indices in [[1,15,16],[0,46,47],[8,9],[20,21,24,38],[25,26],[31,43],[36,37,41],[32,39,40,42],[44,45],[13,29]]:
 for i in indices[1:]:families[rs[i]['id']]=families[rs[indices[0]]['id']]
phasepaths=['geometry/before-search-v1.json','geometry/search-feedback-v1.json','geometry/source-read-receipts-v1.json','integral-history/before-construction-question-freeze-v1.json','integral-history/question-proposal-probe-feedback-v1.json','analytic/questions-frozen-v1.json','analytic/question-proposal-probe-feedback-v1.json','analytic/source-exposure-v1.json','root/prismatic/prospective-questions-v1.json','root/prismatic/search-feedback-v1.json','review-prismatic/surprise-question-v1.json','review-prismatic/surprise-feedback-v1.json']
freeze(O+'record-assembly-input-v1.json',dict(root_adjudicated=True,automatic_promotions=0,work_groups=[dict(number=n,title=t,record_ids=[rs[i]['id']for i in ids])for n,t,ids in groups],families=families,source_context=dict(phase_evidence=[pin(D+p)for p in phasepaths],source_before_constructor_qualification='Fresh blind packet precedes conditioned sources; prospective questions and exact source probes retain actual chronology. The later C5 surprise emerged during independent reconstruction and has separately recorded adaptive/historical search. No first-origin literature discovery is claimed.',after_feedback_retained=True,literal_source_actions=46,paper_execution_effort_receipt=O+'paper-execution-effort-reconciliation-v1.json',separately_scoped_source_adjuncts=pin(O+'separately-scoped-source-adjuncts-v1.json'),source_residual_precision=pin(O+'source-residual-precision-v1.json'),coverage_field_precedence=pin(O+'coverage-field-precedence-v1.json')),halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,original_ASTs_unchanged=True,conditioned=[pin(D+p)for p in ['geometry/trajectory-and-halo-v1.json','analytic/conditioned-halo-v1.json','review-geometry/review-v1.json','review-integral/review-v1.json','review-analytic/review-v1.json','review-prismatic/review-v1.json']],root_conclusions=['Hodge: the CM11 third integral block, actual special divisor recipes and signed TateH2 retractions are available. The retained C5 curve lattice has invariant degree ideal5Z. CM15 historical even reference vanishes; odd replacement still needs nonvanishing/common-cover H1 maps. CM19 ample covers retain zero odd periods. K3 abstract graph index and one algebraic component do not supply the full controlled object.','Categorical Kahler: actual brane homology injection fails; separating theta stability and flat proper base-blowup geometry are constructed. Cusp BettiH1=0 and coherenth1=1 differ. Proper character projectors and local ruled jets retain all response/metric/Floer adapters as missing.','Discrete Lie: actual signed closed-star coinvariants and a history-coupled Heisenberg bundle strengthen the group receivers. Local building scope, rational arithmetic restriction, orientation-cohomology existence and original group/heat obstructions remain explicit.','Condensed perfectoid: finite solid Witt layers and full Galois comparison retain the actual valuation/period inputs. The specialized source has nonzero defect while finite-stage limit vanishes; the analytic completed tensor and original filtered receiver remain open.'],blind_native_no_path_bound='Fresh four-client blind packet, native427/439, all15 original gates unchanged; bounded by frozen data/grammar/slice/policy/budget, with missing-producer reopening conditions.')))
services=read('atlas-deltas/theory386/checked-source-services-v1.json');assert services['inherited_services']==88
freeze(O+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,record_count=48,coordinate_count=48,work_count=9,first_work_number=42013,new_checked_services=21,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=8,current_historical_pending_records=245,current_locally_completed_historical_questions=1,coverage_field_precedence=pin(O+'coverage-field-precedence-v1.json')))
freeze(O+'continuity-change-reason-v1.txt','Theory386 advances all50 planned tests with48 qualified main clauses, five separately scoped source adjuncts and21 finite services. All2298 bindings and46 actions received passes; eight exact finite Gamma-DAG tests now become completed inputs. The complete unopened387 handoff keeps63 broad parents,556 operative facets,2290 operative bindings,94 completed inputs,46 source actions and5307 original contexts. Broader questions remain pending; no automatic promotion.\n')
print(json.dumps(dict(status='ASSEMBLY-INPUTS-FROZEN',records=48,works=9,conservative_reference_families=len(set(families.values())))))
