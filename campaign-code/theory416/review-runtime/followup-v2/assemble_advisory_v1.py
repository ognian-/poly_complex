from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from independent_checks_v1 import *

common=dict(status='PASS-ADVISORY',independent_of_primary=True,root_adjudicated=False,automatic_promotions=0)
mapping=pin(RT/'publication-role-map-v3.json')
assert mapping['sha256']=='d39970c10eb5c4062b8c760cd83e60a718976ff696367c26ee18e24f7b576eec'
effort=save('effort-v2.json',dict(schema='Theory416IndependentRuntimeReviewEffort-v2',actual_total=9,actual_protected=0,
    incremental_followup_only=True,previous_effort=pin(D/'effort-v1.json'),cumulative_total=33,cumulative_protected=0,
    unit='Estimated substantive task units, not elapsed time, file count or test volume.',automatic_promotions=0,
    rows=[dict(task='New policy wrapper code and bounded routes',total_units=4,protected_source_to_execution_units=0),
          dict(task='Sixth service adapter and actual backend',total_units=3,protected_source_to_execution_units=0),
          dict(task='Exact metadata projection and publication compatibility',total_units=2,protected_source_to_execution_units=0)]))
advisory=save('advisory-review-v2.json',dict(schema='Theory416IndependentRuntimeAdvisory-v2',**common,
    reviewed_publication_role_map=mapping,reviewed_primary_advisory=pin(RT/'advisory-packet-v3.json'),
    reviewed_seal=pin(RT/'seal-v3.json'),prior_review=pin(D/'advisory-review-v1.json'),prior_review_seal=pin(D/'seal-v1.json'),
    exact_projection_review=pin(D/'followup-v2/projection-audit-v1.json'),
    policy_wrapper_review=pin(D/'followup-v2/policy-wrapper-review-v1.json'),
    sixth_service_review=pin(D/'followup-v2/witt-service-review-v1.json'),
    sixth_service_mathematics=pin('campaign-code/theory416/review-integral/witt-execution/adjudication-v1.json'),
    derivation=pin(D/'followup-v2/review-v1.md'),incremental_effort=effort,
    native_review=pin(D/'independent-native-review-v1.json'),
    public_router_review=pin(D/'independent-native-review-admission-v1.json'),
    terminal_authority_qualification=pin(D/'terminal-authority-qualification-v1.json'),
    new_service_count=6,inherited_service_count=270,total_service_count=276,
    sixth_service_id='t416-witt-fvr-finite-q1-checked-v3',new_native_rules=2,new_native_interfaces=1,
    additional_native_rules_from_this_followup=0,additional_native_interfaces_from_this_followup=0,
    native_public_union_after_root_admission=[434,442],frozen_raw_policy_traces=72,canonical_policy_cases=36,
    training_effective_sample_size=0,readiness_gate=False,service_schema_compatible=True,
    public_configuration_activated_by_reviewer=False,full_postactivation_wrapper_checks_pending=True,
    accepted_with_qualifications=['Sealed v1 review remains operative for the first five services and native mathematics.',
        'Witt service is finite t-free q1 and separately callable; no native or full/derived/solid promotion.',
        'V3 authority labels now apply the independently reviewed terminal mapping; all original execution fields remain unchanged.',
        'The sixth service adds no samples to the frozen trajectory experiment.',
        'Bounded installed-router and dispatch checks pass; full public policy prepare/run checks follow activation.'],
    recommended_decision='Adopt exact v3 runtime map and six service contracts with inherited and followup qualifications; retain root-only publication authority.'))
old={r['path']for r in load(D/'seal-v1.json')['files']}
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and '__pycache__'not in p.parts and str(p.relative_to(ROOT))not in old and p.name not in ['seal-v1.json','seal-v2.json']]
save('seal-v2.json',dict(schema='Theory416IndependentRuntimeFollowupSeal-v1',**common,prior_seal=pin(D/'seal-v1.json'),
    files=files,advisory=advisory,authoritative_edits=0,producer_files_modified=0,all_files_below_100000000=all(r['bytes']<100000000 for r in files)))
print('SEALED FOLLOWUP',len(files),advisory)
