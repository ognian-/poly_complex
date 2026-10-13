"""Seal exact v3 continuity roles after the independently reviewed two-pair closure.

The packet uses the supported v2 contract. V1 remains historical; the unsealed
v2 role draft is explicitly rejected for its opening/successor count naming.
No authoritative record, ledger, atlas, grammar or git state is mutated.
"""
from common_v1 import *
M=read(OUT/'current-role-map-v3.json');V=M['current_roles']
validation=read(OUT/'validation-v3.json')
assert validation['status']=='PASS-ADVISORY' and validation['whole_binding_closures']==2
admission=read(M['binding_completion_admission'])
review=read(admission['independent_review'])
assert admission['selected_records']==review['selected_records']==M['root_selected']
assert admission['completed_bindings']==review['accepted_bindings']
assert review['status']=='PASS-ADVISORY' and review['independent_of_primary']
assert review['broad_parent_closures']==0 and len(review['accepted_bindings'])==2
prior_admission=read('campaign-code/theory397/admission-review/advisory-packet-v1.json')
assert prior_admission['status']=='PASS-ADVISORY'
assert prior_admission['root_selected']==read(OUT/'current-role-map-v1.json')['root_selected']
old=read(prior_admission['root_selected'])['records'];current=read(M['root_selected'])['records']
assert old[:30]==current[:30] and old[31:]==current[31:]
assert review['current_record_guard_accuracy'].startswith('PASS:')
rejected=read(OUT/'draft-v2-disposition-v1.json')
assert rejected['status']=='REJECTED-AS-CURRENT-PUBLICATION-INPUT'
assert all('-v3.'in p['path']for p in V.values())
B=read(V['complete_binding_supplement'])
assert len(B['rows'])==2290 and sum(len(r['all_context_indices'])for r in B['rows'])==B['active_contexts']==5213
assert B['completed_input_contexts']==94 and B['historical_contexts']==5307
assert B['successor_active_contexts']==5211 and B['successor_completed_inputs']==96
assert len(canonical(B))==validation['projected_compact_coverage_bytes']<100000000
life=read(V['local_debt_lifecycle']);assert len(life['completed_bindings'])==96
for p in read(OUT/'seal-v1.json')['files']:
 assert pin(p['path'])==p
for p in rejected['draft_files']:
 assert pin(p['path'])==p

eff=save('effort-accounting-v3.json',dict(schema='Theory397ContinuityEffort-v2',previous=pin(OUT/'effort-accounting-v1.json'),unit='Retrospective bounded research/implementation estimate, not wall time',total=36,protected=0,incremental_total=8,incremental_protected=0,details='Retain the prior28 continuity/original-mathematics estimate; eight additional units reconcile the independently proved narrow CM11 closure, exact source-interface obligations, all current selected views, completed/pending partition, successor source watches and actual closure/transition contracts. No independent paper-to-execution or duplicate reviewer proof credit is claimed.',automatic_promotions=0))
files=[pin(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name not in['manifest-v3.json','advisory-packet-v3.json','seal-v3.json']]
manifest=save('manifest-v3.json',dict(schema='Theory397ContinuityManifest-v2',previous_seal=pin(OUT/'seal-v1.json'),rejected_unsealed_draft=pin(OUT/'draft-v2-disposition-v1.json'),files=files,automatic_promotions=0))
roles={k:V[k]for k in['complete_binding_supplement','residual_decisions','residual_handoff','local_debt_lifecycle','successor_test_portfolio','current_parent_passes','source_followups','source_action_addenda','successor_preservation']}
packet=dict(schema='Theory397ContinuityFinalAdvisory-v2',status='PASS-ADVISORY',root_selected=M['root_selected'],**roles,
 validation=pin(OUT/'validation-v3.json'),binding_completion_admission=M['binding_completion_admission'],
 independent_literal_discharge_review=admission['independent_review'],
 root_literal_adjudication=pin('campaign-code/theory397/root/cm11-literal-adjudication-v1.md'),
 previous_global_record_admission=pin('campaign-code/theory397/admission-review/advisory-packet-v1.json'),
 current_record31_guard_review=review['current_record_guard_review'],
 previous_sealed_advisory=pin(OUT/'advisory-packet-v1.json'),
 rejected_unsealed_v2_draft=pin(OUT/'draft-v2-disposition-v1.json'),
 current_qualification_delta_audit=pin(OUT/'qualification-delta-audit-v3.json'),
 new_discovery_handoff=V['new_discovery_handoff'],inherited_discovery_complete_consumers=V['inherited_discovery_complete_consumers'],
 current_binding_probes=V['current_binding_probes'],current_donor_decisions=pin(OUT/'reviewed-donor-guard-decisions-v3.json'),
 current_role_map=pin(OUT/'current-role-map-v3.json'),full_parent_resolution=pin(OUT/'full-parent-resolution-audit-v1.json'),
 literal_question_freeze=pin(OUT/'question-freeze-v1.json'),post_discovery_feedback=pin(OUT/'post-discovery-question-feedback-v3.json'),
 manifest=manifest,effort=eff,assembler=pin(OUT/'assemble_final_v3.py'),
 exact_closure_view_qualifier=pin(OUT/'closure_views_v3.py'),validator=pin(OUT/'validate_final_v3.py'),
 source_counts=dict(literal=46,inherited_supplemental=23,new_supplemental=2,total_supplemental=25),
 successor_tests=74,new_discovery_questions=51,current_discovery_consumer_pairs=287,
 inherited_discovery_groups=30,inherited_discovery_consumer_pairs=189,older_inherited_discovery_groups=4,older_inherited_consumer_pairs=77,
 discovery_universe_audit=pin(OUT/'discovery-universe-audit-v3.json'),
 current_mathematical_association_bindings=2277,current_source_policy_bindings=13,
 all_current_binding_investigations=2290,all_historical_contexts=5307,
 opening_active_contexts=5213,opening_completed_inputs=94,
 successor_pending_bindings=2288,successor_pending_facets=555,successor_active_contexts=5211,successor_completed_inputs=96,
 new_whole_binding_closures=2,new_exact_local_discharges=2,broad_parent_closures=0,
 independent_binding_experiment_claims=0,automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,
 qualification_precedence='Current root-selected v2 statements and exact reviews are operative. The root-admitted original CM11 good-prime/saturated-stabilizer predicate is complete for exactly two bindings on p23/67, while both broad parents and separate crystalline, integral and characteristic-zero target debts remain open. Full2290-row coverage retains opening context counts; separate successor fields describe the exact2288-row pending projection. Original literal predicates, source prefixes and sealed v1 history remain unchanged. Draft v2 roles must not be installed.',
 new_receiver_math=pin(OUT/'sl2-pf-current-feedback-v2.json'))
ap=save('advisory-packet-v3.json',packet)
save('seal-v3.json',dict(schema='Theory397ContinuitySeal-v2',previous=pin(OUT/'seal-v1.json'),packet=ap,
 files=[pin(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-v3.json'],automatic_promotions=0))
print('Sealed',ap)
print('Opening investigations2290 / contexts5213 + completed94 = history5307; successor pending2288 / facets555 / active5211 / completed96.')
