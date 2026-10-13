"""Root-authored mathematical grouping and publication decisions for Theory395."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory395/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
sel=read(H+'selected-records-input-v1.json');rows=sel['records'];by={r['ordinal']:r for r in rows};assert sorted(by)==list(range(1,75))
groups=[
('Work2 next primary law, exact all-sector continuation and independent phase walls',[1,54,55]),
('Actual primitive attachments, incoming integral differentials and signed syzygies',[2,3,4,5,16,46]),
('Nonabelian lattice carriers, secondary periods and complete seam prisms',[25,28,37,38,39,58]),
('Original event encoding, retained residuals and all finite recorder coherences',[6,40,44,53,63,73]),
('Marked binary metrics, constrained Schur boundary and retained projections',[7,36,52,56,60,61,72]),
('Joint stopped laws, three-residue mixtures and compactified objective minimum',[8,13,14,30,41,49,65]),
('Angular local minimum, geometric-core obstructions and quantum production',[9,10,11,12,34,35,45,59,62]),
('Actual AF scale and modular generators, source interleaving and survival domains',[64,67,70,71,74]),
('Original coefficient Roos maps and Witt differential relations',[26,27,48]),
('Integral product cycles, new prime torsion and coefficient-sensitive projectors',[15,31,42,43,50,51,57,66,68,69]),
('Compiler depth characters, isolated CM donors and producer-class exclusions',[17,18,19,29]),
('Primitive K3 marking, non-graph kernel frontier and mixed deformation debt',[23,24,32,33]),
('Categorical frame ambiguity, conductor torsion and integral Rees descent',[20,21,22,47])]
assert sorted(n for _,ns in groups for n in ns)==list(range(1,75))
families={r['id']:r['id']for r in rows}
for ns in [[1,55],[2,3],[6,8,40,49,65],[7,52],[10,34],[12,59,62],[16,46],[23,29],[24,32],[26,27],[28,58],[43,51],[50,57],[60,61],[67,74]]:
 for n in ns:families[by[n]['id']]=by[ns[0]]['id']
# Numerical coordinates are only the current explicitly proved quantities.
# Every record also has its full guarded written statement and residual.
numeric={
1:dict(sectors=243,secondary_at1170=81,unique_winner=40,primary_wall='209200/179',new_radius='3t/8023750+8712/160475',winner_interval=['209200/179','1171']),
2:dict(target='minimal CW (T3 times S3)^(3)=T3 wedge S3',H3_rank=2,factorization_unique=False),
4:dict(B_H2='Z/2',SL2Z_H2=0,E2_H1_both='Z/10',incoming_B_image='2Z/10',incoming_G_image='Z/10',after_d2='Z/2 to0',explicit_bar3_pending=True),
5:dict(handedness='left',degree=6,kernel_rank=47,image_rank=47,smith_all_units=True,next_relation_rank=40),
6:dict(native_initial_pairs=36,conditional_bin_mass='1/36',timed_observer=False),
7:dict(inverse_CDF_boundary_exponents=['-2/3','-1/2'],closed_box_C1=False,original_graded_homology=[1,4,6,84]),
9:dict(local_stationary_center=['.020902414208','.024376220122','.030470343620'],cube_radius='1e-7',ratio_approx='1.962974706453',global_optimum=False),
10:dict(L2_Riesz_norm=1,form_domain='U^-1 H1',operator_domain='U^-1 Dom Delta',Fisher_potential='sum |dp_i|²/(4p_i)',source_Lp_adapter=False),
11:dict(anchored_log_drift=1,remaining_clock_Laplace='(a/3)^((-1+sqrt(1+4q))/2)',two_sided_independent_Brownian=False),
12:dict(Heisenberg_counting_exponent='3/2',quarter_Cantor_heat_exponent='1/4',scalar_connected_H1_projection_embedding=False),
13:dict(BetaPrime_shapes=['5/2','1/2'],positive_scales=2,matched_residues=3,physical_strip_matched=True,p1_approx='.118068258682',fourth_residue_matches=False),
14:dict(damping_lower_bound='1/2',infinite_kernel_rank=True,trace_class_Gram=True,new_checker='t395-beta-ratio-exact-checker',common_Gamma_rate_required=True),
15:dict(cube_Picard_terms=8,receiver='J11^3 overF243',division_required=False),
17:dict(character_depth=2,trivial_depth=3,K0_conjugations=34,original_splitting_ratio_identified=False),
18:dict(harmonic_isolated_fibres=306,quotient_dimension=9,Prym_dimension=9,Galois_relabelings=18,required_type_matches=0,all_isolated_fibres_excluded=False),
21:dict(fixed_conductor_push_kills_order2=True,universal_stack_survival=False),
22:dict(actual_Rees_H1='Z[C2]^2',eigenlattice_index=4,positive_group_cohomology=0,split_replacement_false_torsion=True),
23:dict(primitive_geometric_invariant_rank=6,determinant=-81,smith=[1,1,3,3,3,3],rank16_complement_marked=False),
24:dict(graph_directsum_Ext_lower=2354688,allowed_Ext_cap=523779,transcendental_graph_coefficient=0,general_perfect_kernel_excluded=False),
25:dict(vertices=57,edges=159,chambers=103,H0='Z^3',H1=0,H2=0,underlying_components=1),
26:dict(nonidentity_original_integral_chain_map=True,target='uniform c0',target_contractible=True,equivalence_claimed=False),
27:dict(weight='3^(h+j²)',j_shift_defect='3^(2j+1)',scalar_twist_preserves_integral_source=False),
28:dict(attached_seams=3042,endpoint_Stokes_checks=11632,denominator_bound=2,global_deck_coherence=False),
31:dict(Cartier_ranks=[3,2,1,0],p_rank=0,a_number=2,full_crystalline_marking=False),
33:dict(extension_parameters=20,ordered_zero_products=400,missing_normal_lifts=3,full_mixed_Atiyah_matrix=False),
36:dict(exit_traction='-L(2a+L)/2',entrance_traction=0,pressure_xy_periodic=False),
37:dict(original_pi1_abelian=True,Heisenberg_abelian_image_rank_at_most=2,all_original_H3_maps_zero=True),
39:dict(Heisenberg_H1_rank=2,ordinary_triple_cups=0,Massey_xxy='[xz]',indeterminacy=0,secondary_volume='-[xyz]'),
41:dict(compactified_minimizer_unique=True,u_approx='.790000684358',weight_approx='.776569529577',objective_approx='9.831507734666e-7',finite_support_attainment=False,infinite_atom_is_finite_valued_probability=False),
42:dict(torsion_order=64,field='F_(3^96)',points_per_quotient=4096,norm_normalization=43,reduction_mod32=11),
43:dict(coefficient_prime=5,H1_half_swap_integral=True,retained_NS14_integral=False,necessary_NS_denominator=10),
44:dict(changed_language_reciprocal_cases=36,exp_Log_cases=8,original_primitive_compilation=False),
45:dict(fixed_expectation_dimension=243,stationary_population_ratio_lower='3.4',improved_witness=False),
47:dict(F2_norm_image_index=2,optimal_in_norm_class=True,outside_norm_class_excluded=False),
48:dict(Witt_length=3,coefficient_monomials=20,exact_product_checks=400,extra_Witt_relations=['v dv=2dt','v dt=2t dv'],full_Witt_initiality=False),
50:dict(new_integral_CH1_order=11,unchanged_functionals=25,field='F9',F9_F3_trace=0,universal_kernel=False),
51:dict(retained_connecting_class='Z/5',H1_half_swap_integral_at5=True,NS14_action_integral_at5=False),
52:dict(original_graded_ranks=[1,4,6,84],completed_top_projection_rank=4,kernel=80,arbitrary_extending_adapter_rank_bound=4,old95oneform_model_cohomology_rank=0),
53:dict(attachment_map='f1=1,f2=m',m2_loop_killed='Z/2',full_state_implies_higher_cell_fidelity=False),
54:dict(independent_walls=3,strata=27,coordinates=486,equations=324,central_Boolean_variables=61,full_central_enumeration=False),
55:dict(winner_coordinates=324,original_periods=85,global_secondary_interval=['209200/179','1171'],graded95_geometric_adapter=False),
56:dict(transition_p_b_i_a='I',chain_map_condition='alpha_a*beta_a=alpha_b*beta_b',distinct_retracts_common_positive_orthogonalizing_metric=False),
60:dict(binary_ratio=2,all_marked_chains=85,positive_all_prism_isometry=False,semidefinite_fourfold_origin_rank=256,full_fine_origin_dimension=1296),
61:dict(minimum_squared_Frobenius_distance='12/5',spectrum=['0','0','2/5','1','1','6/5'],half_objective_multipliers=['12/5','18/5'],positive_definite=False,nonnegative_unital_Markov=False),
63:dict(all_finite_bar_arities=True,actual_path_edges=[788,500],fourth_arity_checks_per_path=96,nonzero_F4_per_path=16,analytic_completed_bar_claim=False),
64:dict(new_near_pole_calls=4,new_service_budget_extension=False,leading_residue='(d/b)exp(-c0 t0)/log4'),
65:dict(stopping_depth=48,mean_enclosure=['1.9921452322669175','1.9921452322669364'],whole_poststop_iid_independent=True,original_timed_native_residual=False),
66:dict(actual_rational_Chow_extension=True,retained_NS_rank=14,H1_rank=20,all_H1_cup_compatible=False,nonzero_cup_compatible_H1_NS_rank_lower=25,Lean_scope='generic ring idempotent only'),
67:dict(finite_tail='M6',binary_intermediate='M2 tensor I3',eigenvalues=[0,4,8],matrix_multiplicities=[1,3,32],global_A3_tensor_identification=False,actual_global_adapter_record=74),
68:dict(new_integral_CH1_order=13,unchanged_functionals=43,field='F9',original_CM15_H1=False),
69:dict(F2_commutant_idempotent_ranks=[0,2,4,6],rank2_kills_delta7=False,odd_degree_F3_elliptic_retract_killing_delta=False),
70:dict(burn_and_terminal_buffers='n²',infinite_continuation='exact P tail',natural_mass_metric_norm_resolvent=True,canonical_zeta_measure=False),
71:dict(base_stage=3,base_kernel_dimension=104436,detail_multiplicity='3655260*36^(n-1)',spectral_scale=16,modular_frequency_count=19,base_modular_zero_dimension=20844,base_gauge_fixed_dimension=24732,scalar_centralizer=False),
72:dict(marked_columns=85,marked_rank=84,Fourier_characters_met=81,all_prism_mark_preserving_projection='identity',nontrivial_removal=False),
73:dict(actual_original_winding=1,changed_winding_budget=[-64,64],effective_differential='m',second_order_transfer=0,even_mod2_cup='m/2 mod2',native_constructor=False),
74:dict(actual_interleaved_blocks=9,B0_dimension=419004,A3_dimension=104436,base_correction_rank=314568,base_correction_eigenvalue=4,heat_abscissa=2,fractional_exponent='log6/log16',comparison_constants=['1/9','23/15'],constants_sharp_for_retained_order=True,retained_order_strong_commutation=True,all_changed_orders_commute=False,global_tensor_A3=False)
}
coords=[['test'+str(n)+'-'+by[n]['id'],by[n]['id'],dict(current_scoped_statement=by[n]['statement'],remaining_operand=by[n]['remaining_operand'],**numeric.get(n,{}))]for n in range(1,75)]
reviews=[pin(D+p)for p in ['review-analytic/advisory-review-v1.json','review-geometry-root/advisory-packet-v1.json','review-integral/advisory-packet-v1.json','review-interleaving/advisory-packet-v1.json']]
advisories=[pin(D+p)for p in ['analytic/advisory-packet-v1.json','geometry/advisory-packet-v1.json','integral-history/advisory-packet-v1.json','root/advisory-packet-v1.json','continuity-review/new-scoped-record-proposal-v1.json']]
eff=[('Root changed actual chain, metric, Chow and AF constructions',54,26,'root/effort-accounting-v1.json'),('Analytic changed source implementations',61,43,'analytic/effort-v1.json'),('Geometry actual cycles and source receivers',72,44,'geometry/effort-accounting-v1.json'),('Integral/history source and original constructions',37,18,'integral-history/effort-accounting-v1.json'),('Fresh geometry/root independent review',24,0,'review-geometry-root/effort-v1.json'),('Fresh analytic independent review',15,0,'review-analytic/effort-v1.json'),('Fresh integral independent review',9,0,'review-integral/effort-v1.json'),('Continuity receiver investigations and actual AF repair',32,11,'continuity-review/effort-accounting-v1.json'),('Fresh runtime, trajectory and source guards',20,0,'review-runtime/effort-accounting-v1.json'),('Fresh interleaving and Schur review',12,0,'review-interleaving/effort-receipt-v1.json'),('Root mathematical integration, current guards and admission',12,0,None)]
source=dict(literal_source_actions=46,additional_source_followups=20,inherited_supplemental_prefix=18,new_supplemental_sources=['oai290-modular-spectral-localization','artebani-sarti-2008-order3-fixed-lattice'],paper_execution_effort_receipt=H+'paper-execution-effort-v1.json',phase_evidence=[pin(H+'blind-adjudication-v1.json')],source_packets=[pin(D+p)for p in ['integral-history/literal-source-coverage-v1.json','analytic/source-action-results-v1.json','geometry/source-actions-v1.json','root/source-actions-v1.json','root/discovery-addendum-v1.json','review-runtime/question-proposal-probe-feedback-v1.json']],source_association_not_execution=True,protected_source_effort='Changed implementations count once by mathematical family; source13/23 primary ownership retained. Reading, administration and reviewer duplicate primary reconstruction receive no protected credit.',orthogonal_surprise='Actual mixed-center path factorization repairs the ordered AF generator, preserving nontracial state and yielding a fractional-domain comparison. An H1-positive Chow extension keeps NS14, but every nonzero cup-compatible H1 action on the same simple receiver forces NS rank25. Original95 is graded; completed-torus geometry loses80 top classes. Integral Rees Haar gluing cancels false split-lattice torsion.',search_diagnostic=pin(D+'review-runtime/question-proposal-probe-feedback-v1.json'))
halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,conditioned=[pin(H+'mathematical-adjudication-v1.md'),pin(D+'review-runtime/conditioned-halo-advisory-v1.json'),*reviews],client_receipts={'classical-hodge':'Actual H1-positive rational Chow extension and stronger NS25 cup obstruction, integral11/13-torsion targets, primitive rank6 K3 invariant marking,306 harmonic CM19 donors and F3 elliptic-retract exclusion. OriginalCM15 surface maps, full KS complement and characteristic-zero transport remain pending.','categorical-kahler':'Actual fixed-conductor torsion dies after gluing; integral Rees module retains its Haar extension and avoids spurious split torsion. Weighted collision and graph/perfect-kernel boundaries advance; original frame, full mixed normals, all terms and same-open maps remain pending.','discrete-lie':'Actual lattice enlargement, all seam triangles/corner prisms,64-torsion deck maps, nonabelian secondary detector, exact incoming group differentials and actual AF interleaving. Full original group/building/geometric/timed maps remain pending.','condensed-perfectoid':'Nonidentity original integral Roos maps to c0 and rapid domains, completeW3 coefficients and necessary Witt differential relations, actual incoming integral differential images. Full solid tensor/limit interfaces, localized vertical source domain, Witt initiality and explicit bar transgressions remain pending.'},blind_before_literature=True,deep_attacks_triggered_by_typed_inputs=True,unaffected_clients=[],authority='All four clients received fresh blind and conditioned passes. Scoped advances close no standing hard gate.')
out=dict(schema='Theory395RootPublicationDecisions-v1',root_adjudicated=True,automatic_promotions=0,work_groups=[dict(number=42122+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],families=families,coordinates=coords,source_context=source,halo=halo,effort_rows=[dict(work=n,total=a,protected=b,evidence=pin(D+e)if e else None)for n,a,b,e in eff],reviews=reviews,lane_advisories=advisories,source_growth_records={'oai290-modular-spectral-localization':71,'artebani-sarti-2008-order3-fixed-lattice':23},source_growth_reason='Actual19-band modular localization and its failed scalar-centralizer guard, plus geometric primitive order3 K3 fixed-lattice execution, add two precise persistent source obligations. The46 literal actions and exact18 supplement prefix remain.',current_historical_pending_records=245,first_work_number=42122,new_checked_services=2,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0)
p=R/H/'publication-decisions-v1.json';b=(json.dumps(out,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print('Root publication decisions:74 records/coordinates,13 works,2 services,20 supplements,142/348 protected effort units.')
