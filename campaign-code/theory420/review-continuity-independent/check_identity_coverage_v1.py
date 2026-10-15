"""Independent set reconstruction from primary records, not the continuity audit counts."""
from pathlib import Path
import json,gzip,hashlib
from collections import Counter,defaultdict
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory420';O=Path(__file__).parent;cache={};checked={}
def load(x):
 p=Path(x['path'] if isinstance(x,dict) else x);p=p if p.is_absolute() else R/p
 if str(p) not in cache:
  b=p.read_bytes();checked[str(p)]=(len(b),hashlib.sha256(b).hexdigest());cache[str(p)]=json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
 if isinstance(x,dict):assert checked[str(p)]==(x['bytes'],x['sha256']),p
 return cache[str(p)]
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def resolve(q):
 x=load(q['manifest'])
 for k in q['json_pointer'].split('/')[1:]:x=x[int(k)] if isinstance(x,list) else x[k.replace('~1','/').replace('~0','~')]
 return x
def pair(x):return x['commitment_id'],x['facet_id']
I=load(D/'root/opening/inventory-v1.json');refs=I['complete_inputs'];B=load(refs['complete_binding_handoff'])['rows'];contexts=load(refs['complete_context_inventory'])['contexts'];view=load(refs['operative_binding_view']);pending={tuple(p)for p in view['operative_pairs']};complete={tuple(p)for p in view['completed_local_pairs']};assert pending.isdisjoint(complete)
ctx=defaultdict(list)
for k,c in enumerate(contexts):ctx[pair(c)].append(k)
assert set(ctx)==pending|complete and len(B)==len(pending)==2272 and len(complete)==158 and len(contexts)==5353
assert {pair(b)for b in B}==pending and sum(len(ctx[p])for p in pending)==5067 and sum(len(ctx[p])for p in complete)==286
files={'analytic':('analytic/literal-results-v1.json.gz','rows'),'integral-history':('integral-history/literal-facet-handoff-v1.json.gz','rows'),'geometry':('geometry/complete-literal-passes-v1.json','rows'),'root-marking':('root/marking/consumer-handoff-v1.json','watched_producer_passes'),'root-octic':('root/octic/consumer-handoff-v1.json','watched_producer_passes'),'root-runtime':('runtime/runtime-literal-coverage-v1.json','rows')};owners=Counter();allviews=0
for role,(f,key) in files.items():
 port=load(I['roles'][role])['literal_binding_obligations'];expected={pair(B[i])for i in port['mandatory_literal_binding_indices']};owned={pair(B[i])for i in port['owned_literal_binding_indices']};rows=load(D/f)[key];actual=[pair(r)for r in rows];assert len(actual)==len(set(actual)) and set(actual)==expected
 for r in rows:
  if 'all_context_indices' in r:assert r['all_context_indices']==ctx[pair(r)]
  if pair(r)in owned:owners[pair(r)]+=1
 allviews+=len(rows)
assert set(owners)==pending and set(owners.values())=={1}
sets={};files2={
'discovery':['analytic/discovery-consumer-results-v1.json.gz','integral-history/discovery-consumer-probes-v1.json.gz','geometry/discovery-consumer-passes-v1.json','root/marking/discovery-consumer-probes-v1.json','root/octic/discovery-consumer-probes-v1.json','runtime/discovery-consumer-passes-v1.json','geometry/discovery-consumer-current-addenda-v1.json'],
'source':['analytic/source-action-results-v1.json','integral-history/source-consumer-passes-v1.json','geometry/source-consumer-passes-v1.json','root/marking/source-consumer-probes-v1.json','root/octic/source-consumer-probes-v1.json','runtime/source-consumer-passes-v1.json','geometry/source-consumer-current-addenda-v1.json'],
'discussion':['analytic/discussion-consumer-results-v1.json','geometry/discussion-consumer-passes-v1.json','root/marking/discussion-consumer-results-v1.json','root/octic/discussion-consumer-results-v1.json','runtime/discussion-consumer-passes-v1.json']}
def sourcekey(r):
 s=r.get('source_id',r.get('id'));return ('literal',int(s)) if type(s)is int or str(s).isdigit() else ('supplemental',s)
expected={
'discovery':{(q['id'],n)for q in load(refs['new_discovery_handoff'])['questions']for n in q['tests']},
'source':{(*sourcekey(q),q['consumer_test_ordinal'])for q in load(refs['source_consumer_probes'])['rows']},
'discussion':{(q['persistent_question_id'],n)for q in load(refs['discussion_supplement'])['commitments']for n in q['consumer_test_ordinals']}}
for kind,fs in files2.items():
 found=set();occurrences=0
 for f in fs:
  for q in load(D/f)['rows']:
   if kind=='source':key=(*sourcekey(q),q['consumer_test_ordinal'])
   elif kind=='discovery':key=(q.get('discovery_id',q.get('question_id')),q['consumer_test_ordinal'])
   else:
    old=q if 'persistent_question_id'in q else resolve(q['exact_inherited_discussion']);key=(old['persistent_question_id'],q['consumer_test_ordinal'])
   found.add(key);occurrences+=1
 assert found==expected[kind],(kind,len(found),len(expected[kind]))
 sets[kind]=dict(unique_consumer_pairs=len(found),views=occurrences)
selected=load(D/'root/selected-records-input-v2.json');records={r['ordinal']:r for r in selected['records']};assert len(records)==89 and set(records)==set(range(1,90));assert selected['whole_binding_closures_proposed']==selected['whole_parent_closures_proposed']==0
# Current authoritative clauses are inspected, while superseded originals stay in provenance.
qual=load(D/'root/receiver-qualifications-v1.json');qid={r['id']:r for r in qual['qualifications']};assert len(qid)==5
assert qid['t420-as3-integral-lattice-input']['evidence'][0]['path']=='campaign-code/theory417/integral/as3-integral-gluing-v1.json'
for n in [17,68]:assert 'A genuine nonproduct attemptedcodim2carrier'not in records[n]['statement']
for n in [19,23,76,78]:
 for field in ['remaining_operand','next_exact_test']:
  s=records[n][field];assert 'completed inputs' in s and 'outside-span' in s and 'Independently review the geometricflatness' not in s
for n in [77,79,88]:assert 'two' in json.dumps(records[n]).lower()
precedence=load(D/'root/current-producer-precedence-v2.json');assert precedence['selected_records']==pin(D/'root/selected-records-input-v2.json')
source=load(D/'review-continuity/source-identity-applications-v1.json');assert source['aliases']['2609.15902']==source['aliases']['2609.15902v1']==4 and source['new_identity_count']==2 and set(source['new_ids'])=={'2609.36425v1','2609.18507v1'}
literal=load(D/'review-continuity/literal-source-identity-check-v1.json');assert literal['checked_actions']==46 and {r['literal_id']for r in literal['rows']}=={4,5}
out=dict(schema='Theory420IndependentIdentityCoverage-v1',status='PASS-ADVISORY',independent_of_primary=True,root_adjudicated=False,automatic_promotions=0,inputs=[pin(D/'root/opening/inventory-v1.json'),pin(D/'root/selected-records-input-v2.json'),pin(D/'root/current-producer-precedence-v2.json'),pin(D/'root/receiver-qualifications-v1.json'),pin(D/'review-continuity/source-identity-applications-v1.json')],counts=dict(tests=89,pending_bindings=len(pending),completed_inputs=len(complete),contexts=len(contexts),active_contexts=5067,completed_contexts=286,literal_views=allviews,**sets),current_completed_clause_precedence_checked=True,literal_source_actions4_and5_preserved_distinct=True,original_predicates_retained=True,whole_binding_closures=0,whole_parent_closures=0,authority='Set and current-clause verification only. Consumer multiplicity and preservation are not independent mathematics or source execution.',final_assembled_successor_review_pending=True)
(O/'identity-coverage-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(out['counts']))
