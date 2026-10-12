"""Advisory literal receiver audit; all mathematical promotions belong to root.

Each row retains its exact literal operands and an actually run fresh query.
Reviewed donor facts are not silently converted into receiver constructions.
"""
from common_v1 import *
import copy,collections
B='campaign-code/theory389/'
qp=B+'continuity-review/literal-producer-questions-v1.json.gz'
pp=B+'continuity-review/producer-probe-results-v1.json.gz'
cp=B+'root/candidate-catalogue-v2.json'
oldp='campaign-code/theory388/root/complete-receiver-coverage-v1.json'
wp='campaign-code/theory387/successor-prep/whole-view-assignment-v2.json'
ap=B+'continuity-prep/complete-assignment-v1.json'
Q=read(qp)['rows'];R=read(pp)['rows'];C=read(cp)['records'];OLD=read(oldp)['rows'];W=read(wp);A=read(ap)
byid={r['id']:r for r in C}
review={}
for path in [B+'review-integral/per-record-review-v1.json',B+'review-geometry/per-record-review-v1.json',B+'review-analytic-scale/record-verdicts-v1.json']:
    for i,r in enumerate(read(path)['records']):
        review[r.get('id',r.get('record_id'))]=(r,ptr(path,'/records/'+str(i)))
op=B+'review-geometry/root-orbit-norm-candidate-review-v1.json'
review[read(op)['record_id']]=(read(op),ptr(op,''))
assert set(review)==set(byid) and len(review)==74

# These are receiver-specific mathematical boundaries, manually compared with
# the named independent proofs. They supplement, never replace, all review data.
special={
 't389-cm11-first-new-A3-block-and-integral-straightening': 'The 34-term relation lives in characteristic-zero rank5 NS and ordinary integral exterior multiplication. Full characteristic3 rank25 NS is a different lattice; absent an actual marked comparison it cannot complete this A3/confluence question. Six changed overlaps do not prove all overlaps or Chow equality.',
 't389-cm11-special-orbit-divisors-and-ambient-integral-lattice': 'Actual characteristic3 endomorphisms and the integral NS sandwich now supply the ambient rank25 lattice. This reopens numerical integral calculations on that actual abelian variety. It does not give characteristic-zero specialization marking, integral Betti-to-crystalline comparison, rational equivalence, or prescribed target maps.',
 't389-cm11-outside-generated-curve-lattice-for-f3-descent': 'The orbit-divisor identity proves theta degree lies in5Z for every integral arithmetic-Frobenius-invariant numerical curve functional, sharp by the F3 Abel curve. The literal invariant integral degree1 request is obstructed. Broader original bindings include other fields/classes or Chow/target maps and remain pending; F243 nonfixed signed degree1 and rational C/5 are explicit guards.',
 't389-cm15-odd-schwartz-gradient-and-common-cover-switch': 'The actual common-cover matrix stabilizer calculation is available. The scalar of the honest unitary splitting representation and its conductor are additional data; a finite matrix congruence subgroup does not provide four rational same-surface H1 maps or their nonzero ordered cup. Preserve both switches,12 directions,isogeny2025 and integral5 gluing.',
 't389-k3-explicit-section-matrix-and-full-mukai-target': 'The actual K3 primitive extension has only rank1 primitive span. The separate full18-component prescribed-p K0 construction uses the source marked line bundles conditionally. Neither the rank1 object nor513 scalar interpolation moments furnish the complete prescribed object and Ext maps.',
 't389-k3-clifford-full-contraction-from-actual-object': 'The full source cap/trace argument has all18 commutant constraints and forces Ext2 at least523796 versus the required523779; the gap is at least17. This excludes that written prescribed-p construction from the requested bound. It is not a primitive rank1 object proof of the18-component target or rational H1 factorization.',
 't389-k3-trace-ext2-map-and-marked-deformation': 'Only the two stated directions belong to a genuine extending family. A vanishing trace obstruction does not imply all Ext2 classes vanish, and the full ev_E map and literal rank2 extension Ext2 remain missing.',
 't389-marked-ghost-native-parallel-comparison-and-extension': '2540 is the parameter dimension of an H3 retained-complement torsor on Z84, not a number of cells or a geometric mapping fibre. Dense N,M and the parallel conjugacy act on that torsor. An actual chain lift to the1215-cell ghost or the source derived Cartier fibre requires separate maps.',
 't389-building-next-star-boundary-cocycle-and-valued-framing': 'The earlier equality gL=hgL fixes a lattice vertex and is not motion to a new chamber. The new actual Q2 star supplies distinct lattice/chamber data; it does not yield an integral original boundary map, a complex toric comparison, or arithmeticity.',
 't389-tag-inverse-history-to-native-recorder-map': 'The literal initialized M1 is a monotone zero sweep. Retained old-position/history and time change do not change its transition into the new tag append instruction. A specified tag-simulating machine and encoder are the exact producer; generic source376 universality is a different assertion.',
 't389-homogeneous-tangent-composition-correction': 'Projection onto pZ=0,DZ=Zd supplies the unique finite weighted endpoint optimum and actual third-cube correction. Positivity can fail on positive input. Consequently this is not a Markov/UCP or state-preserving normalization without an additional positivity/state argument; integral and equivariant normalizations are separate.',
 't389-cantor-retained-graded-chain': 'Finite interval-cylinder expectations commute with the graded boundary and preserve all2^N H0 generators. The weighted adjoint is R^t/2 and incidence Laplacian2I; hierarchical16^k is another operator. A coarse-only contraction cannot discard the nonzero detail homology.',
 't389-actual-gasket-retained-retraction': 'The checked nearest-owner retraction is bounded to coarse levels0..2; its kernel has nonzero H1 rank3^(level+1). Naive conditional path averages fail boundary commutation. Retraction alone does not prove a homotopy equivalence, orthogonal/positive infinite map, or original RDIC domain intertwiner.',
 't389-actual-torus-scale-metric-defect': 'Actual translation averaging commutes with the boundary but fails the weighted metric-adjoint/Hodge compatibility for the historical cochain metric. Chain and cochain variance differ. Partition defect ranks54,162,162,54 obstruct that specified averaging scheme, not all filtrations.',
 't389-cantor-haar-markov-matrix': 'The quarter-metric Pearson-Bellissard reconstruction is affine: L=(120/31)A_PB+(16/31)(I-E0); the pointwise Weyl count has a floor. Matrix-tower multiplicities3*4^(k-1) differ from diagonal2^(k-1). A source eigenspace match supplies neither16^k automatically nor an actual M81/Psi state/core map.',
 't389-cantor-haar-mellin-logphase': 'The Gamma Fourier logarithmic phase and vertical poles exclude only the specified finite real-slope Fox-H class. Under actual Psi the heat trace is finite only for t>1/2(classical), t>1(matrix); Markov existence and normalization are distinct. Other slopes, infinite lists and original Thorin receivers remain open.',
 't389-flat-rees-integral-fibre-and-supported-nearby-map': 'The new C2 branched Rees family is an actual separate geometric carrier. It does not identify the original Fermat84/95 same-open compactification or its full integral supported-to-nearby/filtered cone maps. Source31 must consume integral3/39 separately, and logCY/coherent/Betti guards remain.',
 't389-brane-kernel-aware-determinant-and-disk-response': 'Source11 requires a genuine retraction giving pi1 injectivity, along with fixed-locus/spin hypotheses. A killed H2 class obstructs that retraction, not pi1 injectivity by itself. The disk normal-cokernel calculation does not supply global signed MC counts or all broken-boundary terms.',
 't389-initialized-history-conditional-law-and-fourth-route': 'The six depth11 subcylinders and their conditional masses are finite initialized events. Equal coarse labels can have distinct next-route laws. Preserve whole cylinder containment and tie-side histories; no full infinite simultaneous routing follows.',
 't389-cantor-haar-weighted-physical-history': 'Weighted Bernoulli4/9 cylinder expectations preserve the20/81 event under the stated iid law; variable-length extraction uses unused independent coordinates. Under geometric mu tilt the same-event mass and dependence change; neither multiplying by20/81 nor physical itinerary access is automatic.',
 't389-orbit-norm-integral-pairing-mechanism': 'For an actual polarized primitive Phi_n receiver with Rosati inverse, unit a, and arithmetic q transitive modulo sign, the orbit sum is-mu(n)theta. For squarefree n invariant integral degrees are divisible by phi(n)/2. Mixed CM15 eigenorders, generic sharpness, CM19 marking, Chow descent and an original RDIC boundary/state norm map are not supplied.',
}
donors=[]
for i,c in enumerate(C):
    v,vref=review[c['id']]
    statement=v.get('reviewed_statement',v.get('conclusion',c['statement']))
    guards=v.get('current_guards',v.get('required_guards',v.get('guards',c['guards'])))
    residual=v.get('retained_residual',v.get('remaining_residual',v.get('residual',c['remaining_operand'])))
    donors.append(dict(id=c['id'],candidate_record=ptr(cp,'/records/'+str(i)),full_independent_review=v,independent_review_ref=vref,reviewed_donor_statement=statement,reviewed_donor_guards=guards,reviewed_donor_residual=residual,manual_receiver_boundary=special.get(c['id'],'The reviewed construction is available only on the displayed literal receiver with its stated guards. Its exact remaining operand is retained below; a map to a broader registered receiver must be supplied and checked before transport.'),same_parent_is_not_mathematical_transport=True,whole_binding_completion_by_this_review=False,automatic_promotions=0))
dpin=save('reviewed-donor-guard-decisions-v1.json',dict(schema='Theory389ReviewedDonorGuardDecisions-v1',records=donors,counts=dict(reviewed=74,special_receiver_boundary_decisions=len(special)),authority='Advisory review integration and receiver-boundary decisions; root adoption required',automatic_promotions=0))
dindex={r['id']:i for i,r in enumerate(donors)}
rows=[]
for i,(q,r,old) in enumerate(zip(Q,R,OLD)):
    assert q['binding_index']==r['binding_index']==i
    assert q['full_query_sha256']==r['question_sha256']
    prior=set(q['prior_scoped_inputs'])
    direct=[c['id']for c in C if prior.intersection(c['consumes_record_ids'])]
    watched=r['parent_watch_candidates']
    candidate_ids=list(dict.fromkeys(direct+watched+[h['id']for h in r['candidate_probe']['displayed_candidates']]))
    decisions=[]
    for cid in candidate_ids:
        c=byid[cid];v=donors[dindex[cid]]
        consumed=sorted(prior.intersection(c['consumes_record_ids']))
        role='direct-successor-of-prior-root-scoped-input' if consumed else 'declared-parent-watch; actual-receiver-map-required' if cid in watched else 'retrieval-only-cross-line-proposal; no-receiver-transport-shown'
        decisions.append(dict(candidate_id=cid,association=role,consumed_prior_scoped_inputs=consumed,reviewed_donor_guard_decision=dict(manifest=dpin,json_pointer='/records/'+str(dindex[cid])),receiver_completion_operand=q['incoming_current_residual'],receiver_guard_record=dict(manifest=pin(qp),json_pointer='/rows/'+str(i)+'/guards'),donor_residual=v['reviewed_donor_residual'],donor_conclusion_is_not_whole_receiver_completion=True,decision='Retain as guarded scoped successor input' if consumed else 'Retain as guarded producer investigation; do not assign execution credit',required_transport='Supply an actual map/construction satisfying this binding literal completion test and each retained coefficient/domain/orientation/variance/state/core/marking guard. The candidate review proves only its displayed receiver statement.',original_receiver_guard_executed=False,original_binding_closed=False))
    n=copy.deepcopy(q)
    n.update(dict(inherited_complete_coverage=old,lane=q['current_campaign_owner'],literal_original_question=q['literal_facet_question'],literal_question_and_guard_input=ptr(qp,'/rows/'+str(i)),incoming_current_residual=q['incoming_current_residual'],incoming_current_residual_ref=q['incoming_current_residual_ref'],registered_required_producer=q['registered_producer_obligation'],exact_missing_input=q['incoming_current_residual'],named_original_guards=q['guards'],prospective_bounded_probe=dict(manifest=pin(pp),json_pointer='/rows/'+str(i),query_sha256=r['question_sha256'],query_ran=True,display_limit=3,public_contract_bound=165,changed_scoped_record_bound=74,written_library_bound=74,bound_kind='pinned reviewed advisory candidate pool, not published atlas',full_candidate_order_hashed=True),direct_successor_scoped_inputs=direct,root_declared_changed_binding_context=[],advisory_changed_binding_context=decisions,changed_binding_context_is_not_whole_target_execution=True,contract_availability_outcome=r['contract_probe']['result'],receiver_local_argument=dict(original_question=q['literal_facet_question'],original_completion_test=q['literal_completion_test'],exact_original_remaining_input=q['incoming_current_residual'],new_probe_actual_result='The pinned fresh query ran against all74 reviewed proposals and all165 proposed service contracts. Donor receiver facts, guards and precise residuals are individually attached. Only direct predecessor consumption supplies an existing scoped binding association; every broader transport remains an explicit producer obligation.',absence_boundary='No registry certificate or recorded transport is a metadata observation, never a mathematical nonexistence result.'),whole_target_missing_input_disposition='Original exact completion operand retained; query and reviewed scoped inputs are partial research. No automatic whole-binding closure.',reopening_conditions=[dict(kind='registered-producer-or-changed-guard',producer=q['registered_producer_obligation'],exact_missing_input=q['incoming_current_residual'],guard_ref=ptr(qp,'/rows/'+str(i)+'/guards')),dict(kind='reviewed-scoped-successor-input',candidate_ids=direct,required_action='Consume under its own actual receiver guards and test the remaining original map, rather than replaying an unchanged example.'),dict(kind='new-cross-line-producer',candidate_ids=[x for x in candidate_ids if x not in direct],required_action='Supply the actual receiver adapter and completion evidence before mathematical transport; lexical proximity and parent incidence alone do not suffice.')],status='fresh prospective missing-producer investigation; original target pending',root_substantive_attempt_adjudication_required=True,original_guard_discharged=False,original_facet_closed=False,broader_parent_closed=False,independent_mathematical_experiment=False,automatic_promotions=0))
    rows.append(n)
bp=save('complete-binding-supplement-v1.json.gz',dict(schema='Theory389CompleteBindingProspectiveSupplement-v1',authority='Advisory complete literal prospective search and reviewed-producer guard audit; root adjudicates attempt credit and all mathematical adoption',rows=rows,counts=dict(bindings=2290,parents=63,facets=556,contexts=5307,completed_whole_input_prefix=94,source_actions=46),root_adjudicated=False,automatic_promotions=0,original_completions=0,new_mathematical_experiments_claimed_by_this_packet=0))

# Source ownership is exact, and source31 has a mandatory cross-owner route.
source_reviews={}
specs=[('integral-history',B+'review-integral/source-action-review-v1.json','rows','old_source_inventory_ordinal'),('geometry',B+'review-geometry/source-action-review-v1.json','source_actions','source_action_ordinal'),('analytic',B+'analytic/source-action-results-v1.json','rows','source_action_ordinal')]
for lane,path,key,nkey in specs:
    expected=set(read(A['assignments'][lane]['path'])['literal_source_action_ordinals'])
    actual=set()
    for i,z in enumerate(read(path)[key]):
        n=z[nkey];assert n not in source_reviews;actual.add(n)
        source_reviews[n]=(lane,z,ptr(path,'/'+key+'/'+str(i)))
    assert actual==expected,(lane,actual^expected)
assert set(source_reviews)==set(range(46))
source=[]
oldsource='campaign-code/theory388/continuity-review/source-action-supplement-v3.json'
old_by_ord={z['source_action_ordinal']:z for z in read(oldsource)['source_actions']}
assign_by_ord={z['source_action_ordinal']:z for z in W['source_action_assignments']}
for n in range(46):
    a=assign_by_ord[n];old=old_by_ord[n];lane,z,zref=source_reviews[n]
    exact_action=old['literal_original_action'];falsifier=old['literal_original_falsifier']
    assert not z.get('literal_source_action_closed',z.get('literal_action_closed',False))
    if 'original_literal_next_action'in z:assert z['original_literal_next_action']==exact_action,(n,'changed literal source action')
    if 'original_literal_falsifier'in z:assert z['original_literal_falsifier']==falsifier,(n,'changed literal falsifier')
    role=z.get('association_class',z.get('current_source_association_class','receiver-local-mechanism-execution' if z.get('source_implementation_credit') else 'receiver-local-source-guard-investigation'))
    new_application=z.get('receiver_local_application',z.get('reviewed_statement',z.get('reviewed_limit')))
    tests=z.get('test_ordinals',[])
    if lane=='integral-history':
        tests=sorted({t for c in C for s in c.get('source_application_results',[]) if s.get('source_action_ordinal',s.get('old_source_inventory_ordinal'))==n for t in c['test_ordinals']})
    if n==31:tests=sorted(set(tests+[3,39]))
    candidate_ids=[c['id']for c in C if set(tests)&set(c['test_ordinals'])]
    residual=z.get('remaining_source_application',z.get('current_guards_and_residual',new_application))
    item=dict(source_action_ordinal=n,commitment_id=a['commitment_id'],current_owner=lane,literal_original_action=exact_action,literal_original_falsifier=falsifier,literal_original_ref=old['literal_original_ref'],incoming_precise_missing_producer=old['incoming_precise_missing_producer'],inherited_complete_source_record=old,current_review=z,current_review_ref=zref,current_source_association_class=role,current_source_mechanism_application=new_application,reviewed_scope_residual=residual,reviewed_candidate_inputs=candidate_ids,candidate_inputs_are_context_not_literal_execution=True,original_required_producer=a['precise_missing_producer'],next_action=exact_action,next_falsifier=falsifier,reopening_conditions=[dict(registered_commitment_id=a['commitment_id'],exact_literal_action=exact_action,current_guard_or_missing_operand=residual),dict(candidate_ids=candidate_ids,required_action='Use the new reviewed sub-input only after supplying the original source hypotheses and actual receiver map. Keep the source action pending when a broader operand is absent.')],whole_original_action_closed=False,root_admission_of_current_application=False,root_coverage_adjudication_required=True,automatic_promotions=0)
    if n==31:item['cross_owner_original_receiver_correction']=dict(owner='geometry',required_integral_test_ordinals=[3,39],actual_changed_inputs=[c['id']for c in C if set(c['test_ordinals'])&{3,39}],rule='Addressed original free faces and local abelian rank2 capacity are scoped inputs; neither the new Rees C2 family nor its supported-nearby calculation supplies original Fermat84/95 filtered boundary cone/period maps.')
    if n==11:item['source_hypothesis_correction']='The source uses pi1 injectivity supplied by an actual retraction. Killed H2 obstructs that retraction, not pi1 injectivity directly.'
    if n==22:item['same_event_probability_correction']=ptr(B+'review-integral/cylinder-probability-correction-v1.json','')
    source.append(item)
sp=save('source-action-supplement-v1.json',dict(schema='Theory389ContinuitySourceActionSupplement-v1',source_action_count=46,source_actions=source,current_owner_counts=dict(collections.Counter(x['current_owner']for x in source)),root_admission_of_associations=False,context_associations_are_not_literal_applications=True,whole_original_actions_closed=0,automatic_promotions=0))
parents=[]
for a in W['parent_assignments']:
    cid=a['commitment_id'];inds=[i for i,q in enumerate(Q)if q['commitment_id']==cid]
    parents.append(dict(commitment_id=cid,original_question_ref=a['original_question_ref'],literal_parent_question=Q[inds[0]]['original_parent_question'],literal_parent_completion_test=Q[inds[0]]['original_parent_completion_test'],binding_indices=inds,literal_prospective_probes=len(inds),direct_successor_input_bindings=sum(bool(rows[i]['direct_successor_scoped_inputs'])for i in inds),actual_changed_candidates=[r['id']for r in C if cid in r['parents']],all_original_receiver_guards_retained=True,precise_residuals=dict(manifest=bp,json_pointers=['/rows/'+str(i)+'/exact_missing_input'for i in inds]),status='pending',broader_parent_closed=False))
facets=[]
for a in W['facet_assignments']:
    fid=a['facet_id'];inds=[i for i,q in enumerate(Q)if q['facet_id']==fid]
    assert inds==a['binding_assignment_indices']
    facets.append(dict(facet_id=fid,binding_indices=inds,all_registered_parent_bindings_preserved=True,status='pending',original_facet_closed=False))
assert len(parents)==63 and len(facets)==556
pres=save('successor-preservation-v1.json',dict(schema='Theory389CompleteSuccessorPreservationRecommendation-v1',whole_view_input=pin(wp),current_assignment=pin(ap),parent_assignments=parents,facet_assignments=facets,all5307_historical_contexts=W['all5307_historical_contexts'],completed_whole_input_prefix=dict(manifest=pin(wp),json_pointer='/completed_whole_inputs',count=94,canonical_sha256=digest(W['completed_whole_inputs']),unchanged=True,replay_required=False),source_action_supplement=sp,binding_supplement=bp,new_questions_handled_by='campaign-code/theory389/successor-review; root owns final adoption',all_broad_parents_pending=True,whole_binding_closure_recommended=False,automatic_promotions=0))
counts=dict(bindings=2290,parents=63,facets=556,historical_contexts=5307,active_historical_contexts=5213,completed_input_historical_contexts=94,completed_whole_input_prefix=94,source_actions=46,current_binding_owners=dict(collections.Counter(q['current_campaign_owner']for q in Q)),source_owners=dict(collections.Counter(x['current_owner']for x in source)),fresh_corrected_literal_queries=2290,changed_advisory_records=74,proposed_checked_contracts=165,direct_scoped_successor_input_bindings=sum(bool(r['direct_successor_scoped_inputs'])for r in rows),bindings_with_declared_parent_watch=sum(bool(r['parent_watch_candidates'])for r in R),question_display_fallbacks=74,completion_operand_fallbacks=54,new_whole_binding_completions=0,new_independent_math_experiments_in_this_packet=0,query_truncations=0)
save('summary-v1.json',dict(schema='Theory389ContinuityReviewSummary-v1',counts=counts,utc=utc(),result='Complete prospective literal-question and reviewed-producer guard audit; broad and whole original binding commitments preserved pending root adoption',root_adjudicated=False,root_substantive_attempt_adjudication_required=True,original_wording_claimed_recovered_for_fallbacks=False,mathematical_no_path_from_metadata_absence=False,whole_binding_closure_candidates=[],source_action_closure_candidates=[],source_association_class_counts=dict(collections.Counter(x['current_source_association_class']for x in source)),files=dict(binding_supplement=bp,source_actions=sp,successor_preservation=pres,reviewed_donor_guard_decisions=dpin,questions=pin(qp),probe_results=pin(pp)),automatic_promotions=0))
print(json.dumps(counts,indent=2))
