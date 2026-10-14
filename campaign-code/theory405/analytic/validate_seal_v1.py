from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).parent
def read(p):return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
checks=[]
def walk(x):
 if isinstance(x,dict):
  if 'path'in x and 'sha256'in x and isinstance(x['path'],str):
   p=Path(x['path']);assert p.is_file(),p;b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==x['sha256'],p
   if 'bytes'in x:assert len(b)==x['bytes'],p
   checks.append(str(p))
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for p in D.rglob('*'):
 if p.is_file()and(p.suffix=='.json'or p.name.endswith('.json.gz'))and p.name not in ['seal-v1.json','validation-v1.json']:walk(read(p))
P=read(Path('campaign-code/theory405/opening-continuity/analytic-portfolio-v2.json'))
records=read(D/'proposed-records-v1.json')['records'];assert sorted(x['ordinal']for x in records)==P['test_ordinals']
literal=read(D/'literal-results-v1.json.gz')['rows'];assert [r['current_array_index']for r in literal]==P['owned_literal_binding_row_indices']
sources=read(D/'source-action-results-v1.json')['consumer_pairs'];assert [r['source_consumer_row_index']for r in sources]==P['source_consumer_row_indices']
disc=read(D/'discovery-consumer-results-v1.json.gz')['rows'];assert [[r['discovery_question_index'],r['consumer_test_ordinal']]for r in disc]==P['discovery_question_index_and_consumer_ordinal']
assert all(r['new_receiver_local_attempts']for r in literal)
eff=read(D/'effort-v1.json');assert eff['paper_to_execution_numerator']*3>=eff['denominator']
checks_run={'AF_square':18,'entropy_changed_support':9,'CIR_joint':6,'CIR_service':7,'Thorin_charts':3,'period_equal_primitive_cost':8,'root_extension_levels':4,'smooth_state_Gram_modes':81,'inverse_geometric_boxes':6,'spin_cover_heat':12,'NPT_changed_phase_fields':3}
v=dict(schema='Theory405AnalyticValidation-v1',status='PASS-WITH-EXPLICIT-GUARDS',automatic_promotions=0,tests=25,literal_rows=len(literal),source_consumers=len(sources),discovery_consumers=len(disc),distinct_verified_pins=len(set(checks)),new_computational_checks=checks_run,authority='Mathematical scripts executed during construction; this validator checks resulting packet coverage and exact pins, not an independent proof of analytic/geometric theorems.',source_download_guard='DLMF direct downloads returned403; primary equations were separately verified through the browser and its full receipt is pinned. Mirror files unchanged.',native_ports=0,Lean_new_proofs=0,whole_parent_closures=0)
(D/'validation-v1.json').write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json'and'__pycache__'not in p.parts]
assert all(f['bytes']<100000000 for f in files)
(D/'seal-v1.json').write_text(json.dumps(dict(schema='Theory405AnalyticSeal-v1',authority='Advisory; root adjudication required',automatic_promotions=0,files=files,count=len(files),validation=pin(D/'validation-v1.json')),indent=2,sort_keys=True)+'\n')
print(json.dumps(v))
