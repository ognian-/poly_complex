import json,gzip,pathlib,hashlib,collections
ROOT=pathlib.Path('.').resolve();OUT=ROOT/'campaign-code/theory422/review-continuity-independent';D='campaign-code/theory422/'
def load(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def pin(p):
 b=pathlib.Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
cache={}
def resolve(r):
 p=r['manifest']['path']
 if p not in cache:
  actual=pin(p);assert actual['bytes']==r['manifest']['bytes']and actual['sha256']==r['manifest']['sha256'];cache[p]=load(p)
 x=cache[p]
 for k in r['json_pointer'].split('/')[1:]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
inventory=load(D+'root/opening/inventory-v1.json');source0=load(inventory['complete_inputs']['source_consumer_probes']['path'])['rows'];discovery0=load(inventory['complete_inputs']['new_discovery_handoff']['path'])['questions'];discussion0=load(inventory['complete_inputs']['discussion_supplement']['path'])['commitments']
sourcefiles=[D+p for p in ['analytic/source-action-results-v1.json','integral-history/source-consumer-passes-v1.json','geometry/source-consumer-passes-v1.json','root/marking/source-consumer-probes-v1.json','root/octic/source-consumer-probes-v1.json','runtime/source-consumer-passes-v1.json']]
discoveryfiles=[D+p for p in ['analytic/discovery-consumer-results-v1.json.gz','integral-history/discovery-consumer-probes-v1.json.gz','geometry/discovery-consumer-passes-v1.json','root/marking/discovery-consumer-probes-v1.json','root/octic/discovery-consumer-probes-v1.json','runtime/discovery-consumer-passes-v1.json']]
discussionfiles=[D+p for p in ['analytic/discussion-consumer-results-v1.json','integral-history/discussion-consumer-passes-v1.json','geometry/discussion-consumer-passes-v1.json','root/marking/discussion-consumer-results-v1.json','root/octic/discussion-consumer-results-v1.json','runtime/discussion-consumer-passes-v1.json']]
def sk(r):
 s=r.get('source_id',r.get('id'));return ('literal',int(s),r['consumer_test_ordinal'])if str(s).isdecimal()else('supplemental',s,r['consumer_test_ordinal'])
sc=collections.Counter(sk(r)for p in sourcefiles for r in load(p)['rows']);ds=collections.Counter((r.get('discovery_id',r.get('question_id')),r['consumer_test_ordinal'])for p in discoveryfiles for r in load(p)['rows'])
def discussionkey(r):
 if 'persistent_question_id'in r:s=r['persistent_question_id']
 else:s=resolve(r.get('exact_inherited_discussion',r.get('exact_original_discussion_consumer')))['persistent_question_id']
 return s,r['consumer_test_ordinal']
dq=collections.Counter(discussionkey(r)for p in discussionfiles for r in load(p)['rows'])
assert set(sc)=={sk(r)for r in source0}and len(sc)==1215
assert set(ds)=={(r['id'],n)for r in discovery0 for n in r['tests']}and len(ds)==6063
assert set(dq)=={(r['persistent_question_id'],n)for r in discussion0 for n in r['consumer_test_ordinals']}and len(dq)==54
olds=load(inventory['complete_inputs']['source_followups']['path']);news=load(D+'review-continuity/source-followups-prepared-v3.json')
assert olds['source_actions']==news['source_actions'] and olds['additional_source_followups']==news['additional_source_followups']
assert len(news['source_actions'])==46 and len(news['additional_source_followups'])==133
aliases=load(D+'review-continuity/source-identity-applications-v3.json');assert aliases['new_identity_count']==0
q=load(D+'review-continuity/source-preparation-qualification-v1.json');a=resolve(q['current_body']);b=resolve(q['older_body']);assert a['sha256']==b['sha256']=='11259b158a710e729e3e61421b4167c2ac92fee990e1f30f53f8c19b9a7ca702'
ids={r['id']for r in olds['additional_source_followups']}
for r in load(D+'root/new-source-followups-v1.json')['additional_source_followups']:assert r['source_id']in ids and r['source_first_appearance_credit']==0
literalfiles={'analytic':('analytic/literal-results-v1.json.gz','rows'),'integral-history':('integral-history/literal-facet-handoff-v1.json.gz','rows'),'geometry':('geometry/complete-literal-passes-v1.json','rows'),'root-marking':('root/marking/consumer-handoff-v1.json','watched_producer_passes'),'root-octic':('root/octic/consumer-handoff-v1.json','watched_producer_passes'),'root-runtime':('runtime/runtime-literal-coverage-v1.json','rows')}
counts={};allpairs=set();views=collections.Counter();ownedset=set()
oldbind=load(inventory['complete_inputs']['complete_binding_handoff']['path'])['rows'];pairidx={(r['commitment_id'],r['facet_id']):i for i,r in enumerate(oldbind)}
for role,(p,k)in literalfiles.items():
 r=load(D+p)[k];spec=load(inventory['roles'][role]['path'])['literal_binding_obligations'];seen=set()
 for row in r:
  pair=row['commitment_id'],row['facet_id'];idx=pairidx[pair];assert idx not in seen;seen.add(idx);allpairs.add(pair);views[pair]+=1
  if idx in spec['owned_literal_binding_indices']:assert idx not in ownedset;ownedset.add(idx)
 assert seen==set(spec['mandatory_literal_binding_indices']);counts[role]={'mandatory':len(seen),'owned':len(spec['owned_literal_binding_indices'])}
assert len(allpairs)==len(ownedset)==2272
out={'schema':'Theory422IndependentConsumerPreflight-v1','status':'PASS','source_consumer_pairs':len(sc),'source_raw_views':sum(sc.values()),'discovery_consumer_pairs':len(ds),'discovery_raw_views':sum(ds.values()),'discussion_consumer_pairs':len(dq),'discussion_raw_views':sum(dq.values()),'literal_binding_pairs':len(allpairs),'historical_owner_partition':len(ownedset),'multiple_role_view_bindings':sum(n>1 for n in views.values()),'literal_role_counts':counts,'source_identity_count':179,'new_source_identities':0,'old_literal_and_supplemental_source_arrays_exact':True,'stable_kernel_paper_alias_exact_body_sha256':a['sha256'],'root_source_ids_reused':True,'independent_execution_credit_per_consumer':0,'qualification':'This verifies exact current input populations and source identity conservation. Mathematical applicability is reviewed at shared construction-family level, not inferred from matching row counts. Final assembled artifact checks are separate.','inputs':[pin(p)for p in sourcefiles+discoveryfiles+discussionfiles]}
(OUT/'consumer-preflight-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='inputs'}))
