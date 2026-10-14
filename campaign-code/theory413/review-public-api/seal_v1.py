"""Freeze only independent postactivation API evidence; no authority mutation."""
from pathlib import Path
from hashlib import sha256
import json,importlib.util,gzip
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def dump(p,x):
 raw=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode();p=D/p
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)
def walk(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path']
  for y in x.values():walk(y)
 elif type(x)is list:
  for y in x:walk(y)
public=read(D/'public-api-review-v1.json');assert public['status']=='PASS';walk(public)
assert len(read('campaign-code/theory413/root/selected-records-input-v1.json')['records'])==89
assert read(D/'current-fields-review-v1.json')['qualification_count']==50
source=R/'campaign-code/theory413/publication-engineering/finish_campaign_v5.py';spec=importlib.util.spec_from_file_location('t413finalaudit',source);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
ids={r['id']for r in read('campaign-code/theory413/root/candidate-service-contracts-v1.json')['services']};counts=mod.public_review_counts(public,ids,read('theory413-scoped-math-publication-v1.json'))
assert len(public['native_invocations'])==4 and public['current_required_qualification_count']==50
assert {r['case_class']for r in public['checked_invocations']}=={'positive','changed','hostile'}
for sid in ids:assert {r['case_class']for r in public['checked_invocations']if r['service_id']==sid}=={'positive','changed','hostile'}
assert any(r['name']=='coupling-scientific-notation-hostile'and r['returncode']==2 for r in public['checked_invocations'])
dump('closure-schema-compatibility-v1.json',dict(schema='Theory413IndependentPublicClosureSchemaReview-v1',status='PASS',automatic_promotions=0,public_review=pin(D/'public-api-review-v1.json'),closure_helper=pin(source),actual_helper_result=counts,helper_writes=0))
dump('effort-v1.json',dict(schema='Theory413PublicAPIReviewEffort-v1',automatic_promotions=0,total_substantive_units=0,paper_to_execution_units=0,new_mathematical_execution_credit=0,administrative_execution_only=True,scope='Changed publication routing, literal manual recipes, actual backend field projection and API guard validation. This follow-up adds no new mathematical/source implementation effort; earlier independent runtime review remains separately counted.'))
advisory=dict(schema='Theory413IndependentPublicAPIAdvisory-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,public_api=pin(D/'public-api-review-v1.json'),current_fields=pin(D/'current-fields-review-v1.json'),schema_compatibility=pin(D/'closure-schema-compatibility-v1.json'),effort=pin(D/'effort-v1.json'),current_configuration=public['current_configuration'],current_manual=public['current_manual'],literal_manual_commands=public['literal_fenced_commands'],public_service_calls=len(public['checked_invocations']),native_calls=len(public['native_invocations']),native_callbacks=sum(r['actual_checker_calls']for r in public['native_invocations']),selected_backend_records=89,current_qualifications=50,services=255,all89_separate_public_queries_claimed=False,aliases_or_authority_mutated=False,remaining='Root adoption of this exact public review and final campaign/goal closure remain separate.')
dump('advisory-packet-v1.json',advisory)
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.name!='seal-v1.json'];assert all(f['bytes']<100_000_000 for f in files)
for p in sorted(D.rglob('*.json')):walk(read(p))
dump('seal-v1.json',dict(schema='Theory413IndependentPublicAPISeal-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,files=files,file_count=len(files),advisory=pin(D/'advisory-packet-v1.json'),public_api=pin(D/'public-api-review-v1.json'),authority='Frozen independent API evidence; root admission and closure remain separate.'))
print(json.dumps(dict(status='PASS-ADVISORY',files=len(files),public=pin(D/'public-api-review-v1.json'),advisory=pin(D/'advisory-packet-v1.json'),seal=pin(D/'seal-v1.json'),counts=counts)))
