"""Seal independently reviewed advice, never root admission."""
from independent_checks_v1 import *

mapping=pin(RT/'publication-role-map-v2.json')
common=dict(automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,status='PASS-ADVISORY')
qualification=save('terminal-authority-qualification-v1.json',dict(schema='Theory416TrajectoryTerminalAuthorityQualification-v1',**common,
    sealed_evaluation=pin('campaign-code/theory416/trajectory/evaluation-v2.json'),
    sealed_canonical=pin('campaign-code/theory416/trajectory/canonical-trajectories-v2.json.gz'),
    field='authority_after',sealed_value='runtime-checked-instance',sealed_records_modified=False,
    mapping={
        'validated':'Checked receiver-local result only; source and mathematical authority remain separate and root adjudication is required.',
        'useful-partial':'Only the actually executed and checked retained subconstruction/data; no completed target construction.',
        'invalid':'Guard-rejection receipt only; no constructed-instance authority.',
        'bounded-no-path':'Bounded abstention under frozen visible action slice and budget; no constructed-instance authority or impossibility claim.'},
    affected_nonvalidated_traces=58,all_72_traces_retain_automatic_promotions_zero=True,
    reopening='Restore a missing typed action/producer or change a justified guard/budget and rerun the affected receiver.'))
native=save('independent-native-review-v1.json',dict(schema='Theory416IndependentNativeReview-v1',**common,
    component=pin(RT/'native_component_v1.py'),accounted_recorder=pin(RT/'recorder_accounted_v1.py'),
    native_checks=pin(D/'native-checks-v1.json'),derivation=pin(D/'review-v1.md'),
    conclusion='Two guarded callbacks compose an actually resumed fixed-table product with an actual principal114 function power. No new geometric direction or generic AST interpretation.',
    mathematical_dependency='Root marking/principal mathematics must be independently admitted; this review checks runtime transfer and composition, not all K3 derivations.',
    local_supporting_counts=dict(rules=24,interfaces=33),inherited_public_union=dict(rules=432,interfaces=441),
    conditional_new_union=dict(rules=434,interfaces=442),new_rules=2,new_interfaces=1,
    source_cost_units_distinct=True,coefficient_bound_preserved=True,raw_product_injection_refused=True,
    no_automatic_promotion=True))
admission=save('independent-native-review-admission-v1.json',dict(schema='Theory416IndependentNativeAdmissionReview-v1',**common,
    router=pin(RT/'current_atlas_search_416.py'),candidate_admission=pin(RT/'native/candidate-admission-v2.json'),
    actual_private_router=pin(D/'executions/private-router-fresh.json.gz'),
    public_candidate_refusal=pin(D/'public-candidate-refusal-v1.json'),
    fresh_admission_guards=pin(D/'admission-checks-v1.json'),
    inherited_route=pin(D/'inherited-info-v1.json.gz'),
    conclusion='Candidate route works privately and is refused publicly. Exact dependencies and contract mutations are rejected. Existing routes delegate unchanged.',
    public_installation_performed=False,post_installation_public_validation_required=True,
    required_final_component_byte_identity=pin(RT/'native_component_v1.py'),
    current_snapshot_checks_not_atomic_or_permanent_ABA=True))
effort=save('effort-v1.json',dict(schema='Theory416IndependentRuntimeReviewEffort-v1',actual_total=24,actual_protected=0,
    unit='Estimated substantive task units, not elapsed time or file count.',automatic_promotions=0,
    rows=[dict(task='Implementation and mathematical boundary review',total_units=8,protected_source_to_execution_units=0),
          dict(task='Independent changed and hostile execution',total_units=8,protected_source_to_execution_units=0),
          dict(task='Trajectory and dependency analysis',total_units=5,protected_source_to_execution_units=0),
          dict(task='Admission and count integration',total_units=3,protected_source_to_execution_units=0)],
    source_credit='Direct review of inherited source transfer earns no new implementation credit.'))
roles=save('publication-role-map-v1.json',dict(schema='Theory416IndependentRuntimePublicationRoleMap-v1',**common,
    reviewed_primary_role_map=mapping,primary_role_map_adoption_unchanged=True,
    suggested_distinct_native_review_roles=dict(mathematical_review=pin(D/'review-v1.md'),runtime_review=native,public_router_review=admission),
    mathematical_role_scope='Composition argument only; root should separately bind accepted principal114/K3 mathematics.',
    required_trajectory_qualification=qualification))
advisory=save('advisory-review-v1.json',dict(schema='Theory416IndependentRuntimeAdvisory-v1',**common,
    reviewed_publication_role_map=mapping,reviewed_primary_advisory=pin(RT/'advisory-packet-v2.json'),
    reviewed_seal=pin(RT/'seal-v1.json'),receipt_integrity=pin(D/'receipt-integrity-v1.json'),
    detached_checks=pin(D/'detached-checks-v1.json'),native_review=native,public_router_review=admission,
    derivation=pin(D/'review-v1.md'),publication_roles=roles,terminal_authority_qualification=qualification,effort=effort,
    new_service_count=5,inherited_service_count=270,total_service_count=275,new_native_rules=2,new_native_interfaces=1,
    native_public_union_after_root_admission=[434,442],training_effective_sample_size=0,readiness_gate=False,
    accepted_with_qualifications=['Terminal-class mapping overrides blanket authority_after labels.','Current pins do not certify atomic snapshots or permanent ABA history.','Public post-installation checks remain required.','Principal and pencil geometry require root mathematical admission.'],
    mathematical_failure_found=False,producer_code_modified=False,public_admission_performed=False,
    recommended_decision='Adopt reviewed five-service packet and two-rule native component with stated qualifications and root-only admission.'))
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file() and '__pycache__' not in p.parts and p.name!='seal-v1.json']
save('seal-v1.json',dict(schema='Theory416IndependentRuntimeReviewSeal-v1',**common,files=files,
    advisory=advisory,authoritative_edits=0,producer_files_modified=0,all_files_below_100000000=all(x['bytes']<100000000 for x in files)))
print('SEALED',len(files),'files',advisory)
