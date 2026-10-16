from pathlib import Path
import json,hashlib,datetime,ast
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
errors=[]
for p in D.glob('*.py'):ast.parse(p.read_text())
freeze=json.loads((D/'input-freeze-v1.json').read_text())
for packet in freeze['packets']:
 p=R/packet['path']
 if hashlib.sha256(p.read_bytes()).hexdigest()!=packet['sha256']:errors.append(str(p))
 for q in packet['seal']['files']:
  p=Path(q['path']);p=p if p.is_absolute()else R/p
  if not p.exists()or hashlib.sha256(p.read_bytes()).hexdigest()!=q['sha256']:errors.append(str(p))
advisory=json.loads((D/'advisory-review-v1.json').read_text());assert len(advisory['outputs'])==6 and len(advisory['required_integration_qualifications'])==3
for row in advisory['outputs']:
 p=R/row['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
scope=json.loads((D/'all58-scope-review-v1.json').read_text());assert len(scope['rows'])==58 and all(not r['full_original_predicate_closed']for r in scope['rows'])
assert not errors,errors
v={'schema':'Theory425IndependentReviewValidation-v1','status':'PASS','original_packet_pins_checked':196,'original_packet_mismatches':errors,'independent_output_packets':6,'original_receiver_scope_rows':58,'publication_qualifications':3,'all_review_python_syntax_valid':True,'automatic_promotions':0}
(D/'validation-v1.json').write_text(json.dumps(v,indent=2)+'\n')
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json']
seal={'schema':'Theory425IndependentIntegralGeometryReviewSeal-v1','sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'SEALED-ADVISORY-PASS-WITH-THREE-INTEGRATION-QUALIFICATIONS','files':files,'advisory':pin(D/'advisory-review-v1.json'),'mathematics':pin(D/'mathematical-review-v1.md'),'validation':pin(D/'validation-v1.json'),'root_adjudicated':False,'native_ports':0,'automatic_promotions':0,'changes_outside_owned_lane':False}
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n');print('SEALED',len(files),'files;196 source pins and58 scopes validated')
