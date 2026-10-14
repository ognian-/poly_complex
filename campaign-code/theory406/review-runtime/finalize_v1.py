"""Validate detached evidence with the exact406 publication bridge, then seal."""
from support_v1 import *

bridge=loadmodule('campaign-code/theory406/publication-prep/publication_evidence_v1.py','t406_publication_evidence_review')
reader=lambda path:read(R/path)
t=read('trajectory/evaluation-v1.json')
check=bridge.trajectory_v2_check(t,reader,pin)
roles={k:pin(path)for k,path in bridge.ROLES.items()if k not in('root_contracts',)}
view,runtime,checked=bridge.trajectory_publication_view(reader,pin,dict(roles=roles))
need(check==checked,'Publication trajectory bridge mismatch')
review=read('review-v1.json');contracts=read('candidate-service-contract-proposals-v1.json');reg=read('proposed-service-registry-v1.json');old=json.loads(core.read_pin(read(R/CFG)['checked_source_services']['manifest']))
need(review['schema']=='Theory406CandidateRuntimeAdmissionReview-v1'and review['status']=='PASS','Runtime compatibility')
need(len(contracts['services'])==review['new_services']==4 and reg['services'][:225]==old['services']and reg['services'][225:]==contracts['services'],'Exact service prefix/suffix')
need(read('runtime-literal-coverage-v1.json')['bindings']==23 and len(read('source-consumer-passes-v1.json')['rows'])==3 and len(read('discovery-consumer-passes-v1.json')['rows'])==2,'Complete23/3/2 scope')
for obj in(review,contracts,read('native-api-review-v1.json')):bridge.pin_tree(obj,pin)
save('publication-compatibility-v1.json',dict(schema='Theory406RuntimePublicationCompatibility-v1',status='PASS',automatic_promotions=0,implementation=pin('campaign-code/theory406/publication-prep/publication_evidence_v1.py'),runtime_review=pin(D/'review-v1.json'),trajectory_checks=check,qualified_runtime_counts=runtime,exact_inherited_prefix=225,new_service_suffix=4,continuity_counts=dict(bindings=23,source_consumers=3,discovery_consumers=2),root_adoption_simulated=False,public_admission=False,scope='Exact406 trajectory_v2_check and trajectory_publication_view evaluated against detached explicit role pins. Runtime exact schema/count/prefix/suffix and pin tree checked. Root service adoption/public activation remain later dependent work.'))
rawsave('manual-suggestions-v1.md',b'''Theory406 proposed public service recipes after root activation:

python3 -B apoly/checked_source_service_qualified.py execute t406-original-seven-rule-count-recorder --input campaign-code/theory406/review-runtime/service-inputs/recorder-positive.json
python3 -B apoly/checked_source_service_qualified.py execute t406-actual-AF-cyclic-expectation-repair --input campaign-code/theory406/review-runtime/service-inputs/af-positive.json
python3 -B apoly/checked_source_service_qualified.py execute t406-original-anti8-signed-divisor-constructor --input campaign-code/theory406/review-runtime/service-inputs/anti-partial.json
python3 -B apoly/checked_source_service_qualified.py execute t406-hermitian-triple-v1 --input campaign-code/theory406/review-runtime/service-inputs/hermitian-partial.json

Inspect dispatcher and nested output. Anti PASS certifies the projected class;
complete_requested_class=false preserves a nonzero invariant remainder.
Hermitian rank5 gives a matrix without an odd-degree certificate, and does not
exclude an even-degree isogeny. The recorder uses the actual general finite
seven-rule table; numeric radix geometry, physical force/clock and tape rational
normalization remain. AF repairs stored transitions1..3 only. These are strict
separately callable services with no native ports. Exact schemas reject missing,
unknown, duplicate, nonfinite and out-of-range inputs; dependency changes fail.

The fourth explicit residual routing contract is campaign-local. Its ten frozen
cases compare two full scans at equal counted five-field/UTF8-byte primitives.
This is not public free-text inference or a ranking speedup. Historical405 public
validation is consumed as an input. Fresh406 public recipes must run only after
root activation; none of this detached review claims that validation.

The trajectory lane evaluates36states/72traces with40actual checker calls and
four executed mathematical families. Shared conic data is one family. Typed
temporal225-service and whole-declared-lineage masks give bounded abstention;
training ESS0, no model or readiness gain, no reinforcement training.
''')
save('effort-v1.json',dict(schema='Theory406RuntimeEffort-v1',automatic_promotions=0,substantive_units=8,protected_source_implementation_units=0,unit='Estimated normalized substantive runtime/research engineering blocks, not elapsed time.',exclusions=['Administrative serialization','Old405 public checks','Unchanged source replay','Co-consumption of already reviewed papers','Duplicated conic companions'],source_execution_credit=0))
files=[pin(path)for path in sorted(D.rglob('*'))if path.is_file()and path.name not in('seal-runtime-v1.json','advisory-v1.json')and'__pycache__'not in path.parts]
seal=save('seal-runtime-v1.json',dict(schema='Theory406RuntimeEvidenceSeal-v1',automatic_promotions=0,root_adjudicated=False,file_count=len(files),files=files,authority='Advisory detached code/evidence only; no public configuration,atlas,grammar or admission writes.',source_execution_credit=0))
advice=dict(schema='Theory406RuntimeAdvisory-v1',status='SEALED-ADVISORY',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,public_admission_performed=False,review=pin(D/'review-v1.json'),proposed_records=pin(D/'proposed-records-v1.json'),contracts=pin(D/'candidate-service-contract-proposals-v1.json'),proposed_registry=pin(D/'proposed-service-registry-v1.json'),native_api_review=pin(D/'native-api-review-v1.json'),trajectory_evaluation=pin(D/'trajectory/evaluation-v1.json'),trajectory_model_card=pin(D/'trajectory/model-card-v1.json'),trajectory_publication_qualification=pin(D/'trajectory/publication-qualification-v1.json'),trajectory_scope=pin(D/'trajectory/scope-qualification-v1.json'),canonical_trajectories=pin(D/'trajectory/canonical-trajectories-v1.json.gz'),conditioned_halo=pin(D/'conditioned-halo-v1.json'),literal_coverage=pin(D/'runtime-literal-coverage-v1.json'),source_consumers=pin(D/'source-consumer-passes-v1.json'),discovery_consumers=pin(D/'discovery-consumer-passes-v1.json'),discovery_feedback=pin(D/'discovery-feedback-v1.json'),independent_router_review=pin(D/'router-independent-review-v1.json'),publication_compatibility=pin(D/'publication-compatibility-v1.json'),manual_suggestions=pin(D/'manual-suggestions-v1.md'),effort=read('effort-v1.json'),seal=seal,lane_semantics=dict(research87='Fourth exact contract; independent10case reconstruction,4routes6abstentions per equal field/byte policy; prior405 public checks consumed without replay.',runtime='Four strict candidates with unchanged225 inherited rows; finite parser/receiver, validpartial and copied dependency controls.',native='Six fresh changed inherited Euler probes; blind406 Source-interface sentinels consumed. Zero new rules/interfaces;15hardgates open.',trajectory='72traces/36states/40calls/four executed families; conic companions grouped; equal checker and instrumented policy-scan costs, no cross-family primitive/wall-time gain; ESS0.'),later_required='Root adopts exact revisions, activates406, then fresh actual public/manual/service checks. These dependent checks are not claimed here.')
save('advisory-v1.json',advice)
print('SEALED',len(files),'files; exact406 publication trajectory bridge PASS')
