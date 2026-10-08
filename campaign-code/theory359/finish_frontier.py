"""One-shot root full-question handoff after actual watched runtime receipts exist."""
import json
from copy import deepcopy
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest(),bytes=(R/p).stat().st_size)
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
opening=read('campaign-code/theory359/execution-scope-v2.json');scope_id=opening['scope_id']
adjudication=read('theory359-commitment-adjudication-v2.json');rows={r['commitment_id']:r for r in adjudication['rows']}
root='campaign-code/theory359/review/runtime/'
required=[root+p for p in ['profiles-receipt.json','native-hostile-receipt.json','original-questions-receipt.json','current59-policy-receipt.json','conditioned-halo.json','manual-recipes-receipt.json','mechanism-receipt.json','revision-boundary-receipt.json']]
assert all((R/p).is_file()for p in required)
q=read(root+'original-questions-receipt.json');assert q['original_full_questions']==63
assert q['retained_exact_question_context'] and q['old46_registry_prefix_preserved_exact_bytes']
assert not q['all_parent_closures_claimed'] and not q['question_variants_replace_originals']
assert all(x['root_context_rows']==1 and x['source_native_checker_calls']==0 for x in q['source_and_adjudication_queries'])
profiles=read(root+'profiles-receipt.json')
assert profiles['expected_profiles']==13 and len(profiles['profiles'])==13
assert all(x['status']=='constructed' and x['checker_calls']==1 for x in profiles['profiles'])
assert len(profiles['controls'])==39 and all(x['rejected'] for x in profiles['controls'])
hostiles=read(root+'native-hostile-receipt.json')
assert hostiles['source_cards_prevented_construction']==10 and hostiles['wrong_sorts_rejected_before_execution']==10
assert all(x['source_card_guard']['status']=='no-certificate' and x['wrong_raw_sort_translation']['status']=='type-mismatch' for x in hostiles['cases'])
recipes=read(root+'manual-recipes-receipt.json')
assert len(recipes['commands'])==9 and all(x['exit_code']==0 for x in recipes['commands'])
policy=read(root+'current59-policy-receipt.json')
assert policy['raw_original_query_count']==63 and policy['equal_limit_episodes']==189
assert policy['native_constructor_calls']==0 and not policy['learned_training']
halo=read(root+'conditioned-halo.json')
assert len(halo['clients'])==4 and halo['hard_gates']==15 and halo['global_targets']==4
assert halo['unchanged_spec_and_guard_bytes'] and halo['all_inherited_rule_interface_signatures_preserved']
assert all(x['hard_discharges']==0 and not x['typed_inventory_trigger'] for x in halo['clients'])
mechanisms=read(root+'mechanism-receipt.json')
assert all(mechanisms[k]['rejected'] for k in ['missing_pin','stale_pin','pin_after_events'])
revision=read(root+'revision-boundary-receipt.json')
assert revision['only13_goal_references_changed'] and revision['goal_status_convention_only']
assert revision['invalid_parent_source_calls']==0 and revision['mathematical_authority_promotions']==0
assert all(read(p)['automatic_promotions']==0 for p in required)
raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();assert len(raw.splitlines())==opening['opening_event_count']
assert sha256(raw).hexdigest()==opening['opening_prefix']['sha256']
events=[json.loads(s)for s in raw.splitlines()];lines=sorted({x for r in opening['questions']for x in r['lines']})
publication=[pin(p)for p in ['theory359-publication.json','theory359-addendum-publication.json','theory359-scope-publication.json']]
events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+1,event='change',scope_id=scope_id,reason='Actual new period/metric/flow/field/descent producers, source-context discovery and corrected runtime/receiver metadata activated before all63watched current probes',changes=dict(lines=lines,inputs=['actual elliptic rank44 cycle/period family','fullSNCmetric/energy/Gammaclock','actualcoupledWork2/higher maps','actualHermitianGram/thickness/Galois','gradedMilnor/directcubeprior','receiver-aware59bindings and retained39sourceidentities','correctedgoal-reference/scopeview'],commitment_ids=opening['carried_commitment_ids']),evidence=publication+[pin(root+'original-questions-receipt.json')],automatic_promotions=0))
newattempts=[]
for cid in opening['carried_commitment_ids']:
 r=rows[cid];result=' '.join([r['source_finding']]+r['actual_new_advances']+[r['receiver_local_adjudication'],'All current original-question/source/binding/context probes executed after corrected activation; original full scope remains partial.'])
 evidence=[pin('theory359-commitment-adjudication-v2.json'),pin(root+'original-questions-receipt.json')]+publication
 e=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+1,event='attempt',scope_id=scope_id,commitment_id=cid,question_addressed=r['question'],completion_test_addressed=r['completion_test'],result=result,outcome='partial',adjudicated_by='root',evidence=evidence,next_action=r['next_action'],original_registered_next_action=r['original_registered_next_action'],retained_facets=r['retained_facets'],new_facets_from_theory359=r['new_facets_from_theory359'],accepted_source_facets=r['accepted_cross_facets'],accepted_actual_math_facets=r['accepted_actual_math_facets'],atlas_disposition=dict(status='published',node='t359-question-'+cid,final_disposition='t359a-final-adjudication',actual_full_question_constructor=False,authority=r['authority']),revisit_triggers=r['watch_inputs']+r['watch_lines'],watch_inputs=r['watch_inputs'],changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0)
 events.append(e);newattempts.append(e)
newraw=raw+''.join(json.dumps(e,sort_keys=True)+'\n'for e in events[len(raw.splitlines()):]).encode();(R/'discovery-frontier/commitments-v1.jsonl').write_bytes(newraw)
# Successor explicitly merges facets/watches: the generic projection intentionally does not.
nextscope=deepcopy(opening)
for k in ['baseline','descriptor_correction','original_opening_descriptor','closure_evidence']:nextscope.pop(k,None)
nextscope.update(scope_id='theory360-complete-successor-v1',execution_status='prospective',opening_event_count=len(events),opening_prefix=pin('discovery-frontier/commitments-v1.jsonl'),parent_scope=pin('campaign-code/theory359/execution-scope.json'),primary_frontier='Consume actual rank44/fullmetric/higher/descent producers through remaining integral40period, law/domain, target-cycle and general-group maps while advancing every originalfacet',priority_order=['Remaining 16 generic plus 24 surface producers and all 84 period/integral weight/deck maps; six resonant overlaps retained','Full physical-to-addressed tensor/law/state/domain and categorical closed ambient/Floer maps','Genuine two-star or mixed-sign sharp Work2 phase and general integral H-series/exterior/nonabelian maps','Actual characteristic-zero cubic/CM/KS target-cycle producers and invariant numerical saturation','Complex support ancilla/complete entropy, actual original law cells, positive Fox-H inversion and infinite weak-star bounds','Full tail/whole box/floor/simultaneous recorder/observer and all less prominent universal Rees/Jacobian/definable/building/prismatic facets'],current_search_configuration=pin('theory359-search-current-v3.json'),current_manual=pin('theory359-search-manual-v3.md'),authority_boundary='Priorities never remove full questions; integrated subfacets remain evidence, unsupplied adapters remain questions; automatic_promotions=0')
questions=[]
for old in opening['questions']:
 r=rows[old['commitment_id']];item=deepcopy(old)
 item.update(status='partial',next_action=r['next_action'],remaining_full_question=r['remaining_full_question'],last_root_result=next(e['result']for e in newattempts if e['commitment_id']==old['commitment_id']),last_attempt_evidence=next(e['evidence']for e in newattempts if e['commitment_id']==old['commitment_id']),retained_facets=r['retained_facets'],new_facets_from_theory359=r['new_facets_from_theory359'],original_registered_next_action=r['original_registered_next_action'],accepted_source_facets=r['accepted_cross_facets'],accepted_actual_math_facets=r['accepted_actual_math_facets'],source_ids=r['source_ids'],source_context_refs=r['source_context_refs'],watch_inputs=r['watch_inputs'],watch_lines=r['watch_lines'],facet_state_note='Inherited facet descriptions retain historical provenance; local accepted constructions are integrated evidence, while remaining_full_question and next_action govern new work. No automatic replay.')
 item.update(retained_guards=r['retained_guards'],dependencies=r['dependencies'],integrated_local_advances=r['actual_new_advances'],local_evidence=r['proofs'],authority=r['authority'])
 questions.append(item)
nextscope['questions']=questions
successor='planning/after-theory359/scope-v1.json';write(successor,nextscope)
md=['# Complete frontier after Theory359\n','The primary deliverable remains the searchable typed atlas. All 63 original full questions remain partial; every old facet, original registration action, source association, local result and watch is retained. Priorities sequence execution without narrowing scope.\n','Actual progress: 20 distinct elliptic producer directions integrated (remaining 40 = 16 generic plus 24 surface), full metric/energy and original-clock trace/Mellin boundaries, exact local moment geometry, coupled star/higher Work2 and actual field/prior/Gram/Galois cycle data. Use these as inputs to the missing maps.\n','Recommended order is in the [complete machine scope](planning/after-theory359/scope-v1.json). A fresh blind four-client halo, corpus/source/adapter/surprise pass and verifier-constrained trajectory lane recur; five portable contracts and source identity context are actual search inputs under their guards.\n']
for item in questions:
 md += ['## '+item['commitment_id']+'\n',item['question']+'\n','Next: '+item['next_action']+'\n','Full conserved facets, original action, source identities, guards, dependencies and watches are in the machine scope.\n']
path='next-campaign-after-theory359.md';assert not(R/path).exists();(R/path).write_text('\n'.join(md))
write('discovery-frontier/manifest-v7.json',dict(schema='ResearchFrontierManifest-v7',campaign='Theory359',parent_manifest=pin('discovery-frontier/manifest-v6.json'),event_count=len(events),event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,root_adjudication=pin('theory359-commitment-adjudication-v2.json'),publication=pin('theory359-scope-publication.json'),scope=pin(successor),successor=pin(path),automatic_promotions=0))
pointer=read('research-frontier-current.json');pointer.update(schema='ResearchFrontierCurrent-v5',frontier_manifest=pin('discovery-frontier/manifest-v7.json'),scope=pin(path),commitment_scope=pin(successor),closure='python3 apoly/research_commitments.py closure --scope campaign-code/theory359/execution-scope-v3.json',validate='python3 apoly/research_commitments.py validate --scope '+successor,status='Theory359 executed63 fullquestion passes;15closed63partial; completefacet-conserved successor and corrected currentbackend',native_execution_added=True)
(R/'research-frontier-current.json').write_text(json.dumps(pointer,indent=2,sort_keys=True)+'\n')
opening.update(execution_status='executed',closure_evidence={'prospective_search':[pin(root+'original-questions-receipt.json'),pin('campaign-code/theory359/search/query-freeze.json'),pin(root+'current59-policy-receipt.json')],'source_mechanisms':[pin('campaign-code/theory359/corpus/packet-freeze.json'),pin('theory359-source-context-manifest.json'),pin('theory359-commitment-adjudication-v2.json'),pin('theory359-mechanism-contracts-v2.json')],'atlas_publication':publication,'successor_scope':[pin(successor)]})
opening['prospective_descriptor']=pin('campaign-code/theory359/execution-scope-v2.json')
write('campaign-code/theory359/execution-scope-v3.json',opening)
write('theory359-frontier-closure-inputs.json',{'schema':'Theory359FrontierClosureInputs-v1','automatic_promotions':0,'attempts':63,'event_count':len(events),'new_full_registrations':0,'accepted_discoveries':'all conserved under existing exact parents; nine sourcefacets/tenactualmath facets','successor':pin(successor),'execution_scope':pin('campaign-code/theory359/execution-scope-v3.json'),'runtime_receipts':[pin(p)for p in required]})
print('APPENDED',len(newattempts),'postchange fullquestionattempts;292eventprefix and complete63 successor')
