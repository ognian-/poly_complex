"""Seal fresh runtime and trajectory advisory after actual public tests."""
import hashlib,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;raw=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def read(p):return json.loads((HERE/p).read_text())
def write(p,d):
 p=HERE/p;assert not p.exists();p.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')
q=read('case-freeze-v1.json');public=read('public-installation/receipt-v1.json');examples=read('public-installation/advertised-examples-v1.json');ev=read('trajectory/evaluation-v1.json');wr=read('wrapper-review-v1.json')
assert public['status']==examples['status']==ev['status']==wr['status']=='PASS'
native=['apoly/checked_source_service.py','apoly/policy_bound_search.py','apoly/theory368_search.py']
for p in native:assert subprocess.check_output(['git','show',q['repository_commit']+':'+p],cwd=ROOT)==(ROOT/p).read_bytes()
review=dict(schema='Theory381IndependentRuntimeReview-v1',status='PASS',authority='Independent bounded runtime advisory; root alone admits mathematics and atlas changes',automatic_promotions=0,
 baseline=q['campaign_baseline'],reviewed_current_search=q['current_search'],configuration=public['configuration'],registry=public['registry'],root_admission=public['root_admission'],
 environments=[pin('campaign-code/theory381/root/python-environment-v1.json'),pin('campaign-code/theory381/root/sage-environment-v1.json')],
 wrappers=dict(review=pin(HERE/'wrapper-review-v1.json'),all_eight_dependency_schema_and_byte_budgets_reviewed=True,original_sealed_implementations_preserved=True),
 public_installation=pin(HERE/'public-installation/receipt-v1.json'),advertised_examples=pin(HERE/'public-installation/advertised-examples-v1.json'),trajectory_evaluation=pin(HERE/'trajectory/evaluation-v1.json'),
 actual_public_invocations=public['actual_new_service_invocations']+examples['invocations'],new_services_tested=8,all_services_discovered=32,inherited_service_records_unchanged=24,inherited_service_replays=0,
 all_new_positive_changed_hostile_cases_pass=True,explicit_partial_guards=ev['useful_partial_constructions'],exact_negative_certificates='Joint marked flags: independent mod8 dual row annihilates system with right-side residue4; checked negative is distinct from rejected input',
 finite_budgets={r['service']:r['resource_review']for r in wr['services']},dependency_pins_verified=True,
 adapter_repair='Fresh prospective source audit caught missing typed schema and unsupported rejection status in CM11 v2 direct entrypoints; append-only root v3 adapter preserves mathematical kernels, strips exact schema only, adds declared output schema and recognized rejection status. Public dispatcher unchanged.',
 read_only_boundary=dict(source_inspection='Checker bodies read supplied input and pinned dependencies; no authoritative write operation',observed_flags='Public invocations report atlas_mutated=false, native_source_port=false, automatic_promotions=0',policy_pins='Registry, admission, config, dispatcher, implementation and evidence pins unchanged',filesystem_monitoring_claimed=False),
 unchanged_native_runtime=dict(rules=427,interfaces=439,new_rules=0,new_interfaces=0,old_native_port_promotions=0,files_byte_identical_to_baseline=[pin(p)for p in native],selector_replay=False,reason='No changed native dependency justifies old empty-given selector replay'),
 trajectory_summary=dict(raw_cases=ev['raw_case_count'],raw_traces=ev['raw_trace_count'],canonical_cases=ev['canonical_execution_count'],service_interfaces=8,mathematical_service_families=ev['canonical_mathematical_families'],trained_model=False,training_effective_sample_size=0,learned_ranking_gain_claimed=False,temporal_holdout='UNSCORED: no trained policy',whole_lineage_holdout='UNSCORED: variants and CM11/root shared-family grouping',readiness=False),
 unresolved_debt=['Separately callable services supply no unsupplied native geometric constructor or composition','CM11 local divisor/cochain and coefficient flags do not provide a global physical marking, arbitrary Nygaard origin or Hodge surface H1 producer','Gamma output has coupling and failure bounds under ideal independent fair bits; seeded execution does not certify randomness or exact law conditioned on success','SL3 rational flags do not construct an extended Bruhat-Tits framing or identify original Work2 group','Damped Gram enclosures do not provide undamped moments or Fox-H parameters','No learned ranking or holdout-generalization conclusion'],
 recurrent_lane_receipt=dict(runtime_and_trajectory='Fresh frozen cases, two equal-budget symbolic policies, actual public dispatch and canonical export ran',blind_benchmark='Parent separately froze blind sentinel packet; runtime role is conditioned',corpus='No new literature assertion or mirror mutation in runtime role',training_and_RL='Not run: readiness false, no trained model',inherited_service_and_old_native_selector_replays='Intentional no-op: old records/dependencies unchanged',literal_current_manual='Runs after maintained aliases publication and explicit repository quiet window; separate append-only receipt'))
write('review-v1.json',review)
files=sorted(p for p in HERE.rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.name!='seal-v1.json')
write('seal-v1.json',dict(schema='Theory381RuntimeReviewSeal-v1',status='SEALED',files=[pin(p)for p in files],file_count=len(files),automatic_promotions=0,authority='Append-only advisory snapshot; later literal manual checks append distinct evidence.'))
print(json.dumps(dict(status='PASS',public_invocations=review['actual_public_invocations'],files=len(files))))
