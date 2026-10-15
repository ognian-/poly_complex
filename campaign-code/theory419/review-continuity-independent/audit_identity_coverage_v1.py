"""Independent complete identity/predicate-reference audit. No producer imports."""
import gzip,hashlib,json
from pathlib import Path
from collections import defaultdict
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;B=R/'campaign-code/theory419';cache={};pins={};resolved=0

def pin(p):
 p=Path(p);p=(p if p.is_absolute() else R/p).resolve()
 if p not in pins:
  b=p.read_bytes();pins[p]={'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
 return pins[p]
def load(p):
 if isinstance(p,dict):
  a=pin(p['path']);assert all(a[k]==p[k] for k in ('bytes','sha256'));p=p['path']
 p=Path(p);p=(p if p.is_absolute() else R/p).resolve()
 if p not in cache:
  b=p.read_bytes();cache[p]=json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
 return cache[p]
def resolve(ref):
 global resolved
 assert ref['full_record_preserved'] is True
 x=load(ref['manifest'])
 for t in ref['json_pointer'].split('/')[1:]:
  t=t.replace('~1','/').replace('~0','~');x=x[int(t)] if isinstance(x,list) else x[t]
 resolved+=1;return x
def pair(r):return r['commitment_id'],r['facet_id']
def sourcekey(r):
 s=r.get('source_id',r.get('id'));return ('literal',int(s)) if str(s).isdecimal() else ('supplemental',str(s))
I=load(B/'root/opening/inventory-v1.json');IN=I['complete_inputs'];tests=load(B/'root/execution-test-portfolio-v1.json')['tests']
bindings=load(IN['complete_binding_handoff'])['rows'];route=load(IN['complete_receiver_routing'])['rows'];contexts=load(IN['complete_context_inventory'])['contexts'];op=load(IN['operative_binding_view'])
pending={tuple(p) for p in op['operative_pairs']};completed={tuple(p) for p in op['completed_local_pairs']};by=defaultdict(list)
for i,c in enumerate(contexts):by[pair(c)].append(i)
assert len(bindings)==len(route)==len(pending)==2272 and len(completed)==158
assert pending.isdisjoint(completed) and set(by)==pending|completed
assert sum(len(by[p]) for p in pending)==5067 and sum(len(by[p]) for p in completed)==286 and len(contexts)==5353
assert all(pair(b)==pair(t) for b,t in zip(bindings,route))
index={pair(b):i for i,b in enumerate(bindings)};seenprimary={};seenall=defaultdict(list);details={}
lf={'analytic':('analytic/literal-results-v1.json.gz','rows','full_literal_question_guard_completion_ref'),'integral-history':('integral-history/literal-facet-handoff-v1.json.gz','rows','exact_inherited_binding'),'geometry':('geometry/complete-literal-passes-v1.json','rows','full_inherited_binding'),'root-runtime':('runtime/runtime-literal-coverage-v1.json','rows','full_inherited_binding'),'root-marking':('root/marking/consumer-handoff-v2.json','watched_producer_passes','exact_literal_binding'),'root-octic':('root/octic/consumer-handoff-v2.json','watched_producer_passes','exact_literal_binding')}
for role,(p,key,rkey) in lf.items():
 roledata=load(I['roles'][role]);ob=roledata['literal_binding_obligations'];mandatory=set(ob['mandatory_literal_binding_indices']);owned=set(ob['owned_literal_binding_indices']);seen=set()
 for row in load(B/p)[key]:
  k=pair(row);j=index[k];assert j in mandatory and j not in seen;seen.add(j);seenall[k].append(role)
  inherited=resolve(row[rkey]);assert inherited==bindings[j],(role,j,'original complete predicate body changed')
  assert row.get('all_context_indices',by[k])==by[k]
  for flag in ('full_original_binding_closed','full_original_predicate_closed','full_literal_predicate_closed','whole_binding_closed','complete_literal_question_answered','broader_parent_closed','full_parent_closed','facet_closed'):
   assert row.get(flag,False) is False,(role,j,flag)
  assert row.get('automatic_promotions',0)==0
  if j in owned:assert k not in seenprimary;seenprimary[k]=role
 assert seen==mandatory,(role,'coverage',len(mandatory-seen))
 details[role]={'mandatory':len(mandatory),'owned':len(owned),'watched':len(mandatory-owned)}
assert set(seenprimary)==pending
Dexp={(q['id'],n) for q in load(IN['new_discovery_handoff'])['questions'] for n in q['tests']}
Sexp={(*sourcekey(q),q['consumer_test_ordinal']) for q in load(IN['source_consumer_probes'])['rows']}
Qexp={(q['persistent_question_id'],n) for q in load(IN['discussion_supplement'])['commitments'] for n in q['consumer_test_ordinals']}
paths={
 'discovery':['analytic/discovery-consumer-results-v1.json.gz','integral-history/discovery-consumer-probes-v1.json.gz','geometry/discovery-consumer-passes-v1.json','root/marking/discovery-consumer-probes-v2.json','root/octic/discovery-consumer-probes-v2.json','runtime/discovery-consumer-passes-v1.json'],
 'source':['analytic/source-action-results-v1.json','integral-history/source-consumer-passes-v1.json','geometry/source-consumer-passes-v1.json','root/marking/source-consumer-probes-v2.json','root/octic/source-consumer-probes-v2.json','runtime/source-consumer-passes-v1.json'],
 'discussion':['analytic/discussion-consumer-results-v1.json','geometry/discussion-consumer-passes-v1.json','root/marking/discussion-consumer-results-v2.json','root/octic/discussion-consumer-results-v2.json','runtime/discussion-consumer-passes-v1.json']}
counts={}
for typ,ps in paths.items():
 found=defaultdict(int)
 for p in ps:
  for row in load(B/p)['rows']:
   n=row['consumer_test_ordinal']
   if typ=='discovery':k=(row.get('discovery_id',row.get('question_id')),n)
   elif typ=='source':k=(*sourcekey(row),n)
   else:
    old=resolve(row['exact_inherited_discussion']) if 'exact_inherited_discussion' in row else row
    k=(old['persistent_question_id'],n)
   found[k]+=1
 expected={'discovery':Dexp,'source':Sexp,'discussion':Qexp}[typ]
 assert set(found)==expected,(typ,'missing',len(expected-set(found)),'extra',len(set(found)-expected))
 counts[typ]={'unique_pairs':len(found),'views':sum(found.values()),'duplicate_comparisons':sum(found.values())-len(found),'identities':len({k[:-1] for k in found})}
assert len(tests)==89 and {t['ordinal'] for t in tests}==set(range(1,90))
for name,n in [('discovery',5149),('source',1028),('discussion',54)]:assert counts[name]['unique_pairs']==n
out={'schema':'Theory419IndependentIdentityCoverage-v1','status':'PASS-ADVISORY','automatic_promotions':0,'independent_of_primary':True,'tests':89,'pending_bindings':len(pending),'completed_inputs':len(completed),'pending_facets':len({p[1] for p in pending}),'pending_parents':len({p[0] for p in pending}),'historical_contexts':len(contexts),'active_contexts':5067,'completed_contexts':286,'complete_original_binding_body_references_checked':sum(v['mandatory'] for v in details.values()),'primary_bindings':len(seenprimary),'roles':details,'consumer_counts':counts,'resolved_full_record_pointers':resolved,'opening':pin(B/'root/opening/inventory-v1.json'),'evidence':[pin(B/p) for p,_,_ in lf.values()]+[pin(B/p) for ps in paths.values() for p in ps],'scope':'Exact identity, full inherited predicate-body references, context and zero-closure conservation. No new mathematical proof or source implementation; current qualifications and selected-set authority are separate checks.'}
assert not (D/'identity-coverage-v1.json').exists();(D/'identity-coverage-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','tests','pending_bindings','completed_inputs','pending_facets','pending_parents','consumer_counts','resolved_full_record_pointers']}))
