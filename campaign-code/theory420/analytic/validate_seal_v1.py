from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).parent;cache={};hashes={};refs=0;pins=0;errors=[]
def body(p):
 if p not in cache:cache[p]=json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
 return cache[p]
def digest(p):
 if p not in hashes:hashes[p]=hashlib.sha256(Path(p).read_bytes()).hexdigest()
 return hashes[p]
def walk(x,origin):
 global refs,pins
 if isinstance(x,dict):
  if 'path'in x and 'sha256'in x and isinstance(x['path'],str) and Path(x['path']).is_file():
   pins+=1
   if digest(x['path'])!=x['sha256']:errors.append([origin,'pin mismatch',x['path']])
  if isinstance(x.get('manifest'),dict)and'json_pointer'in x:
   refs+=1;p=x['manifest']['path']
   try:
    z=body(p)
    for k in x['json_pointer'].strip('/').split('/'):
     if k:z=z[int(k)]if isinstance(z,list)else z[k.replace('~1','/').replace('~0','~')]
   except Exception as e:errors.append([origin,'pointer failure',p,x['json_pointer'],str(e)])
  for v in x.values():walk(v,origin)
 elif isinstance(x,list):
  for v in x:walk(v,origin)
files=['advisory-v1.json','proposed-records-v1.json','per-test-results-v1.json','mechanism-comparisons-v1.json','peer-receiver-comparisons-v1.json','literal-results-v1.json.gz','discovery-consumer-results-v1.json.gz','source-action-results-v1.json','discussion-consumer-results-v1.json','current-qualification-consumers-v1.json','peer-only-owned-results-v1.json','new-discovery-questions-v1.json','candidate-contracts-v1.json','post-donor-consumer-passes-v1.json','effort-v1.json','discovery-feedback-v1.json']
for f in files:walk(body(str(D/f)),f)
o=body('campaign-code/theory420/root/opening/analytic-portfolio-v1.json');b=body(o['literal_binding_obligations']['exact_binding_manifest']['path'])['rows'];lit=body(str(D/'literal-results-v1.json.gz'))['rows']
assert {x['current_array_index']for x in lit}==set(o['literal_binding_obligations']['mandatory_literal_binding_indices'])
for x in lit:
 i=x['current_array_index'];assert x['binding_index']==b[i]['binding_index'];assert x['original_completion_test']==b[i]['original_completion_test'];assert x['original_question']==b[i]['original_question'];assert x['full_literal_question_guard_completion_ref']['json_pointer']==f'/rows/{i}'
assert len([x for x in lit if x['peer_only_owned'] and x['actual_current_peer_passes']])==31
assert len(body(str(D/'proposed-records-v1.json'))['records'])==25
result=dict(schema='Theory420AnalyticValidation-v1',status='PASS'if not errors else'FAIL',pin_occurrences_checked=pins,json_pointer_occurrences_checked=refs,unique_pin_files=len(hashes),errors=errors,exact_original_literal_predicates_checked=len(lit),array_index_and_historical_binding_id_kept_distinct=True,all31peer_only_have_actual_pass=True,automatic_promotions=0)
(D/'validation-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
assert not errors
# Freeze only this owned directory. The seal does not grant mathematical authority.
artifacts=[]
for p in sorted(D.iterdir()):
 if p.is_file()and p.name!='seal-v1.json':
  raw=p.read_bytes();artifacts.append(dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
seal=dict(schema='Theory420AnalyticSeal-v1',frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='BOUNDED-ADVISORY-FROZEN',artifacts=artifacts,validation=result,automatic_promotions=0,root_adjudicated=False)
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
