"""Independent conservation audit. Does not import the assembler or promote mathematics."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict,Counter
import gzip,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory412/';P=str(O.relative_to(R))+'/'
cache={};checked={};stats={};semantic_count=0

def canon(j):return(json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def check(p):
 path=p['path'];f=R/path
 if path not in checked:
  b=f.read_bytes();assert len(b)==p['bytes']and sha256(b).hexdigest()==p['sha256'],p;checked[path]=dict(p);stats[path]=f.stat()
 else:assert checked[path]==p and f.stat()==stats[path],p
 return path

def rd(p):
 if isinstance(p,dict):p=check(p)
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def resolve(r):
 global semantic_count
 j=rd(r['manifest'])
 for token in r['json_pointer'].split('/')[1:]:
  token=token.replace('~1','/').replace('~0','~');j=j[int(token)]if isinstance(j,list)else j[token]
 semantic_count+=1;return j

def walk(x):
 if isinstance(x,dict):
  if set(x)=={'path','bytes','sha256'}:check(x)
  elif {'manifest','json_pointer'}<=x.keys():resolve(x)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)

def key(r):return r['commitment_id'],r['facet_id']
A=rd(P+'advisory-packet-v1.json');I=rd(D+'opening-continuity/inventory-v1.json');IN=I['complete_inputs'];S=rd(D+'root/execution-scope-v1.json');C=rd(A['root_selected'])['records'];C=sorted(C,key=lambda r:r['ordinal']);B=rd(A['complete_binding_supplement'])['rows'];OLD=rd(IN['complete_binding_handoff'])['rows'];route=rd(A['literal_routing_repair'])['rows'];oldroute=rd(IN['complete_receiver_routing'])['rows'];V=rd(A['literal_variant_adjudications'])['rows'];OV=rd(IN['complete_literal_variants'])['rows'];contexts=rd(IN['complete_context_inventory'])['contexts'];by={r['ordinal']:r for r in C}
assert len(B)==len(OLD)==2299 and len(V)==len(OV)==601 and len(C)==89
assert len({key(r)for r in B})==2299 and len({r['facet_id']for r in B})==562 and len({r['commitment_id']for r in B})==63
ctx=defaultdict(list)
for i,r in enumerate(contexts):ctx[key(r)].append(i)
assert len(contexts)==5353 and sum(len(ctx[key(b)])for b in B)==5168
for i,(b,old,t,ot)in enumerate(zip(B,OLD,route,oldroute)):
 assert key(b)==key(old)==key(t)==key(ot) and b['current_array_index']==i
 assert b['binding_index']==old['binding_index']==t['binding_index'] and b['all_context_indices']==ctx[key(b)]
 for f in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','registered_required_producer']:
  assert b.get(f)==old.get(f),(i,f)
 assert resolve(b['inherited_complete_coverage'])==old
 assert not b['facet_closed']and not b['broader_parent_closed']and not b['original_literal_guard_executed']and not b['independent_experiment_per_binding']
 assert t['current_changed_producer_test_ordinals']==ot['current_changed_producer_test_ordinals'] and t['execution_owner']==ot['execution_owner']
 primary=resolve(b['actual_primary_receiver_pass']);assert key(primary)==key(b)
 for w in b['current_watched_producer_passes']:assert key(resolve(w['actual_pass']))==key(b)
 vi=resolve(b['receiver_local_argument']['literal_variant_adjudication']);assert(vi['facet_id'],vi['literal_question'],vi['literal_completion_test'])==(b['facet_id'],b['original_question'],b['original_completion_test'])
for v,old in zip(V,OV):
 for f in ('facet_id','literal_question','literal_completion_test'):assert v[f]==old[f]
 assert not v['complete_literal_question_answered']and not v['completed_binding_pairs_for_this_predicate']
# Independent role partition reconstruction, not a count-only check.
for role,p in I['roles'].items():
 view=rd(p)['literal_binding_obligations'];owned={i for i,b in enumerate(B)if b['lane']==role};watched={i for i,b in enumerate(B)if any(w['role']==role for w in b['current_watched_producer_passes'])}
 assert owned==set(view['owned_literal_binding_indices']) and watched==set(view['watched_literal_binding_indices'])
life=rd(A['local_debt_lifecycle']);oldlife=rd(S['local_debt_lifecycle']);assert life['completed_bindings']==oldlife['completed_bindings'] and len(life['completed_bindings'])==131
assert life['partial_completed_clauses']==oldlife['partial_completed_clauses'] and life['partial_transitions']==oldlife['partial_transitions']
assert len(life['new_completed_scoped_clauses'])==89 and not life['new_exact_local_discharges']
res=rd(A['residual_decisions']);assert set(res['residual_targets'])=={r['id']for r in C};assert {key(b)for t in res['residual_targets'].values()for b in t['cross_line_guard_bindings']}=={key(b)for b in B}
for c in C:
 t=res['residual_targets'][c['id']];assert t['remaining_operand']==c['remaining_operand'] and t['next_action']==c['next_exact_test'] and not t['full_parent_closed']
# Discovery identities and exact consumer edges, including late recovered IDs.
H=rd(A['new_discovery_handoff'])['questions'];OH=rd(IN['new_discovery_handoff'])['questions'];IC=rd(A['inherited_discovery_complete_consumers'])['rows'];hm={r['id']:r for r in H};assert len(hm)==len(H)
expected={(q['id'],n)for q in OH for n in q['tests']};actual={(r['discovery_id'],r['consumer_test_ordinal'])for r in IC};assert expected==actual and len(actual)==3340 and len(OH)==647
for i,q in enumerate(OH):
 d=H[i];assert d['id']==q['id'] and set(q['tests'])<=set(d['tests']) and resolve(d['historical_discovery'])==q
 for n in q['tests']:
  rr=d['declared_primary_next_questions_by_consumer'][str(n)];assert resolve(rr['exact_inherited_consumer_question'])==q['declared_primary_next_questions_by_consumer'][str(n)]
for r in IC:
 p=resolve(r['primary_substantive_consumer_pass']);assert p.get('discovery_id',p.get('question_id'))==r['discovery_id']and p['consumer_test_ordinal']==r['consumer_test_ordinal']
 for v in r['all_primary_consumer_views']:
  x=resolve(v);assert x.get('discovery_id',x.get('question_id'))==r['discovery_id']and x['consumer_test_ordinal']==r['consumer_test_ordinal']
 assert not r['whole_parent_closed']and not r['independent_execution_credit']and not r['original_consumer_interface_supplied']
primary_questions=[]
for path,k in [('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-question-proposals-v1.json','questions'),('geometry/new-discoveries-v1.json','questions'),('root/marking/new-discoveries-v1.json','questions'),('runtime/new-discoveries-v1.json','questions')]:
 for q in rd(D+path)[k]:
  ns=q.get('consumer_test_ordinals',q.get('candidate_successor_test_ordinals',q.get('consumers')));assert q['id']in hm and set(ns)<=set(hm[q['id']]['tests']);primary_questions.append(q['id'])
atomic='t412-head-covariant-smoothing-atomic-domain-comparison';assert hm[atomic]['tests']==[7,9,10,12,30,34,37,45,52,55,56,59,61,62,65,70,75]
for did in ['t412-geometric-mixed-two-primary-kernel','t412-finite-NS-monodromy-marked-conic-family','t412-principal-functions-beyond36-catalog']:assert hm[did]['concrete_root_successor_probe_notes']==A['concrete_root_successor_probe_notes']
assert {'t410-catalog-Chow-equality-witness-output','t410-uniform-recorder-cost-and-native-lowering'}<=hm.keys()
assert all(not d['whole_parent_closed']and d['mandatory_successor_consumers']for d in H)
# Source aliases must preserve original arrays and every old/new consumer.
SF=rd(A['source_followups']);OS=rd(IN['source_followups']);SC=rd(A['source_consumer_probes'])['rows'];OSC=rd(IN['source_consumer_probes'])['rows'];updates=rd(A['current_source_updates'])['rows']
assert SF['source_actions']==OS['source_actions'] and SF['additional_source_followups'][:86]==OS['additional_source_followups']
assert len({r['id']for r in SF['additional_source_followups']})==len(SF['additional_source_followups'])
def sk(r):return r['source_kind'],r['source_id'],r['consumer_test_ordinal']
expected_sources={sk(r)for r in OSC}|{(r['source_kind'],r['source_id'],n)for r in updates for n in r['consumer_test_ordinals']};assert {sk(r)for r in SC}==expected_sources and len(SC)==len(expected_sources)
for r in SC[:539]:
 assert resolve(r['full_inherited_source_consumer'])==next(x for x in OSC if sk(x)==sk(r))
 for v in r['all_primary_source_consumer_views']:
  x=resolve(v);assert x['source_id']==r['source_id']and x['consumer_test_ordinal']==r['consumer_test_ordinal']
assert {r['id']for r in SF['additional_source_followups'][86:]}=={'2609.24951v1-polynomial-Shapiro','milne-JV-Jacobian-divisorial-correspondence','dlmf-gamma-beta-2026-10-15'},[r['id']for r in SF['additional_source_followups'][86:]]
assert any(r['literal_source_identity']=='milne-AV2022-dual-isogeny-kernel'and r['id']=='milne-abelian-varieties'for r in updates)
assert any(r['literal_source_identity']=='geometry'and r['id']=='ozeki-2209.01811v2'for r in updates)
assert any(r['literal_source_identity']=='2609.18454v1-normal-cone'and r['id']=='2609.18454v1'for r in updates)
# Every test carries all bindings/discoveries/sources; no returned parent shrinks.
T=rd(A['successor_test_portfolio']);assert len(T['tests'])==89 and T['successor_campaign']==413 and not T['successor_opened']
for n,t in enumerate(T['tests'],1):
 c=by[n];assert t['ordinal']==n and t['consumes_record_ids']==[c['id']]and resolve(t['current_scoped_input_ref'])==c
 assert t['current_exact_residuals']==[c['remaining_operand']] and t['current_qualified_guards']==c['guards']
 if n!=87:assert t['next_exact_test']==c['next_exact_test']
 assert {resolve(r)['current_array_index']for r in t['complete_literal_binding_obligations']}=={i for i,r in enumerate(route)if n in r['current_changed_producer_test_ordinals']}
 assert {r['id']for r in t['additional_discovery_questions']}=={d['id']for d in H if n in d['tests']}
 assert {(r['source_kind'],r['source_id'])for r in t['source_specific_consumer_followups']}=={(r['source_kind'],r['source_id'])for r in SC if n==r['consumer_test_ordinal']}
assert A['new_whole_binding_closures']==0 and A['automatic_promotions']==0 and A['native_ports']==0
# Check all direct pins and semantic references in each newly assembled output.
for p in O.glob('*-v1.json'):
 if p.name not in ('independent-validation-v1.json','seal-v1.json'):walk(rd(str(p.relative_to(R))))
for p in O.glob('*-v1.json.gz'):walk(rd(str(p.relative_to(R))))
for p,st in stats.items():assert(R/p).stat()==st,('Changed validation input',p)
report=dict(schema='Theory412IndependentContinuityValidation-v1',status='PASS',bindings=2299,facets=562,parents=63,contexts=5353,pending_contexts=5168,completed_inputs=131,literal_variants=601,successor_tests=89,inherited_discovery_groups=647,inherited_discovery_consumers=3340,current_discovery_groups=len(H),current_discovery_consumers=sum(len(d['tests'])for d in H),primary_question_rows=len(primary_questions),reviewer_questions=1,source_identities=46+len(SF['additional_source_followups']),source_consumers=len(SC),new_source_identities=len(SF['additional_source_followups'])-86,whole_binding_closures=0,unique_checked_file_pins=len(checked),resolved_semantic_references=semantic_count,pinned_inputs_stable=True,scope='Exact identity, original-predicate, source, discovery, context and successor preservation. Mathematical review remains the pinned fresh reviewers and root adjudication.',automatic_promotions=0)
b=canon(report);out=O/'independent-validation-v1.json';assert not out.exists()or out.read_bytes()==b;out.write_bytes(b);print(json.dumps(report,indent=2))
