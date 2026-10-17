import json, pathlib, hashlib
P=pathlib.Path
BASE=P('campaign-code/theory428/review-publication')
def load(p):return json.loads(P(p).read_text())
def pin(p):
 b=P(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def verify(ref):
 a=pin(ref['path']);assert (a['bytes'],a['sha256'])==(ref['bytes'],ref['sha256']),ref['path']
stagepath='campaign-code/theory428/publication-engineering/closure-stage-v1.json'
s=load(stagepath);assert pin(stagepath)['sha256']=='a928210e6ed46075eb18be41679fa653732e47f2f5c24308cb8160b949cdab01'
for r in s['inputs']+s['dependencies']+[s['implementation'],s['base_manifest']]:verify(r)
assert len(s['outputs'])==7
for o in s['outputs']:
 verify(o['staged']);assert o['expected']['path']==o['destination'];assert o['staged']['sha256']==o['expected']['sha256'];assert o['staged']['bytes']==o['expected']['bytes']
outs={o['destination']:o for o in s['outputs']}
def staged(p):return load(outs[p]['staged']['path'])
old=load('campaign-code/theory428/opening-engineering/scope-v1.json');new=staged('planning/after-theory428/scope-v1.json');executed=staged('campaign-code/theory428/executed-scope-v1.json')
for k in ['questions','carried_commitment_ids','must_attempt_commitment_ids','question_storage','question_resolution','question_resolver']:
 assert new[k]==old[k],k
 assert executed[k]==old[k],k
assert new['question_addenda'][:-1]==old['question_addenda']
assert new['question_addenda'][-1]==outs['campaign-code/theory428/root/question-continuity-addenda-v1.json']['expected']
assert new['campaign']=='Theory429' and new['campaign_index']==2
assert new['campaign_opened'] is False and new['successor_opened'] is False and new['goal_complete'] is False
assert new['authorized_campaigns']==list(range(428,434)) and new['completed_campaigns']==[428] and new['remaining_authorized_campaigns']==list(range(429,434))
assert new['active_goal']==old['active_goal'];assert new['goal_continuation']['campaign_index']==2
assert new['goal_continuation']['remaining_after_campaign'][:4]==list(range(430,434))
for r in new['complete_current_inputs'].values():verify(r)
for k in ['current_search_configuration','current_manual','current_accepted_discovery_backlog','completed_scoped_operand_metadata']:verify(new[k])
c=new['counts'];assert {k:c[k] for k in ['pending_bindings','pending_facets','literal_variants','historical_contexts','active_contexts','completed_contexts','completed_bindings','tests','current_discoveries','current_discovery_consumer_pairs','current_source_identities','current_source_consumer_pairs','qualifications']}==dict(pending_bindings=2272,pending_facets=557,literal_variants=601,historical_contexts=5353,active_contexts=5067,completed_contexts=286,completed_bindings=158,tests=89,current_discoveries=1389,current_discovery_consumer_pairs=8202,current_source_identities=228,current_source_consumer_pairs=1801,qualifications=914)
completed=load(new['completed_scoped_operand_metadata']['path']);assert len(completed['rows'])==110
handoff=load(new['complete_current_inputs']['new_discovery_handoff']['path']);assert len(handoff['new_discovery_ids'])==47 and len(handoff['questions'])==1389
assert load(new['current_accepted_discovery_backlog']['path'])['complete_current_discovery_handoff']==new['complete_current_inputs']['new_discovery_handoff']
segment=next(o for o in s['outputs'] if o['destination'].endswith('.jsonl'));events=[json.loads(x) for x in P(segment['staged']['path']).read_text().splitlines()]
assert len(events)==64 and [e['sequence'] for e in events]==list(range(4772,4836));assert events[0]['event']=='change'
questions={q['commitment_id']:q for q in old['questions']};assert len(questions)==63
assert {e['commitment_id'] for e in events[1:]}==set(questions)
for e in events[1:]:
 q=questions[e['commitment_id']];assert e['event']=='attempt' and e['outcome']=='partial' and e['full_parent_closed'] is False
 assert e['question_addressed']==q['question'] and e['original_completion_test']==q['completion_test']
 assert e['automatic_promotions']==0 and e['result']['original_completion_test_not_closed'] is True
adj=staged('theory428-commitment-adjudication-v1.json');assert len(adj['rows'])==63 and adj['all_original_parents_pending'] is True
for r in adj['rows']:
 q=questions[r['commitment_id']];assert r['question']==q['question'] and r['completion_test']==q['completion_test'] and r['full_original_parent_closed'] is False and r['status']=='pending'
base=load(s['base_manifest']['path']);closing=staged(s['closing_manifest']['path']);assert closing['segments'][:-1]==base['segments'] and closing['parent_manifest']==s['base_manifest']
assert closing['logical']['events']==4835 and closing['segments'][-1]['events']==64
assert closing['logical']['bytes']==base['logical']['bytes']+segment['expected']['bytes']
assert json.loads(s['new_alias'])['manifest']==s['closing_manifest'];assert s['official_predicates']['status']=='PASS' and set(s['official_predicates']['pending'])==set(questions)
con=staged('campaign-code/theory428/root/continuity-conservation-v1.json');assert con['new_whole_binding_closures']==0 and con['partial_attempts']==63 and con['change_events']==1
report={'schema':'Theory428IndependentClosureStageReview-v1','status':'PASS-WITH-EXPLICIT-GUARDS','root_adjudicated':False,'automatic_promotions':0,'stage':pin(stagepath),'checks':{'seven_staged_output_pins':True,'all_direct_input_pins':True,'append_only_manifest_segment_prefix':True,'one_change_plus_63_partial_attempts':True,'all_original_questions_and_completion_predicates_preserved':True,'full_unopened_authorized_429_index_2':True,'current_v4_config_manual_handoff_pins':True,'completed_scoped_operands':110,'new_questions':47,'whole_parent_or_binding_closures':0},'public_execution_review':{'receipt':pin('campaign-code/theory428/root/public-execution-complete-v1.json'),'scope':'Read independent public PASS and root native evidence; retained original service-audit classification failure and corrected v2 audit. No extra public-command replay.'},'effort_review':{'receipt':pin('campaign-code/theory428/root/effort-final-v1.json'),'reported_substantive':374,'reported_protected':118,'arithmetic_checked':True,'source_hours_independently_certified':False},'limitations':['Stage validation is not installed-state verification; root install and canonical installed closure check remain required.','Coverage and metadata counts do not establish substantive mathematics; root mathematical admissions and reviewed interface-family passes remain authority.','Current_goal_authorization retains the original batch authorization snapshot (campaign index 1); current campaign and goal_continuation correctly identify authorized successor index 2.'],'effort':{'additional_428_estimated_active_minutes':3,'protected_minutes':0,'already_counted_prior_review_minutes':25,'includes':'Actual public/effort receipt review and exact closure-stage review since prior closure preparation','429_prospective_review_excluded_minutes':5,'waiting_excluded':True}}
p=BASE/'closure-stage-review-v1.json';p.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(pin(p)))
