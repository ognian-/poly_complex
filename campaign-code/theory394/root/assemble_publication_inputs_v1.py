"""Serialize root decisions only after current selection and fresh reviews exist."""
from pathlib import Path
from fractions import Fraction
import json,hashlib
R=Path(__file__).resolve().parents[3];D='campaign-code/theory394/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,v):
 b=(json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();p=R/p;p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():assert p.read_bytes()==b,p
 else:p.write_bytes(b)
sel=read(H+'selected-records-input-v1.json');rows=sel['records'];by={r['ordinal']:r for r in rows};assert sorted(by)==list(range(1,74))
reviews=[pin(D+p)for p in ['review-analytic-integral/advisory-review-v1.json','review-analytic-integral/seal-v1.json','review-geometry-root/per-test-reviews-v1.json','review-geometry-root/seal-v1.json']]
runtime=read(D+'review-runtime/review-v1.json');assert runtime['status']=='PASS' and runtime['new_services']==2
write(H+'reviewed-mathematics-freeze-v1.json',dict(schema='Theory394ReviewedMathematicsFreeze-v1',root_adjudicated=True,automatic_promotions=0,selected=pin(H+'selected-records-input-v1.json'),reviews=reviews,lane_advisories=[pin(D+p)for p in ['analytic/seal-v2.json','geometry/seal-v1.json','integral-history/seal-v1.json','root/advisory-packet-v1.json']],root_derivations=pin(H+'mathematical-adjudication-v1.md'),new_discovery=pin(H+'discovery-addendum-v1.json'),state_correction=pin(H+'gns-state-correction-v1.json'),crossline_metric=pin(D+'continuity-review/crossline-metric-advisory-v1.json')))
write(H+'scoped-math-admission-v1.json',dict(schema='RootScopedMathematicsAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',record_count=73,new_checked_services=2,new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=0,selected=pin(H+'selected-records-input-v1.json'),root_mathematics=pin(H+'mathematical-adjudication-v1.md')))
oldpath=read('campaign-code/theory393/root/publication-contract-v1.json')['reviewed_record_qualifications']['path'];old=read(oldpath)
q={k:v for k,v in old.items()if k not in ['previous_revision','previous_qualifications','current_qualification_admission','current_selection']}
q.update(campaign='Theory394',previous_qualifications=pin(oldpath),current_qualification_admission=pin(H+'mathematical-adjudication-v1.md'),current_selection=pin(H+'selected-records-input-v1.json'))
write(H+'reviewed-record-receiver-qualifications-v1.json',q)
# Conservative retrospective estimates, not elapsed measurements or independent samples.
eff=[('root changed chain, metric, Chow and AF receivers',49,22,'root/effort-accounting-v1.json'),('analytic changed source implementations',58,46,'analytic/effort-v1.json'),('geometry actual cycles, families and integral receivers',84,51,'geometry/effort-accounting-v1.json'),('integral/history changed source constructions',100,54,'integral-history/effort-accounting-v1.json'),('fresh mathematical review and reconstruction',64,0,'review-analytic-integral/advisory-review-v1.json'),('root integration and current receiver qualification',10,0,None),('complete prospective receiver investigation and new metric theorem',12.5,3.5,'continuity-review/effort-accounting-phase1-v1.json'),('fresh runtime and trajectory construction',25,0,'review-runtime/effort-accounting-v1.json'),('public adapters and hostile validations',8,0,None)]
t=sum(Fraction(str(x[1]))for x in eff);p=sum(Fraction(str(x[2]))for x in eff);assert p/t>=Fraction(1,4)
write(H+'paper-execution-effort-v1.json',dict(schema='Theory394PaperExecutionEffort-v1',status='PASS',automatic_promotions=0,total_substantive_units=str(t),protected_implementation_units=str(p),protected_fraction=str(p/t),minimum='1/4',unit='Retrospective normalized substantive research/implementation estimate; not measured elapsed time or independent sample count',rows=[dict(work=n,total=a,protected=b,evidence=pin(D+e)if e else None)for n,a,b,e in eff],exclusions=['Reading and pinning alone','Administrative serialization','Unchanged replay','Source13 and23 duplicate consumer credit','Primary result co-consumption counted twice','Companion receipts as independent families'],native_new_constructors=0,separately_callable_checkers=2,written_results_remain_separate=True))
groups=[('Strict Work2 sector chambers, independent phase walls and the next exact event',[1,54,55]),('Actual higher attachments, integral Fox homology and adjacent syzygies',[3,4,5,16]),('Nonabelian lattice generators, local seam prisms and conditional path spectra',[2,25,28,37,38,58,59,67]),('Positive-volume coding, complete histories and third cup coherence',[6,40,44,53,63]),('Joint metrics, marked subdivision and perturbed retained chains',[7,36,52,56,60,61,72,73]),('Literal laws, global two-atom boundary and dependency-sensitive source routes',[8,13,14,30,41,49]),('Survival form limits, quantum cusp production and certified hierarchy traces',[9,10,11,12,34,35,45,62,64,65,70]),('Uniform original coefficient actions, Witt critical classes and Chow realization',[26,27,48,66]),('Full special-fibre product divisors, new torsion cycles and F9 projectors',[15,31,43,50,51,57,68,69]),('Compiler splitting depths, full CM19 families and actual incidence surfaces',[17,18,19,29]),('K3 primitive lattice, nonexternal graph object and rational boundary lifts',[23,24,32,33]),('Categorical plumbing, wall torsion, Rees monodromy and arithmetic descent',[20,21,22,47]),('Signed powers, derived residue topology and nontracial AF conditioning',[39,42,46,71])]
assert sorted(i for _,ns in groups for i in ns)==list(range(1,74))
families={r['id']:r['id']for r in rows}
for ns in [[1,55],[2,3],[6,7,8,30,49,65],[12,59],[15,31],[16,46],[24,32],[26,27],[28,58],[43,51],[50,57],[53,63]]:
 for n in ns:families[by[n]['id']]=by[ns[0]]['id']
source=dict(literal_source_actions=46,additional_source_followups=18,inherited_supplemental_prefix=17,new_supplemental_sources=['finite-transfer-2609.27799'],paper_execution_effort_receipt=H+'paper-execution-effort-v1.json',phase_evidence=[pin(H+'blind-adjudication-v1.json')],source_packets=[pin(D+p)for p in ['integral-history/literal-source-coverage-v1.json','analytic/source-action-results-v1.json','geometry/source-actions-v1.json','root/source-actions-v1.json','root/discovery-addendum-v1.json','review-runtime/question-proposal-probe-feedback-v1.json']],source_association_not_execution=True,protected_source_effort='Source13 and23 producer credit only in integral; changed HPL metric obstruction counted separately from its primary transfer construction. Reading and duplicate consumption excluded.',orthogonal_surprise='Whole differential-pair DPP observations become chain-compatible, but finite HPL perturbation cannot retain the original boundary/flat-adjoint metric commutant except at zero. Actual full divisor data miss new2-torsion Chow classes beyond the old67 orbit. Positive-volume baker coding supplies a physical measure while the prescribed smooth-force partition has missing words.',search_diagnostic=pin(D+'review-runtime/question-proposal-probe-feedback-v1.json'))
halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,conditioned=[pin(H+'mathematical-adjudication-v1.md'),*reviews],client_receipts={'classical-hodge':'Actual F9 integral Chow idempotent improves F729; full NS100/225 products, new2-torsion cycles and rational rank14 Chow realization. Original CM15 H1, characteristic-zero transport and requested target membership remain pending.','categorical-kahler':'Rigidified conic Serre trace, actual wall2-torsion, K3 rational lifts, Rees parity and weighted log-CY target. Original Blaschke scalar, all same-energy terms, universal stabilization and same-open maps remain pending.','discrete-lie':'Actual elementary building generator, all-piece local Heisenberg prism, 32-torsion tower, nontracial AF GNS/modular density and conditional spectral intertwiners. Global seam cells, original group/building/physical maps and full AF generator domain remain pending.','condensed-perfectoid':'Uniform actual semilinear Galois action on original-coefficient c0 inverse, genuine integral Fox endpoint map and W3 coefficients/nonexact dlog. Full Roos-to-c0 map, incoming d2, W3 forms/Nygaard and solid tensor interfaces remain pending.'},blind_before_literature=True,deep_attacks_triggered_by_typed_inputs=True,unaffected_clients=[],authority='Receiver-local advances; no standing hard gate closed.')
write(H+'record-assembly-input-v1.json',dict(schema='Theory394RootRecordAssembly-v1',root_adjudicated=True,automatic_promotions=0,families=families,work_groups=[dict(number=42109+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],source_context=source,halo=halo))
coords={
1:dict(strict_sectors=[105,81],wall='3200/9',secondary_event='209200/179',event_coordinate=42,global_primary_at1170='6273/114625',global_secondary_at1170=False),
4:dict(coefficient_rank=11,B_H1='Z/10',G_H1='Z/10',generator_image=9,inclusion_cokernel=0,B_H0='Z+Z/2',G_H0='Z/12',QQ_kernel_claim_withdrawn=True,incoming_d2_pending=True),
5:dict(adjacent_degree=5,kernel_rank=29,image_rank=29,smith_units=29,quotient=0,degree4_nonnull_class_preserved=True),
6:dict(density='45(1-z^2)^2(1-u^2)/128',baker_probability='4/9',positive_cylinder_mass='24414062500000000/79766443076872509863361',actual_prescribed_force_map=False),
7:dict(coarse_cochain_coordinates=324,fine_cochain_coordinates=5184,marked_pairings=85,degree3_flat_cochain_norm_factor=2,chain_norm_factor=8,original_geometric95=False),
9:dict(radial_bracket=['3/200','1/50'],epsilon='10^-12',full_three_gradient_zero=False),
11:dict(excursion_hit_intensity='1/3',conditioned_mean_occupation='3/2',lower_unshifted_clock='infinite',renormalized_clock=False),
12:dict(cover_degree=81,horizontal_generator_factor=9,central_generator_factor=81,single_scalar_rescaling=False),
13:dict(alpha='5/2',matched_initial_residues=2,beta_approx='.071989',scale_approx='.964496',third_residue_and_strip_match=False),
14:dict(new_gamma_shapes=['2/7','5/11'],checked_moments=8,independent_construction_families=1,damped_Thorin_Gram_rank=3),
15:dict(geometric_NS_ranks=[25,100,225],End_rank=50,definition_field='F243',all_F3_invariant=False),
16:dict(powers=[2,3,6,9],character_variance='chi^m to chi',strict_ordered_cup=False,cohomological_naturality=True),
17:dict(actual_K0_matrices=34,Lie_rank=32,ratio_trivial_depth3=1,ratio_trivial_depth5=3,honest_original_K0_splitting=False),
18:dict(signature_tuples=1842,multisets=89,family_genus=18,Fermat_base_genus=153,Fermat_lambda_degree=361,connected_projective_monodromy='PGL2',family_equivariant_Prym_line=False,isolated_CM_fibres_excluded=False),
19:dict(full_cycle_class='36h^2',degree=108,new_complement_rank=0),
20:dict(rigidified_Serre_comparison='I2',original_Blaschke_frame_scalar=False),
21:dict(normalization_CH2_class='xi^2=l*xi',class_order=2,unmarked_bridge_stabilizer='Gm',universal_torsion_survival=False),
22:dict(minimal_good_Rees_ramification=2,supported_multiplicities=[2,1,1],weighted_boundary_class=[2,2,2],original_same_open_map=False),
23:dict(candidate_signature=[2,14],discriminant_order=81,complement='U(3)+A2(-1)^2',glue_index=81,geometric_marking=False),
24:dict(nonexternal_graph=True,Ext2_upper=132865,threshold=523779,K3_coefficient_rank=1,tau=0),
25:dict(building_vertices=41,edges=111,chambers=71,H0='Z^3',H1=0,actual_new_generator='I+E12'),
26:dict(actual_uniform_Galois_action=True,c0_inverse_equivariant=True,full_Roos_point_section_in_c0=False),
28:dict(pieces=10572,edges=73744,unattached_connector_jumps=3042,global_degree_changing_homotopy=False),
29:dict(entire_affine_induced_order3_Kummer_fixed_H2=10,target_fixed_H2=6,noninduced_automorphisms_excluded=False),
31:dict(actual_Tate_moduli=[64,128],full_End_Rosati_checks=True,original_Betti_or_crystalline3=False),
33:dict(serialized_rational_boundary_lifts=7,remaining_normal_lifts=3,full_mixed_obstruction_matrix=False),
34:dict(Gamma_comparator_TV_upper='.969',bounded_generator_defect_upper=2,complete_sector_bound='10^10',resolvent_bound='3*10^10'),
35:dict(faithful_NPT_pinching_production='log(10)/3',fixed_entangled_factor_integrated_cusp_identity=True,all_entangled_LlogL=False),
36:dict(entrance_traction=0,exit_traction='-L^2/2',same_shear_both_zero_for_positive_L=False),
37:dict(source='nonspherical nilmanifold',N_projection_degree=1,history_integer_states_attained=True,old_S3_obstruction_preserved=True),
38:dict(actual_relator_faces=27,sign_characters=16,missing_edge_commutator_killed=True,inverse_group_map=False),
39:dict(cone_degrees=[4,3,2,1,0],before_free=[0,3,6,3,0],after_free=[1,5,7,3,0],torsion=False,original_decomposable_triple_pullback=0),
40:dict(tail_variants=18,accepted=3,rejected=15,two_draw_graph_pairs=36,independent_ancilla=True),
41:dict(finite_positive_two_atom_minimum_attained=False,infimum_interval=['9.6727221260e-7','9.8315619191e-7'],all_compactified_minimizers_at_infinite_support=True,unique_boundary_optimizer=False),
42:dict(actual_field='F_(3^48)',torsion_order=32,pairing_order=32,points_per_quotient=1024,norm_inverse=11,full_infinite_Tate_module=False),
43:dict(integral_swap_commuting_H1_idempotents=['0','I'],rational_proper_H1_projector_rank=10,essential_denominator=2),
44:dict(canonical_reciprocal_preserves_length=True,positive_macro_length_increments=[2,4],positive_macro_realization=False,other_encodings_excluded=False),
45:dict(outward_NPT_boxes=16,population_triples=4,fixed_dimension=243,improves_previous_upper=False),
47:dict(F2_corestriction_rank=6,image_index=8,kernel='anti-invariant line',same_old_contracted_line_kernel=False),
48:dict(Witt_length=3,coefficient_checks=3600,critical_dlog_nonexact_all_lengths=True,full_W3_forms=False),
50:dict(expanded_translation_orbit=134,orbit_Chow_group='Z+Z/67+Z/2',all25_functionals_equal=True,universal_kernel=False),
52:dict(global_model_sections=95,global_L2_Gram_rank=95,pointwise_rank=1,actual_original95_marks=False),
53:dict(actual_two_tape_squares=394000,first_path_edges=788,second_path_edges=500,original_one_tape_state_injective_square=False),
54:dict(independent_walls=['pa=1/2','pb=1/2'],offwall_minimizers=4,singlewall_minimizers=2816,intersection_minimizers=71319424,intersection_full_fixed=256,exact_order3=[22272,22272,4944,4944],trivial_stabilizer=71264736),
55:dict(winner_coordinates=324,strict_secondary_competitors=80,retained_marks=85,event='209200/179',failed_add42_only_face_preserved=True),
56:dict(nested_retained_ranks=[1,2,4,6],retained_vertices=3,transport_holonomy='identity',finite_CM_dimensions=[1,2,3,4,5,6],original_metric_adjoints_repaired=False),
58:dict(local_connector='k+iY-jX-ij/2',global_side_cells_pending=3042),
60:dict(local_cell_totals=[216,648],local_homology=[1,3,3,1],triple_cup_orders=6,completed_refinement_cells=1296,all_marked_chains=85,primitive_mark_rank=84,collapse_strict_cup=True,retained3_skeleton_equivalence=False),
61:dict(translation_metric_dimension=41,retained_nearest_cost='910744604/4982259375',completed_nearest_cost='194292619/1062882000',per_axis_retained_top_chain_defect=80,completed_defect=0),
62:dict(tail_matrix='M81',new_expectation_fixed_dimension=2187,PF_preserving=True,grade_expectation_distinct=True,two_level_generator=[0,2,5,7],Psi_additive=False),
63:dict(third_coherence='delta F3=R3',exact_checks_per_axis=81,nonzero_values_per_axis=27,full_A_infinity=False),
64:dict(outward_certified_complex_quadrature=True,absolute_bits=[20,200],compact_time_budget=10,receivers=[[2,1],[4,3]],new_checked_service=True,original_state_map=False),
66:dict(actual_rational_Chow_idempotent=True,NS_rank=14,necessary_NS_denominator=10,displayed_cycle_denominator=330,cycle_denominator_minimal=False,H1_action=0),
67:dict(AF_stage_sizes=[307,1842,11052],coarse_prefixes_checked=2149,three_step_continuations=6,conditional_weights='1/6',offdiagonal_AF_generator=False),
68:dict(new_Chow_difference_order=2,old_Chow_difference_order=67,full_product_functionals=43,original_CM15_H1=False),
69:dict(field='F9',integral_Chow_degree=1,pairing='diag(d,20)',gcd_d_20=1,naive_F3_factor_resultant=108,F3_descent=False,explicit_isogeny_equations=False),
70:dict(exact_cylinder_error='(3^-(H-d+1)+3^-H)/(1-3^-H)',TV_bound='error/2',required_joint_limit='H-d to infinity',multiplicative_form_bound_guard='0<=epsilon<1',initial_bulk_endpoint_identical=False),
71:dict(GNS_hyperfinite_II1_summands=9,PF_state_tracial=False,bounded_density_values=6,modular_ratios=19,finite_Toeplitz_corners=[307,552,1044],compatible_graph_inclusion=False,amenable_F2_action_on_exact_AF=False),
72:dict(mode_observation_chain_compatible=True,literal_cell_conditioning=False,retained_contraction_denominators=[6,3],strict_cup=False,harmonic_removal_preserves_H1=False),
73:dict(second_order_retained_entry='-alpha*beta',oblique_chain_retract=True,Euclidean_projector_commutator_rank_nonzero_control=1,original_B_and_Bt_commuting_positive_metric_iff='alpha=beta=0',changed_split_metric=True)
}
write(H+'coordinate-specs-v1.json',dict(schema='Theory394CoordinateSpecifications-v1',root_adjudicated=True,automatic_promotions=0,coordinates=[['test'+str(n)+'-'+by[n]['id'],by[n]['id'],v]for n,v in coords.items()]))
write(H+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,record_count=73,coordinate_count=len(coords),work_count=13,first_work_number=42109,new_checked_services=2,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,current_historical_pending_records=245,scoped_math_admission=pin(H+'scoped-math-admission-v1.json'),reviewed_record_qualifications=pin(H+'reviewed-record-receiver-qualifications-v1.json'),mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),coordinate_specification=pin(H+'coordinate-specs-v1.json')))
(R/H/'continuity-change-reason-v1.txt').write_text('All72 inherited clauses receive changed work and new finite-perturbation clause73 is retained. Preserve63parents,556facets,2290bindings,5307contexts,46literal source actions,94completed whole inputs and17supplements; append1new source obligation. Current actual receiver, supplied Galois/cylinder inputs, PF-state correction and original-metric obstruction remain explicit. No broad or whole-binding closure.\n')
(R/H/'successor-primary-frontier-v1.txt').write_text('Consume all73 current findings and complete persistent commitments: Work2 event209200/179 and full1170 secondary chambers with actual anisotropic metrics; all85 refined cellular periods and actual95 geometric functions; original non-null attachments, incoming integral Fox d2 and signed cup homotopies; actual global seam connectors and group/building maps; two-tape F3 and next coherence with original smooth-force observation; whole-pair DPP and finite HPL on named original nonproduct boundaries under the now explicit metric obstruction; actual nine-factor nontracial AF density, Enew and offdiagonal generator/domain; survival PB bulk/domain convergence, quantum cusp and true angular stationary system; certified complex trace and new whole-law residue/strip tests; full product Chow targets, F3 descent/isogeny equations, nonzero original CM15 H1 and isolated CM19 donors; actual K3 marking/normal lifts, all categorical gluing terms and original same-open maps; full Roos-to-c0, incoming d2, W3 forms/Nygaard and solid interfaces. Preserve all source23 bounded-runtime/retrieval and dependency-sensitive holdout findings, all46literal source actions and18supplements.\n')
print('Prepared73records,13works,',len(coords),'coordinates, paper implementation',p,'/',t)
