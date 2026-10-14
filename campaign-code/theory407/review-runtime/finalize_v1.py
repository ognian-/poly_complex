"""Validate detached evidence with the exact407 publication bridge, then seal."""
from support_v1 import *

bridge=loadmodule('campaign-code/theory407/publication-prep/publication_evidence_v1.py','t407_publication_evidence_review')
reader=lambda path:read(R/path)
t=read('trajectory/evaluation-v1.json')
check=bridge.trajectory_v2_check(t,reader,pin)
roles={k:pin(path)for k,path in bridge.ROLES.items()if k not in('root_contracts',)}
view,runtime,checked=bridge.trajectory_publication_view(reader,pin,dict(roles=roles))
need(check==checked,'Publication trajectory bridge mismatch')
review=read('review-v1.json');contracts=read('candidate-service-contract-proposals-v1.json');reg=read('proposed-service-registry-v1.json');old=json.loads(core.read_pin(read(R/CFG)['checked_source_services']['manifest']))
need(review['schema']=='Theory407CandidateRuntimeAdmissionReview-v1'and review['status']=='PASS','Runtime compatibility')
need(len(contracts['services'])==review['new_services']==4 and reg['services'][:229]==old['services']and reg['services'][229:]==contracts['services'],'Exact service prefix/suffix')
need(read('runtime-literal-coverage-v1.json')['bindings']==23 and len(read('source-consumer-passes-v1.json')['rows'])==3 and len(read('discovery-consumer-passes-v1.json')['rows'])==2,'Complete23/3/2 scope')
for obj in(review,contracts,read('native-api-review-v1.json')):bridge.pin_tree(obj,pin)
save('publication-compatibility-v1.json',dict(schema='Theory407RuntimePublicationCompatibility-v1',status='PASS',automatic_promotions=0,implementation=pin('campaign-code/theory407/publication-prep/publication_evidence_v1.py'),runtime_review=pin(D/'review-v1.json'),trajectory_checks=check,qualified_runtime_counts=runtime,exact_inherited_prefix=229,new_service_suffix=4,continuity_counts=dict(bindings=23,source_consumers=3,discovery_consumers=2),root_adoption_simulated=False,public_admission=False,scope='Exact406 trajectory_v2_check and trajectory_publication_view evaluated against detached explicit role pins. Runtime exact schema/count/prefix/suffix and pin tree checked. Root service adoption/public activation remain later dependent work.'))
rawsave('manual-suggestions-v1.md',b'''After root activation, invoke the exact service IDs and inputs in
candidate-service-contract-proposals-v1.json through:

python3 -B apoly/checked_source_service_qualified.py execute SERVICE_ID --input PATH.json

The four IDs are t407-original-rational-pair-seven-rule-recorder,
t407-original-L81-geometric-jump, t407-original134-rational-cycle-constructor,
and t407-special82-signed-cycle-constructor. Their positive, changed and hostile
inputs are pinned in the contracts. Inspect the outer dispatcher and nested
output. Full134 rational Hodge40 is constructed in its explicitly extended
original marking; integral unimodular gluing, compatible families and historical
joint Hensel embeddings remain. Normalized82 is a distinct receiver, with two
centered CM columns still absent for its broader84 target. Rational tape pairs
have positive denominators without canonical gcd reduction. Geometric jump is
bounded, but it is not a smooth diffusion or an original force/clock adapter.

All services are separately callable and dependency-pinned. No new native port
is admitted. Special82 has an explicit strict dispatcher schema envelope that
calls the independently reviewed geometric checker after removing only schema.
The fifth residual contract is campaign-local, requiring supplied literal
receiver/operand/coefficient/missing-producer/capability fields. Its13 cases
and two full scans have equal checker and measured scan budgets; this is not
free-text receiver inference or a ranking speedup. The frozen grammar-key typo
is qualified: that key pins the manual, while canonical trajectories pin the
actual atlas and grammar.

Trajectory evaluation has36 states,72 traces and40 actual service calls across
four executed receiver families. Companions and policy twins are grouped.
Temporal229-action and whole-declared-lineage masks test availability, with
training ESS0 and no model, readiness gate or reinforcement training. These
are detached tests. Actual public/manual checks must follow root activation.
''')
save('effort-v1.json',dict(schema='Theory407RuntimeEffort-v1',automatic_promotions=0,substantive_units=8,protected_source_implementation_units=0,unit='Estimated normalized substantive runtime/research engineering blocks, not elapsed time.',exclusions=['Administrative serialization','Old405 public checks','Unchanged source replay','Co-consumption of already reviewed papers','Duplicated conic companions'],source_execution_credit=0))
files=[pin(path)for path in sorted(D.rglob('*'))if path.is_file()and path.name not in('seal-runtime-v1.json','advisory-v1.json')and'__pycache__'not in path.parts]
seal=save('seal-runtime-v1.json',dict(schema='Theory407RuntimeEvidenceSeal-v1',automatic_promotions=0,root_adjudicated=False,file_count=len(files),files=files,authority='Advisory detached code/evidence only; no public configuration,atlas,grammar or admission writes.',source_execution_credit=0))
advice=dict(schema='Theory407RuntimeAdvisory-v1',status='SEALED-ADVISORY',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,public_admission_performed=False,review=pin(D/'review-v1.json'),proposed_records=pin(D/'proposed-records-v1.json'),contracts=pin(D/'candidate-service-contract-proposals-v1.json'),proposed_registry=pin(D/'proposed-service-registry-v1.json'),native_api_review=pin(D/'native-api-review-v1.json'),trajectory_evaluation=pin(D/'trajectory/evaluation-v1.json'),trajectory_model_card=pin(D/'trajectory/model-card-v1.json'),trajectory_publication_qualification=pin(D/'trajectory/publication-qualification-v1.json'),trajectory_scope=pin(D/'trajectory/scope-qualification-v1.json'),canonical_trajectories=pin(D/'trajectory/canonical-trajectories-v1.json.gz'),conditioned_halo=pin(D/'conditioned-halo-v1.json'),literal_coverage=pin(D/'runtime-literal-coverage-v1.json'),source_consumers=pin(D/'source-consumer-passes-v1.json'),discovery_consumers=pin(D/'discovery-consumer-passes-v1.json'),discovery_feedback=pin(D/'discovery-feedback-v1.json'),independent_router_review=pin(D/'router-independent-review-v1.json'),publication_compatibility=pin(D/'publication-compatibility-v1.json'),manual_suggestions=pin(D/'manual-suggestions-v1.md'),effort=read('effort-v1.json'),seal=seal,lane_semantics=dict(research87='Fifth exact supplied contract; independent13case reconstruction,2complete checked instances,2checker rejections,5abstentions and4historical routes per policy;8actual checker calls total.',runtime='Four strict candidates with unchanged229 inherited rows;64 finite guards,51 copied pins,24 detached CLI malformed controls,4 direct dependency refusals.',native='Six fresh changed inherited Euler probes; blind406 Source-interface sentinels consumed. Zero new rules/interfaces;15hardgates open.',trajectory='72traces/36states/40calls/four executed families; conic companions grouped; equal checker and instrumented policy-scan costs, no cross-family primitive/wall-time gain; ESS0.'),later_required='Root adopts exact revisions, activates407, then fresh actual public/manual/service checks. These dependent checks are not claimed here.')
save('advisory-v1.json',advice)
print('SEALED',len(files),'files; exact407 publication trajectory bridge PASS')
