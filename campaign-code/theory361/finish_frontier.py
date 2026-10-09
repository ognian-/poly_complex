"""Root publishes full substantive/postchange attempts and conserved handoff.

Coverage completion is distinct from campaign commit completion. This script
requires actual current runtime receipts; it never closes a full research
parent or claims a clean successor baseline.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
R=Path(__file__).resolve().parents[2]
LANE='campaign-code/theory361/lane-prep/runs/active-complete-v2/'
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest(),bytes=(R/p).stat().st_size)
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def union(*xs):
 out=[];seen=set()
 for x in xs:
  for y in x:
   key=json.dumps(y,sort_keys=True)
   if key not in seen:seen.add(key);out.append(deepcopy(y))
 return out
opening=read('campaign-code/theory361/execution-scope.json')
assert (R/'search-current.json').read_bytes()==(R/'theory361-search-current-v3.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory361-search-manual-v3.md').read_bytes()
adjudication=read('theory361-commitment-adjudication-v3.json')
rows={r['commitment_id']:r for r in adjudication['rows']}
assert len(rows)==63 and not adjudication['full_parent_closures']
completion=read(LANE+'completion.json');assert completion['status']=='PASS' and completion['lane']=='all'
queries=read(LANE+'original-questions-receipt.json');by={q['commitment_id']:q for q in queries['queries']}
facets=read(LANE+'postchange-facet-probes.json');assert facets['facet_count']==33 and facets['parent_incidences']==146
facet_requests=read('campaign-code/theory361/review/candidate-integrity/facet-proposals-v2.json')
facet_request_rows={f['facet_id']:f for f in facet_requests['facets']}
assert len(facet_request_rows)==33
assert set(rows)==set(by)==set(opening['carried_commitment_ids'])
assert read('theory361-policy-lane.json')['independent_training_effective_sample_size']==0
projector_followup=read('theory361-projector-candidate-followup.json')
projector=read('theory361-projector-successor-candidate.json')
projector_packet=read('campaign-code/theory361/cm-projector-probe/advisory-packet-v1.json')
projector_prospective=read('campaign-code/theory361/cm-projector-probe/prospective-current-query-receipt-v1.json')
assert projector_followup['query_executed'] and not projector_followup['mathematical_promotions']
projector_parents=set(projector['parents'])
projector_guard_parents={x['commitment_id'] for x in projector_packet['guard_only_parent_receipts']}-projector_parents
assert len(projector_parents)==7 and len(projector_guard_parents)==2
assert projector_parents|projector_guard_parents <= set(rows)
projector_extension=dict(facet_id=projector['candidate_id'],existing_facet=projector['existing_facet'],
 authority='persistent candidate question; bounded advisory conclusions require root receiver-local admission',
 status='pending',parents=projector['parents'],guard_only_parents=sorted(projector_guard_parents),
 question=projector['question'],completion_test=projector['completion_test'],next_actions=projector['next_actions'],
 retained_guards=projector['guards'],advisory_literal_tests=projector_packet['literal_tests'],
 required_residuals=projector_packet['required_residuals'],
 prospective_queries=projector_prospective['questions'],
 historical_prospective_query_origin=pin('campaign-code/theory361/cm-projector-probe/prospective-current-query-receipt-v1.json'),
 advisory_bounded_results=projector_packet['bounded_results'],
 advisory_pending_flags_are_root_closures=False,receiver_local_admission_required=True,
 source=pin('theory361-projector-successor-candidate.json'),
 advisory_packet=pin('campaign-code/theory361/cm-projector-probe/advisory-packet-v1.json'),
 actual_followup=pin('theory361-projector-candidate-followup.json'),
 watch_inputs=union(projector['watch_inputs'],[
  'campaign-code/theory361/cm-projector-probe/projector-proof-v1.md',
  'campaign-code/theory361/cm-projector-probe/advisory-packet-v1.json',
  'campaign-code/theory361/cm-projector-probe/scoped-hodge-question-proposal-v1.json',
  'theory361-projector-candidate-followup.json','theory361-search-projector-candidate.json']),
 automatic_promotions=0)
prym=read('theory361-prym-conic-successor-candidates.json')
prym_query=read('campaign-code/theory361/prym-current-queries/receipt.json')
assert prym_query['status']=='PASS' and len(prym_query['queries'])==5
prym_parents=set(prym['parents']);assert len(prym_parents)==11 and prym_parents<=set(rows)
prym_extensions=[]
for pq in prym['questions']:
 assert set(pq['parent_ids'])==prym_parents
 prym_extensions.append(dict(facet_id=pq['id'],question=pq,parents=pq['parent_ids'],
  status='pending',authority='root-accepted persistent research question; advisory/source-scoped claims unpromoted',
  completion_test=pq['completion_test'],all_literal_tests_full_text=prym['literal_next_tests_full_text'],
  literal_test_ids=prym['literal_test_ids'],source_provenance=prym['source_provenance'],
  index_status=prym['index_status'],native_execution_authority=False,
  source=pin('theory361-prym-conic-successor-candidates.json'),full_packet=prym['full_packet'],
  proof_manifest=prym['proof_manifest'],actual_current_query=pin('campaign-code/theory361/prym-current-queries/receipt.json'),
  watch_inputs=union(prym['watch_inputs'],['campaign-code/theory361/prym-current-queries/receipt.json']),
  mathematical_promotions=0,automatic_promotions=0))
raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes()
assert sha256(raw[:opening['opening_prefix']['bytes']]).hexdigest()==opening['opening_prefix']['sha256']
events=[json.loads(l)for l in raw.splitlines()]
assert events[-1]['event']=='change' and events[-1]['scope_id']==opening['scope_id']
assert set(events[-1]['changes']['commitment_ids'])==set(rows)
publication=[pin(p)for p in ['theory361-publication.json','theory361-compact-publication.json','theory361-current-context-publication.json']]
activation=pin('theory361-native-activation.json')
global_watch=['apoly/theory361_live_search_current.py','adjudication/theory361/manifest.json',
 'theory361-source-context-manifest-v3.json','theory361-source-excerpt-pin-refinement.json',
 'theory361-compact-guard-refinement.json','theory361-coordinate-conventions.json']
future=[];attempts=[]
for old in opening['questions']:
 cid=old['commitment_id'];r=rows[cid];q=by[cid]
 assert r['opening_record']==old and q['full_opening_record_preserved'] and q['source_identity_conserved']
 assert r['question']==old['question'] and r['completion_test']==old['completion_test']
 assert r['original_registered_next_action']==old['original_registered_next_action']
 assert r['source_finding'] and r['receiver_local_adjudication'] and r['source_advisory_row']
 result=' '.join([r['source_finding'],*r['actual_new_advances'],r['receiver_local_adjudication'],
  'Actual current361 original-question/source/registry/context probe and all attached new-facet probes ran after final activation. Local results are integrated inputs; original full question remains partial.'])
 evidence=[pin('theory361-commitment-adjudication-v3.json'),pin(LANE+'original-questions-receipt.json'),q['raw'],
  pin(LANE+'postchange-facet-probes.json'),pin('campaign-code/theory361/corpus/manifest.json'),activation,*publication,*r['proofs']]
 item=deepcopy(old)
 for key in ['retained_facets','retained_guards','dependencies','watch_inputs','watch_lines','source_ids',
  'source_context_refs','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets',
  'new_facets_from_theory357','new_facets_from_theory358','new_facets_from_theory359',
  'new_facets_from_theory360','new_facets_from_theory361','local_evidence','integrated_local_advances']:
  item[key]=union(old.get(key,[]),r.get(key,[]))
 attached=[f for f in adjudication['new_parent_attached_facets']if cid in f['parents']]
 item['accepted_cross_facets']=union(item['accepted_cross_facets'],attached)
 item['watch_inputs']=union(item['watch_inputs'],global_watch,*[f.get('watch_inputs',[])for f in attached])
 item['local_evidence']=union(item['local_evidence'],r['proofs'])
 item['integrated_local_advances']=union(item['integrated_local_advances'],r['actual_new_advances'])
 item['current_facet_receiver_interpretations']=union(item.get('current_facet_receiver_interpretations',[]),[
  dict(facet_id=f['facet_id'],current_remaining_operand=facet_request_rows[f['facet_id']]['current_remaining_operand'],
   interpretation_notes=facet_request_rows[f['facet_id']]['current_interpretation_notes'],
   explicit_prospective_request=facet_request_rows[f['facet_id']]['query'],
   full_raw_facet_preserved=True,request_origin=pin('campaign-code/theory361/review/candidate-integrity/facet-proposals-v2.json'),
   actual_current_receipt=pin(LANE+'postchange-facet-probes.json'))for f in attached])
 item.update(status='partial',next_action=r['next_action'],root_theory361_next_action=r['next_action'],
  historical_theory360_next_action=old['next_action'],
  historical_theory361_root_record=dict(manifest=pin('theory361-commitment-adjudication-v3.json'),commitment_id=cid),
  historical_pending_prospective_facets=deepcopy(r.get('pending_prospective_facets',[])),
  historical_prospective_note='Preserve earlier proposal branches and origins; completed compact maps/cylinders are current inputs, not recreated fixture debt. Consult the final root row for guarded remaining operands.',
  current_local_debt_separate_from_historical_advice=r['current_local_debt_separate_from_historical_advice'],
  remaining_full_question=r['remaining_full_question'],exact_missing_operand=r['exact_missing_operand'],
  concrete_new_probe=r['concrete_new_probe'],last_root_result=result,last_attempt_evidence=evidence,
  historical_source_context_refs=deepcopy(old['source_context_refs']),authority=r['authority'],
  final_root_adjudication=pin('theory361-commitment-adjudication-v3.json'),
  current_source_context_manifest=pin('theory361-source-context-manifest-v3.json'),
  current_compact_guard_refinement=pin('theory361-compact-guard-refinement.json'),
  historical_opening_scope=pin('campaign-code/theory361/execution-scope.json'),
  facet_state_note='Consume actual full graph-family obstruction, ordinary/equivariant complements, resolved CM map/cylinders, changed Work2/Heis/higher maps, original clock cell, diffuse crossed domain obstruction, algebraic EML class and exact source hostiles as inputs. Full parent and all other facets/actions remain pending; no duplicate fixture replay as mathematical debt.')
 if cid in projector_parents|projector_guard_parents:
  extra=deepcopy(projector_extension)
  extra['receiver_role']='primary persistent question' if cid in projector_parents else 'unchanged guarded receiver; actual bridge remains an obligation'
  item['accepted_cross_facets']=union(item['accepted_cross_facets'],[extra])
  item['watch_inputs']=union(item['watch_inputs'],extra['watch_inputs'])
  item['retained_guards']=union(item['retained_guards'],projector['guards'])
  item['pending_candidate_extensions']=union(item.get('pending_candidate_extensions',[]),[extra])
  item['projector_successor_actions']=deepcopy(projector['next_actions'])
  item['projector_successor_literal_tests']=deepcopy(projector_packet['literal_tests'])
  item['local_evidence']=union(item['local_evidence'],[pin('theory361-projector-candidate-followup.json'),pin('campaign-code/theory361/cm-projector-probe/manifest-v1.json')])
  item['next_action']+=' Also carry and receiver-locally adjudicate the entire rational-projector packet, CP1–CP9 and all five literal successor actions; retain its coefficient, descent, native/affine, complement and standing-target guards.'
  result+=' The new rational-projector question received an actual current candidate-view query; all scoped claims remain advisory, CP1–CP9 and full residuals are retained for root reconstruction.'
  item['last_root_result']=result
  evidence+=[pin('theory361-projector-candidate-followup.json'),pin('campaign-code/theory361/cm-projector-probe/manifest-v1.json')]
 if cid=='search-prospective-cross-lineage':
  item['operational_search_feedback']=pin('theory361-source-request-feedback.json')
  item['next_action']+=' Consume observed32term/structured-request limits and the actual guard-versus-operand ranking feedback; investigate the historical Prym/conic reopening before selecting a producer, keeping full receiver guards separate from lexical request terms.'
  item['watch_inputs']=union(item['watch_inputs'],['theory361-source-request-feedback.json'])
  evidence+=[pin('theory361-source-request-feedback.json')]
 if cid in prym_parents:
  item['accepted_cross_facets']=union(item['accepted_cross_facets'],prym_extensions)
  item['pending_candidate_extensions']=union(item.get('pending_candidate_extensions',[]),prym_extensions)
  item['watch_inputs']=union(item['watch_inputs'],*[x['watch_inputs']for x in prym_extensions])
  item['pending_advisory_source_provenance']=union(item.get('pending_advisory_source_provenance',[]),prym['source_provenance'])
  item['prym_conic_literal_tests_full_text']=prym['literal_next_tests_full_text']
  item['next_action']+=' Also consume the complete five-question Prym/conic packet, everyP1–P9 test and explicit normalized incidence/Q-elliptic maps; audit the powers-of-two operator before any3-local generation claim, mark the new genus4 anti-part, and preserve affine boundary, fullnodal/fold history, field and standing-target guards. The external source and newpacket themselves require typed atlas/source integration; historicalPrym retrieval alone doesnot establish indexing.'
  result+=' Fresh historicalPrym retrieval led to actual conic/normalizedcover and Q-elliptic-map advisory mathematics plus a conditional3-local incidence route; allfive candidate questions received actual bounded watched current queries, with no externalsource-index or mathematical promotion.'
  evidence+=[pin('theory361-prym-conic-successor-candidates.json'),pin('campaign-code/theory361/prym-conic-probe/manifest-v1.json'),pin('campaign-code/theory361/prym-current-queries/receipt.json')]
 item['last_root_result']=result
 future.append(item)
 event=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+1,event='attempt',
  scope_id=opening['scope_id'],commitment_id=cid,question_addressed=old['question'],
  completion_test_addressed=old['completion_test'],result=result,outcome='partial',adjudicated_by='root',
  evidence=evidence,next_action=item['next_action'],original_registered_next_action=old['original_registered_next_action'],
  atlas_disposition=dict(status='published',evidence=publication,
    scope='New guarded receiver-local source controls and attached actual local results; no full-parent closure'),
  revisit_triggers=union(item['watch_inputs'],item['watch_lines']),
  changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0)
 for key in ['retained_facets','retained_guards','dependencies','watch_inputs','watch_lines','source_ids',
  'accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets','new_facets_from_theory361',
  'current_facet_receiver_interpretations','pending_candidate_extensions','pending_advisory_source_provenance']:
  if key not in item:continue
  event[key]=item[key]
 events.append(event);attempts.append(event)
newraw=raw+''.join(json.dumps(e,sort_keys=True)+'\n'for e in attempts).encode()
(R/'discovery-frontier/commitments-v1.jsonl').write_bytes(newraw)
assert len(events)==423
successor=deepcopy(opening)
for key in ['baseline','closure_evidence']:successor.pop(key,None)
successor.update(scope_id='theory362-complete-successor-v1',execution_status='prospective',
 opening_event_count=len(events),opening_prefix=pin('discovery-frontier/commitments-v1.jsonl'),
 parent_scope=pin('campaign-code/theory361/execution-scope.json'),questions=future,
 primary_frontier='Consume Theory361 actual compact geometric/central-group/algebra-domain/clock/algebraic-germ operands through missing marked integral, affine, faithful-domain, mixed-filling and categorical maps; receiver-locally reconstruct the rational-projector/scoped X/E Hodge candidate CP1–CP9 and the five Prym/conic questions P1–P9. Every63 original question, all33 admitted/source facets and all6pendingcandidate extensions remain in scope. Index newexternal source/packet honestly before claiming new atlas visibility.',
 priority_order=[
  'Receiver-locally adjudicate the complete degree9 rational Chow projector and separately scoped X^r times E^s divisor/blowup Hodge argument; keep Q/K/Artin/marking/coefficient and exact Chow-versus-Hodge authority distinct. Execute every CP1–CP9 test and all five proposed actions, carrying all seven primary and two guard-only parent obligations.',
  'Pursue allfive actual nodal conic/Prym questions across11parents: normalizedFano gluing, actualincidence powers-of-two middle identity and conditionalfreeBetti3-local generation, compactGL10/index243/affinecomparison, genus4quotient/fieldguards, and complete seven-node/fold/history/current-search obligations. Preserve everyP1–P9 test, reuse knownQ-ellipticcone families asinputs, and integrate NagelSaito0806.1507v2 into typedsource/atlas ratherthan pretending itis alreadyindexed.',
  'Mark relative elliptic-cone/CM pushforward positions in compact H3; test all-cone Smith image and primitive3-defect repair, affine seam fills, MHS and standing characteristic0/CM/KS target guards.',
  'Actual same-carrier law/Jacobian/metric/algebra-state-domain maps: reconcile Borel crossed matrix units with geometricH1 seams, normal smooth operations, conditional law and groupoid/Floer/ambient realizations.',
  'Mixed Work2 sink mismatch, global facets and higher integral/nonabelian/exterior transfers: consume full changed uniforms/common-sink cones and all-degree Heis PBW, actualcover/nilmanifold/higher maps.',
  'Original-clock finer lawcells, Stein/Mellin/FoxH maps and genuineGamma expectation/precomposition corrections; faithful relative entropy, diffuse/infinite analytic domains and retained nonadditive clocks.',
  'Operation-stable auxiliary polynomial-graph EML compiler with actual changed charts/critical branches; full Fold/recorder/history/floor/wholebox/tail and semantic-versus-physical clock maps.',
  'All inherited and newly sourced Rees/stackJacobian/definable/building/prismatic/field/filtration/general-filler/categorical facets; every63 complete question receives new math/source investigation and changed watch pass.'],
 current_search_configuration=pin('theory361-search-current-v3.json'),current_manual=pin('theory361-search-manual-v3.md'),
 new_discoveries=dict(queue=pin('theory361-discovery-candidates-v1.json'),recovery_events=pin('theory361-discovery-events-v1.jsonl'),
  admitted=pin('theory361-commitment-adjudication-v3.json'),new_facets=33,existing_parent_attachments=146,new_full_questions=0,
  additional_candidate_extensions=[projector_extension,*prym_extensions],candidate_primary_attachments=7,candidate_guard_only_attachments=2,
  prym_candidate_questions=5,prym_parent_incidences=55,total_candidate_primary_attachments=62,
  candidate_query=pin('theory361-projector-candidate-followup.json'),
  prym_current_queries=pin('campaign-code/theory361/prym-current-queries/receipt.json')),
 campaign_baseline_requirement='Theory362 opens only after validated coherent Theory361 phase and synthesis commits with a clean tree; this prospective handoff is not that baseline.',
 authority_boundary='Every literal original question/test/action, facet, source identity/physical provenance, guard, dependency and watch survives. Local results shrink local debt; source proximity/ranking and parameter profiles never promote. automatic_promotions=0.')
sp='planning/after-theory361/scope-v1.json';write(sp,successor)
md='next-campaign-after-theory361.md'
(R/md).write_text('# Complete frontier after Theory361\n\nAll63 full questions remain partial. The successor conserves every original action, source and watched facet. New local debt is integrated; marked target, affine boundary, general filling, analytic domain and full-history obligations remain explicit.\n\n[Complete machine scope]('+sp+'). Priorities sequence the complete scope. Theory362 requires the committed clean Theory361 baseline.\n\n'+'\n'.join('- '+x for x in successor['priority_order'])+'\n')
write('discovery-frontier/manifest-v9.json',dict(schema='ResearchFrontierManifest-v9',campaign='Theory361',
 parent_manifest=pin('discovery-frontier/manifest-v8.json'),event_count=len(events),
 event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,
 root_adjudication=pin('theory361-commitment-adjudication-v3.json'),publication=publication,
 scope=pin(sp),successor=pin(md),campaign_commit_completion='pending Git write access',automatic_promotions=0))
executed=deepcopy(opening)
executed.update(execution_status='executed',prospective_descriptor=pin('campaign-code/theory361/execution-scope.json'),
 mathematical_and_search_scope_executed=True,campaign_commits_complete=False,
 closure_evidence=dict(prospective_search=[pin(LANE+'original-questions-receipt.json'),pin(LANE+'postchange-facet-probes.json'),
    pin('campaign-code/theory361/corpus/questions-before-proposals.json')],
  source_mechanisms=[pin('campaign-code/theory361/corpus/manifest.json'),pin('theory361-source-context-manifest-v3.json'),
    pin('theory361-commitment-adjudication-v3.json'),pin('theory361-mechanism-contracts.json')],
  atlas_publication=publication,successor_scope=[pin(sp)]))
ep='campaign-code/theory361/execution-scope-v2.json';write(ep,executed)
pointer=read('research-frontier-current.json')
pointer.update(schema='ResearchFrontierCurrent-v7',frontier_manifest=pin('discovery-frontier/manifest-v9.json'),
 scope=pin(md),commitment_scope=pin(sp),operational_search=pin('theory361-search-current-v3.json'),
 closure='python3 apoly/research_commitments.py closure --scope '+ep,
 validate='python3 apoly/research_commitments.py validate --scope '+sp,
 status='Theory361 mathematical/search scope executed;63 substantive postchange passes,33 facets146attachments,86current sources plus rational-projector CP1–CP9 and five Prym/conic P1–P9 candidate questions (62primary/2guard-only attachments); externalPrym source/packet indexing remains explicitdebt. Phase/synthesis commits blocked by read-only.git. Theory362 not opened.',native_execution_added=True)
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,indent=2)+'\n')
write('theory361-frontier-closure-inputs.json',dict(schema='Theory361FrontierCoverageCompletion-v1',
 attempts=63,event_count=len(events),full_parent_closures=0,new_facets=33,parent_attachments=146,
 additional_candidate_extensions=6,candidate_primary_attachments=62,candidate_guard_only_attachments=2,
 prym_candidate_questions=5,prym_candidate_parent_incidences=55,
 successor=pin(sp),execution_scope=pin(ep),campaign_commits_complete=False,
 distinction='Actual substantive and changed-watch coverage completed; this is not clean committed campaign closure or completion of the four-campaign goal.',automatic_promotions=0))
print('PASS 63 actualpostchange attempts;423 events; complete63-question/33-facet/146-attachment successor; commits pending')
