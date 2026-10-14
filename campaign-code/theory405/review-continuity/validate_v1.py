"""Independent structural and residual preservation checks for fresh Theory405 handoff."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import argparse,json,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
p=argparse.ArgumentParser();p.add_argument('--packet',default=str(O.relative_to(R)/'advisory-packet-v1.json'));p.add_argument('--output');a=p.parse_args()
def read(x):
 if isinstance(x,dict):
  b=(R/x['path']).read_bytes();assert len(b)==x['bytes']and sha256(b).hexdigest()==x['sha256'];path=x['path']
 else:path=x;b=(R/path).read_bytes()
 return json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
P=read(a.packet);I=read('campaign-code/theory405/opening-continuity/inventory-v2.json');S=read('campaign-code/theory405/root/execution-scope-v1.json');C=read(P['root_selected'])['records'];by={r['ordinal']:r for r in C}
assert len(C)==89 and set(by)==set(range(1,90));assert P['root_adjudicated']is False and P['automatic_promotions']==0
B=read(P['complete_binding_supplement']);L=read(P['local_debt_lifecycle']);V=read(S['operative_binding_view']);pairs={(r['commitment_id'],r['facet_id'])for r in B['rows']}
assert pairs=={tuple(k)for k in V['operative_pairs']} and len(pairs)==2302
assert len({f for c,f in pairs})==563 and len({c for c,f in pairs})==63
oldlife=read(S['local_debt_lifecycle']);assert L['completed_bindings']==oldlife['completed_bindings']and len(L['completed_bindings'])==128
assert not L['new_exact_local_discharges']and L['new_whole_binding_closures']==0
CI=read(B['context_inventory']);oldci=read(I['complete_inputs']['complete_context_inventory']);assert CI==oldci and len(CI['contexts'])==5353
contexts={}
for i,r in enumerate(CI['contexts']):contexts.setdefault((r['commitment_id'],r['facet_id']),[]).append(i)
old=read(I['complete_inputs']['complete_receiver_coverage']);ob={(r['commitment_id'],r['facet_id']):r for r in old['rows']}
for r in B['rows']:
 k=(r['commitment_id'],r['facet_id']);assert r['all_context_indices']==contexts[k]
 assert r['original_question']==ob[k]['original_question']and r['original_completion_test']==ob[k]['original_completion_test']
 assert r['facet_closed']is False and r['broader_parent_closed']is False
 assert r['current_residual']['historical_residual_is_not_reasserted_as_current']is True
 assert r['actual_primary_receiver_pass']['manifest']['path'].startswith('campaign-code/theory405/')
 assert r['current_residual']['current_primary_remaining']
assert sum(len(contexts[k])for k in pairs)==5171
D=read(P['new_discovery_handoff']);oldD=read(I['complete_inputs']['complete_discovery_handoff']);db={x['id']:x for x in D['questions']}
assert len(db)==len(D['questions'])
for r in oldD['questions']:assert r['id']in db and db[r['id']]['tests']==r['tests']
assert len(oldD['questions'])==382 and sum(len(d['tests'])for d in oldD['questions'])==2054
DC=read(P['inherited_discovery_complete_consumers']);assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in DC['rows']}=={(d['id'],n)for d in oldD['questions']for n in d['tests']}
F=read(P['source_followups']);oldF=read(I['complete_inputs']['complete_source_followups']);assert F['source_actions']==oldF['source_actions'];assert F['additional_source_followups'][:57]==oldF['additional_source_followups'];assert len(F['source_actions'])==46 and len(F['additional_source_followups'])==58
SC=read(P['source_consumer_probes'])['rows'];oldSC=read(I['complete_inputs']['complete_source_consumer_probes'])['rows'];keys=lambda rows:{(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rows}
assert keys(oldSC)<keys(SC)and len(keys(SC))==len(SC)==332
assert keys(SC)-keys(oldSC)=={('supplemental','dlmf-23.6-elliptic-periods-1.2.8',83),('supplemental','dlmf-23.6-elliptic-periods-1.2.8',89)}
for r in SC:
 if r['source_id']=='schur-2609.34751':assert r['source_authority_qualification']
T=read(P['successor_test_portfolio']);assert len(T['tests'])==89 and T['successor_campaign']==406 and T['successor_opened']is False
all_bind_refs=set();all_discoveries=set();all_sources=set()
for t in T['tests']:
 n=t['ordinal'];assert t['next_exact_test']==by[n]['next_exact_test'] and t['current_exact_residuals']==[by[n]['remaining_operand']]
 assert t['current_scoped_input_ref']['manifest']==P['root_selected'];assert t['completed_results_are_inputs']is True
 all_bind_refs.update((x['manifest']['path'],x['json_pointer'])for x in t['complete_literal_binding_obligations'])
 all_discoveries.update((d['id'],n)for d in t['additional_discovery_questions'])
 for s in t['source_specific_consumer_followups']:all_sources.add((s['source_kind'],s['source_id'],n))
assert len(all_bind_refs)==2302
assert all_discoveries=={(d['id'],n)for d in D['questions']for n in d['tests']}
assert all_sources==keys(SC)
res=read(P['residual_decisions']);assert set(res['residual_targets'])=={c['id']for c in C}
assert {(r['commitment_id'],r['facet_id'])for t in res['residual_targets'].values()for r in t['cross_line_guard_bindings']}==pairs
assert all(t['full_parent_closed']is False for t in res['residual_targets'].values())
out=dict(schema='Theory405ContinuityIndependentStructuralValidation-v1',status='PASS-ADVISORY',packet=pin(a.packet),bindings=2302,facets=563,parents=63,contexts=5353,active_contexts=5171,completed_contexts=182,completed_inputs=128,tests=89,whole_binding_closures=0,inherited_discoveries=382,inherited_discovery_pairs=2054,current_discoveries=len(db),current_discovery_pairs=sum(len(d['tests'])for d in D['questions']),literal_sources=46,supplemental_sources=58,source_consumer_pairs=332,all_original_questions_and_predicates_preserved=True,all_current_residuals_exact_selected=True,all_successor_consumer_partitions_complete=True,automatic_promotions=0)
if a.output:
 p=R/a.output;b=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(out,indent=2))
