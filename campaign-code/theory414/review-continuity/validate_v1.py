"""Independent full conservation audit; does not import the assembler or promote mathematics."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import gzip,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory414/';P=str(O.relative_to(R))+'/'
cache={};checked={};stats={};resolved={};semantic_count=0

def canon(j):return(json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def check(p):
 path=p['path'];f=R/path
 if path not in checked:
  b=f.read_bytes();assert len(b)==p['bytes']and sha256(b).hexdigest()==p['sha256'],p;checked[path]={k:p[k]for k in ('path','bytes','sha256')};stats[path]=f.stat()
 else:assert checked[path]=={k:p[k]for k in ('path','bytes','sha256')}and f.stat()==stats[path],p
 return path

def rd(p):
 if isinstance(p,dict):p=check(p)
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def resolve(r):
 global semantic_count
 k=(check(r['manifest']),r['json_pointer']);semantic_count+=1
 if k not in resolved:
  j=rd(r['manifest'])
  for token in r['json_pointer'].split('/')[1:]:
   token=token.replace('~1','/').replace('~0','~');j=j[int(token)]if isinstance(j,list)else j[token]
  resolved[k]=j
 return resolved[k]
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():check(x)
  elif {'manifest','json_pointer'}<=x.keys():resolve(x)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
def key(r):return r['commitment_id'],r['facet_id']
def sk(r):return r['source_kind'],r['source_id'],r['consumer_test_ordinal']
A=rd(P+'advisory-packet-v1.json');I=rd(D+'root/opening/inventory-v1.json');IN=I['complete_inputs'];S=rd(D+'root/execution-scope-v1.json');C=rd(A['root_selected'])['records'];B=rd(A['complete_binding_supplement'])['rows'];OLD=rd(IN['complete_binding_handoff'])['rows'];route=rd(A['literal_routing_repair'])['rows'];oldroute=rd(IN['complete_receiver_routing'])['rows'];V=rd(A['literal_variant_adjudications'])['rows'];OV=rd(IN['complete_literal_variants'])['rows'];contexts=rd(IN['complete_context_inventory'])['contexts'];by={r['ordinal']:r for r in C}
AD=rd(A['binding_completion_admission']);added=AD['completed_bindings'];closed={key(r)for r in added};adby={key(r):r for r in added};priorclosed={key(r)for r in OLD if r['facet_closed']};allpairs={key(r)for r in B};pending=allpairs-priorclosed-closed
assert len(B)==len(OLD)==2299 and len(V)==len(OV)==601 and len(C)==89 and list(by)==list(range(1,90))
assert len(priorclosed)==12 and len(closed)==12 and not(priorclosed&closed)and len(pending)==2275
assert len({key(r)for r in B})==2299 and len({r['facet_id']for r in B})==562 and len({r['commitment_id']for r in B})==63
assert AD['root_adjudicated']and AD['automatic_promotions']==0 and AD['selected_records']==A['root_selected']and AD['independent_review']==A['independent_whole_binding_review']
cr=rd(AD['independent_review']);assert cr['accepted_bindings']==added and cr['recommendation']=='ACCEPT-EXACT-LITERAL-BINDINGS'
for r in added:
 lr=r['literal_reference'];lit=resolve(dict(manifest={k:lr[k]for k in ('path','bytes','sha256')},json_pointer=lr['json_pointer']));assert key(lit)==key(r)and lit['literal_facet_question']==r['literal_facet_question']and lit['literal_completion_test']==r['literal_completion_test']and lit['guards']==r['literal_guards']
 assert r['full_literal_predicate_proved']and not r['full_parent_closed']and r.get('new_mathematical_proof_credit',0)==r.get('new_execution_credit',0)==0
 assert set(r['record_ids'])<={c['id']for c in C}
 for p in r['proof_evidence']+r['dependency_evidence']:check(p)
ctx=defaultdict(list)
for i,r in enumerate(contexts):ctx[key(r)].append(i)
assert len(contexts)==5353 and sum(len(ctx[k])for k in allpairs-priorclosed)==5119
for i,(b,old,t,ot)in enumerate(zip(B,OLD,route,oldroute)):
 k=key(b);assert k==key(old)==key(t)==key(ot)and b['current_array_index']==i and b['binding_index']==old['binding_index']==t['binding_index']and b['all_context_indices']==ctx[k]
 for f in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','registered_required_producer']:assert b.get(f)==old.get(f),(i,f)
 assert not b['broader_parent_closed']and not b['independent_experiment_per_binding']
 if k in priorclosed:
  assert resolve(b['inherited_completed_binding'])==old and b['facet_closed']and b['current_literal_completion']==old['current_literal_completion']and b['current_residual']==old['current_residual']
  assert key(resolve(b['current_completed_input_consumption_pass']))==k and b['completed_input_reproof_credit']==0 and t==ot
  watches=b['current_completed_input_watched_passes']
 else:
  assert resolve(b['inherited_complete_coverage'])==old and b['facet_closed']is(k in closed)and not b['original_literal_guard_executed']
  assert key(resolve(b['actual_primary_receiver_pass']))==k;watches=b['current_watched_producer_passes']
  assert t['execution_owner']==ot['execution_owner']
  if k in closed:
   assert resolve(b['current_literal_completion'])==adby[k]and b['current_residual']['lifecycle_closed']and t['inherited_current_changed_producer_test_ordinals']==ot['current_changed_producer_test_ordinals']
   assert t['current_changed_producer_test_ordinals']==[r['ordinal']for r in C if r['id']in adby[k]['record_ids']]
  else:assert t['current_changed_producer_test_ordinals']==ot['current_changed_producer_test_ordinals']
 for w in watches:assert key(resolve(w['actual_pass']))==k
for role,p in I['roles'].items():
 view=rd(p)['literal_binding_obligations'];owned={i for i,b in enumerate(B)if b['lane']==role};watched={i for i,b in enumerate(B)if any(w['role']==role for w in b.get('current_completed_input_watched_passes',b['current_watched_producer_passes']))}
 assert owned==set(view['owned_literal_binding_indices'])and watched==set(view['watched_literal_binding_indices'])
for v,old in zip(V,OV):
 for f in ('facet_id','literal_question','literal_completion_test'):assert v[f]==old[f]
 if old['complete_literal_question_answered']:assert v==old
 else:
  occurrences={key(r)for r in v['all_current_binding_occurrences']};assert v['complete_literal_question_answered']is(bool(occurrences)and occurrences<=closed)
  assert {key(r)for r in v['completed_binding_pairs_for_this_predicate']}==occurrences&closed
life=rd(A['local_debt_lifecycle']);oldlife=rd(S['local_debt_lifecycle']);assert life['completed_bindings']==oldlife['completed_bindings']+added and len(oldlife['completed_bindings'])==143 and len(life['completed_bindings'])==155
assert life['partial_completed_clauses']==oldlife['partial_completed_clauses']and life['partial_transitions']==oldlife['partial_transitions']and len(life['new_completed_scoped_clauses'])==89 and life['new_exact_local_discharges']==added
res=rd(A['residual_decisions']);assert set(res['residual_targets'])=={r['id']for r in C}and {key(b)for t in res['residual_targets'].values()for b in t['cross_line_guard_bindings']}==pending
for c in C:
 t=res['residual_targets'][c['id']];assert t['remaining_operand']==c['remaining_operand']and t['next_action']==c['next_exact_test']and not t['full_parent_closed']
H=rd(A['new_discovery_handoff'])['questions'];OH=rd(IN['new_discovery_handoff'])['questions'];IC=rd(A['inherited_discovery_complete_consumers'])['rows'];hm={r['id']:r for r in H};assert len(hm)==len(H)
expected={(q['id'],n)for q in OH for n in q['tests']};assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in IC}==expected and len(expected)==3798 and len(OH)==731
for i,q in enumerate(OH):
 d=H[i];assert d['id']==q['id']and set(q['tests'])<=set(d['tests'])and resolve(d['historical_discovery'])==q
 for n in q['tests']:assert resolve(d['declared_primary_next_questions_by_consumer'][str(n)]['exact_inherited_consumer_question'])==q['declared_primary_next_questions_by_consumer'][str(n)]
for r in IC:
 for v in [r['primary_substantive_consumer_pass']]+r['all_primary_consumer_views']:
  p=resolve(v);assert p.get('discovery_id',p.get('question_id'))==r['discovery_id']and p['consumer_test_ordinal']==r['consumer_test_ordinal']
 assert not r['whole_parent_closed']and not r['independent_execution_credit']and not r['original_consumer_interface_supplied']
aliases=rd(A['blind_question_identity_qualification']).get('aliases',{})
for row in rd(A['discovery_identity_audit'])['rows']:
 if 'primary'not in row:continue
 raw=resolve(row['primary']);canonical=aliases.get(raw['id'],raw['id']);assert canonical==row['id']and canonical in hm
 ns=raw.get('consumer_test_ordinals',raw.get('candidate_successor_test_ordinals',raw.get('consumers')));assert set(ns)<=set(hm[canonical]['tests'])
for path,field in [('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-question-proposals-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/marking/new-discoveries-v1.json','questions'),('runtime/new-discoveries-v1.json','questions'),('root/cross-lineage/new-discoveries-v1.json','questions'),('root/blind-question-handoff-v1.json','questions')]:
 for q in rd(D+path)[field]:assert aliases.get(q['id'],q['id'])in hm and set(q.get('consumer_test_ordinals',q.get('candidate_successor_test_ordinals',q.get('consumers'))))<=set(hm[aliases.get(q['id'],q['id'])]['tests'])
assert all(not d['whole_parent_closed']and d['mandatory_successor_consumers']for d in H)
SF=rd(A['source_followups']);OS=rd(IN['source_followups']);SC=rd(A['source_consumer_probes'])['rows'];OSC=rd(IN['source_consumer_probes'])['rows'];updates=rd(A['current_source_updates'])['rows']
assert SF['source_actions']==OS['source_actions']and SF['additional_source_followups'][:94]==OS['additional_source_followups']and len(SF['additional_source_followups'])==98
assert len({r['id']for r in SF['additional_source_followups']})==98
assert {sk(r)for r in SC}=={sk(r)for r in OSC}|{(r['source_kind'],r['source_id'],n)for r in updates for n in r['consumer_test_ordinals']}and len({sk(r)for r in SC})==len(SC)
for r in SC[:647]:
 assert resolve(r['full_inherited_source_consumer'])==next(x for x in OSC if sk(x)==sk(r))
 for v in r['all_primary_source_consumer_views']:
  x=resolve(v);assert str(x['source_id'])==str(r['source_id'])and x['consumer_test_ordinal']==r['consumer_test_ordinal']
assert {r['id']for r in SF['additional_source_followups'][94:]}=={'t414-triangular-2609.17233v3','t414-doublecover-duality-2609.35724','t414-determinant-2609.23722v1','fonollosa-2609.33491-Kummer-valuation-marking'}
assert not {'dembele-2023-Dieudonne','t413-joint-CM15-torus'}&{r['source_id']for r in SC}
T=rd(A['successor_test_portfolio']);assert len(T['tests'])==89 and T['successor_campaign']==415 and not T['successor_opened']
for n,t in enumerate(T['tests'],1):
 c=by[n];assert t['ordinal']==n and t['consumes_record_ids']==[c['id']]and resolve(t['current_scoped_input_ref'])==c and t['current_exact_residuals']==[c['remaining_operand']]and t['current_qualified_guards']==c['guards']
 if n!=87:assert t['next_exact_test']==c['next_exact_test']
 assert {resolve(r)['current_array_index']for r in t['complete_literal_binding_obligations']}=={i for i,r in enumerate(route)if n in r['current_changed_producer_test_ordinals']and key(r)in pending}
 assert {key(resolve(r))for r in t['completed_literal_binding_inputs']}=={key(r)for r in added if c['id']in r['record_ids']}
 assert {r['id']for r in t['additional_discovery_questions']}=={d['id']for d in H if n in d['tests']}
 assert {(r['source_kind'],r['source_id'])for r in t['source_specific_consumer_followups']}=={(r['source_kind'],r['source_id'])for r in SC if n==r['consumer_test_ordinal']}
assert rd(A['current_context_role_map'])['root_adjudicated']and A['new_whole_binding_closures']==12 and A['automatic_promotions']==0 and A['native_ports']==0
assert len(rd(A['per_binding_completion_audit'])['rows'])==2299
for path,codec in rd(A['serialization_audit'])['outputs'].items():
 raw=(R/path).read_bytes();decoded=gzip.decompress(raw)if path.endswith('.gz')else raw
 assert len(raw)==codec['stored_bytes']<100_000_000 and len(decoded)==codec['decoded_bytes']and sha256(decoded).hexdigest()==codec['decoded_sha256']and canon(json.loads(decoded))==decoded
for p in O.glob('*-v1.json'):
 if p.name not in ('independent-validation-v1.json','seal-v1.json'):walk(rd(str(p.relative_to(R))))
for p in O.glob('*-v1.json.gz'):walk(rd(str(p.relative_to(R))))
for p,st in stats.items():assert(R/p).stat()==st,('Changed validation input',p)
report=dict(schema='Theory414IndependentContinuityValidation-v1',status='PASS',historical_binding_rows=2299,opening_pending_bindings=2287,inherited_completed_consumption_rows=12,parents=63,contexts=5353,pending_contexts=sum(len(ctx[k])for k in pending),pending_bindings=len(pending),pending_facets=len({f for c,f in pending}),completed_inputs=155,completed_contexts=len(contexts)-sum(len(ctx[k])for k in pending),literal_variants=601,successor_tests=89,inherited_discovery_groups=731,inherited_discovery_consumers=3798,current_discovery_groups=len(H),current_discovery_consumers=sum(len(d['tests'])for d in H),source_identities=144,source_consumers=len(SC),new_source_identities=4,whole_binding_closures=12,new_mathematical_proof_credit_for_recoveries=0,unique_checked_file_pins=len(checked),resolved_semantic_references=semantic_count,unique_semantic_references=len(resolved),pinned_inputs_stable=True,scope='Exact identity, literal predicate, historical closure, current source/discovery consumer and complete successor conservation. Root and independent mathematical reviews retain the authority boundary.',automatic_promotions=0)
b=canon(report);out=O/'independent-validation-v1.json';assert not out.exists()or out.read_bytes()==b;out.write_bytes(b);print(json.dumps(report,indent=2))
