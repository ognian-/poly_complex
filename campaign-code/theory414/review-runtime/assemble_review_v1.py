"""Materialize the independent advisory review and immutable publication views.

No root admission, public registry mutation, or new arithmetic is performed.
"""
from pathlib import Path
from hashlib import sha256
import json,copy,gzip,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=ROOT/'campaign-code/theory414/runtime';T=D/'trajectory';T.mkdir(exist_ok=True)
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');return pin(p)
checks=read(D/'independent-runtime-checks-v1.json');structural=read(D/'structural-guard-review-v1.json');normal=read(D/'normalizer-identity-control-v1.json')
assert checks['status']==structural['status']==normal['status']=='PASS'
candidate=read(R/'proposed-records-v1.json')['records'][0]
evidence=[pin(D/x)for x in ['independent-runtime-checks-v1.json','structural-guard-review-v1.json','normalizer-identity-control-v1.json']]
evidence += [pin(R/x)for x in ['seal-v1.json','candidate-service-contract-proposals-v1.json','trajectory/coarse-ancestry-evaluation-v1.json','trajectory/model-card-v1.json']]
evidence += [pin(ROOT/'campaign-code/theory414/root/mathematical-adjudication-v1.md')]
qualified=('Eight bounded detached interfaces independently pass runtime review: fixed48 principal functions, actual rank10 tau monodromy, actual normalization canonical bases, continuous GEM differential-entropy bounds, fixed Eplus polynomial differential reduction, higher-order original-clock normalization, unary multiplication with the literal recorder, and retained fair-bit coupling sampling. The proposed263-service registry preserves its255 inherited rows exactly. Independent changed-receiver reconstruction supplies21 fresh calls, recursive declared dependency checks, a changed copied tau ancestor refusal, duplicate-key refusal, and actual loader refusal without root admission. The frozen120 symbolic traces represent60 typed states across8 operational receivers and5 coarse ancestries; four additional benchmark labels are unexecuted missing-native sentinels. Each policy uses32 checker calls, obtains16 positive/changed results and8 detached constructions with an unsupplied native tail, rejects8 hostile inputs, and abstains on28 masked or zero-budget states. The16 supplemental whole-current-ancestry masks abstain at equal allocated budgets and zero calls; they do not test learned historical-lineage generalization. Training ESS0, new native rules/interfaces0 and automatic promotions0. All23 opening bindings,8 discovery consumers and4 source consumers are retained without whole-parent closure.')
residual=('General typed construction ASTs and actual native lowering remain; multiplication backward motion needs receiver-local frontier-cost composition and a resumable configuration producer if resumption is requested. Atomic transitive snapshots, ABA-history verification and proof-equivalent concurrent caching remain. Fixed48 rank30 recipes, rank10 tau transport and its Fermat cover are completed inputs to the larger full192 catalog/original312 product, fullNS18 and original134 comparison questions. Finite fair-bit prefixes do not supply independent infinite randomness, an atomless continuous law, or a physical clock. Historical whole-lineage learned generalization, independent ranking gain and any RL readiness remain unestablished.')
next_test=('Use the reviewed fixed48 recipes and rank10 transport in the actual full192/original312 and fullNS18 comparison frontiers, retaining their exact receiver maps. Lower the new multiplication with its nonmonotone frontier-cost certificate into genuine native actions and define explicit resumable machine state only if needed. Add multi-step construction episodes only when actual producer-to-receiver adapters exist, preserving same-family deduplication, primitive-cost distinctions, typed abstention and all original benchmark gates.')
extra_guards=[
 'Independent runtime review reconstructs finite outputs and interfaces; it does not reprove geometric support, normalization, entropy, contour, source-law or global marking theorems. Those use separately root-adjudicated mathematical evidence.',
 'The21 new reviewer calls are changed bounded checks, not independent mathematical families; author48 malformed and32 dependency controls are sealed author evidence whose construction and output pins were inspected.',
 'Multiplication BUDGET_EXHAUSTED is a checked incomplete count/work witness. Schema normalization adds no product, complete tape, resumable machine configuration or halting proof beyond the source theorem. NEEDS_MORE_BITS retains rejected trials and suffix, without supplying randomness.',
 'The actual backend labels those valid partial responses checked; their nested literal status and missing result fields determine incompletion. A caller must not interpret checked alone as a completed product or sample.',
 'Direct wrapper invocation assumes the strict adapter code is the pinned snapshot. Public dispatch verifies the adapter and manifest pins; verified entrypoint bytes and pre/post declared dependency reads do not establish an atomic whole-tree snapshot, transitive import-from-buffer execution or ABA-history exclusion.',
 'Trajectory120 traces quotient to60 typed states,8 operational receivers and5 coarse ancestries. Four missing-native benchmark labels are not four executed or independent mathematical samples. The16 supplemental whole-current-ancestry masks are bounded abstention controls, not learned full historical-lineage generalization.',
 'A useful partial trajectory completes a detached checker while retaining an unsupplied native continuation; the native tail was frozen before execution. It is distinct from the two literal bounded product/bit-prefix responses.',
 'No learned model, fitting, ranking gain, return conditioning, RL, weights or automatic promotion occurred. Training ESS is0, all equal budgets are checker calls, and quadrature/recorder/bit-trial/matrix costs remain different.',
 'Public admission and postactivation public CLI validation are current Theory414 publication gates. Once root completes them, carry mathematical successor debt rather than scheduling completed admission again.'
]
guards=[g if isinstance(g,str)else json.dumps(g,sort_keys=True,separators=(',',':'))for g in candidate['guards']]+extra_guards
depth=('Fresh skeptical code and contract review of all eight strict adapters and primary callables;21 new changed/hostile/partial calls, exact principal divisor/degree reconstruction, rank10 word action, m7 monomial basis, degree6 Eplus differential identity, explicit finite sampler interval, literal multiplication cost reconstruction, and independent90-digit positive-real-integral normalizer control. Recursive local pin closure and actual mutated-copy rejection; exact23/8/4 opening coverage; full120 trace/index hashes and checker-budget/mask aggregation,16 supplemental coarse-ancestry masks, and code-level leakage/readiness review. The normalizer comparison is numerical control, not a new analytic proof. No public activation or new native execution was performed by this reviewer.')
record=dict(ordinal=87,id=candidate['id'],verdict='PASS-QUALIFIED-INDEPENDENT-RUNTIME',qualified_statement=qualified,accepted_statement=qualified,current_residual=residual,remaining_operand=residual,next_exact_test=next_test,guards=guards,qualifications=extra_guards,evidence=evidence,independent_review_depth=depth,publication_gates_current_phase=['Root admission of reviewed contracts and service registry.','Actual postactivation public CLI tests and search-manual/configuration snapshots.'],full_parent_closed=False,automatic_promotions=0,root_adjudicated=False,source_execution_credit=0)
pr=dump(D/'per-record-review-v1.json',dict(schema='Theory414IndependentRuntimePerRecordReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,records=[record]))

# Identical inherited/service rows; only the envelope acquires review metadata.
contracts=read(R/'candidate-service-contract-proposals-v1.json')
contracts.update(root_admission_pending=True,mathematics_changed=False,independently_reviewed=True,independent_review=pr,original_proposal=pin(R/'candidate-service-contract-proposals-v1.json'))
contract_pin=dump(D/'candidate-service-contract-proposals-v1.json',contracts)
(D/'proposed-service-registry-v1.json').write_bytes((R/'proposed-service-registry-v1.json').read_bytes())
registry_pin=pin(D/'proposed-service-registry-v1.json')

native=read(R/'native-api-review-v1.json')
expected={'native-positive':0,'native-changed':0,'native-hostile-source-sort':2,'native-zero-budget':0}
for row in native['native_execution_probes']:
 row['expected_exit_code']=expected[row['case']];assert read(row['receipt']['path'])['exit_code']==row['expected_exit_code']
native.update(independent_review=pr,original_observation=pin(R/'native-api-review-v1.json'),new_execution_by_reviewer=False)
native_pin=dump(D/'native-api-review-v1.json',native)
(T/'canonical-trajectories-v1.json.gz').write_bytes((R/'trajectory/canonical-trajectories-v1.json.gz').read_bytes());canonical_pin=pin(T/'canonical-trajectories-v1.json.gz')
evaluation=read(R/'trajectory/evaluation-v1.json');evaluation['canonical_trajectories']=canonical_pin
evaluation.update(original_execution_evaluation=pin(R/'trajectory/evaluation-v1.json'),independent_review=pr,execution_rows_and_traces_unchanged=True)
evaluation_pin=dump(T/'evaluation-v1.json',evaluation)
scope=read(R/'trajectory/scope-qualification-v1.json');scope.update(evaluation=evaluation_pin,native_api_review=native_pin,independent_review=pr,original_scope=pin(R/'trajectory/scope-qualification-v1.json'))
scope_pin=dump(T/'scope-qualification-v1.json',scope)
model=read(R/'trajectory/model-card-v1.json');model.update(evaluation=evaluation_pin,trace_index=canonical_pin,independent_review=pr,original_model_card=pin(R/'trajectory/model-card-v1.json'))
model_pin=dump(T/'model-card-v1.json',model)
qualification=read(R/'trajectory/publication-qualification-v1.json');qualification.update(raw_evaluation=evaluation_pin,scope_qualification=scope_pin,independent_review=pr,original_qualification=pin(R/'trajectory/publication-qualification-v1.json'))
qualification_pin=dump(T/'publication-qualification-v1.json',qualification)
review=read(R/'review-v1.json');review.update(independent_reconstruction=True,independent_review_required=False,independent_review=pr,independent_runtime_controls=pin(D/'independent-runtime-checks-v1.json'),independent_structural_controls=pin(D/'structural-guard-review-v1.json'),independent_normalizer_control=pin(D/'normalizer-identity-control-v1.json'),original_runtime_review=pin(R/'review-v1.json'),proposed_service_registry=registry_pin,reviewed_contracts=contract_pin,runtime_results=evaluation_pin,partial_scope=residual,publication_gates_current_phase=record['publication_gates_current_phase'],parser_scope='Independent21 changed/hostile/partial calls plus changed ancestor, duplicate-key and no-admission controls; author48/32 controls retained. No public activation or new native rules.',reviewed_statement=qualified)
review_pin=dump(D/'review-v1.json',review)
roles=dict(runtime=review_pin,reviewed_contracts=contract_pin,native=native_pin,evaluation=evaluation_pin,qualification=qualification_pin,scope=scope_pin,model_card=model_pin,canonical=canonical_pin)

# Read-only compatibility check of actual publication bridge, no root authority.
path=ROOT/'campaign-code/theory414/publication-prep/publication_evidence_v1.py'
spec=importlib.util.spec_from_file_location('publication_evidence',path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
view,counts,bridge=mod.trajectory_publication_view(read,pin,dict(roles=roles))
assert contracts['services']==read(R/'candidate-service-contract-proposals-v1.json')['services']
assert read(D/'proposed-service-registry-v1.json')['services'][255:]==contracts['services']
projection_check=dump(D/'publication-projection-check-v1.json',dict(schema='Theory414ReviewedRuntimeProjectionCheck-v1',status='PASS',automatic_promotions=0,bridge_implementation=pin(path),advisory_role_arguments_only=True,root_admission_supplied=False,trajectory_bridge=bridge,native_count_projection=counts,service_rows_unchanged=True,registry_bytes_unchanged=registry_pin['sha256']==pin(R/'proposed-service-registry-v1.json')['sha256'],actual_execution_receipts_unchanged=True,changes='Reviewed metadata, role links, and explicit native expected exit codes only. No arithmetic, trace, service contract row, runtime output or authority changed.'))
effort=dump(D/'effort-v1.json',dict(schema='Theory414IndependentRuntimeReviewEffort-v1',estimated_not_measured_time=True,total_substantive_units=16,units=dict(code_and_contract_review=5,changed_receiver_reconstruction=5,trajectory_and_leakage_review=3,consumer_and_dependency_semantics=3),paper_to_execution_units=0,source_implementation_credit=0,administrative_serialization_units_counted=0,automatic_promotions=0,basis='Retrospective substantive review estimate; packet routing, pinning, serialization and bookkeeping excluded. Primary source implementation credit remains in its original lanes.'))
advisory=dump(D/'advisory-review-v1.json',dict(schema='Theory414IndependentRuntimeAdvisoryReview-v1',status='PASS-QUALIFIED',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,candidate_seal=pin(R/'seal-v1.json'),per_record_review=pr,runtime_review=review_pin,effort=effort,projection_check=projection_check,evidence=evidence,material_defects_found=[],authority_boundary='Advisory independent runtime review; only root may adopt and publish. New exact finite checks do not promote geometric, analytic, source-law or benchmark claims.',publication_gates_current_phase=record['publication_gates_current_phase'],successor_residual=residual))
dump(D/'publication-role-map-v1.json',dict(schema='Theory414ReviewedPublicationRoleMap-v1',automatic_promotions=0,root_adjudicated=False,independent_review_required=False,advisory=advisory,operative_proposed_records=pin(R/'proposed-records-v1.json'),operative_independent_record_review=pr,consumer_handoff=pin(R/'consumer-handoff-v1.json'),roles=roles,validation=dict(status='PASS-INDEPENDENT-REVIEWED',trajectory_bridge=bridge,projection=projection_check)))
print('PASS independent review, ordinal87, reviewed role projection;16 substantive units,0 protected source credit')
