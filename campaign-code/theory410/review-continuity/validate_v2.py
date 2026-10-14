"""Independent continuity conservation audit against frozen opening and actual role packets.
This validates identities, context partitions, current qualifications and full successor
coverage; it supplies no mathematical proof or promotion and does not replay old work.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
from functools import lru_cache
import argparse,gzip,json,os
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory410/'
cache={};pins={};refs=set()
@lru_cache(maxsize=None)
def rel(p):
 p=Path(p);target=p if p.is_absolute()else R/p
 lexical=Path(os.path.normpath(str(target)));resolved=target.resolve()
 assert resolved==lexical,('Symlink evidence escape',str(p))
 assert any(resolved.is_relative_to(base)for base in [R,R.parent/'poly-assist'/'sources',R.parent/'openai'/'math'/'preprints']),('Outside evidence roots',p)
 return os.path.relpath(resolved,R)
def pin(p):
 p=rel(p)
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[p]
def check(ref):
 assert isinstance(ref,dict)and {'path','bytes','sha256'}<=ref.keys()
 p=rel(ref['path']);assert type(ref['bytes'])is int and pin(p)==dict(path=p,bytes=ref['bytes'],sha256=ref['sha256']),('Changed pin',ref)
def read(ref):
 if isinstance(ref,dict):check(ref);p=rel(ref['path'])
 else:p=rel(ref)
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def resolve(ref):
 j=read(ref['manifest']);q=ref['json_pointer'];assert not q or q.startswith('/')
 refs.add((rel(ref['manifest']['path']),q))
 for k in q.strip('/').split('/')if q else[]:j=j[int(k)]if isinstance(j,list)else j[k.replace('~1','/').replace('~0','~')]
 return j
def pair(r):
 if 'commitment_id'in r:return r['commitment_id'],r['facet_id']
 for k in ['exact_literal_binding','exact_inherited_binding','full_inherited_binding']:
  if k in r:return pair(resolve(r[k]))
 raise AssertionError(('No pair',list(r)))
def norm(v):
 if isinstance(v,list):return[norm(x)for x in v]
 if isinstance(v,dict):
  j={k:norm(x)for k,x in v.items()}
  if {'path','bytes','sha256'}<=j.keys():j['path']=rel(j['path'])
  return j
 return v
def walk(v):
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=v.keys():check(v)
  if {'manifest','json_pointer'}<=v.keys():resolve(v)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def sk(r):return r['source_kind'],r['source_id'],r['consumer_test_ordinal']
a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');args=a.parse_args()
P=read(D+'review-continuity/advisory-packet-v2.json');S=read(D+'root/execution-scope-v1.json');I=read(D+'opening-continuity/inventory-v1.json');INP=I['complete_inputs']
C=read(P['root_selected'])['records'];by={r['ordinal']:r for r in C};assert list(by)==list(range(1,90))
assert all(r['root_adjudicated']and not r['full_parent_closed']and r['automatic_promotions']==0 for r in C)
assert P['root_mathematical_adjudication']==pin(D+'root/mathematical-adjudication-v1.md')
opening=read(INP['exact_literal_mapping'])['rows'];om={pair(r):r for r in opening};pairs=set(om);assert len(pairs)==2299
assert pairs=={tuple(x)for x in read(S['operative_binding_view'])['operative_pairs']}
old=read(INP['complete_literal_binding_handoff']);ob={pair(r):r for r in old['rows']}
assert INP['complete_literal_binding_handoff']['path'].endswith('-v2.json.gz')
B=read(P['complete_binding_supplement']);rows=B['rows'];assert len(rows)==2299 and{pair(r)for r in rows}==pairs
assert len({r['facet_id']for r in rows})==562 and len({r['commitment_id']for r in rows})==63
CI=read(B['context_inventory']);assert CI==read(INP['complete_context_inventory'])and len(CI['contexts'])==5353
contexts=defaultdict(list)
for i,r in enumerate(CI['contexts']):contexts[pair(r)].append(i)
assert sum(len(contexts[k])for k in pairs)==5168
life=read(P['local_debt_lifecycle']);priorlife=read(S['local_debt_lifecycle']);assert life['completed_bindings']==priorlife['completed_bindings']and len(life['completed_bindings'])==131
assert not life['new_exact_local_discharges']and life['partial_completed_clauses']==priorlife['partial_completed_clauses']and life['partial_transitions']==priorlife['partial_transitions']
completed={pair(r)for r in life['completed_bindings']};assert not pairs&completed and len(completed)==131 and sum(len(contexts[k])for k in completed)==185
elliptic=read(P['current_elliptic_supplement']);ens=set(elliptic['affected_consumer_ordinals'])
assert P['current_elliptic_supplement']==pin(D+'root/marking/elliptic-bridge-supplement-v2.json')
owners=Counter();watched=Counter();watchedpairs=defaultdict(set);variants={};vcons=defaultdict(set)
for i,r in enumerate(rows):
 k=pair(r);assert r['current_array_index']==i and r['all_context_indices']==contexts[k]==om[k]['all_context_indices']
 for f in ['binding_index','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','question_display_kind','completion_display_kind','registered_required_producer','prior_scoped_inputs','query_sha256','literal_question_and_guard_input']:
  if f in ob[k]:assert r[f]==ob[k][f],(k,f)
 assert pair(resolve(r['actual_primary_receiver_pass']))==k
 owners[r['lane']]+=1
 assert r['lane']==om[k]['execution_owner']
 assert not any(r[x]for x in ['facet_closed','broader_parent_closed','independent_experiment_per_binding','original_literal_guard_executed'])
 vr=r['receiver_local_argument']['literal_variant_adjudication'];v=resolve(vr);vk=vr['json_pointer'];variants[vk]=v
 historical=resolve(v['inherited_literal_variant']);assert v['exact_remaining_literal_clauses']==historical['exact_remaining_literal_clauses']
 assert v['literal_question']==r['original_question']and v['literal_completion_test']==r['original_completion_test']and not v['complete_literal_question_answered']
 ns=om[k]['current_changed_producer_test_ordinals']or([87]if r['lane']=='root-runtime'else[]);vcons[vk].update(ns)
 assert [resolve(x)['ordinal']for x in r['current_scoped_candidate_inputs']]==ns
 assert [resolve(x)for x in r['current_precise_scoped_residuals']]==[by[n]['remaining_operand']for n in ns]
 assert [resolve(x)for x in r['current_completed_clause_inputs']]==[by[n]['statement']for n in ns]
 assert not r['current_residual']['lifecycle_closed']and r['current_residual']['historical_residual_is_not_reasserted_as_current']
 q=r['current_producer_change_reconciliation'];assert [resolve(x)['ordinal']for x in q['current_root_records']]==ns
 assert bool(q['late_elliptic_producer'])==bool(ens.intersection(ns))
 assert r['missing_registered_producer']['current_exact_producers']==[dict(registered_commitment_ids=by[n]['parents'],exact_missing_input=by[n]['remaining_operand'],next_exact_probe=by[n]['next_exact_test'])for n in ns]
 for w in r['current_watched_producer_passes']:
  assert pair(resolve(w['full_current_watched_pass']))==k and w['independent_execution_credit']==0
  watched[w['role']]+=1;watchedpairs[w['role']].add(k)
assert owners==dict(analytic=940,geometry=609,**{'integral-history':727,'root-runtime':23})
assert watched==dict(analytic=1443,geometry=1003,**{'integral-history':1783,'root-marking':13,'root-runtime':23})and {k:len(v)for k,v in watchedpairs.items()}==dict(watched)
assert len(variants)==601
for vk,v in variants.items():
 ns=sorted(vcons[vk]);assert [resolve(x)for x in v['current_completed_components_are_inputs']]==[by[n]['statement']for n in ns]
 assert [resolve(x)for x in v['current_remaining_interfaces']]==[by[n]['remaining_operand']for n in ns]
 assert bool(v['current_operative_qualification']['late_elliptic_producer'])==bool(ens.intersection(ns))
joins=read(P['current_crosslane_donor_joins'])['rows'];assert len(joins)==60
expected_integral={pair(r)for r in read(D+'integral-history/historical-crosslane-peer-handoff-v1.json.gz')['rows']}
expected_geometry={pair(r)for r in read(D+'geometry/literal-binding-handoff-v1.json')['rows']if r['crosslane_only_changed_producer_guard']}
assert len(expected_integral)==35 and len(expected_geometry)==25 and not expected_integral&expected_geometry
assert{pair(r)for r in joins}==expected_integral|expected_geometry
for r in joins:
 k=pair(r);assert r['original_question']==ob[k]['original_question']and r['original_completion_test']==ob[k]['original_completion_test']and not r['full_original_predicate_supplied']
 for d in r['current_actual_donors']:assert d['statement']==by[d['ordinal']]['statement']and d['remaining_operand']==by[d['ordinal']]['remaining_operand']and d['guards']==by[d['ordinal']]['guards']
parents=read(P['current_parent_passes'])['parents'];assert len(parents)==63 and{p['commitment_id']for p in parents}=={q['commitment_id']for q in S['questions']}
for p in parents:
 q=resolve(p['full_original_parent_ref']);assert p['original_question']==q['question']and p['completion_test']==q['completion_test']
 inds=[i for i,r in enumerate(rows)if r['commitment_id']==p['commitment_id']];assert p['current_array_indices']==inds
 assert p['all_context_indices']==sorted({j for i in inds for j in rows[i]['all_context_indices']})and not p['whole_parent_closed']
HD=read(INP['complete_discovery_handoff']);ND=read(P['new_discovery_handoff']);db={d['id']:d for d in ND['questions']};oldpairs={(d['id'],n)for d in HD['questions']for n in d['tests']};assert len(HD['questions'])==568 and len(oldpairs)==2920
IC=read(P['inherited_discovery_complete_consumers'])['rows'];assert len(IC)==2920 and{(r['discovery_id'],r['consumer_test_ordinal'])for r in IC}==oldpairs
for d in HD['questions']:assert set(d['tests'])<=set(db[d['id']]['tests'])and resolve(db[d['id']]['historical_discovery'])==d
for r in IC:
 did,n=r['discovery_id'],r['consumer_test_ordinal'];probe=resolve(r['primary_substantive_consumer_pass']);assert probe['consumer_test_ordinal']==n
 assert r['actual_current_result']==by[n]['statement']and r['remaining_consumer_operand']==by[n]['remaining_operand']and r['next_exact_test']==by[n]['next_exact_test']
 assert resolve(r['exact_inherited_consumer_question'])==next(x for x in HD['questions']if x['id']==did)['declared_primary_next_questions_by_consumer'][str(n)]
 assert bool(r['current_producer_change_reconciliation']['late_elliptic_producer'])==(n in ens)
newids=set();newpairs=set()
for tail in ['analytic/new-discovery-questions-v1.json','integral-history/new-discoveries-v1.json','geometry/new-discoveries-v1.json','root/marking/new-discoveries-v3.json','review-continuity/root-question-addendum-v1.json']:
 packet=read(D+tail);key='discoveries'if'discoveries'in packet else'questions'
 for d in packet[key]:
  ns=d.get('consumer_test_ordinals',d.get('consumers',d.get('mandatory_successor_consumer_tests',d.get('consumer_tests'))));assert ns
  newids.add(d['id']);newpairs.update((d['id'],n)for n in ns)
  assert d['id']in db
  if 'full_new_question_and_guards'in db[d['id']]:assert db[d['id']]['full_new_question_and_guards']==norm(d)
  else:assert any(a['full_new_question_and_guards']==norm(d)for a in db[d['id']]['current_question_addenda'])
assert len(db)==len(ND['questions'])and set(db)=={d['id']for d in HD['questions']}|newids
assert{(d['id'],n)for d in ND['questions']for n in d['tests']}==oldpairs|newpairs
oldF=read(INP['complete_source_followups']);F=read(P['source_followups']);assert F['source_actions']==oldF['source_actions']and len(F['source_actions'])==46
assert F['additional_source_followups'][:77]==oldF['additional_source_followups']and len(F['additional_source_followups'])==83 and len({r['id']for r in F['additional_source_followups']})==83
SC=read(P['source_consumer_probes'])['rows'];oldSC=read(INP['complete_source_consumer_probes'])['rows'];oldkeys={sk(r)for r in oldSC};sourcekeys={sk(r)for r in SC}
assert len(oldkeys)==432 and len(sourcekeys)==len(SC)and oldkeys<sourcekeys
updates=read(P['current_source_updates'])['rows'];assert len(updates)==18
expectednew={('supplemental',r['id'],n)for r in updates for n in r['consumer_test_ordinals']}-oldkeys
assert sourcekeys==oldkeys|expectednew
assert P['source_identity_aliases']=={'2609.12854':'conductor-extension-2609.12854-version-unresolved','2610.01829':'t408-compactified-cusp','2609.32065':'zarhin-2609.32065-Smith-difference','1712.02252v3':'floer-1712.02252v3-intersection-complex'}
for r in SC:
 n=r['consumer_test_ordinal'];assert resolve(r['current_root_record'])==by[n]and r['remaining_marked_source_receiver_input']==by[n]['remaining_operand']and not r['original_source_predicate_closed']
 assert bool(r['current_producer_change_reconciliation']['late_elliptic_producer'])==(n in ens)
 if sk(r)in oldkeys:
  probe=resolve(r['primary_source_consumer_pass']);sid=probe.get('source_id',probe.get('id'));kind=probe.get('source_kind',probe.get('kind'))or('literal'if type(sid)is int else'supplemental');assert(kind,sid,probe['consumer_test_ordinal'])==sk(r)
for r in updates:
 original=norm(resolve(r['full_literal_original_source_record']));assert r['raw_original_record']==original
 rawid=original.get('id',original.get('source_id'));assert r['id']==P['source_identity_aliases'].get(rawid,rawid)
T=read(P['successor_test_portfolio']);assert len(T['tests'])==89 and T['successor_campaign']==411 and not T['successor_opened']
allbinds=set();alldisc=set();allsources=set();alltyped=set()
for t in T['tests']:
 n=t['ordinal'];assert resolve(t['current_scoped_input_ref'])==by[n]and t['current_exact_residuals']==[by[n]['remaining_operand']]and t['preserved_current_next_exact_test']==by[n]['next_exact_test']
 assert t['mandatory_current_receiver_qualifications']==INP['mandatory_current_receiver_qualifications']and resolve(t['opening_execution_test'])['ordinal']==n
 if n!=87:assert t['next_exact_test']==by[n]['next_exact_test']
 else:assert t['current_runtime_public_validation_must_precede_closure']and t['current_record_next_exact_test_is_historical_after_current_closure']
 allbinds.update(pair(resolve(x))for x in t['complete_literal_binding_obligations']);alldisc.update((d['id'],n)for d in t['additional_discovery_questions']);allsources.update((r['source_kind'],r['source_id'],n)for r in t['source_specific_consumer_followups']);alltyped.update((resolve(r)['id'],n)for r in t['mandatory_typed_result_consumer_annotations'])
assert allbinds==pairs and alldisc==oldpairs|newpairs and allsources==sourcekeys
TR=read(P['typed_result_consumer_annotations'])['rows'];assert len(TR)==10 and len({r['id']for r in TR})==10 and alltyped=={(r['id'],n)for r in TR for n in r['consumer_test_ordinals']}
for r in TR:assert norm(resolve(r['full_typed_result']))==norm(r['full_original_record'])and not r['pending_question_created']and not r['independent_execution_credit']
res=read(P['residual_decisions']);assert set(res['residual_targets'])=={r['id']for r in C}and{pair(r)for t in res['residual_targets'].values()for r in t['cross_line_guard_bindings']}==pairs
assert all(not t['full_parent_closed']for t in res['residual_targets'].values())
LR=read(P['local_binding_review']);assert len(LR['rows'])==2299 and not LR['new_exact_completed_bindings']and not any(r['whole_binding_closed']for r in LR['rows'])
assert len(read(INP['mandatory_current_receiver_qualifications'])['qualifications'])==26
paths=sorted(p for p in O.glob('*-v[12].json*')if p.name not in ['structural-validation-v2.json','seal-v1.json'])
for p in paths:assert p.stat().st_size<100_000_000;walk(read(str(p.relative_to(R))))
out=dict(schema='Theory410ContinuityIndependentStructuralValidation-v2',status='PASS-ADVISORY',advisory=pin(D+'review-continuity/advisory-packet-v2.json'),counts=dict(bindings=2299,facets=562,parents=63,completed_inputs=131,contexts=5353,active_contexts=5168,completed_contexts=185,tests=89,literal_variants=601,discoveries=len(db),discovery_pairs=len(oldpairs|newpairs),sources=46+83,source_pairs=len(sourcekeys),new_question_ids=len(newids-{d['id']for d in HD['questions']}),new_source_identities=6,source_identity_alias_addenda=4,explicit_crosslane_joins=60,typed_result_annotations=10,unique_direct_manifests=len(pins),unique_direct_pointers=len(refs)),primary_ownership=dict(owners),watched_passes=dict(watched),all_literal_fields_exact=True,all_source_and_discovery_consumer_partitions_exact=True,all_direct_pins_and_pointers_resolved=True,current_elliptic_and_TV_and_dispatcher_qualifications_preserved=True,whole_binding_closures=0,root_authority_required=True,automatic_promotions=0)
if args.write:
 p=O/'structural-validation-v2.json';b=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(out,indent=2))
