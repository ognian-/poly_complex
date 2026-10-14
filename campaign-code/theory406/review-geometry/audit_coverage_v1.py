import json,gzip,hashlib,pathlib,collections
D=pathlib.Path(__file__).resolve().parent;P=D.parent/'geometry';root=D.parents[2]
cache={};pins={};seen=set();errors=[];pointers=0

def resolve_path(path):
 p=pathlib.Path(path)
 return p if p.is_absolute()else root/p

def verify(pin):
 path=pin['path']
 if path not in pins:
  raw=resolve_path(path).read_bytes();pins[path]=(len(raw),hashlib.sha256(raw).hexdigest())
 if pins[path]!=(pin['bytes'],pin['sha256']):errors.append({'path':path,'issue':'pin mismatch'})

def get(ref):
 global pointers
 pin=ref['manifest'];verify(pin);path=pin['path'];ptr=ref.get('json_pointer','')
 if path not in cache:
  p=resolve_path(path)
  with(gzip.open(p,'rt')if p.suffix=='.gz'else p.open())as stream:cache[path]=json.load(stream)
 obj=cache[path]
 for key in ptr.strip('/').split('/')if ptr else[]:
  key=key.replace('~1','/').replace('~0','~');obj=obj[int(key)]if isinstance(obj,list)else obj[key]
 if(path,ptr)not in seen:seen.add((path,ptr));pointers+=1
 return obj

def walk(obj):
 if isinstance(obj,list):
  for item in obj:walk(item)
 elif isinstance(obj,dict):
  if all(k in obj for k in ['path','sha256','bytes']):verify(obj)
  if 'manifest'in obj and 'json_pointer'in obj:get(obj)
  for item in obj.values():walk(item)
for p in P.glob('*.json'):
 walk(json.loads(p.read_text()))
records=json.loads((P/'proposed-records-v1.json').read_text())['records'];frozen=json.loads((P/'full-inputs-v1.json').read_text());old={r['ordinal']:r for r in frozen['qualified_records']}
quals=[]
for record in records:
 assert record['full_parent_closed']is False and record['automatic_promotions']==0 and record['native_composable']is False
 assert set(old[record['ordinal']]['guards'])<=set(record['guards'])
 quals.append({'ordinal':record['ordinal'],'all_inherited_guards_preserved':True,'broad_parent_closed':False})
counts={};rowaudit=[]
for name,refkey in [('binding-applicability-v1.json','full_original_binding_ref'),('watched-producer-passes-v1.json','full_original_binding_ref'),('source-consumer-passes-v1.json','full_original_source_consumer_ref'),('discovery-consumer-passes-v1.json','full_question_ref')]:
 rows=json.loads((P/name).read_text())['rows'];counts[name]=len(rows)
 for index,row in enumerate(rows):
  original=get(row[refkey]);assert row['automatic_promotions']==0 and row['independent_execution_credit']==0
  if 'source_predicate_closed'in row:assert row['source_predicate_closed']is False
  for key in ['commitment_id','facet_id']:
   if key in row and key in original:assert row[key]==original[key]
  rowaudit.append({'file':name,'row':index,'original_ref':row[refkey],'original_semantic_sha256':hashlib.sha256(json.dumps(original,sort_keys=True,separators=(',',':')).encode()).hexdigest(),'authority':'pointer and preservation checked; inherited predicate is not replaced by the local family result','predicate_closed':False})
assert not errors
out={'schema':'Theory406GeometryCoverageReview-v1','status':'PASS','counts':counts,'unique_pinned_files':len(pins),'unique_resolved_pointers':pointers,'all27_inherited_guard_sets_preserved':quals,'errors':errors,'all_rows':rowaudit,'automatic_promotions':0,'review_boundary':'Full original binding/source/discovery predicates are pinned and recoverable. This audit is preservation/index coverage, not thousands of independent proofs or all sources reread.'}
(D/'coverage-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS coverage',counts,len(pins),'pins',pointers,'pointers')
