"""Direct-reference conservation validation, separate from assembly; no atlas writes."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import gzip,json,argparse,re
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory408/'
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
cache={};pins={};references=set()
def norm(p):
 p=Path(p);return str(p.relative_to(R))if p.is_absolute()and p.is_relative_to(R)else str(p)
def pin(p):
 p=norm(p)
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[p]
def read(x):
 path=x['path']if isinstance(x,dict)else x
 if isinstance(x,dict):
  q=pin(path);assert q['bytes']==x['bytes']and q['sha256']==x['sha256'],('Changed pin',path)
 path=norm(path)
 if path not in cache:
  b=(R/path).read_bytes();cache[path]=json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
 return cache[path]
def resolve(x):
 key=(norm(x['manifest']['path']),x['json_pointer']);references.add(key);j=read(x['manifest'])
 for k in x['json_pointer'].strip('/').split('/')if x['json_pointer']else[]:j=j[int(k)]if isinstance(j,list)else j[k.replace('~1','/').replace('~0','~')]
 return j
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   q=pin(x['path']);assert q['bytes']==x['bytes']and q['sha256']==x['sha256'],('Changed direct pin',x['path'])
  if {'manifest','json_pointer'}<=x.keys():resolve(x)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
P=read(str(O.relative_to(R)/'advisory-packet-v1.json'));I=read(D+'opening-inventory/inventory-v1.json');S=read(D+'root/execution-scope-v1.json');C=read(P['root_selected'])['records'];by={c['ordinal']:c for c in C}
assert P['schema']=='Theory408ContinuityFinalAdvisory-v1'and P['status']=='PASS-ADVISORY'and not P['root_adjudicated']and P['automatic_promotions']==0
assert list(by)==list(range(1,90))and all(c['root_adjudicated']for c in C)
V=read(S['operative_binding_view']);pairs={tuple(k)for k in V['operative_pairs']};completed={tuple(k)for k in V['completed_local_pairs']};historical={tuple(k)for k in V['all_historical_pairs']}
assert len(pairs)==2299 and len(completed)==131 and not pairs&completed and pairs|completed==historical and len(historical)==2430
B=read(P['complete_binding_supplement']);L=read(P['local_debt_lifecycle']);oldL=read(S['local_debt_lifecycle']);assert L['completed_bindings']==oldL['completed_bindings']and len(L['completed_bindings'])==131
assert not L['new_exact_local_discharges']and not P['binding_completion_admission']and P['new_whole_binding_closures']==0
assert {(r['commitment_id'],r['facet_id'])for r in B['rows']}==pairs and len(B['rows'])==2299
assert len({f for c,f in pairs})==562 and len({c for c,f in pairs})==63
CI=read(B['context_inventory']);assert CI==read(I['complete_inputs']['complete_context_inventory'])and len(CI['contexts'])==5353
contexts={}
for i,r in enumerate(CI['contexts']):contexts.setdefault((r['commitment_id'],r['facet_id']),[]).append(i)
assert sum(len(contexts[k])for k in pairs)==5168 and sum(len(contexts[k])for k in completed)==185
old=read(I['complete_inputs']['complete_receiver_coverage']);ob={(r['commitment_id'],r['facet_id']):r for r in old['rows']}
fields=['binding_index','commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','question_display_kind','completion_display_kind','registered_required_producer','prior_scoped_inputs','query_sha256','literal_question_and_guard_input']
watched=Counter();watched_ids={};owners=Counter();variantdonors={};variantcompleted={}
for i,r in enumerate(B['rows']):
 k=r['commitment_id'],r['facet_id'];prior=ob[k]
 for f in fields:
  if f in prior:assert r[f]==prior[f],('Changed literal',k,f)
 assert r['current_array_index']==i and r['all_context_indices']==contexts[k]and not r['facet_closed']and not r['broader_parent_closed']
 assert r['current_residual']['historical_residual_is_not_reasserted_as_current']and r['current_residual']['current_primary_remaining']
 primary=resolve(r['actual_primary_receiver_pass']);assert (primary['commitment_id'],primary['facet_id'])==k;owners[r['lane']]+=1
 current=resolve(r['receiver_local_argument']['literal_variant_adjudication']);before=resolve(prior['receiver_local_argument']['literal_variant_adjudication'])
 assert current['exact_remaining_literal_clauses']==before['exact_remaining_literal_clauses']
 assert current['inherited_completed_literal_clauses']==before.get('inherited_completed_literal_clauses',before.get('completed_literal_clauses',[]))
 assert not current['complete_literal_question_answered']
 v=r['receiver_local_argument']['literal_variant_adjudication']['json_pointer'];d=tuple(r['receiver_local_argument']['matched_primary_producer_test_ordinals'])
 if v in variantdonors:assert variantdonors[v]==d
 variantdonors[v]=d;done=json.dumps(current['inherited_completed_literal_clauses'],sort_keys=True)
 if v in variantcompleted:assert variantcompleted[v]==done
 variantcompleted[v]=done
 for w in r['current_watched_producer_passes']:
  x=resolve(w['full_current_watched_pass']);assert (x['commitment_id'],x['facet_id'])==k;watched[w['role']]+=1;watched_ids.setdefault(w['role'],set()).add(k)
assert owners=={'analytic':940,'integral-history':727,'geometry':609,'root-runtime':23}
assert watched=={'analytic':1443,'integral-history':1783,'geometry':1003,'root-marking':13}and {k:len(v)for k,v in watched_ids.items()}==dict(watched)
J=read(P['current_crosslane_donor_joins']);assert len(J['rows'])==35 and Counter(r['actual_donor_role']for r in J['rows'])=={'analytic':31,'root-marking':4}
for r in J['rows']:
 k=r['commitment_id'],r['facet_id'];assert r['original_question']==ob[k]['original_question']and r['original_completion_test']==ob[k]['original_completion_test']and not r['full_original_predicate_supplied']
 for d in r['current_actual_donors']:
  c=by[d['ordinal']];assert d['statement']==c['statement']and d['remaining_operand']==c['remaining_operand']and d['guards']==c['guards']
D0=read(I['complete_inputs']['complete_discovery_handoff']);D1=read(P['new_discovery_handoff']);db={d['id']:d for d in D1['questions']};assert len(db)==len(D1['questions'])==535
for d in D0['questions']:assert db[d['id']]['tests']==d['tests']
assert len(D0['questions'])==493 and sum(len(d['tests'])for d in D0['questions'])==2529
oldpairs={(d['id'],n)for d in D0['questions']for n in d['tests']};dc=read(P['inherited_discovery_complete_consumers'])['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in dc}==oldpairs
newids=set();newpairs=set()
for tail in ['analytic/new-discovery-questions-v1.json','integral-history/new-discoveries-v1.json','geometry/discovery-backlog-v1.json','root/marking/new-discoveries-v1.json']:
 for d in read(D+tail)['questions']:
  ns=d.get('consumer_test_ordinals',d.get('consumers',d.get('mandatory_successor_consumer_tests',d.get('consumer_tests'))));assert ns
  assert d['id']not in newids;newids.add(d['id']);newpairs.update((d['id'],n)for n in ns)
  assert db[d['id']]['full_new_question_and_guards']==d and db[d['id']]['tests']==ns
assert len(newids)==42 and len(newpairs)==211 and {(d['id'],n)for d in D1['questions']for n in d['tests']}==oldpairs|newpairs
F=read(P['source_followups']);oldF=read(I['complete_inputs']['complete_source_followups']);assert F['source_actions']==oldF['source_actions']and len(F['source_actions'])==46
assert F['additional_source_followups'][:60]==oldF['additional_source_followups']and len(F['additional_source_followups'])==71
srcids={r['id']for r in F['additional_source_followups']};assert len(srcids)==71
SC=read(P['source_consumer_probes'])['rows'];oldSC=read(I['complete_inputs']['complete_source_consumer_probes'])['rows'];keys=lambda rows:{(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rows}
assert len(oldSC)==341 and keys(oldSC)<keys(SC)and len(keys(SC))==len(SC)==387
for r in F['additional_source_followups'][60:]:
 original=resolve(r['full_literal_original_source_record']);ns=original.get('consumer_test_ordinals',original.get('consumer_tests'));assert r['consumer_test_ordinals']==ns
 for n in ns:assert ('supplemental',r['id'],n)in keys(SC)
T=read(P['successor_test_portfolio']);assert len(T['tests'])==89 and T['successor_campaign']==409 and not T['successor_opened']
allbinds=set();alldisc=set();allsources=set()
for t in T['tests']:
 n=t['ordinal'];assert t['current_exact_residuals']==[by[n]['remaining_operand']]and resolve(t['current_scoped_input_ref'])==by[n]
 assert t['preserved_current_next_exact_test']==by[n]['next_exact_test']
 if n!=87:assert t['next_exact_test']==by[n]['next_exact_test']
 else:assert t['current_runtime_public_validation_must_precede_closure']and t['current_record_next_exact_test_is_historical_after_current_closure']
 assert resolve(t['opening_execution_test'])['ordinal']==n
 assert t['mandatory_current_receiver_qualifications']==I['complete_inputs']['mandatory_current_receiver_qualifications']
 allbinds.update((x['manifest']['path'],x['json_pointer'])for x in t['complete_literal_binding_obligations']);alldisc.update((d['id'],n)for d in t['additional_discovery_questions']);allsources.update((s['source_kind'],s['source_id'],n)for s in t['source_specific_consumer_followups'])
assert len(allbinds)==2299 and alldisc==oldpairs|newpairs and allsources==keys(SC)
res=read(P['residual_decisions']);assert set(res['residual_targets'])=={c['id']for c in C}
assert {(r['commitment_id'],r['facet_id'])for t in res['residual_targets'].values()for r in t['cross_line_guard_bindings']}==pairs
assert all(not t['full_parent_closed']for t in res['residual_targets'].values())
LR=read(P['local_binding_review']);assert len(LR['rows'])==2299 and not LR['new_exact_completed_bindings']
Q=read(P['new_discovery_misbinding_qualification']);assert Q['id']=='t407-integral-indexed-DPP-ring-order'and Q['mandatory_consumers']==[56,61,72,75]and Q['secondary_recorder_question_preserved']
M=read(P['marking_receiver_target_qualification']);assert 'index4^2=16' in M['current_cycle_lattices']and 'completed' in M['compact_integral']
paths=sorted(p for p in O.glob('*-v1.json*')if p.name not in ['independent-semantic-review-v1.json','structural-validation-v1.json','seal-v1.json'])
for path in paths:walk(read(str(path.relative_to(R))));assert path.stat().st_size<100_000_000
roles={'validation':'validation','complete_binding_supplement':'complete-binding-supplement','residual_decisions':'residual-decisions-advisory','residual_handoff':'residual-handoff-advisory','local_debt_lifecycle':'local-debt-lifecycle-advisory','successor_test_portfolio':'successor-test-portfolio','current_parent_passes':'parent-substantive-passes','source_followups':'source-followups','source_action_addenda':'source-action-addenda','successor_preservation':'successor-preservation'}
for role,stem in roles.items():
 ref=P[role];ext=r'\.json\.gz'if role=='complete_binding_supplement'else r'\.json';assert re.fullmatch(re.escape(D+'review-continuity/'+stem+'-v')+r'[1-9][0-9]*'+ext,ref['path'])and pin(ref['path'])==ref
out=dict(schema='Theory408ContinuityIndependentStructuralValidation-v1',status='PASS-ADVISORY',advisory=pin(str(O.relative_to(R)/'advisory-packet-v1.json')),counts=dict(bindings=2299,facets=562,parents=63,completed_inputs=131,contexts=5353,active_contexts=5168,completed_contexts=185,tests=89,literal_variants=len(variantdonors),discoveries=535,discovery_pairs=2740,sources=117,source_pairs=387,unique_direct_manifests=len(pins),unique_direct_pointers=len(references)),primary_ownership=dict(owners),watched_passes=dict(watched),all_literal_fields_exact=True,all_source_and_discovery_consumer_partitions_exact=True,all_direct_pins_and_pointers_resolved=True,whole_binding_closures=0,root_authority_required=True,automatic_promotions=0)
if a.write:
 f=O/'structural-validation-v1.json';b=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode();assert not f.exists()or f.read_bytes()==b;f.write_bytes(b)
print(json.dumps(out,indent=2))
