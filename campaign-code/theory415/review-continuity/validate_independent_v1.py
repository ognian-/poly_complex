"""Independent full-identity/consumer/authority validation; does not import assembly."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict,Counter
import json,gzip
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent; D='campaign-code/theory415/'; P=str(O.relative_to(R))+'/'
cache={}; checked={}; pin_cache={}
def pin(p):
 if p not in pin_cache:
  b=(R/p).read_bytes();pin_cache[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pin_cache[p]
def rd(p):
 if isinstance(p,dict):
  assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')};p=p['path']
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def resolve(r):
 j=rd(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:j=j[int(k)]if isinstance(j,list)else j[k.replace('~1','/').replace('~0','~')]
 return j
def pair(r):return r['commitment_id'],r['facet_id']
def sourcepair(r):return r['source_kind'],r['source_id'],r['consumer_test_ordinal']
H=rd(P+'historical-preseal-pin-qualification-v1.json');historical_allowed={};historical_seen=set()
for i,h in enumerate(H['rows']):
 origin=h['observation_manifest']['path'];assert origin==P+'opening-semantic-input-audit-v1.json'
 assert resolve(dict(manifest=h['observation_manifest'],json_pointer=h['json_pointer']))==h['historical_declared_pin']
 assert pin(h['current_sealed_pin']['path'])==h['current_sealed_pin']
 historical_allowed[(origin,h['json_pointer'])]=h['historical_declared_pin']
 historical_allowed[(P+'historical-preseal-pin-qualification-v1.json','/rows/'+str(i)+'/historical_declared_pin')]=h['historical_declared_pin']
assert len(H['rows'])==3 and H['operative_current_pin_exceptions']==0
def nestedpins(x,origin,pointer=''):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   key=x['path'];decl={k:x[k]for k in ('path','bytes','sha256')}
   if(origin,pointer)in historical_allowed:
    assert historical_allowed[origin,pointer]==decl;historical_seen.add((origin,pointer))
   elif key in checked:assert checked[key]==decl,('CONFLICTING_DECLARED_PINS',key,checked[key],decl)
   else:assert pin(key)==decl,('CURRENT_PIN_MISMATCH',pin(key),decl);checked[key]=decl
  for k,v in x.items():nestedpins(v,origin,pointer+'/'+k.replace('~','~0').replace('/','~1'))
 elif isinstance(x,list):
  for i,v in enumerate(x):nestedpins(v,origin,pointer+'/'+str(i))
A=rd(P+'advisory-packet-v3.json'); I=rd(D+'root/opening/inventory-v1.json'); IN=I['complete_inputs']; S=rd(D+'root/execution-scope-v1.json'); selected=rd(A['root_selected'])['records']; assert len(selected)==89
assert A['new_whole_binding_closures']==0 and A['binding_completion_admission']is None and A['broad_parent_closures']==0
raw=rd(A['raw_complete_binding_history']); old=rd(IN['complete_binding_handoff']); active=rd(A['complete_binding_supplement'])
assert len(raw['rows'])==len(old['rows'])==2299 and len(active['rows'])==2275
oldby={pair(r):r for r in old['rows']}; rawby={pair(r):r for r in raw['rows']}; activeby={pair(r):r for r in active['rows']}
assert len(rawby)==2299 and set(rawby)==set(oldby)
operative={tuple(x)for x in rd(S['operative_binding_view'])['operative_pairs']}; assert set(activeby)==operative
assert {pair(r)for r in raw['rows']if not r['facet_closed']}==operative
assert len({r['facet_id']for r in active['rows']})==558 and len({r['commitment_id']for r in active['rows']})==63
for k,r in rawby.items():
 for f in ('original_question','original_completion_test','original_parent_question','original_parent_completion_test','binding_index'):
  if f in oldby[k]:assert r[f]==oldby[k][f],(k,f)
 if k in operative:
  assert not r['facet_closed'] and not r['broader_parent_closed']
  resolve(r['actual_primary_receiver_pass'])
  for w in r['current_watched_producer_passes']:resolve(w['actual_pass'])
 else:
  assert r['current_literal_completion']==oldby[k]['current_literal_completion'] and r['completed_input_reproof_credit']==0
contexts=rd(IN['complete_context_inventory'])['contexts']; assert len(contexts)==5353
ctxby=defaultdict(list)
for i,r in enumerate(contexts):ctxby[pair(r)].append(i)
for k,r in rawby.items():assert r['all_context_indices']==ctxby[k]
assert sum(len(ctxby[k])for k in operative)==5070
life=rd(A['local_debt_lifecycle']); oldlife=rd(S['local_debt_lifecycle']); assert life['completed_bindings']==oldlife['completed_bindings'] and len(life['completed_bindings'])==155
variants=rd(A['literal_variant_adjudications'])['rows']; oldvariants=rd(IN['complete_literal_variants'])['rows']; assert len(variants)==len(oldvariants)==601
for a,b in zip(variants,oldvariants):
 for k in ('facet_id','literal_question','literal_completion_test'):assert a[k]==b[k]
 assert a['complete_literal_question_answered']==b['complete_literal_question_answered']
portfolio=rd(A['successor_test_portfolio']); assert len(portfolio['tests'])==89
for i,(t,c)in enumerate(zip(portfolio['tests'],selected)):
 assert t['ordinal']==c['ordinal']==i+1 and t['next_exact_test']==c['next_exact_test'] and t['consumes_record_ids']==[c['id']]
 assert not t['current_record_next_exact_test_is_historical_after_current_closure']
 assert resolve(t['current_scoped_input_ref'])==c
 assert t['completed_results_are_inputs'] and t['broader_parents_remain_open']
SF=rd(A['source_followups']); OSF=rd(IN['source_followups']); assert SF['source_actions']==OSF['source_actions'] and SF['additional_source_followups'][:98]==OSF['additional_source_followups']
assert len(SF['source_actions'])==46 and len(SF['additional_source_followups'])==105
source=rd(A['source_consumer_probes'])['rows']; oldsource=rd(IN['source_consumer_probes'])['rows']; sourcekeys={sourcepair(r)for r in source}; oldkeys={sourcepair(r)for r in oldsource}
assert len(sourcekeys)==len(source) and len(oldkeys)==761 and oldkeys<=sourcekeys
updates=rd(A['current_source_updates'])['rows']; aliases=rd(P+'source-alias-identity-evidence-v1.json')['aliases']; application_refs=set()
for u in updates:
 original=resolve(u['full_literal_original_source_record']);assert original==u['raw_original_record']
 application_refs.add((u['full_literal_original_source_record']['manifest']['path'],u['full_literal_original_source_record']['json_pointer']))
 rawid=original.get('id',original.get('source_id',original.get('source_action_ordinal')));sid=aliases.get(str(rawid),rawid);sid=int(sid)if str(sid).isdecimal()else sid
 assert u['id']==sid
 assert all((u['source_kind'],sid,n)in sourcekeys for n in u['consumer_test_ordinals'])
expected_source=set(oldkeys)|{(u['source_kind'],u['id'],n)for u in updates for n in u['consumer_test_ordinals']};assert sourcekeys==expected_source
source_inputs=[('analytic/new-source-followups-v1.json','sources'),('analytic/new-source-followups-v1.json','source_action_addenda'),('analytic/new-source-followups-v1.json','web_sources'),('integral-history/new-source-followups-v1.json','rows'),('integral-history/additional-source-proposal-v1.json','rows'),('geometry/new-source-followups-v1.json','followups'),('root/marking/new-source-followups-v1.json','additional_source_followups')]
expected_apprefs={(D+p,'/'+k+'/'+str(i))for p,k in source_inputs for i in range(len(rd(D+p)[k]))}
for ep in A.get('extra_source_application_inputs',[]):expected_apprefs.update((ep['path'],'/rows/'+str(i))for i in range(len(rd(ep)['rows'])))
assert application_refs==expected_apprefs
assert len(rd(A['source_identity_merge_audit'])['new_source_ids'])==7
assert any(u['id']==4 and u['full_literal_original_source_record']['json_pointer'].startswith('/source_action_addenda/')for u in updates)
for r in source:
 if sourcepair(r)in oldkeys:assert r['source_specific_original_question_preserved'] and not r['original_source_predicate_closed']
HD=rd(IN['new_discovery_handoff']); ND=rd(A['new_discovery_handoff']); inherited={d['id']:d for d in HD['questions']}; current={d['id']:d for d in ND['questions']};assert len(inherited)==767 and len(current)==len(ND['questions']) and set(inherited)<=set(current)
oldpairs={(d['id'],n)for d in HD['questions']for n in d['tests']};newpairs={(d['id'],n)for d in ND['questions']for n in d['tests']};assert len(oldpairs)==4022 and oldpairs<=newpairs
IC=rd(A['inherited_discovery_complete_consumers'])['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in IC}==oldpairs and len(IC)==4022
for did,d in inherited.items():
 now=current[did];assert resolve(now['historical_discovery'])==d
 for n in d['tests']:assert resolve(now['declared_primary_next_questions_by_consumer'][str(n)]['exact_inherited_consumer_question'])==d['declared_primary_next_questions_by_consumer'][str(n)]
question_inputs=[('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-question-proposals-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/marking/new-discoveries-v1.json','questions'),('runtime/new-discoveries-v1.json','questions')]
for p,k in question_inputs:
 for d in rd(D+p)[k]:
  assert d['id']in current;out=current[d['id']]
  if 'full_primary_discovery_before_qualification'in out:assert resolve(out['full_primary_discovery_before_qualification'])==d
for ep in A.get('extra_discovery_question_inputs',[]):
 for d in rd(ep)['questions']:
  assert d['id']in current;out=current[d['id']]
  refs=([out['full_primary_discovery_before_qualification']]if 'full_primary_discovery_before_qualification'in out else[])+[a['full_record']for a in out.get('current_question_addenda',[])]
  assert any(resolve(r)==d for r in refs)
  ns=d.get('consumer_test_ordinals',d.get('candidate_successor_test_ordinals'));assert set(ns)<=set(out['tests'])
cable=current['t415-analytic-cable-domain-star-compatible-action'];assert cable['completed_subclause_qualification']['raw_question_retained'] and not cable['completed_subclause_qualification']['new_whole_closure']
assert 'Consume the explicit equivalent graph-metric star representation'in cable['next_exact_test']
BTESTS={1,3,28,35,37,38,39,53,54,55,56,58,60,61,65,66,67,70,72,75,83}; route=rd(A['literal_routing_repair'])['rows']; routeby={pair(r):r for r in route}
for k,r in activeby.items():
 ns=set(routeby[k]['current_changed_producer_test_ordinals']); late=r['current_producer_change_reconciliation']['late_current_producer_addenda'];assert bool(late)==bool(ns&BTESTS)
 if late:assert {n for z in late for n in z['matched_consumer_test_ordinals']}==ns&BTESTS
for r in source+IC:
 late=r['current_producer_change_reconciliation']['late_current_producer_addenda'];assert bool(late)==(r['consumer_test_ordinal']in BTESTS)
for t in portfolio['tests']:assert bool(t['late_current_producer_addenda'])==(t['ordinal']in BTESTS)
assert any(set(q['tests'])>=BTESTS and 'bidomain'in q['id']for q in ND['questions']if q['id']not in inherited)
# All existing donor/owner joins remain literal identities; no generated pair gets execution credit.
joins=rd(A['current_crosslane_donor_joins'])['rows'];jc=Counter(r['historical_owner']for r in joins);assert jc=={'analytic':31,'geometry':25,'integral-history':35}
for r in joins:assert not r['original_receiver_interface_supplied']and r['independent_execution_credit']==0
for p in O.glob('*'):
 if p.is_file():assert p.stat().st_size<100_000_000,p
# Validate direct pins in all assembly products, resolving original producer refs exactly.
for p in sorted(O.glob('*.json*')):
 if p.name.startswith('independent-full-validation'):continue
 if p.name.endswith('.json')or p.name.endswith('.json.gz'):nestedpins(rd(str(p.relative_to(R))),str(p.relative_to(R)))
assert historical_seen==set(historical_allowed)
result=dict(historical_preseal_observations_qualified=3,operative_current_pin_exceptions=0,schema='Theory415IndependentCompleteContinuityValidation-v1',status='PASS',advisory=pin(P+'advisory-packet-v3.json'),pending_bindings=2275,completed_inputs=155,facets=558,parents=63,raw_historical_bindings=2299,literal_variants=601,historical_contexts=5353,active_contexts=5070,completed_contexts=283,original_tests=89,successor_tests=89,inherited_discovery_identities=767,inherited_discovery_pairs=4022,current_discovery_identities=len(current),current_discovery_pairs=len(newpairs),inherited_source_identities=144,current_source_identities=151,inherited_source_pairs=761,current_source_pairs=len(sourcekeys),raw_source_applications=len(updates),explicit_source_aliases=len(aliases),late_bidomain_consumers=21,peer_only_joins=dict(jc),verified_direct_pins=len(checked),new_whole_binding_closures=0,independent_experiment_credit=0,automatic_promotions=0)
p=O/'independent-full-validation-v1.json';b=(json.dumps(result,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps(result,indent=2))
