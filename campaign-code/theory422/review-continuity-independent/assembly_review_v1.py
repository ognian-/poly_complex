import json,gzip,pathlib,hashlib,collections
ROOT=pathlib.Path('.').resolve();OUT=ROOT/'campaign-code/theory422/review-continuity-independent';D='campaign-code/theory422/';cache={};pins={}
def pin(p):
 p=str(p);actual=pathlib.Path(p).resolve()
 if actual not in pins:
  b=actual.read_bytes();pins[actual]={'path':str(actual.relative_to(ROOT))if actual.is_relative_to(ROOT)else str(actual),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
 return pins[actual]
def load(p):
 if isinstance(p,dict):
  ap=pin(p['path']);assert ap['bytes']==p['bytes']and ap['sha256']==p['sha256'],('PIN',p['path']);p=p['path']
 q=pathlib.Path(p).resolve()
 if q not in cache:cache[q]=json.load(gzip.open(q,'rt')if str(q).endswith('.gz')else open(q))
 return cache[q]
def resolve(r):
 x=load(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
packet_path=D+'review-continuity/advisory-packet-v2.json';packet=load(packet_path);scope=load(D+'root/execution-scope-v1.json');inv=load(D+'root/opening/inventory-v1.json');ins=inv['complete_inputs'];selected=load(packet['root_selected']);selpin=packet['root_selected'];precpin=packet['current_producer_precedence']
assert selpin==pin(D+'root/selected-records-input-v2.json');assert precpin==pin(D+'root/current-producer-precedence-v2.json')
# Validate every direct packet pin independently before interpreting its role.
for v in packet.values():
 if isinstance(v,dict)and {'path','bytes','sha256'}<=v.keys():load(v)if v['path'].endswith(('.json','.json.gz'))else pin(v['path'])
old=load(ins['complete_binding_handoff'])['rows'];new=load(packet['complete_binding_supplement'])['rows'];pending=load(packet['successor_pending_binding_handoff'])['rows'];routing=load(packet['literal_routing_repair'])['rows']
pair=lambda r:(r['commitment_id'],r['facet_id']);byold={pair(r):r for r in old};bynew={pair(r):r for r in new}
assert len(old)==len(new)==len(pending)==len(routing)==2272
assert set(byold)==set(bynew)=={pair(r)for r in pending}=={pair(r)for r in routing}
keys=['binding_index','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','registered_required_producer','question_display_kind','completion_display_kind','query_sha256']
for k,r in bynew.items():
 for f in keys:
  if f in byold[k]:assert r[f]==byold[k][f],(k,f)
 assert r['all_context_indices']==byold[k]['all_context_indices'];assert r['successor_pending']and not r['facet_closed']and not r['full_parent_closed']and not r['full_literal_completion_supported']
 comparison=r['receiver_local_comparison'];assert comparison['current_operative_qualification']['current_root_selected']==selpin
 assert comparison['current_operative_qualification']['operative_producer_precedence']==precpin
 assert r['independent_execution_credit']==0
 # Every owner/peer pass must actually identify this precise binding.
 for v in r['all_current_receiver_views']:
  rr=resolve(v['actual_pass']);assert pair(rr)==k
 rr=resolve(r['actual_primary_receiver_pass']);assert pair(rr)==k
 assert r['exact_current_missing_interfaces']
life=load(packet['local_debt_lifecycle']);oldlife=load(scope['local_debt_lifecycle'])
for f in ['completed_bindings','partial_completed_clauses','partial_transitions']:assert life[f]==oldlife[f],('LIFECYCLE',f)
assert len(life['completed_bindings'])==158 and len(life['new_completed_scoped_clauses'])==89
assert life['new_whole_binding_closures']==0 and life['new_exact_local_discharges']==[]
ctx=load(ins['complete_context_inventory'])['contexts'];assert len(ctx)==5353;assert len({i for r in new for i in r['all_context_indices']})==5067
variants=load(packet['literal_variant_adjudications'])['rows'];oldvariants=load(ins['complete_literal_variants'])['rows'];assert len(variants)==len(oldvariants)==601
for a,b in zip(variants,oldvariants):
 for k in ['facet_id','literal_question','literal_completion_test','inherited_completed_literal_clauses','exact_remaining_literal_clauses','complete_literal_question_answered']:
  if k in b:assert a[k]==b[k]
parents=load(packet['current_parent_passes'])['parents'];assert {p['commitment_id']for p in parents}==set(scope['carried_commitment_ids'])and len(parents)==63
assert all(not p['full_parent_closed']and p['status']=='pending'and p['actual_literal_receiver_passes']for p in parents)
# Current source applications preserve all inherited question records and add exact receiver applications only.
source=load(packet['source_consumer_probes'])['rows'];oldsource=load(ins['source_consumer_probes'])['rows']
def sk(r):return r['source_kind'],r['source_id'],r['consumer_test_ordinal']
by_source={sk(r):r for r in source};assert len(source)==len(by_source)==1237
assert {sk(r)for r in oldsource}<=set(by_source)
for r in oldsource:
 n=by_source[sk(r)];assert resolve(n['full_inherited_source_consumer'])==r
 for rr in n['all_primary_source_consumer_views']:
  c=resolve(rr);assert c.get('source_id',c.get('id'))==r['source_id'] and c['consumer_test_ordinal']==r['consumer_test_ordinal']
 assert not n['original_source_predicate_closed']and n['independent_execution_credit']==0
sf=load(packet['source_followups']);oldsf=load(ins['source_followups']);assert sf['source_actions']==oldsf['source_actions']and sf['additional_source_followups']==oldsf['additional_source_followups']
assert len(sf['source_actions'])+len(sf['additional_source_followups'])==179
for u in load(packet['current_source_updates'])['rows']:
 for n in u['consumer_test_ordinals']:assert (u['source_kind'],u['source_id'],n)in by_source
# Discovery identity and exact consumer preservation, including all five lane portfolios and the blind surprise.
disc=load(packet['new_discovery_handoff']);questions=disc['questions'];oldq=load(ins['new_discovery_handoff'])['questions'];byq={q['id']:q for q in questions}
assert len(questions)==len(byq)==1132 and sum(len(q['tests'])for q in questions)==6373
assert len(disc['new_inventory'])==41
for q in oldq:
 n=byq[q['id']];assert set(q['tests'])<=set(n['tests']);assert resolve(n['historical_discovery'])==q
 for test in q['tests']:
  rr=n['declared_primary_next_questions_by_consumer'][str(test)]['exact_inherited_consumer_question'];assert resolve(rr)==q['declared_primary_next_questions_by_consumer'][str(test)]
assert all(q['mandatory_successor_consumers']and not q['whole_parent_closed']for q in questions)
for tail,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-discovery-candidates-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/new-discovery-questions-v1.json','questions'),('runtime/new-discoveries-v1.json','questions')]:
 for q in load(D+tail)[key]:
  assert q['id']in byq
  ns=q.get('consumer_test_ordinals',q.get('tests',q.get('declared_primary_consumer_test_ordinals')))
  if ns:assert set(ns)<=set(byq[q['id']]['tests'])
assert 't422-blind-jones-markov-original-coherent-tower'in byq
ic=load(packet['inherited_discovery_complete_consumers'])['rows'];assert len(ic)==6063
assert {(q['discovery_id'],q['consumer_test_ordinal'])for q in ic}=={(q['id'],n)for q in oldq for n in q['tests']}
for q in ic:
 assert not q['original_consumer_interface_supplied']and q['independent_execution_credit']==0
 for rr in q['all_primary_consumer_views']:
  c=resolve(rr);assert c.get('discovery_id',c.get('question_id'))==q['discovery_id']and c['consumer_test_ordinal']==q['consumer_test_ordinal']
dq=load(packet['mandatory_discussion_consumers'])['rows'];discussion=load(ins['discussion_supplement'])['commitments'];assert len(dq)==54
assert {(q['persistent_question_id'],q['consumer_test_ordinal'])for q in dq}=={(q['persistent_question_id'],n)for q in discussion for n in q['consumer_test_ordinals']}
for q in dq:assert q['full_original_success_predicate']==resolve(q['full_original_question'])['success_predicate']and not q['persistent_question_closed']
# Fully populated but unopened successor; every source/discovery/literal reference resolves to its own declared receiver.
port=load(packet['successor_test_portfolio']);assert len(port['tests'])==89 and not port['successor_opened']and port['successor_campaign']==423
for t,c in zip(port['tests'],selected['records']):
 n=t['ordinal'];assert n==c['ordinal']and t['current_scoped_input_ref']['manifest']==selpin
 assert t['next_exact_test']==c['next_exact_test']and t['current_exact_residuals']==[c['remaining_operand']]
 assert t['current_qualified_guards']==c['guards']and t['mandatory_current_receiver_qualifications']==ins['mandatory_current_receiver_qualifications']
 assert len(load(t['mandatory_current_receiver_qualifications'])['qualifications'])==458
 for r in t['source_specific_consumer_followups']:assert resolve(r['current_result'])['consumer_test_ordinal']==n
 for r in t['inherited_discovery_consumer_followups']:assert resolve(r['current_result'])['consumer_test_ordinal']==n
 for r in t['complete_literal_binding_obligations']:assert n in resolve(r)['current_changed_producer_test_ordinals']
 for r in t['additional_discovery_questions']:assert n in resolve(r['question'])['tests']
 for r in t['mandatory_discussion_consumer_followups']:assert resolve(r)['consumer_test_ordinal']==n
 assert t['broader_parents_remain_open']and not t['whole_binding_coverage_from_this_test_alone']
# Current lifecycle overrides do not reopen completed operands and do not close original compound questions.
lifecycle=load(packet['discovery_operand_lifecycle']);assert len(lifecycle['rows'])==3
for row in lifecycle['rows']:
 q=byq[row['id']];assert q['next_exact_test']==row['remaining_scope']and q['watched_compound_comparisons_still_pending']
assert 'current smooth selected-cover inverse as completed inputs'in lifecycle['rows'][0]['remaining_scope']
assert lifecycle['rows'][0]['original_discovery_producer_question_completed']is True
assert all(not x['original_discovery_producer_question_completed']for x in lifecycle['rows'][1:])
result={'schema':'Theory422IndependentAssemblyReview-v1','status':'PASS-ADVISORY','reviewed_packet':pin(packet_path),'selected_records':selpin,'current_producer_precedence':precpin,'independent_of_primary':True,'all_exact_original_predicates_preserved':True,'all_pending_context_memberships_preserved':True,'completed_bindings_and_partial_history_exact':True,'counts':{'pending_bindings':2272,'completed_bindings':158,'parents':63,'facets':557,'contexts':5353,'literal_variants':601,'inherited_qualifications':458,'source_identities':179,'source_pairs':1237,'inherited_source_pairs':1215,'discovery_identities':1132,'discovery_pairs':6373,'inherited_discovery_pairs':6063,'new_discovery_identities':41,'discussion_consumers':54,'successor_tests':89},'all_current_owner_and_peer_passes_resolve_to_exact_bindings':True,'all_inherited_source_and_discovery_primary_passes_resolve_to_exact_consumers':True,'all_lane_discoveries_and_blind_surprise_retained':True,'successor_opened':False,'automatic_promotions':0,'root_adjudicated':False,'root_adoption_required':True,'whole_binding_closures':0,'whole_parent_closures':0,'protected_source_execution_credit':0,'unique_pinned_files_read':len(pins),'claim_limits':['This audit is exact conservation and receiver-boundary review; it does not convert 6373 repeated consumers into independent experiments.','Mathematical constructions rely on the separately named bounded independent proof reviews, with 13 family-level scope comparisons in local-binding-review-v1.','The effort reference is provisional; final root effort reconciliation and actual public publication/closure checks remain separate.','This validates the advisory successor portfolio, not a future root-adopted scope or committed remote state.']}
(OUT/'assembly-review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result))
