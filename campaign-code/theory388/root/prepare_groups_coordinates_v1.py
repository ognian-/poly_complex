"""Root-authored mathematical grouping and exact invariant coordinates."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory388/root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 b=json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n';f=R/p
 if f.exists():assert f.read_text()==b,p
 else:f.write_text(b)
rows=read(D+'selected-records-input-v1.json')['records'];byid={r['id']:r for r in rows};bytest={r['test_ordinal']:r['id'] for r in rows if 'test_ordinal'in r}
def rid(x):return bytest[x] if type(x)is int else 't388-'+x
chain='optimal-graded-chain-section';cube='cube-optimal-composition-obstruction';adapted='integral-adapted-metric-choice';cocycle='cm11-choice-cocycle-order-five';equiv='cm11-equivariant-chain-denominator';signed='actual-signed-cm11-metric-projectors';lean='orthogonal-remainder-formal-kernel';nil='heisenberg-varying-metric-ricci-flow'
groups=[
 ('Work2 wall neighbourhoods and marked Cayley–Menger profiles',[1,55]),
 ('Integral higher relations, field syzygies and native ghost maps',[2,3,4,5,16,46]),
 ('Group cycles, finite covers and evolving Heisenberg geometry',[25,28,37,38,39,42,nil]),
 ('Initialized history, full jets, recorder inverses and physical force guards',[6,7,30,36,40,44]),
 ('Optimal chain sections, fold transport and correlated object metrics',[53,52,chain,cube,adapted,lean]),
 ('Gamma arithmetic, moving Thorin laws and Stein composition',[8,13,14,41,49]),
 ('Original spectral, contact, pinching and entropy receivers',[9,10,11,12,34,35,45]),
 ('Perfect scalar exchange on the specified solid Witt pro-system',[26,27]),
 ('CM11 integral order lattices, cycle pairings and equivariance obstruction',[15,31,50,54,57,cocycle,equiv,signed]),
 ('Actual Hodge compiler operands and corrected K3 source premises',[17,18,19,23,24,29,32,33,47]),
 ('Resonant disks, theta stability walls and supported degenerations',[20,21,22,48])]
groups=[dict(number=42033+i,title=t,record_ids=[rid(v) for v in ns]) for i,(t,ns) in enumerate(groups)]
assert sorted(v for g in groups for v in g['record_ids'])==sorted(byid)
fs=[('Work2-two-parameter-marked-wall',[1,55]),('signed-higher-cells',[2,3,16,46]),('integral-Moore-and-Schreyer',[4,5]),('valued-building-frames',[25]),('Heisenberg-cycle-metric-flow',[28,nil]),('actual-loop-nerve',[37,38]),('actual-affine-period',[39]),('Artin-Schreier-norm',[42]),('initialized-history-and-chart',[6,7,30]),('original-force',[36]),('tag-and-partial-exponential-domain',[40,44]),('optimal-chain-sections',[53,chain,cube,adapted,lean]),('correlated-object-metric',[52]),('Gamma-local-program',[8,49]),('finite-Thorin-Stein',[13,14,41]),('original-angular-pinching',[9,45]),('Clifford-coordinate-module',[10]),('stopped-CIR-kernel',[11]),('contact-window',[12]),('original-Psi-entropy',[34,35]),('solid-perfect-scalar-exchange',[26,27]),('CM11-integral-block',[15]),('CM11-order-lattice-choice',[31,50,54,57,cocycle,equiv,signed]),('CM15-finite-Weil',[17]),('CM19-nonample-curve',[18]),('actual-cubic',[19]),('K3-object-and-integral-marking',[23,24,32,33]),('proper-character-period',[29]),('Hermitian-Picard',[47]),('resonant-disk',[20]),('theta-wall',[21]),('proper-Rees',[22]),('nilpotent-Kummer',[48])]
families={rid(x):f for f,ns in fs for x in ns};assert set(families)==set(byid)
values={
 1:dict(wall='48a+131b=83',a_center='113/250',a_half_width='1/100000',transverse_half_width='1/10000',closed_triangles=8,sectors=[24,105,81],exclusive_wall_labels=0),
 2:dict(comparison_faces=7,total_two_generators=8,three_generators=1,atom_to_length2_lifts=0),
 3:dict(exponents=[[2,5],[3,5]],universal_faces=[90,135],universal_geometric_coefficient=1),
 4:dict(weight=12,bidegree=[9,3],degree2_basis=266,kernel_rank=38,nonzero_degree3_columns=56,Smith_units=38),
 5:dict(coefficient='Q for bounded Schreyer',degree=3,integral_degree2_Smith=[2,20],integral_degree3_Smith=[2]),
 6:dict(p='4/9',common_event='20/81',time=6,fine_cylinders=5,coarse_next_weights=['5/9','4/9'],representative_routes=10),
 7:dict(jet_order=3,metric_transport='inverse Jacobian covariance',determinant_ratio='q^4',full_global_marking=False),
 8:dict(written_shape_interval='0<a<=1/32',new_shapes=['2/257','1/1024'],callable_lower_shape='2^-128',external_product_bits=True),
 9:dict(certified_crossing=['2477/500','1239/250'],midpoint_unresolved='991/200',global_optimum=False),
 10:dict(coordinate_module_complete_bound=1,actual_generator_module_invariant=False),
 11:dict(A='1/2',b=0,exact_kernel_killing=0,shared_external_event='20/81'),
 12:dict(neighbouring_count_exponents=['1/3','2/3'],fixed_set_mass_zero='limit only',Robin_zero='one obstruction absent'),
 13:dict(alpha='5/2',candidate='BetaPrime(5/2,1/2)*Gamma(kstar)',both_endpoints_fit=True,interior_transform_separates=True,universal_FoxH_exclusion=False),
 14:dict(new_shape='1/2',local_typed_actions=2,effective_family=1,learned_gain=False),
 15:dict(multidegree=[3,2,1],ordinary_rows=54000,ordinary_columns=1300,rank=760,Smith_units=760),
 16:dict(power=5,ordinary_K3_terms=78,ordinary_H2_terms=27,signed_geometric_terms=2136,omitted_term_residual=-1),
 17:dict(prime=29,torus_order=30,Weil_dimension=29,powers_checked=[2,3,15,30],rational_H1_kernel=False),
 18:dict(genus='1+964246550400*d',d='chi(L_B)>0, not pinned to1',odd_mixed_cups=[0,0,0,0,0,0],proper_cycle_degree='CH_2'),
 19:dict(Veronese_ideal=1,proper_section_class='2h^2',incidence_class='2g',outside_V=0),
 20:dict(cover_degree=2,energy='8pi/3',branched=True,regular_disk_counts_supplied=False),
 21:dict(components=['E','P1'],nodes=2,arithmetic_genus=2,conductor_translation_order=2,theta='ls-mr',wall_character=[0,0]),
 22:dict(central_components=2,H2_specialization=[1,1],exceptional_kernel=[1,-1],H1_specialization='I2'),
 23:dict(actual_integral_graph_classes=16,pullback_multiplier=6,image_index='2^16*3^12',sigma_fixed_rank=0,primitive_marking=False),
 24:dict(ch=[2,'2H','-22pt'],Mukai=[2,'2H','-20pt'],mixed='2H tensor ell',prescribed_algebraic_Clifford_p=False),
 25:dict(frame_commutator='I+4E13',base_field='Q2',full_chamber_incidence_serialized=False),
 26:dict(perfect_scalar='Z/3',actual_Ainf_specialization=False),
 27:dict(perfect_two_term_scalar=True,exchange_cone='Cone(id)',exchange_cone_contractible=True,old_comparison_cone_nonzero=True,finite_changed_checks=9),
 28:dict(bar_cycle_terms=10,boundary=0,integral_pairing=1,Work2_commutator_map_extends=False),
 29:dict(proper_cover_degree=6,genus=7,symplectic_cycles=14,gauge_denominator=19,proper_correspondence='2N',rank=4,square='12*(2N)'),
 30:dict(shared_external_event='20/81',full_correlated_Ito_overlap=True,original_prescribed_force_supplied=False,local_density='symmetrizing'),
 31:dict(old_to_new_divisor_index=243,fixed_index=3,new_Gram_determinant='3^20*11^22',old_Theta_Dj_index_in_new_fixed=4,whole_NS_saturation=False),
 32:dict(actual_T_action=0,prescribed_algebraic_Clifford_p=False,rational_H1_factorization=False),
 33:dict(Ext_S=[1,90,1],HH2_trace=[-22,2,2],Todd_trace=[-20,2,2],kernel_rank=21,g=512,actual_Ext2=176897,source_bound=523779,numerical_comparison_threshold=61),
 34:dict(Harnack_time='1/2',q='9/4',clock=48,unresolved_literal_maps=97),
 35:dict(p_interval='2<p<=3',integrated_high_tail_bound='128*L^(2-p)/(p-2)',lower_production_constant='7/1152',full_UI=False,unresolved_transfers=68),
 36:dict(hostile_force=0,weighted_divergence_nonzero=True,original_force_supplied=False,all_pressure_choices_excluded=False),
 37:dict(corrected_edge='ba to ab',triangle_words=7,abelian_edge_periods_preserved=True,nonzero_filled_cycle_period_preserved=False),
 38:dict(tetrahedra=2,shared_face_dimension=2,augmentation_denominator=1,retained_fixed_vertex=True),
 39:dict(primitive_quarter_deck_column=[0,0,3,7],extension_Smith=[1,1,2],compact_rank=4,killed_star_directions=80),
 40:dict(new_productions=['101001','0111'],two_step_states=6,native_first_control_square=False),
 41:dict(distinct_supports=3,distinct_dampings=3,moving_feature_rank=3,adaptive_attempt_bound=512,unrestricted_law_identifiability=False),
 42:dict(geometric_cover_degree=9,target_H1=0,candidate_H1_rank=6,primitive_Tate_marking=False),
 44:dict(total_real_Log_closed_domain_containing1=False,partial_branch_witnesses_required=True),
 45:dict(target_fixed_algebra_dimension=27,source_dimension=81,source_primitive=False,KMS_fiber_intertwiner=True),
 46:dict(native_cells=1215,coefficient='Z/32',cohomology_identity=True,chain_homotopic=False),
 47:dict(q=2,actual_lines=27,Picard_rank=7,geometric_Picard_unimodular=True,fixed_rank=4,fixed_Gram_Smith=[1,2,2,2],orbit_index=1),
 48:dict(ring='F4[e]/e6',input_count=1024,image_count=28,fibers={'32':24,'64':4},native_tangent_one_exp=False),
 49:dict(local_interval_primitive=True,global_native_rules_added=0,search_checker_budget_separate=True),
 50:dict(order_rank=50,quadratic_generators=1275,curve_lattice_rank=25,fixed_theta_degree='5Z',complete_intersection_functional='1944C'),
 52:dict(symbol_dimension=3,drift_dimension=3,pulled_density='exp(-sumY)*mu(theta)/I',density_authority='local symmetrizing',stationary_stopped_probability=False),
 53:dict(native_history_transitions=5,source_chain_generators=11,target_cube_cells=27,chain_and_homotopy_identities=True,faithful_encoding=False),
 54:dict(tensor_dimension=225,averaging_denominator=45,fixed_coinvariant_Smith=[45]*5,original_Work2_dimension=486),
 55:dict(Cayley_Menger='-4*||h||^2*||v(t)||^2',marked_rows=85,compact_jump=0,distances_determine_orientation=False),
 57:dict(fixed_plus_augmentation_index=3125,Reynolds_denominator=5,both_producer_hashes_required=True),
 chain:dict(objective='Tr(Q^-1 T^t G T)',exact_unique_minimum=True,Loewner_minimum_claim=False),
 cube:dict(cell_counts=[27,25,23,21],stage2_repair_strictly_improved=True,stage3_composed_local_optima_strictly_improved=True),
 adapted:dict(adapted_metric='B^-t B^-1',positive_integral=True,original_physical_metric=False),
 cocycle:dict(connecting_class_order=5,coefficient_lattice_rank=25,actual_Chow_descent=False),
 equiv:dict(complex='L --F-I--> L',H0_rank=5,H1_rank=5,fixed_coinvariant_Smith=[5]*5,optimal_denominator=5,optimal_energy='1017120/11'),
 signed:dict(PQ='Q',QP='P',difference_square=0,averaged_denominator=5,signed_section_energy=5,separate_quotient_minima=['1/9','1/141']),
 lean:dict(formal_kernel=['orthogonal remainder','minimum','uniqueness'],concrete_geometry_formalized=False),
 nil:dict(metric='dt^2+r^2(du-t dv)^2+dv^2',Ricci_operator=['-r^2/2','r^2/2','-r^2/2'],flow_q_cubed='1+3r^2s',cover_index='n^4',cover_metric_identity='delta_n* g_r(s)=n^2 g_(nr)(s/n^2)')}
coords=[[rid(k).removeprefix('t388-'),rid(k),v] for k,v in values.items()]
assert len(coords)==62 and {v[1] for v in coords}==set(byid)
put(D+'coordinate-specs-v1.json',dict(coordinates=coords,root_adjudicated=True,automatic_promotions=0))
put(D+'work-groups-families-v1.json',dict(work_groups=groups,families=families,root_adjudicated=True,automatic_promotions=0))
f=read(D+'reviewed-mathematics-freeze-v1.json')
f.update(previous=pin(D+'reviewed-mathematics-freeze-v1.json'),lane_advisories=[pin('campaign-code/theory388/integral-history/advisory-packet-v2.json'),pin('campaign-code/theory388/analytic/seal-v3.json'),pin('campaign-code/theory388/geometry/advisory-packet-v1.json')])
put(D+'reviewed-mathematics-freeze-v2.json',f)
print(json.dumps(dict(records=len(rows),works=len(groups),coordinates=len(coords),families=len(set(families.values())))))
