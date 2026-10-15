"""Freeze independent review evidence; no root authority or publication action."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json
R=Path.cwd();O=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def out(name,x):(O/name).write_text(json.dumps(x,indent=2)+'\n')
fixed={
 'campaign-code/theory415/runtime/advisory-packet-v1.json':'3ab3a11928375ee1086d70f552280e2227888e64450f2fb93d057c8078a23916',
 'campaign-code/theory415/runtime/seal-v1.json':'1163e31441a9c338e48360a082eea3b3ddde199ece551b6b127d297ad744c401',
 'campaign-code/theory415/runtime/publication-role-map-v1.json':'2019133afbd9597e231618beade184bc95bc9edbdd6fe3f368e69a778cc98f91',
 'campaign-code/theory415/publication-engineering/native-extension/installation-manifest-v1.json':'13df00f2dc721993cc9a4fad93b8274f9b9f8b44d953be889f705095bb81f268',
 'campaign-code/theory415/publication-engineering/native-extension/seal-v1.json':'79d7b4c2f8f110c7513805efcda328c5e77dc444341b3ea3856d5be350371acb',
 'campaign-code/theory415/publication-engineering/native-extension/followup/policy-installation-proposal-v1.json':'ae045a2bc75afe6b92412b65dac097abfc3be9151118c0790ac7eeac311dc49b',
 'campaign-code/theory415/publication-engineering/native-extension/followup/seal-v1.json':'cc709e3fe635501133435e4027ae990e083da36e3f7829169ed73868725f5a18'}
for p,h in fixed.items():assert pin(p)['sha256']==h,p
primary_count=0
for p in fixed:
 if p.endswith('seal-v1.json'):
  for row in read(p)['files']:
   assert pin(row['path'])==row,row['path'];primary_count+=1
repairpath='campaign-code/theory415/publication-engineering/native-extension/followup/policy-installation-proposal-v1.json'
repair=read(repairpath)
virtual={row['target']:dict(pin(row['source']['path']),path=row['target'])for row in repair['copy_exact_bytes']}
for row in repair['dependencies']:assert virtual.get(row['path'],pin(row['path'])if(R/row['path']).exists()else None)==row,row['path']
for n in ['changed-wrapper-results-v1.json','native-changed-results-v1.json','adapter-trajectory-results-v1.json','isolated-policy-results-v1.json','repaired-policy-adapter-results-v1.json']:
 assert read(str((O/n).relative_to(R)))['status']=='PASS',n
out('effort-addendum-v3.json',dict(schema='Theory415IndependentRuntimeReviewEffortAddendum-v3',status='RETROSPECTIVE-FINAL-PREPUBLICATION-ESTIMATE',prior_cumulative_substantive_effort_units=48,additional_substantive_effort_units=2,cumulative_substantive_effort_units=50,additional_work='Actual isolated repair-installer guard previews and changed-policy publication-adapter dependency projection review.',paper_to_execution_units=0,protected_source_implementation_units=0,administration_pin_serialization_and_unchanged_replay_units=0,units_are_estimates_not_wallclock_or_tokens=True,units_not_derived_from_case_counts=True,not_included='Future activated public tests; earlier geometry review48. Cumulative50 includes runtime v1 38 and v2 additional10; do not count addenda cumulatively again.',automatic_promotions=0))
conditions=[
 'Record87 is receiver-local computational/runtime evidence. Its written record remains nonnative; the seven checked services and separate2-rule/1-interface component require distinct root admissions.',
 'Use the exact reviewed policy repair, not sealed v1 launcher. Fixed c2 engine identity and canonical admitted_recorder_principal415 module are unchanged; systemPython/live current-policy and inherited389/Sage/historical-view routes remain explicit.',
 'Preserve failed old launch and config-prefix findings as superseded proposal evidence. Old private tests and canonical traces do not establish a successful old public policy route.',
 'Root must install/adopt separately and then run actual current public positive/changed/partial/hostile CLI, inherited Source/Euler and info/retrieval checks. Isolated synthetic authority fixtures are not public admission.',
 'Keep all full60/rank42 versus catalog192/rank90 receiver distinctions, coefficient-place/support/multiplicity guards and unresolved original312/fullNS18/original134 marking obligations.',
 'A zero-class catalog divisor outside the generated recipe lattice is unconstructed, not nonprincipal. A nonrelation principal seed remains invalid even at zero scalar.',
 'No raw product, partial, derived recipe or Source cast may feed the native component. Coefficient overflow and insufficient local/global budgets cannot yield a completed principal certificate.',
 'Two native callbacks are distinct from source transitions, seven-rule recorder transitions and principal-constructor attempts. Safe continuation and general typed AST composition remain open.',
 '263 exact inherited service rows plus7 equals270. Source427/439 plus preserved Euler3/1 plus separately admitted new2/1 equals432/441; local native24/33 and Euler25/33 are not aggregate counts.',
 'Canonical90 traces represent45 states under2 full-scan policies;24 callbacks each,48 total. Native API17 private callbacks are a different observation set. Three coarse ancestry groups do not establish full historical independence.',
 'Only instrumented binary/native families justify their complete source/recorder counters. Other families have matched callback budgets and output digests; empty primitive maps are unmeasured, and feature byte counts are not memory-read instrumentation.',
 'TrainingESS0, closed readiness/RL gate, no learned-policy benefit, no independent discovery from contract-conditioned retrieval and automatic_promotions genuine integer0 remain explicit.',
 'Dependencies checked before/after and verified-entrypoint compilation do not establish atomic transitive snapshots, ABA detection or proof-equivalent concurrent caching.',
 'All exact role owners and original authored trace paths remain; no copied evidence supplies a missing runtime role. Root is the only authority to adjudicate/admit.',
 'The repair installer alone accepts booleanFalse for review automatic_promotions because it checks equality with0. The actual admitted independent review must contain genuine int0, verified by root and the original strict publication adapter; no generic strictness claim for that one predicate.',
 'No global geometric theorem, original marking, Hodge closure, infinite randomness law or physical-clock identification follows from these runtime results.'
]
packet=dict(schema='Theory415IndependentRuntimeAdvisoryReview-v1',status='PASS-ADVISORY',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,
 created_utc=datetime.now(timezone.utc).isoformat(),supported_record_ordinals=[87],supported_record_ids=['t415-discussion-source-execution-and-retrieval'],authority='Independent skeptical runtime/publication-adapter review with changed exact and hostile actual execution; root adjudication and live public activation gates remain.',
 reviewed_publication_role_map=pin('campaign-code/theory415/runtime/publication-role-map-v1.json'),reviewed_adapter_manifest=pin('campaign-code/theory415/publication-engineering/native-extension/installation-manifest-v1.json'),reviewed_policy_repair_proposal=pin(repairpath),
 primary_pins=[pin(p)for p in fixed],primary_sealed_file_pins_rechecked=primary_count,primary_pin_audit=pin(O/'primary-pin-audit-v1.json'),
 mathematical_review_packets=[pin('campaign-code/theory415/'+d+'/advisory-packet-v1.json')for d in ['review-geometry-marking','review-integral','review-analytic']],
 full_arguments=pin(O/'review-arguments-v1.md'),conditions=conditions,
 independent_checks=[pin(O/n)for n in ['changed-wrapper-results-v1.json','native-changed-results-v1.json','adapter-trajectory-results-v1.json','isolated-policy-results-v1.json','repair-installer-results-v1.json','repaired-policy-adapter-results-v1.json']],
 preserved_actual_findings=[pin(O/'interpreter-contract-failure-v1.json'),pin(O/'policy-configuration-override-failure-v1.json')],
 checked_summary=dict(changed_hostile_detached_CLI=23,changed_native_cases=7,native_hostile_guards=11,original_adapter_hostile_guards=16,actual_isolated_policy_CLI=21,actual_isolated_installer_previews=12,changed_policy_adapter_hostile_guards=12,canonical_states=45,canonical_projection_traces=90,exact_inherited_services=263,new_detached_services=7,total_proposed_services=270,new_native_component_rules=2,new_native_component_interfaces=1,aggregate_rules_after_root_admission=432,aggregate_interfaces_after_root_admission=441,source_implementations_changed=0),
 literal_completion=dict(local_private_runtime_integration='supported with explicit receiver guards',original_whole_bindings_closed=0,broad_parents_closed=0,public_admission_performed=False,actual_live_public_tests='pending root installation/activation'),
 primary_bytes_changed=False,live_files_installed=False,atlas_or_grammar_mutated=False,formal_Lean_claimed=False,source_execution_credit=0,effort=pin(O/'effort-addendum-v3.json'))
out('advisory-review-v1.json',packet)
files=[pin(p)for p in sorted(O.iterdir())if p.is_file()and p.name!='seal-v1.json']
assert all(p['bytes']<100_000_000 for p in files)
out('seal-v1.json',dict(schema='Theory415IndependentRuntimeReviewSeal-v1',status='SEALED-ADVISORY',files=files,file_count=len(files),all_files_below_100MB=True,root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(advisory=pin(O/'advisory-review-v1.json'),seal=pin(O/'seal-v1.json'),files=len(files)),indent=2))
