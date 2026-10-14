"""Independent identity and literal preservation validation; no mathematical promotion."""
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
import gzip,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D=R/'campaign-code/theory403';cache={}
def read(p):
 p=Path(p)if isinstance(p,str)else R/p['path']
 if not p.is_absolute():p=R/p
 if p not in cache:
  b=p.read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return cache[p]
def checkpin(p):
 b=(R/p['path']).read_bytes();assert len(b)==p['bytes'] and sha256(b).hexdigest()==p['sha256'],p['path']
def resolve(r):
 j=read(r['manifest'])
 for k in r['json_pointer'].strip('/').split('/')if r['json_pointer']else[]:j=j[int(k)]if isinstance(j,list)else j[k]
 return j
P=read(str(O/'advisory-packet-v2.json'))
for k in ['validation','complete_binding_supplement','residual_decisions','residual_handoff','local_debt_lifecycle','successor_test_portfolio','current_parent_passes','source_followups','source_action_addenda','successor_preservation','root_selected']:
 checkpin(P[k])
S=read(str(D/'execution-scope-v2.json'));V=read(S['operative_binding_view']);pairs=set(map(tuple,V['operative_pairs']));B=read(P['complete_binding_supplement']);rows=B['rows'];by={(r['commitment_id'],r['facet_id']):r for r in rows};assert len(rows)==len(by)==2293 and set(by)==pairs
old=read(S['complete_current_inputs']['current_coverage']);oldby={(r['commitment_id'],r['facet_id']):r for r in old['rows']};newpairs=pairs-set(oldby);assert len(newpairs)==37
for k in pairs&set(oldby):
 r,b=by[k],oldby[k]
 for f in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','all_context_indices']:
  assert r[f]==b[f],(k,f)
for r in rows:
 v=resolve(r['receiver_local_argument']['literal_variant_adjudication']);assert v['literal_question']==r['original_question'] and v['literal_completion_test']==r['original_completion_test']
 assert not r['facet_closed'] and not r['broader_parent_closed'] and not r['original_literal_guard_executed']
 assert r['current_primary_qualification_refs'] and any(p['path']==str((D/'review-analytic/review-v1.json').relative_to(R))for p in r['current_primary_qualification_refs'])
 for p in r['current_primary_qualification_refs']:checkpin(p)
assert sum(len(r['all_context_indices'])for r in rows)==5162
assert len({r['facet_id']for r in rows})==561
ctx=read(B['context_inventory']);oldctx=read(S['complete_inputs']['historical_contexts']);assert ctx['contexts'][:5307]==oldctx['contexts'] and len(ctx['contexts'])==5344
assert [r['occurrence_index']for r in ctx['contexts'][5307:]]==list(range(5307,5344))
life=read(P['local_debt_lifecycle']);oldlife=read(S['local_debt_lifecycle']);assert life['completed_bindings']==oldlife['completed_bindings'] and len(life['completed_bindings'])==128
assert not life['new_exact_local_discharges'] and life['new_whole_binding_closures']==0
port=read(P['successor_test_portfolio']);opening=read(S['current_execution_test_portfolio']);assert len(port['tests'])==87
for t,o in zip(port['tests'],opening['tests']):
 assert t['ordinal']==o['ordinal'] and o['id']in t['predecessor_test_ids']
 if 'discussion_question_id'in o:assert o['discussion_question_id']in t['predecessor_test_ids']
 assert t['inherited_original_ordinals']==[o['ordinal']] and t['opening_execution_test']['json_pointer']=='/tests/'+str(o['ordinal']-1)
 assert t['broader_parents_remain_open'] and not t['replay_completed_proofs_as_new_work']
src=read(P['source_followups']);oldsrc=read(S['complete_current_inputs']['source_followups']);assert src['source_actions']==oldsrc['source_actions'] and src['additional_source_followups'][:40]==oldsrc['additional_source_followups'];assert len(src['source_actions'])==46 and len(src['additional_source_followups'])==50
cons=read(P['source_consumer_probes'])['rows'];oldcons=read('campaign-code/theory402/review-continuity/source-consumer-probes-v1.json')['rows'];key=lambda r:(r['source_kind'],r['source_id'],r['consumer_test_ordinal']);assert [key(r)for r in cons[:255]]==[key(r)for r in oldcons];assert len(cons)==290 and len(set(map(key,cons)))==290
H=read(P['new_discovery_handoff'])['questions'];oldH=read('campaign-code/theory402/review-continuity/complete-discovery-handoff-v1.json')['questions'];assert len(oldH)==305
for new,old in zip(H,oldH):assert new['id']==old['id'] and new['tests']==old['tests'] and set(new['declared_primary_next_questions_by_consumer'])==set(old['declared_primary_next_questions_by_consumer'])
assert len({d['id']for d in H})==len(H)
IC=read(P['inherited_discovery_complete_consumers'])['rows'];assert len(IC)==1663 and len({(r['discovery_id'],r['consumer_test_ordinal'])for r in IC})==1663
res=read(P['residual_decisions'])['residual_targets'];rp={(r['commitment_id'],r['facet_id'])for t in res.values()for r in t['cross_line_guard_bindings']};assert rp==pairs
cross=read(B['crosslane_interfaces']);assert len(cross['rows'])==52 and all(not r['full_original_predicate_executed']for r in cross['rows'])
for p in O.glob('*'):
 if p.is_file():assert p.stat().st_size<100_000_000
report=dict(schema='Theory403IndependentContinuityStructuralValidation-v1',status='PASS',exact_pending_pairs=2293,facets=561,parents=63,completed_prefix=128,context_prefix=5307,new_contexts=37,all_contexts=5344,pending_contexts=5162,source_prefix_literal=46,source_prefix_supplemental=40,new_sources=10,current_sources_supplemental=50,inherited_source_consumers=255,current_source_consumers=290,inherited_discovery_groups=305,current_discovery_groups=len(H),inherited_discovery_consumers=1663,current_discovery_consumers=sum(len(h['tests'])for h in H),opening_and_successor_tests=87,discussion_ids=12,literal_completion_predicates_preserved=True,exact_current_review_pins_verified=True,whole_binding_closures=0,automatic_promotions=0)
(O/'final-structural-validation-v2.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
