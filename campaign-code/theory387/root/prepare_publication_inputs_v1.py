"""Root's explicit publication choices after the sealed mathematical reviews."""
import copy,json,sys
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
R=Path(__file__).resolve().parents[3];D='campaign-code/theory387/';B=D+'root/'
sys.path.insert(0,str(R/D/'publication-prep'))
from campaign_context_v1 import load_capture
capture=load_capture()
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x,raw=False):
 b=x.encode() if raw else (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();assert len(b)<100_000_000
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def compact(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
s=read(B+'selected-records-input-v2.json');rows=s['records'];byid={r['id']:r for r in rows};bytest={r['test_ordinal']:r['id'] for r in rows if 'test_ordinal'in r}
def rid(x):return bytest[x] if type(x)is int else x
profile='t387-work2-metric-profile';quotient='t387-work2-period-quotient';cell='t387-period-cell-tangent-metric';chain='t387-integral-chain-metric-cancellation';saddle='t387-work2-source-saddle-variance';cm='t387-cm11-rosati-metric-galois-adapter';lean='t387-metric-contraction-formal-kernel';curves='t387-review-cm11-full25-curve-functional-span';repair='t387-metric-chain-reducing-subspace-correction'
groupdata=[
('Work2 walls, marked period quotients and exact metric profiles',[1,54,profile,quotient]),
('Integral higher cells, weight12 relations and derived markings',[2,3,4,5,16,46]),
('Group correspondences, attaching obstructions and actual curve periods',[25,28,37,38,39,42]),
('Recorder laws, fold jets and original force comparisons',[6,7,36,40,44,30,49]),
('Actual cell metrics, Gamma transport and corrected chain sections',[51,53,52,cell,chain,saddle,lean,repair]),
('Gamma constructors, finite Thorin objectives and Stein composition',[8,13,14,41]),
('Original angular, Clifford, contact and entropy receivers',[9,10,11,12,34,35,45]),
('Witt transitions and a specified solid pro-completion',[26,27]),
('CM11 integral blocks, divisor metrics and full curve functionals',[15,31,43,50,cm,curves]),
('Actual CM15 and K3 compiler operands with retained Hodge targets',[17,18,19,23,24,29,32,33,47]),
('Brane resonance, theta conductor and nonreduced degenerations',[20,21,22,48])]
groups=[dict(number=42022+i,title=t,record_ids=[rid(x) for x in xs]) for i,(t,xs) in enumerate(groupdata)]
assert sorted(x for g in groups for x in g['record_ids'])==sorted(byid)
familysets=[('Work2-marked-metric-and-wall',[1,54,profile,quotient,saddle]),('signed-integral-cells',[2,3,16,46]),('integral-Moore-and-Tor',[4,5]),('building-correspondence',[25]),('Heisenberg-history',[28]),('graph-attachment-history',[37,38]),('actual-affine-curve',[39]),('Artin-Schreier-norm',[42]),('initialized-law-and-jets',[6,7,30]),('weighted-force',[36]),('recorder-tag-and-HSI',[40,44]),('metric-chain-section',[51,53,chain,lean,repair]),('actual-Gamma-cell-square',[52,cell]),('Gamma-source-normalization',[8,49]),('Thorin-Stein',[13,14,41]),('original-angular-pinching',[9,45]),('Clifford-Toeplitz',[10]),('CIR-stopped-clock',[11]),('contact-scaling',[12]),('original-Psi-entropy',[34,35]),('solid-Witt-pro',[26,27]),('CM11-integral-producer',[15,43]),('CM11-divisor-and-curve-metric',[31,50,cm,curves]),('CM15-odd-gradient',[17]),('CM19-nonample',[18]),('actual-cubic',[19]),('K3-object-and-marking',[23,24,32,33]),('proper-cover-character',[29]),('Hermitian-Frobenius',[47]),('brane-resonance',[20]),('theta-conductor',[21]),('Rees-central-fibre',[22]),('nonreduced-Milnor',[48])]
families={rid(x):f for f,xs in familysets for x in xs};assert set(families)==set(byid)
# Exact named coordinates; decimal witnesses remain in their interval evidence.
values={
1:dict(segment='a=113/250,b=7663/16375+t/10000,-1<=t<=1',cochain_ranks=[19,37,30],period_ranks=[4,5,4],sectors=[24,105,81]),
4:dict(weight=12,bidegree=[8,4],degree2_generators=957,kernel_rank=249,degree3_inputs=2596,nonzero_images=513,Smith_unit_factors=249),
5:dict(k=[3,2],mod2_Tor_map=[1,0],degree2_marking=[1,1]),
6:dict(p='3/7',event_mass='12/49',finite_routes=4,pieces=8),
8:dict(new_shapes=['1/64','1/96'],external_bit_source=True,native_source_port=False),
9:dict(crossing_bracket=['1981/400','1983/400'],midpoint_unresolved='991/200',global_infimum=False),
10:dict(complete_distortion='1+3*delta',Pauli_norm=3,Fejer_Kadison_defect='N/(N+1)^2'),
12:dict(joint_scale='h=c*t^(-1/4)',leading_heat_exponent='-13/8',fixed_spectrum=False),
13:dict(alpha='5/2',positive_convolution=True,finite_FoxH_candidate_rejected=True,all_FoxH_lists_excluded=False),
15:dict(multidegree=[4,1,1],ambient_rows=21000,ordinary_columns=650,rank=340,integral_Smith_units=340),
17:dict(certified_N=101,N3_unresolved=True,nonzero_local_wedge=True,rational_H1_map=False),
18:dict(surface_q=11,odd_mixed_cups=[0,0,0,0,0,0],nonample_branch=True),
19:dict(plane_family_parameters=3,unit_ideal=True,new_surface_field='Q(sqrt2)',surface_class='h^2',outside_V=False),
20:dict(ell='1/3',known_energy_degrees=[1,2],energy_unit='4*pi/3',disk_counts_supplied=False),
21:dict(theta_square=2,scalar_weight=0,conductor=True,stability_wall=False),
22:dict(integral_coprime_weights=[2,3],other_coprime_weights_nonintegral=True,hostile_single_support='X^3=0'),
23:dict(actual_graph_rank=6,exceptional_columns=12,graph_degree=6,Gram_determinant=-81,full_rank16_marking=False),
24:dict(length=2,Mukai_vector='(1,0,-pt)',Ext_dimensions=[1,4,1]),
25:dict(relative_cells=[2,4,2],relative_integral_homology=0,frame_cocycle='I+2E13',lattice_indices='2^n, n=1,2,3'),
26:dict(Witt_lengths=[3,2,1],twist='phi(q)^r',analytic_completion=False),
27:dict(H0='W(k)^2',H1='Bhat != 0',R1lim=0,specified_pro_system=True),
29:dict(cover_degree=6,genus=7,H1_rank=14,actual_periods=True),
31:dict(actual_divisor_recipes=25,geometric_NS_rank=25,Rosati_determinant='3^30*11^22',field='F243',integral_NS_saturation=False),
32:dict(actual_ordered_mixed_Clifford_contractions=0,nonzero_mixed_target=False),
33:dict(untwisted_HKR_row='beta-2*alpha',rank=1,kernel_rank=21),
35:dict(critical_log_finite_entropy=True,critical_log_outside_every_Lp_p_gt_1=True,initial_production='infinite',integrated_UI_decided=False),
37:dict(oriented_circuits=24,original_torus_period_coordinates=4,chosen_clique_triangle_map_extends=False),
38:dict(chord_eliminations=4,chosen_augmentation_vertex=0,permutation_invariant_integral_section=False),
39:dict(curve='y^2=x^3+s^2*x^2-x',deck_order=4,primitive_period=[0,0,2,5]),
40:dict(tag_DAG_nodes=186,hostile_state=4,tag_successor=51,natural_one_step_encoding=False),
41:dict(distinct_positive_supports=3,distinct_positive_dampings=2,fixed_Q_weight_objective_strictly_convex=True,moving_support_identifiability=False),
42:dict(AS_degree=9,genus=3,point_counts=[10,10,28,82,190,892],H0_degree=9,H1_rank=6),
45:dict(actual_expectation_rank=27,centered_rank=54,Tr9_to_tau9=9),
46:dict(coefficient_rings=['Z/8','Z/16'],same_cohomology=True,chain_homotopic=False,full_native_diagram=False),
47:dict(lines=112,fixed_lines=8,paired_orbits=52,fixed_lattice_rank=12,determinant=-3072,orbit_generator_index=1),
48:dict(changed_nilpotency=4,changed_order=29,Kummer_modulus=3,source_field='F4(t)',deRham_comparison=False),
50:dict(restricted_family='1+zeta^k+pi',functional_rank=15,fixed_rank=3,invariant_degree_image='5Z',full25_companion=curves),
52:dict(mass_simplex_Jacobian='S^2',Fermat_chart_Jacobian='-S^2*exp(-S)/27',H_inverse_13='1/4099',source_cross_Gamma=0,geometric_cross_Gamma='9/(4*pi^2*4099)'),
54:dict(q=['49/100','1/2','51/100'],minimizers=[4,2048,4],invariants=[2,4,2],averaging_denominator=9),
profile:dict(points=24,affine_rank=19,nondegenerate_triangles=2024,declared_nondegenerate_tetrahedra=56),
quotient:dict(original_period_rows=85,period_matrix_rank=84,star_rows=81,compact_rows=4,affine_period_rank=4,affine_coboundary_kernel_rank=15,vertical_projection_rank=19,primitive_coordinates=486),
cell:dict(cube_cells=[8,12,6,1],tangent_Gram_rank=3,correction_rank=2,detH='16797702/16785409',four_area_squared='2/16785409',coordinate_torus_log_period=[1,0,0,0],aliased_grid_vertices=27),
chain:dict(integral_unit_cancellations=2,second_metric_chain_defect_rank=1,homology_preserved=True,Hodge_trace_preserved=False),
saddle:dict(original_period_equations=85,metrics_tested=2,covector_as_vector_violated_equations=83),
cm:dict(Rosati_dimension=25,Rosati_determinant='3^30*11^22',Cayley_determinant='2^25*3^30*11^22',fixed_rank=5,Reynolds_denominator=5,positive_cup_form=False),
lean:dict(kernel_checked=True,determinant_congruence=True,ring_projector_identities=True,analytic_or_geometric_claims_formalized=False),
curves:dict(additional_actual_curves=11,functional_rank=25,fixed_rank=5,invariant_degree_image='5Z',degrees=[65]+[54]*10,integral_saturation=False),
repair:dict(criterion='ker(p) invariant under metric adjoint of D',chain_section='S-h*Delta',energy_penalty='Delta^T*h^T*G*h*Delta',actual_penalty_rank=1,actual_penalty_trace='32890405836269033245/266282269814745628435161',rational_section=True,optimal_among_chain_sections=False)}
coords=[[rid(k).removeprefix('t387-'),rid(k),v] for k,v in values.items()]
put(B+'coordinate-specs-v1.json',dict(coordinates=coords,root_adjudicated=True,automatic_promotions=0))
put(B+'publication-contract-v1.json',dict(record_count=63,coordinate_count=len(coords),work_count=11,first_work_number=42022,new_checked_services=25,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,current_historical_pending_records=245,current_locally_completed_historical_questions=1,root_adjudicated=True,automatic_promotions=0,coverage_field_precedence=pin(B+'coverage-field-precedence-v1.json')))
registry=read(D+'review-runtime/proposed-checked-service-registry-v3.json');registry.update(root_adjudicated=True,adjudicated_by='root',advisory_registry=pin(D+'review-runtime/proposed-checked-service-registry-v3.json'),runtime_review=pin(D+'review-runtime/review-v1.json'))
assert registry['services'][:109]==read('atlas-deltas/theory386/checked-source-services-v1.json')['services']
put('atlas-deltas/theory387/checked-source-services-v1.json',registry)
put(B+'checked-service-admission-v1.json',dict(schema='RootCheckedServiceAdmission-v1',adjudicated_by='root',root_adjudicated=True,status='ADMITTED-CHECKED-INSTANCES',runtime_review=pin(D+'review-runtime/review-v1.json'),independent_analytic_scope=pin(D+'review-analytic/service-admissions-v1.json'),decisions=[dict(id=r['id'],record_sha256=sha256(compact(r)).hexdigest(),authority='Inherited literal checked contract with retained current qualifications' if i<109 else 'Root-admitted literal checked contract after independent mathematical and hostile runtime review',native_ports=0,full_parent_closed=False) for i,r in enumerate(registry['services'])],automatic_promotions=0))
rq=read('campaign-code/theory386/root/reviewed-record-receiver-qualifications-v2.json');rq.update(schema='ReviewedRecordReceiverQualifications-v1',campaign='Theory387',previous_qualifications=pin('campaign-code/theory386/root/reviewed-record-receiver-qualifications-v2.json'),current_selection=pin(B+'selected-records-input-v2.json'),current_qualification_admission=pin(B+'scoped-qualification-admission-v1.json'))
put(B+'reviewed-record-receiver-qualifications-v2.json',rq)
put(B+'manual-input-v1.md',(R/B/'manual-draft-v1.md').read_text(),raw=True)
# Reconcile task units rather than falsely treating agent percentages as hours.
effort_rows=[('integral primary',22,Fraction(13),D+'integral-history/effort-accounting-v1.json','22 named packages'),('geometry primary',24,Fraction(10),D+'geometry/effort-and-failures-v1.json','24 declared source/receiver task units'),('analytic primary',16,Fraction(16)*Fraction(42,100),D+'analytic/effort-v1.json','16 executed receiver tests; relative source implementation allocation42% applied to those units'),('geometry reconstruction',18,Fraction(5),D+'review-geometry/effort-v1.json','18 declared reconstruction tasks'),('integral reconstruction',23,Fraction(7),D+'review-integral/successor-and-effort-v1.json','17 primary families plus6 root metric reviews; seven named source mechanism families'),('analytic reconstruction',16,Fraction(16)*Fraction(30,100),D+'review-analytic/effort-v1.json','16 reviewed receiver families; recorded30% source adapter effort applied to those units'),('root new mathematics and contracts',10,Fraction(2),B+'source-to-execution-freeze-v1.json','Work2 profile, quotient, actual cube, chain cancellation, saddle, CM metric, Lean, reusable metric composition, new CM curves, chain/Stein cross-derivations; only prospective saddle and Schur source adaptations counted'),('runtime and trajectory reconstruction',3,Fraction(0),D+'review-runtime/review-v1.json','strict execution, publication-engineering and trajectory evaluation; zero paper credit')]
total=sum(x[1] for x in effort_rows);protected=sum(x[2] for x in effort_rows);fraction=protected/total
put(B+'paper-execution-effort-v1.json',dict(schema='Theory387SubstantiveEffortReconciliation-v1',status='PASS',root_adjudicated=True,automatic_promotions=0,minimum_fraction='1/4',protected_fraction=str(fraction),protected_implementation_units=str(protected),total_substantive_units=total,method='Retrospective task-unit reconciliation, not measured wall time. Primary and review tasks are substantive effort, not independent mathematical samples. Percentage-only analytic receipts are scaled to their16 actual receiver tasks rather than adding100 points to other task counts.',rows=[dict(lane=l,total_units=n,protected_units=str(p),evidence=pin(ref),conversion=why) for l,n,p,ref,why in effort_rows],excluded=['source reads alone','retrieval volume','file administration','waiting','replaying unchanged prior proofs','the old Euler reciprocal repair','Work2 quotient paper-origin credit: computed before later literature read'],origin_and_authority='Source application credit does not claim first literature origin. Written theorems, local typed composition, callable services and native execution are separately recorded.'))
phasepaths=['root/prospective-metric-questions-v1.json','root/source-to-execution-freeze-v1.json','geometry/before-search-v1.json','geometry/literal-source-reads-v1.json','geometry/source-applications-v1.json','integral-history/before-construction-questions-v1.json','integral-history/exact22-source-applications-v1.json','analytic/prospective-questions-v1.json','analytic/source-exposure-v1.json','analytic/source-action-applications-v1.json']
source=dict(literal_source_actions=46,paper_execution_effort_receipt=B+'paper-execution-effort-v1.json',phase_evidence=[pin(D+p) for p in phasepaths],after_feedback_retained=True,source_before_constructor_qualification='Fresh blind packet precedes conditioned exposure. The prospective question, literal source, local probe and feedback packets retain actual chronology. Work2 quotient predates the later source reads; no retrospective source-origin claim is made. New CM11 curves arose during independent reconstruction.',source_review_packets=[pin(D+'review-'+x+'/'+('source-action-reviews-v1.json' if x=='analytic' else 'source-reviews-v1.json')) for x in ['geometry','integral','analytic']],current_receiver_coverage=pin(B+'complete-receiver-coverage-v1.json'),coverage_field_precedence=pin(B+'coverage-field-precedence-v1.json'),source_actions_completed_whole=0,native_source_additions=0,local_typed_compositions='metric cancellation to profile; actual CM11 divisor recipes to profile; finite-GGC two-action pilot; Gamma-source/current-normalizer composition, each with retained guards')
halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=capture['hard_gates'],hard_gates_closed=0,original_ASTs_unchanged=True,blind_native_no_path_bound='Frozen387 blind packet,427 native rules/439 interfaces; missing typed producers and all15 original gates retained. No universal absence theorem.',conditioned=[pin(D+'review-'+x+'/review-v1.json') for x in ['geometry','integral','analytic']],root_conclusions=[
'Hodge: actual CM11 NS25 Rosati recipes and an enlarged curve family now span all25 functionals/fixed5; generated invariant degree remains5Z, with saturation/Chow descent/lifting/H1 separate. A3(4,1,1) rank340 integral block is complete. CM15 has a certified local odd gradient, still no common cover or rational surface H1 maps. Actual K3 graph rank6 and ideal object retain mixed-target and normalization limits.',
'Categorical Kahler: resonant brane energies, spin control, nonseparating theta conductor and complete diagonal Rees classification add exact local geometry. Floer disk/quilt data, genuine stability wall and universal family remain missing.',
'Discrete Lie: actual Q2 two-chamber extension and frame cocycle, integral Heisenberg correction and original Work2 graph attaching obstructions supply local group operands. Boundary/building comparison and a singular fundamental-cycle chain or proper rational H1 map are not supplied.',
'Condensed perfectoid: genuine Witt3-to2-to1 transition squares and a specified solid pro-completion have nonzero cohomological defect. General analytic completion and completed tensor/limit exchange remain open.'])
put(B+'record-assembly-input-v1.json',dict(root_adjudicated=True,automatic_promotions=0,work_groups=groups,families=families,source_context=source,halo=halo))
put(B+'local-binding-completion-v1.json',dict(schema='Theory387RootLocalBindingCompletion-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,record_ids=[],completed_bindings=[],new_whole_binding_closures=0,full_parent_closed=False,remaining_broader_questions_retained=True,old_completed_inputs=94,new_completed_inputs=94,executed_binding_passes=2290,successor_operative_bindings=2290,successor_operative_facets=556,broad_parents_pending=63,historical_contexts_preserved=5307,reason='The63 new scoped clauses are completed inputs to broader literal receiver tests; no entire original binding completion test has been proved.',independent_review=pin(D+'review-publication/local-binding-closure-review-v1.json'),evidence=[pin(D+'review-publication/local-binding-closure-review-v1.json')]))
put(B+'continuity-change-reason-v1.txt','Theory387 adds exact metric and Cayley profiles on original Work2/period-cell data, rational metric-chain repair, actual CM11 full25 curve functionals, and54 reviewed inherited tests. All63 scoped clauses become inputs; all2290 still-open receiver bindings and46 literal source actions retain substantive reviewed feedback and original guards.\n',raw=True)
put(B+'successor-primary-frontier-v1.txt','Extend the actual metric and producer maps: classify and optimize chain-compatible sections with integral/equivariant guards; cross Work2 walls and higher original subcomplexes while retaining period quotients; test geometric Gamma/RDIC transport after the explicit cross-term obstruction. Use full25 CM11 curve functionals to attack saturation and invariant degree-one production, retaining Chow descent/lift/H1 separately. Execute the complete57-test portfolio and all2290 operative bindings/46 source actions; preserve all54 inherited lines, completed inputs and source qualifications. New watched producers must reopen related facets.\n',raw=True)
print(json.dumps(dict(status='ROOT-PUBLICATION-INPUTS',records=63,coordinates=len(coords),works=11,services=134,paper_fraction=str(fraction))))
