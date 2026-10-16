"""Independent read-only admission/conservation audit; writes this review directory only."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import ast, copy, gzip, json, re, sys

R = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
D = 'campaign-code/theory423/'
cache, checked = {}, {}

def pin(path):
    path = str(path)
    if path not in checked:
        raw = (R/path).read_bytes()
        checked[path] = dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    return dict(checked[path])

def read(path):
    if isinstance(path, dict):
        assert pin(path['path']) == {k:path[k] for k in ('path','bytes','sha256')}
        path = path['path']
    if path not in cache:
        raw = (R/path).read_bytes()
        pin(path)
        cache[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
    return cache[path]

def at(ref):
    value = read(ref['manifest'])
    for token in ref['json_pointer'].split('/')[1:]:
        token = token.replace('~1','/').replace('~0','~')
        value = value[int(token)] if isinstance(value,list) else value[token]
    return value

def pair(row): return row['commitment_id'], row['facet_id']
def source_pair(row): return row['source_kind'], row['source_id'], row['consumer_test_ordinal']
def save(name, value):
    raw = (json.dumps(value,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    path = HERE/name
    assert not path.exists() or path.read_bytes()==raw
    path.write_bytes(raw)
    return pin(str(path.relative_to(R)))

selected_path = D+'root/selected-records-input-v1.json'
selected = read(selected_path)
rows = selected['records']
assert [r['ordinal'] for r in rows] == list(range(1,90))
assert len({r['id'] for r in rows}) == 89
review_map = read(D+'root/current-review-map-v1.json')
assert len(review_map['rows']) == 89
for row, mapping in zip(rows,review_map['rows']):
    assert row['ordinal'] == mapping['ordinal']
    assert row['independent_review_records'] == mapping['reviews']
    assert row['root_adjudicated'] and not row['root_adoption_required']
    assert type(row['automatic_promotions']) is int and row['automatic_promotions']==0
    assert row['record_kind']=='scoped-result'
    assert row['native_ports']==0 and row['native_composable'] is False
    assert row['semantic_executable'] is False
    assert row['full_parent_closed'] is row['full_original_predicate_closed'] is False
    assert row['remaining_operand'] and row['next_exact_test'] and row['guards']
    for ref in row['independent_review_records']:
        assert ref['actual_review_depth_preserved'] is True
        at(ref)

inventory = read(D+'root/opening/inventory-v1.json')
inputs = inventory['complete_inputs']
scope = read(D+'root/execution-scope-v1.json')
opening = read(inputs['operative_binding_view'])
old_pending = set(map(tuple,opening['operative_pairs']))
old_complete = set(map(tuple,opening['completed_local_pairs']))
assert len(old_pending)==2272 and len(old_complete)==158
assert not old_pending & old_complete
assert old_pending|old_complete == set(map(tuple,opening['all_historical_pairs']))
contexts = read(inputs['complete_context_inventory'])['contexts']
context_indices = defaultdict(list)
for i,c in enumerate(contexts): context_indices[pair(c)].append(i)
old_rows = read(inputs['complete_binding_handoff'])['rows']
variants = read(inputs['complete_literal_variants'])['rows']
assert len(contexts)==5353 and len(variants)==601
variant_index = defaultdict(list)
def variant_key(facet,question,completion):
    return facet,json.dumps(question,sort_keys=True),json.dumps(completion,sort_keys=True)
for i,v in enumerate(variants):
    variant_index[variant_key(v['facet_id'],v.get('literal_question'),v.get('literal_completion_test'))].append(i)
structural = read(D+'review-continuity/local-binding-structural-checks-v1.json.gz')
assert len(structural['rows'])==2272
for original, checked_row in zip(old_rows,structural['rows']):
    assert pair(original)==pair(checked_row)
    assert at(checked_row['exact_original_binding'])==original
    expected=variant_index[variant_key(original['facet_id'],original['original_question'],original['original_completion_test'])]
    assert expected and [at(r) for r in checked_row['all_matching_original_variants']]==[variants[i] for i in expected]
    assert checked_row['all_context_indices']==context_indices[pair(original)]
    assert checked_row['whole_binding_closed'] is False
    assert checked_row['current_selected_producers']
    for ref in checked_row['current_selected_producers']:
        assert ref['manifest']==pin(selected_path) and at(ref) in rows

packet_path = D+'review-continuity/advisory-packet-v1.json'
packet = read(packet_path)
assert packet['status']=='PASS-ADVISORY' and packet['root_adjudicated'] is False
assert packet['root_selected']==pin(selected_path)
assert packet['new_whole_binding_closures']==packet['broad_parent_closures']==0
coverage = read(packet['complete_binding_supplement'])['rows']
successor_rows = read(packet['successor_pending_binding_handoff'])['rows']
assert {pair(r) for r in coverage} == {pair(r) for r in successor_rows} == old_pending
assert len(coverage)==len(successor_rows)==2272
old_by = {pair(r):r for r in old_rows}
actual_pass_checks = 0
for r in coverage:
    old = old_by[pair(r)]
    for key in ('original_question','original_completion_test','original_parent_question',
                'original_parent_completion_test','original_question_ref',
                'literal_question_and_guard_input','registered_required_producer'):
        if key in old: assert r[key]==old[key], (pair(r),key)
    assert r['all_context_indices']==context_indices[pair(r)]
    assert r['facet_closed'] is r['broader_parent_closed'] is False
    assert r['prospective_attempt_accepted'] is False
    assert pair(at(r['actual_primary_receiver_pass']))==pair(r)
    for view in r['all_current_receiver_views']:
        assert pair(at(view['actual_pass']))==pair(r)
        actual_pass_checks+=1
assert sum(len(r['all_context_indices']) for r in coverage)==5067
life = read(packet['local_debt_lifecycle'])
prior_life = read(scope['local_debt_lifecycle'])
assert life['completed_bindings']==prior_life['completed_bindings']
assert len(life['new_completed_scoped_clauses'])==89
assert life['new_exact_local_discharges']==[]
port = read(packet['successor_test_portfolio'])
tests=port['tests']
assert port['successor_campaign']==424 and port['successor_opened'] is False
assert [t['ordinal'] for t in tests]==list(range(1,90))
assert port['completed_literal_inputs']==prior_life['completed_bindings']
for t,row in zip(tests,rows):
    assert t['consumes_record_ids']==[row['id']]
    assert at(t['current_scoped_input_ref'])==row
    assert t['next_exact_test']==row['next_exact_test']
parents = read(packet['current_parent_passes'])['parents']
assert {r['commitment_id'] for r in parents}=={q['commitment_id'] for q in scope['questions']}
assert len(parents)==63

old_sources=read(inputs['source_followups']); sources=read(packet['source_followups'])
assert sources['source_actions']==old_sources['source_actions']
assert sources['additional_source_followups'][:133]==old_sources['additional_source_followups']
assert len(sources['source_actions'])==46 and len(sources['additional_source_followups'])==138
assert len({s['id'] for s in sources['additional_source_followups']})==138
source_rows=read(packet['source_consumer_probes'])['rows']
old_source_rows=read(inputs['source_consumer_probes'])['rows']
source_keys={source_pair(r) for r in source_rows}
assert len(source_keys)==len(source_rows)==1340
assert {source_pair(r) for r in old_source_rows}<=source_keys
for t in tests:
    assert {(r['source_kind'],r['source_id'],t['ordinal']) for r in t['source_specific_consumer_followups']}=={k for k in source_keys if k[2]==t['ordinal']}

old_discoveries=read(inputs['new_discovery_handoff'])['questions']
discoveries=read(packet['new_discovery_handoff'])['questions']
discovery_by={r['id']:r for r in discoveries}
assert len(discoveries)==len(discovery_by)==1174
assert sum(len(r['tests']) for r in discoveries)==6687
assert len(old_discoveries)==1132 and sum(len(r['tests']) for r in old_discoveries)==6373
for old in old_discoveries:
    new=discovery_by[old['id']]
    assert at(new['historical_discovery'])==old
    assert set(old['tests'])<=set(new['tests'])
    for n in old['tests']:
        assert at(new['declared_primary_next_questions_by_consumer'][str(n)]['exact_inherited_consumer_question'])==old['declared_primary_next_questions_by_consumer'][str(n)]
for t in tests:
    assert {r['id'] for r in t['additional_discovery_questions']}=={q['id'] for q in discoveries if t['ordinal'] in q['tests']}
discussion=read(inputs['discussion_supplement'])['commitments']
discussion_rows=read(packet['mandatory_discussion_consumers'])['rows']
assert len(discussion)==5 and len(discussion_rows)==54
assert {(r['persistent_question_id'],r['consumer_test_ordinal']) for r in discussion_rows}=={(q['persistent_question_id'],n) for q in discussion for n in q['consumer_test_ordinals']}
for r in discussion_rows:
    q=at(r['full_original_question'])
    assert r['full_original_success_predicate']==q['success_predicate']
    assert r['persistent_question_closed'] is False
residual=read(packet['residual_decisions'])['residual_targets']
assert set(residual)=={r['id'] for r in rows}
assert {pair(b) for target in residual.values() for b in target['existing_bindings']+target['cross_line_guard_bindings']}==old_pending
assert all(not r['full_parent_closed'] and not r['new_pending_records'] for r in residual.values())

# Read actual source bodies: alias normalization does not create new source identities.
aliases=read(packet['exact_source_body_alias_audit'])
def all_pins(value):
    if isinstance(value,dict):
        if {'path','bytes','sha256'}<=value.keys(): yield {k:value[k] for k in ('path','bytes','sha256')}
        for child in value.values(): yield from all_pins(child)
    elif isinstance(value,list):
        for child in value: yield from all_pins(child)
for r in aliases['rows']:
    body=r['exact_primary_body'];assert pin(body['path'])==body
    historical=at(r['historical_active_source'])
    if 'read' in historical and 'manifest' in historical['read']:
        historical=dict(historical,resolved_primary_read=at(historical['read']))
    assert any(p['sha256']==body['sha256'] and p['bytes']==body['bytes'] for p in all_pins(historical))
    current=at(r['current_read'])
    assert any(p['sha256']==body['sha256'] and p['bytes']==body['bytes'] for p in all_pins(current))

# Exact discovery disjunctions can finish while their original compound comparisons stay open.
operand=read(packet['discovery_operand_lifecycle'])
new_completed=[r for r in operand['rows'] if r.get('original_discovery_producer_question_completed') and not r.get('previous_completed_operand')]
assert {r['id'] for r in new_completed}=={'t422-integral-signed-successor','t422-integral-bogomolov-successor'}
old_discovery_by={q['id']:q for q in old_discoveries}
for r in new_completed:
    assert r['watched_consumers']==old_discovery_by[r['id']]['tests']
    assert r['watched_compound_comparisons_still_pending'] is True
    assert r['whole_binding_closed'] is r['whole_parent_closed'] is False
    assert ' or ' in r['original_literal_question']

# Independent checks of the actual small, pure authority gates; no publication execution.
eng=R/D/'publication-engineering';prep=R/D/'publication-prep'
tree=ast.parse((eng/'finish_campaign_v9.py').read_text())
names={'need','zero','final_state_assertions','merge_final_report','trajectory_report_fields'}
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
assert {n.name for n in nodes}==names
ns=dict(C=423,NEXT=424,re=re)
exec(compile(ast.Module(body=nodes,type_ignores=[]),'reviewed-pure-closure-gates','exec'),ns)
flags=['clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor']
state=dict(campaign=423,successor_campaign=424,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0,**{k:True for k in flags})
valid=ns['final_state_assertions'](state)
assert valid['eligible_for_tool_goal_completion'] is True and valid['goal_complete'] is False
assert valid['enclosing_goal_completion_requires_aggregate_review'] is False
rejected=[]
def reject(label,fn):
    try: fn()
    except (ValueError,AssertionError): rejected.append(label)
    else: raise AssertionError('Hostile accepted: '+label)
for flag in flags: reject(flag,lambda flag=flag:ns['final_state_assertions'](dict(state,**{flag:False})))
reject('unpushed-remote',lambda:ns['final_state_assertions'](dict(state,remote_head='b'*40)))
reject('wrong-successor',lambda:ns['final_state_assertions'](dict(state,successor_campaign=423)))
reject('boolean-promotion',lambda:ns['final_state_assertions'](dict(state,automatic_promotions=False)))
reject('metadata-shadow',lambda:ns['merge_final_report'](state,valid,campaign=423))
tc=dict(status='PASS',automatic_promotions=0,canonical_records=22,training_effective_sample_size=0)
projected=ns['trajectory_report_fields'](tc)
assert projected['trajectory_check_result']==tc and 'status' not in projected and 'automatic_promotions' not in projected
reject('failed-trajectory',lambda:ns['trajectory_report_fields'](dict(tc,status='FAIL')))
reject('trajectory-promotion',lambda:ns['trajectory_report_fields'](dict(tc,automatic_promotions=1)))
reject('trajectory-reserved-key',lambda:ns['trajectory_report_fields'](dict(tc,trajectory_check_result={})))

facts=dict(selected_records=89,original_pending_bindings=2272,pending_facets=557,
           pending_parents=63,completed_input_prefix=158,original_contexts=5353,
           active_contexts=5067,original_literal_variants=601,
           actual_receiver_pass_identity_checks=actual_pass_checks,
           successor_tests=89,successor_campaign=424,successor_opened=False,
           source_identities=184,source_consumer_pairs=1340,
           discovery_identities=1174,discovery_consumer_pairs=6687,
           discussion_questions=5,discussion_consumer_pairs=54,
           new_whole_binding_closures=0,new_scoped_discovery_producer_completions=2)
detail=save('independent-assembly-validation-v1.json',dict(
    schema='Theory423IndependentPublicationAssemblyValidation-v1',status='PASS-ADVISORY',
    automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,
    independent_of_continuity_assembly=True,implementation=pin(str(Path(__file__).relative_to(R))),
    selected_records=pin(selected_path),continuity_advisory=pin(packet_path),
    opening_operative_view=inputs['operative_binding_view'],facts=facts,
    helper_hostile_rejections=rejected,helper_semantics='Single423 authorization and unopened424; native versus checked authority; exact root roles; final clean/upstream/live remote gate; collision-safe trajectory metadata; immutable old ledger prefix and reconstructible bounded suffix.',
    nonoperative_inventory_qualification='test_closure_report_v1.py is a copied historical repair test with obsolete staging and aggregate-goal assumptions. It is not called by current publication or closure and receives no current validation credit.',
    scope='Exact current identities, original predicates, current producer references, completed-prefix and successor-consumer conservation. This does not independently re-prove every mathematical result and does not claim independent experiment per consumer.',
    new_proof_credit=0,source_implementation_credit=0,authoritative_paths_written=[]))
print(json.dumps(dict(status='PASS-ADVISORY',report=detail,facts=facts),sort_keys=True))
