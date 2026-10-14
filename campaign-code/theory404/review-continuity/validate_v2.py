"""Validate the frozen Theory404 advisory, without granting publication authority."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import gzip,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
cache={}
def read(ref):
 p=R/ref['path'] if isinstance(ref,dict) else R/ref
 if p not in cache:
  b=p.read_bytes()
  if isinstance(ref,dict):assert len(b)==ref['bytes'] and sha256(b).hexdigest()==ref['sha256'],str(p)
  cache[p]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return cache[p]
def resolve(ref):
 j=read(ref['manifest'])
 for key in ref['json_pointer'].strip('/').split('/')if ref['json_pointer']else[]:j=j[int(key)]if isinstance(j,list)else j[key.replace('~1','/').replace('~0','~')]
 return j
def canon(j):return (json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
A=read(str(O.relative_to(R)/'advisory-packet-v2.json'));S=read('campaign-code/theory404/root/execution-scope-v1.json');C=read(A['root_selected'])['records'];V=read(A['validation']);B=read(A['complete_binding_supplement']);P=read(A['successor_test_portfolio']);L=read(A['local_debt_lifecycle']);F=read(A['source_followups']);D=read(A['new_discovery_handoff']);SC=read(A['source_consumer_probes'])['rows'];IC=read(A['inherited_discovery_complete_consumers'])['rows'];RV=read(A['literal_variant_adjudications'])['rows']
oldL=read(S['local_debt_lifecycle']);assert L['completed_bindings']==oldL['completed_bindings'] and len(L['completed_bindings'])==128
contexts=read(B['context_inventory'])['contexts'];oldctx=read('campaign-code/theory404/root/complete-opening-context-inventory-v1.json')['contexts'];assert contexts==oldctx and len(contexts)==5353
index=defaultdict(list)
for i,c in enumerate(contexts):index[(c['commitment_id'],c['facet_id'])].append(i)
pending={tuple(p)for p in read(S['operative_binding_view'])['operative_pairs']};assert {(r['commitment_id'],r['facet_id'])for r in B['rows']}==pending and len(pending)==2302
oldcov={(r['commitment_id'],r['facet_id']):r for r in read(S['complete_current_inputs']['current_coverage'])['rows']}
for i,r in enumerate(B['rows']):
 key=r['commitment_id'],r['facet_id'];assert r['all_context_indices']==index[key] and r['current_array_index']==i
 literal=resolve(r['receiver_local_argument']['literal_variant_adjudication']);assert literal['literal_completion_test']==r['original_completion_test'] and literal['literal_question']==r['original_question']
 if key in oldcov:
  prior=oldcov[key];assert r['original_completion_test']==prior['original_completion_test'] and r['original_question']==prior['original_question']
  oldliteral=resolve(prior['receiver_local_argument']['literal_variant_adjudication']);assert literal['exact_remaining_literal_clauses']==oldliteral['exact_remaining_literal_clauses']
 assert r['facet_closed'] is False and r['broader_parent_closed'] is False
assert sum(len(index[k])for k in pending)==5171 and len(contexts)-5171==182
assert len(P['tests'])==89 and {r['ordinal']for r in P['tests']}==set(range(1,90));assert P['successor_opened']is False and P['successor_campaign']==405
for t,c in zip(P['tests'],C):
 assert resolve(t['current_scoped_input_ref'])==c and t['completed_results_are_inputs']and not t['replay_completed_proofs_as_new_work']
 if t['ordinal']!=87:assert t['current_exact_residuals']==[c['remaining_operand']]and t['next_exact_test']==c['next_exact_test']
assert 'retain completed equations' in P['tests'][87]['next_exact_test']
assert 'completed Theory404 published-backend' in P['tests'][86]['next_exact_test']
assert P['tests'][86]['missing_registered_producer']['exact_required_input']==P['tests'][86]['next_exact_test']
assert P['tests'][86]['completed_current_campaign_validation_is_input'] is True
oldF=read(S['complete_current_inputs']['source_followups']);assert F['source_actions']==oldF['source_actions'] and F['additional_source_followups'][:50]==oldF['additional_source_followups'];assert len(F['source_actions'])==46 and len(F['additional_source_followups'])==57
SI=read('campaign-code/theory404/opening-continuity/source-obligations-v1.json');oldSC=read(SI['inherited_source_consumer_mapping'])['rows'];key=lambda r:(r['source_kind'],r['source_id'],r['consumer_test_ordinal']);assert [key(r)for r in SC[:290]]==[key(r)for r in oldSC];assert len({key(r)for r in SC})==len(SC)==330
DI=read('campaign-code/theory404/opening-continuity/discovery-consumer-routing-v1.json.gz');oldD=read(DI['complete_questions'])['questions'];assert [d['id']for d in D['questions'][:346]]==[d['id']for d in oldD]
assert len({(r['discovery_id'],r['consumer_test_ordinal'])for r in IC})==len(IC)==1911
assert len(D['questions'])==382 and sum(len(d['tests'])for d in D['questions'])==2054
for old,now in zip(oldD,D['questions']):assert old['tests']==now['tests']and resolve(now['historical_discovery'])==old
assert len(RV)==602 and len(read(A['literal_routing_repair'])['rows'])==2302
result=dict(schema='Theory404ContinuityIndependentStructureValidation-v2',status='PASS',advisory=pin(O/'advisory-packet-v2.json'),exact_completed_prefix=128,pending_bindings=2302,full_contexts=5353,pending_contexts=5171,completed_contexts=182,literal_variants=602,successor_tests=89,source_records=[46,57],source_consumer_pairs=330,discovery_groups=382,discovery_consumer_pairs=2054,automatic_promotions=0,scope='Structure and exact prefix conservation; fresh publication reviewer separately checks authority and installation.')
path=O/'structural-validation-v2.json';data=canon(result);assert not path.exists()or path.read_bytes()==data;path.write_bytes(data);print(json.dumps(result,indent=2))
