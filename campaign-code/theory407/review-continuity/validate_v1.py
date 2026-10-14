"""Independent structural and residual preservation checks for fresh Theory407 handoff."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import argparse,json,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
p=argparse.ArgumentParser();p.add_argument('--packet',default=str(O.relative_to(R)/'advisory-packet-v1.json'));p.add_argument('--output');a=p.parse_args()
cache={};pin_cache={}
def pin(p):
 if p not in pin_cache:
  b=(R/p).read_bytes();pin_cache[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pin_cache[p]
def read(x):
 path=x['path']if isinstance(x,dict)else x
 if isinstance(x,dict):assert pin(path)==x
 if path not in cache:
  b=(R/path).read_bytes();cache[path]=json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
 return cache[path]
P=read(a.packet);I=read('campaign-code/theory407/opening-inventory/inventory-v1.json');S=read('campaign-code/theory407/root/execution-scope-v1.json');C=read(P['root_selected'])['records'];by={r['ordinal']:r for r in C}
assert len(C)==89 and set(by)==set(range(1,90));assert P['root_adjudicated']is False and P['automatic_promotions']==0
B=read(P['complete_binding_supplement']);L=read(P['local_debt_lifecycle']);V=read(S['operative_binding_view']);pairs={(r['commitment_id'],r['facet_id'])for r in B['rows']}
assert pairs=={tuple(k)for k in V['operative_pairs']} and len(pairs)==2302
assert len({f for c,f in pairs})==563 and len({c for c,f in pairs})==63
oldlife=read(S['local_debt_lifecycle']);assert L['completed_bindings'][:128]==oldlife['completed_bindings']and len(oldlife['completed_bindings'])==128
admission=read(P['binding_completion_admission'])if P.get('binding_completion_admission')else None
additions=admission['completed_bindings']if admission else [];closed={(r['commitment_id'],r['facet_id'])for r in additions};remaining=pairs-closed
assert L['new_exact_local_discharges']==additions and L['new_whole_binding_closures']==len(closed)
CI=read(B['context_inventory']);oldci=read(I['complete_inputs']['complete_context_inventory']);assert CI==oldci and len(CI['contexts'])==5353
contexts={}
for i,r in enumerate(CI['contexts']):contexts.setdefault((r['commitment_id'],r['facet_id']),[]).append(i)
old=read(I['complete_inputs']['complete_receiver_coverage']);ob={(r['commitment_id'],r['facet_id']):r for r in old['rows']}
for r in B['rows']:
 k=(r['commitment_id'],r['facet_id']);assert r['all_context_indices']==contexts[k]
 assert r['original_question']==ob[k]['original_question']and r['original_completion_test']==ob[k]['original_completion_test']
 assert r['facet_closed']is(k in closed) and r['broader_parent_closed']is False
 assert r['current_residual']['historical_residual_is_not_reasserted_as_current']is True
 assert r['actual_primary_receiver_pass']['manifest']['path'].startswith('campaign-code/theory407/')
 assert r['current_residual']['current_primary_remaining']
assert sum(len(contexts[k])for k in pairs)==5171
D=read(P['new_discovery_handoff']);oldD=read(I['complete_inputs']['complete_discovery_handoff']);db={x['id']:x for x in D['questions']}
assert len(db)==len(D['questions'])
for r in oldD['questions']:assert r['id']in db and db[r['id']]['tests']==r['tests']
assert len(oldD['questions'])==455 and sum(len(d['tests'])for d in oldD['questions'])==2341
DC=read(P['inherited_discovery_complete_consumers']);assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in DC['rows']}=={(d['id'],n)for d in oldD['questions']for n in d['tests']}
F=read(P['source_followups']);oldF=read(I['complete_inputs']['complete_source_followups']);assert F['source_actions']==oldF['source_actions'];assert F['additional_source_followups'][:59]==oldF['additional_source_followups'];assert len(F['source_actions'])==46 and len(F['additional_source_followups'])==60
SC=read(P['source_consumer_probes'])['rows'];oldSC=read(I['complete_inputs']['complete_source_consumer_probes'])['rows'];keys=lambda rows:{(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rows}
assert keys(oldSC)<keys(SC)and len(keys(SC))==len(SC)==341
assert keys(SC)-keys(oldSC)=={('supplemental','bms2-1802.03261v2-actual-root-PD',n)for n in [26,27]}
for r in SC:
 if r['source_id']=='schur-2609.34751':assert r['source_authority_qualification']
T=read(P['successor_test_portfolio']);assert len(T['tests'])==89 and T['successor_campaign']==408 and T['successor_opened']is False
all_bind_refs=set();all_discoveries=set();all_sources=set()
for t in T['tests']:
 n=t['ordinal'];assert t['next_exact_test']==by[n]['next_exact_test'] and t['current_exact_residuals']==[by[n]['remaining_operand']]
 assert t['current_scoped_input_ref']['manifest']==P['root_selected'];assert t['completed_results_are_inputs']is True
 all_bind_refs.update((x['manifest']['path'],x['json_pointer'])for x in t['complete_literal_binding_obligations'])
 all_discoveries.update((d['id'],n)for d in t['additional_discovery_questions'])
 for s in t['source_specific_consumer_followups']:all_sources.add((s['source_kind'],s['source_id'],n))
assert len(all_bind_refs)==len(remaining)
assert all_discoveries=={(d['id'],n)for d in D['questions']for n in d['tests']}
assert all_sources==keys(SC)
res=read(P['residual_decisions']);assert set(res['residual_targets'])=={c['id']for c in C}
assert {(r['commitment_id'],r['facet_id'])for t in res['residual_targets'].values()for r in t['cross_line_guard_bindings']}==remaining
assert all(t['full_parent_closed']is False for t in res['residual_targets'].values())
# Fresh semantic reconstruction: exact original clauses and current donor records.
def resolve(r):
 d=read(r['manifest'])
 for k in r['json_pointer'].strip('/').split('/')if r['json_pointer']else[]:d=d[int(k)]if isinstance(d,list)else d[k.replace('~1','/').replace('~0','~')]
 return d
J=read(P['current_crosslane_donor_joins']);assert len(J['rows'])==35
assert Counter(r['actual_donor_role']for r in J['rows'])=={'analytic':31,'root-marking':4}
assert {r['opening_array_index']for r in J['rows']if r['actual_donor_role']=='root-marking'}=={169,1545,1726,1780}
for r in J['rows']:
 k=r['commitment_id'],r['facet_id'];assert r['original_question']==ob[k]['original_question']and r['original_completion_test']==ob[k]['original_completion_test']
 assert r['exact_missing_original_predicate']==ob[k]['original_completion_test']and not r['full_original_predicate_supplied']
 for d in r['current_actual_donors']:
  c=by[d['ordinal']];assert d['statement']==c['statement']and d['remaining_operand']==c['remaining_operand']and d['guards']==c['guards']
watched=Counter();watched_ids={}
for r in B['rows']:
 for w in r['current_watched_producer_passes']:
  watched[w['role']]+=1;x=resolve(w['full_current_watched_pass']);assert (x['commitment_id'],x['facet_id'])==(r['commitment_id'],r['facet_id']);watched_ids.setdefault(w['role'],set()).add((r['commitment_id'],r['facet_id']))
 current=resolve(r['receiver_local_argument']['literal_variant_adjudication']);prior=resolve(ob[(r['commitment_id'],r['facet_id'])]['receiver_local_argument']['literal_variant_adjudication'])
 assert current['exact_remaining_literal_clauses']==prior['exact_remaining_literal_clauses']
 assert current['inherited_completed_literal_clauses']==prior.get('inherited_completed_literal_clauses',prior.get('completed_literal_clauses',[]))
 assert current['complete_literal_question_answered']is((r['commitment_id'],r['facet_id'])in closed)
assert watched=={'geometry':1006,'root-marking':13,'integral-history':1091}
assert {k:len(v)for k,v in watched_ids.items()}=={'geometry':1006,'root-marking':13,'integral-history':1091}
LR=read(P['local_binding_review']);assert LR['status']=='PASS-ADVISORY'and len(LR['rows'])==2302
assert {(r['commitment_id'],r['facet_id'])for r in LR['rows']}==pairs and LR['new_exact_completed_bindings']==additions
new_ids=set();new_pairs=set()
for path,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-discoveries-v1.json','questions'),('geometry/discovery-backlog-v1.json','questions'),('root/marking/new-discoveries-v1.json','questions')]:
 for r in read('campaign-code/theory407/'+path)[key]:
  ns=r.get('consumer_test_ordinals',r.get('consumers',r.get('mandatory_successor_consumer_tests')));assert r['id']not in new_ids;new_ids.add(r['id']);new_pairs.update((r['id'],n)for n in ns)
  assert db[r['id']]['full_new_question_and_guards']==r and db[r['id']]['tests']==ns
assert set(db)=={r['id']for r in oldD['questions']}|new_ids
assert all_discoveries=={(d['id'],n)for d in oldD['questions']for n in d['tests']}|new_pairs
assert L['completed_bindings']==oldlife['completed_bindings']+additions
assert len(closed)==3 and len(remaining)==2299
assert {r['facet_id']for r in additions}=={'t403-discussion-k3-complete-class-portfolio'}
assert T['counts']['completed_inputs']==131 and T['counts']['bindings']==2299 and T['counts']['facets']==562
# Exact lifecycle and misbinding guards are semantic obligations, not just counts.
assert len(new_ids)==38 and len(db)==493
Q=read(P['new_discovery_misbinding_qualification'])
assert Q['id']=='t407-integral-indexed-DPP-ring-order' and Q['mandatory_consumers']==[56,61,72,75]
assert Q['correct_primary_current_producer']['manifest']==P['root_selected'] and Q['correct_primary_current_producer']['json_pointer']=='/records/71'
assert Q['correct_mathematics']==by[72]['statement'] and Q['secondary_recorder_question_preserved']
for did in ['t407-geometry-tauplus','t407-original134-integral-compact-gluing']:
 assert db[did]['original_question_is_historical'] and db[did]['completed_producer_qualification']
assert db['t407-integral-indexed-DPP-ring-order']['discovery_misbinding_qualification']==P['new_discovery_misbinding_qualification']
assert 1194393600==2304*720**2
assert read(P['marking_receiver_target_qualification'])['NS_index720']['path']=='campaign-code/theory407/review-geometry/NS-index720-addendum-v1.json'
# Validate all ten exact path schemas required by the effective publication adapter.
import re
stems={'validation':'validation','complete_binding_supplement':'complete-binding-supplement','residual_decisions':'residual-decisions-advisory','residual_handoff':'residual-handoff-advisory','local_debt_lifecycle':'local-debt-lifecycle-advisory','successor_test_portfolio':'successor-test-portfolio','current_parent_passes':'parent-substantive-passes','source_followups':'source-followups','source_action_addenda':'source-action-addenda','successor_preservation':'successor-preservation'}
for role,stem in stems.items():
 ref=P[role];assert set(ref)=={'path','bytes','sha256'};ext=r'\.json\.gz'if role=='complete_binding_supplement'else r'\.json'
 assert re.fullmatch(re.escape('campaign-code/theory407/review-continuity/'+stem+'-v')+r'[1-9][0-9]*'+ext,ref['path']);assert pin(ref['path'])==ref
out=dict(schema='Theory407ContinuityIndependentStructuralValidation-v1',status='PASS-ADVISORY',packet=pin(a.packet),opening_bindings=2302,bindings=len(remaining),opening_facets=563,facets=len({f for c,f in remaining}),parents=63,contexts=5353,active_contexts=5171-len(closed),completed_contexts=182+len(closed),completed_inputs=128+len(closed),tests=89,whole_binding_closures=len(closed),inherited_discoveries=455,inherited_discovery_pairs=2341,current_discoveries=len(db),current_discovery_pairs=sum(len(d['tests'])for d in D['questions']),literal_sources=46,supplemental_sources=60,source_consumer_pairs=341,all_original_questions_and_predicates_preserved=True,all_current_residuals_exact_selected=True,all_successor_consumer_partitions_complete=True,crosslane_analytic_joins=31,crosslane_root_marking_joins=4,geometry_watched_pairs=1006,marking_watched_pairs=13,integral_watched_pairs=1091,new_discovery_questions=len(new_ids),all_literal_clause_variants_preserved=True,publication_role_schema_compatible=True,DPP_summary_misbinding_qualified=True,completed_fixed134_not_reopened=True,automatic_promotions=0)
if a.output:
 p=R/a.output;b=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(out,indent=2))
