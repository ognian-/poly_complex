from pathlib import Path
import json,hashlib,gzip,ast,datetime
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def load(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
A=load('campaign-code/theory399/root/assignment-analytic-v1.json');C=load(A['inputs']['current_coverage']['path'])
T=load(D/'per-test-results-v1.json')['records'];B=load(D/'binding-handoff-v1.json')['rows'];F=load(D/'facet-results-v1.json')['facets'];P=load(D/'parent-results-v1.json')['parents'];S=load(D/'source-actions-v1.json');V=load(D/'discovery-consumer-results-v1.json')['rows']
assert len(T)==21 and {r['ordinal']for r in T}=={r['ordinal']for r in A['tests']}
assert len(B)==950 and [[r['commitment_id'],r['facet_id']]for r in B]==A['binding_pairs']
assert len(F)==257 and len(P)==17 and all(not r['facet_closed']for r in F) and all(not r['parent_closed']for r in P)
for row,idx in zip(B,A['binding_row_indices']):
 orig=C['rows'][idx]
 for k in ['commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','literal_question_and_guard_input','registered_required_producer','reopening_conditions']:
  assert row[k]==orig.get(k),(idx,k)
 assert row['current_assignment_row_index']==idx and not row['broader_parent_closed']
assert len(S['rows'])==12 and len(S['supplemental_rows'])==8
assert [r['source_action_ordinal']for r in S['rows']]==A['literal_source_action_ordinals']
assert {r['id']for r in S['supplemental_rows']}==set(A['supplemental_source_ids'])
assert len(V)==156 and {(r['discovery_id'],r['consumer_test_ordinal'])for r in V}=={(r['discovery_id'],r['consumer_test_ordinal'])for r in A['additional_accepted_scope']['mandatory_current_discovery_pairs']}
assert all(r['producer_specific_comparison'] and r['full_pair_guard_input'] and not r['complete_discovery_parent_closed']for r in V)
E=load(D/'effort-v1.json');assert E['paper_implementation_fraction']>=.25 and E['primary_other_lane_units_claimed']==0
Q=load(D/'six-scale-probes-v1.json');assert len(Q['changed_valid'])==6 and len(Q['hostile'])==12 and len(Q['parser_hostile'])==4
Z=load(D/'advisory-packet-v1.json');assert Z['checked_service_candidates']==1 and Z['checked_service_admissions']==0 and not Z['native_composition'] and not Z['root_adjudicated']
cache={};verified=set();json_count=0;py_count=0
prefix='campaign-code/theory399/analytic/'
def check_ref(obj):
 if isinstance(obj,dict):
  if isinstance(obj.get('path'),str) and 'sha256'in obj and obj['path'].startswith(prefix):
   path=obj['path']
   if path not in cache:cache[path]=pin(path)
   assert obj['sha256']==cache[path]['sha256'],('stale own evidence',path)
   if 'bytes'in obj:assert obj['bytes']==cache[path]['bytes']
   verified.add(path)
  if 'automatic_promotions'in obj:assert obj['automatic_promotions']==0
  for val in obj.values():check_ref(val)
 elif isinstance(obj,list):
  for val in obj:check_ref(val)
for p in D.iterdir():
 if p.name in ['seal-v1.json','validation-v1.json']or not p.is_file():continue
 if p.suffix=='.json':check_ref(load(p));json_count+=1
 elif p.suffix=='.py':ast.parse(p.read_text(),filename=str(p));py_count+=1
for row in load(D/'source-read-pins-v1.json')+load(D/'external-source-read-pins-v1.json'):
 p=Path(row['path']);p=p if p.is_absolute()else ROOT/p
 assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'],('source pin',str(p))
for row in load(D/'producer-revisit-output-v1.json')['rows']:
 assert pin(row['producer']['path'])==row['producer'],('producer changed',row['producer']['path'])
cert=load(D/'six-scale-certificate-v1.json');assert cert['cell_count']==1 and cert['all_eighth_disjoint'] and cert['matched']==['normalization','seven right Mellin residues','half regular value','p1 regular value','p2 regular value']
validation={'schema':'Theory399AnalyticValidation-v1','json_files_parsed':json_count,'python_files_syntax_checked':py_count,'distinct_current_evidence_pins_verified':len(verified),'exact_binding_pairs':950,'facets':257,'parents':17,'tests':21,'sources':20,'discovery_consumers':156,'original_predicate_fields_equal_to_current_frozen_input':True,'guarded_candidate_valid':6,'guarded_candidate_math_schema_hostile':12,'guarded_candidate_parser_hostile':4,'whole_parent_closures':0,'source_full_digests_verified':True,'current_other_lane_producer_digests_verified':True,'scientific_validation':'Scientific probes executed when constructed; final check validates their immutable linkage and authority without replaying unchanged predecessors. Exact/interval results are advisory pending independent root review.','automatic_promotions':0}
save('validation-v1.json',validation)
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
manifest_digest=hashlib.sha256(json.dumps(files,sort_keys=True,separators=(',',':')).encode()).hexdigest()
save('seal-v1.json',{'schema':'Theory399AnalyticSeal-v1','baseline':'84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd','authority':'Frozen advisory evidence; independent root review required.','files':files,'manifest_sha256':manifest_digest,'automatic_promotions':0,'root_adjudicated':False,'native_composition':False,'whole_parent_closed':False})
print(json.dumps({'files':len(files),'manifest_sha256':manifest_digest,'advisory_sha256':pin(D/'advisory-packet-v1.json')['sha256'],'validation':validation},indent=2))
