"""Validate full advisory coverage and hashes without replaying unchanged mathematics."""
from pathlib import Path
import json,gzip,hashlib,ast
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
cache={}
def read(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p
 if str(p)not in cache:cache[str(p)]=json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
 return cache[str(p)]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=read('campaign-code/theory409/opening-continuity/analytic-portfolio-v1.json')
checks=[]
for fn,n,key in [('per-test-results-v1.json',25,'rows'),('proposed-records-v1.json',25,'records'),('literal-results-v1.json.gz',940,'rows'),('watched-producer-results-v1.json.gz',1443,'rows'),('literal-variant-results-v1.json',269,'rows'),('source-action-results-v1.json',99,'rows'),('discovery-consumer-results-v1.json.gz',843,'rows')]:
 x=read(D/fn);assert len(x[key])==n;assert x['automatic_promotions']==0;checks.append({'file':fn,'rows':n})
r=read(D/'per-test-results-v1.json')['rows'];assert {x['ordinal']for x in r}==set(p['test_ordinals'])
for x in r:
 assert x['full_parent_closed']is False and x['automatic_promotions']==0 and x['native_ports']==0
 assert x['mandatory_current_qualification']==next(t for t in p['tests']if t['ordinal']==x['ordinal'])['mandatory_current_record_qualification']
 assert x['full_test_ref']==next(t for t in p['tests']if t['ordinal']==x['ordinal'])['full_test']
for fn,field,expected in [('literal-results-v1.json.gz','current_array_index',p['owned_literal_binding_row_indices']),('watched-producer-results-v1.json.gz','current_array_index',p['watched_producer_literal_binding_row_indices']),('literal-variant-results-v1.json','variant_index',p['literal_variant_indices']),('source-action-results-v1.json','source_consumer_row_index',p['source_consumer_row_indices'])]:
 rows=read(D/fn)['rows'];assert [x[field]for x in rows]==expected
rows=read(D/'discovery-consumer-results-v1.json.gz')['rows'];assert [[x['discovery_question_index'],x['consumer_test_ordinal']]for x in rows]==p['discovery_question_index_and_consumer_ordinal']
# Resolve every explicit pin, including inherited original test/source/context manifests.
pins={};pointers=0
def walk(x):
 global pointers
 if isinstance(x,dict):
  if {'path','sha256'}<=x.keys():
   path=Path(x['path']);path=path if path.is_absolute()else ROOT/path
   assert path.exists(),path
   if str(path)not in pins:pins[str(path)]=sha(path)
   assert pins[str(path)]==x['sha256'],(path,'pin mismatch')
   if 'bytes'in x:assert path.stat().st_size==x['bytes'],(path,'size mismatch')
  if 'json_pointer'in x and 'manifest'in x and isinstance(x['manifest'],dict)and'path'in x['manifest']:
   q=read(x['manifest']['path'])
   for token in x['json_pointer'].split('/')[1:]:
    token=token.replace('~1','/').replace('~0','~');q=q[int(token)]if isinstance(q,list)else q[token]
   pointers+=1
  for y in x.values():walk(y)
 elif isinstance(x,list):
  for y in x:walk(y)
for fn in ['advisory-packet-v1.json','source-pins-v1.json','cross-receivers-output-v1.json','proposed-records-v1.json','successor-test-portfolio-v1.json','literal-results-v1.json.gz','watched-producer-results-v1.json.gz','literal-variant-results-v1.json','source-action-results-v1.json','discovery-consumer-results-v1.json.gz']:
 walk(read(D/fn))
for f in D.glob('*.py'):ast.parse(f.read_text())
for fn in ['mellin-positive-output-v1.json','mellin-changed-output-v1.json','mellin-continuation-output-v1.json']:
 x=read(D/fn);assert x['status']=='PASS' and x['request']['w_imag']!='0'
for f in D.glob('mellin-hostile-*-output-v1.json'):assert read(f)['status']=='REJECT'
e=read(D/'effort-v1.json');assert e['denominator']==60 and e['paper_to_execution_numerator']>=24 and sum(x['substantive_units']for x in e['rows'])==60
out={'schema':'Theory409AnalyticPacketValidation-v1','status':'PASS','coverage':checks,'resolved_pin_count':len(pins),'resolved_json_pointers':pointers,'all25_current_qualifications_and_full_test_refs_preserved':True,'source_pairs':99,'discovery_pairs':843,'public_complex_Mellin_cases':3,'public_Mellin_hostiles':len(list(D.glob('mellin-hostile-*-output-v1.json'))),'paper_execution_units':e['paper_to_execution_numerator'],'estimated_substantive_units':60,'automatic_promotions':0}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
# Seal finite packet, not mutable peer files; all peer pins were checked above.
rows=[]
for f in sorted(D.iterdir()):
 if f.is_file()and f.name!='seal-v1.json':rows.append({'path':str(f.relative_to(ROOT)),'bytes':f.stat().st_size,'sha256':sha(f)})
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory409AnalyticSeal-v1','files':rows,'automatic_promotions':0,'authority':'Advisory; root owns integration and publication'},indent=2)+'\n')
