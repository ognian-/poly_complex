"""Independent exact-reference audit, with no publisher imports or repository writes."""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys,re,copy
ROOT=Path(__file__).resolve().parents[3]
OWN=ROOT/'campaign-code/theory425/review-publication'
CACHE={};PINS={};CHECKS=[]
def pin(path):
 p=ROOT/path; b=p.read_bytes();return {'path':str(path),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def read(p):
 if isinstance(p,str):p=pin(p)
 path=p['path'];actual=PINS.get(path)or pin(path);assert actual=={k:p[k]for k in actual},('pin mismatch',p)
 PINS[path]=actual
 if path not in CACHE:
  b=(ROOT/path).read_bytes();CACHE[path]=json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
 return CACHE[path]
def resolve(r):
 x=read(r['manifest']);ptr=r['json_pointer'];assert ptr==''or ptr.startswith('/')
 for token in ptr.split('/')[1:]:
  k=token.replace('~1','/').replace('~0','~')
  if isinstance(x,list):assert re.fullmatch('0|[1-9][0-9]*',k);x=x[int(k)]
  else:x=x[k]
 return x
def check(name,condition,detail=None):
 assert condition,(name,detail);CHECKS.append({'name':name,'status':'PASS','detail':detail})
def key(r):return r['commitment_id'],r['facet_id']
def walk_refs(x):
 if isinstance(x,dict):
  if 'manifest'in x and 'json_pointer'in x:resolve(x);return 1
  return sum(walk_refs(v)for v in x.values())
 if isinstance(x,list):return sum(walk_refs(v)for v in x)
 return 0
base=sys.argv[1]if len(sys.argv)>1 else'campaign-code/theory425/publication-engineering/assembled-v1/'
report=read(base+'assembly-report.json');I=read(report['opening_inventory']);IN=I['complete_inputs'];outs={k:read(v)for k,v in report['outputs'].items()}
expected={'tests':89,'pending_bindings':2272,'completed_bindings':158,'pending_facets':557,'parents':63,'historical_contexts':5353,'active_contexts':5067,'completed_contexts':286,'discussion_consumers':54,'discovery_groups':1219,'discovery_consumer_pairs':7041,'source_identities':195,'source_consumer_pairs':1466,'qualifications':725}
check('opening exact counts',all(report['counts'][k]==v for k,v in expected.items()),expected)
B=read(IN['complete_binding_handoff'])['rows'];ctx=read(IN['complete_context_inventory'])['contexts'];newB=outs['complete-binding-supplement']['rows']
check('binding ordered identities',list(map(key,B))==list(map(key,newB)))
check('every literal question and completion retained',all(resolve(r['exact_original_question'])==b['original_question']and resolve(r['exact_original_completion'])==b['original_completion_test']and resolve(r['historical_binding'])==b for r,b in zip(newB,B)))
check('all literal contexts exact',all(r['all_context_indices']==[i for i,c in enumerate(ctx)if key(c)==key(r)]for r in newB))
check('no parent closure',all(not r['facet_closed']and not r['full_parent_closed']and r['successor_pending']for r in newB))
oldtests=read(I['successor_portfolio'])['tests'];occ=outs['successor-test-portfolio']['test_occurrences'];materialized=[]
for i,(o,t)in enumerate(zip(occ,oldtests),1):
 inherited=resolve(o['exact_inherited_test']);check('test original full payload '+str(i),inherited==t)
 x=copy.deepcopy(inherited);x.update(copy.deepcopy(o['overrides']));materialized.append(x)
 check('test all unoverridden fields '+str(i),all(x[k]==v for k,v in t.items()if k not in o['overrides']))
check('all89 tests ordered',len(occ)==89 and[x['ordinal']for x in materialized]==list(range(1,90)))
oldD=read(IN['new_discovery_handoff'])['questions'];newD=outs['complete-discovery-handoff']['questions']
check('all inherited discoveries ordered',[(q['id'],q['tests'])for q in newD[:len(oldD)]]==[(q['id'],q['tests'])for q in oldD])
check('all inherited discovery payloads resolve',all(resolve(n['historical_discovery'])==o for n,o in zip(newD,oldD)))
check('all7041 inherited discovery consumer questions resolve',all(resolve(n['declared_primary_next_questions_by_consumer'][str(k)]['exact_inherited_consumer_question'])==o['declared_primary_next_questions_by_consumer'][str(k)]for n,o in zip(newD,oldD)for k in o['tests']))
oldS=read(IN['source_followups']);newS=outs['source-followups'];check('source full original prefix',newS['source_actions']==oldS['source_actions']and newS['additional_source_followups'][:len(oldS['additional_source_followups'])]==oldS['additional_source_followups'])
oldSC=read(IN['source_consumer_probes'])['rows'];newSC=outs['source-consumer-probes']['rows'];check('all1466 source consumer payloads retained',all(resolve(n['full_inherited_source_consumer'])==o for n,o in zip(newSC,oldSC))and len(newSC)>=len(oldSC)==1466)
oldU=read(IN['mandatory_discussion_consumer_results'])['rows'];newU=outs['discussion-consumer-results']['rows'];check('all54 discussion consumer payloads retained',len(newU)==54 and all(resolve(n['full_original_discussion_consumer'])==o for n,o in zip(newU,oldU)))
check('all725 prior qualifications retained',outs['qualification-continuity']['inherited_all_qualifications']==IN['qualifications']and outs['qualification-continuity']['inherited_count']==725)
refcount=sum(walk_refs(v)for v in outs.values());check('all staged reference objects resolve',True,{'reference_occurrences':refcount,'unique_pinned_files':len(PINS)})
check('every physical audit input under100MB',all(p['bytes']<100000000 for p in PINS.values()))
check('all invocation input pins remain exact',all(pin(k)==v for k,v in PINS.items()))
result={'schema':'Theory425IndependentCompactReview-v1','status':'PASS-STRUCTURAL-ONLY','assembly':pin(base+'assembly-report.json'),'checks':CHECKS,'pins':list(PINS.values()),'mathematical_admission':False,'automatic_promotions':0,'assembly_blockers':report['blockers'],'scope':'Independent payload/count/reference retention. No mathematical validation or root admission inferred.'}
out=OWN/('compact-review-'+base.rstrip('/').split('/')[-1]+'.json');out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'status':result['status'],'checks':len(CHECKS),'references':refcount,'pins':len(PINS),'out':str(out)}))
