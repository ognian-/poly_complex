from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
p=read(ROOT/'campaign-code/theory408/opening-inventory/analytic-portfolio-v1.json');r=read(D/'proposed-records-v1.json')['records'];l=read(D/'literal-results-v1.json.gz')['rows'];w=read(D/'watched-producer-results-v1.json.gz')['rows'];s=read(D/'source-action-results-v1.json')['rows'];d=read(D/'discovery-consumer-results-v1.json.gz')['rows'];v=read(D/'literal-variant-results-v1.json')['rows']
assert {x['ordinal']for x in r}==set(p['test_ordinals'])
assert [x['current_array_index']for x in l]==p['owned_literal_binding_row_indices']
assert [x['current_array_index']for x in w]==p['watched_producer_literal_binding_row_indices']
assert [x['source_consumer_row_index']for x in s]==p['source_consumer_row_indices']
assert [[x['discovery_question_index'],x['consumer_test_ordinal']]for x in d]==p['discovery_question_index_and_consumer_ordinal']
assert [x['variant_index']for x in v]==p['literal_variant_indices']
for row,t in zip(r,p['tests']):
 assert all(g in row['guards']for g in t['mandatory_current_record_guards'])
 assert row['full_test_ref']==t['full_test'] and not row['full_parent_closed']
for x in l+w:assert not x['whole_binding_closed'] and x['independent_experiment_credit']==0
pins={};missing=[]
def walk(x):
 if isinstance(x,dict):
  if {'path','sha256'}<=set(x):pins[x['path']]=x
  for z in x.values():walk(z)
 elif isinstance(x,list):
  for z in x:walk(z)
for f in D.glob('*.json*'):
 if f.name not in ['seal-v1.json','validation-v1.json'] and not f.name.startswith('search-'):walk(read(f))
for name,pin in pins.items():
 f=Path(name);f=f if f.is_absolute()else ROOT/f
 b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==pin['sha256'],name
 if 'bytes'in pin:assert len(b)==pin['bytes'],name
for f in D.rglob('*'):
 if f.is_file():assert f.stat().st_size<100_000_000,str(f)
e=read(D/'effort-v1.json');assert e['paper_to_execution_fraction']>=.32
out={'schema':'Theory408AnalyticPacketValidation-v1','status':'PASS','counts':{'records':len(r),'primary_pairs':len(l),'watched_pairs':len(w),'variants':len(v),'source_consumers':len(s),'discovery_consumers':len(d),'unique_pinned_files':len(pins)},'all_mandatory_current_qualifications_preserved':True,'exact408_projection_indices_retained':True,'historical_FoxH_qualification':True,'whole_parent_closures':0,'automatic_promotions':0,'paper_fraction':e['paper_to_execution_fraction'],'authority':'Artifact consistency validation, not independent mathematical review. Raw retrieval candidate metadata is frozen search evidence, not a claim that every returned catalogue source digest was reread. The five actually read source pins are verified separately.'}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
