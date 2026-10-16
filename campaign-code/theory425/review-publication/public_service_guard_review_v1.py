from pathlib import Path
from hashlib import sha256
import json,subprocess,os
R=Path(__file__).resolve().parents[3];O=R/'campaign-code/theory425/review-publication';Q=O/'guard-requests';Q.mkdir(exist_ok=True)
rows=json.loads((R/'atlas-deltas/theory425/checked-source-services-v1.json').read_bytes())['services'][-3:];checks=[]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
initial=pin(R/'theory425-search-current-v1.json')
def run(name,service,path,accept):
 before=pin(path);cmd=['python3','-B','apoly/checked_source_service_qualified.py','--config','theory425-search-current-v1.json','execute',service,'--input',str(path)];p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=160,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
 out=O/(name+'-response-v1.json');err=O/(name+'-stderr-v1.txt');out.write_bytes(p.stdout);err.write_bytes(p.stderr)
 value=json.loads(p.stdout or p.stderr);assert pin(path)==before
 if accept:assert p.returncode==0 and value['status']=='checked'and value['automatic_promotions']==0 and value['atlas_mutated']is False and value['native_source_port']is False
 else:assert p.returncode==2 and value['status']in ['guard-rejected','rejected']and value['automatic_promotions']==0
 checks.append(dict(name=name,status='PASS',command=cmd,expected_checked=accept,input=before,caller_bytes_unchanged=True,returncode=p.returncode,output=pin(out),stderr=pin(err)))
for row in rows:
 family=row['family'];run(family+'-changed',row['id'],R/row['changed']['path'],True)
 x=json.loads((R/row['positive']['path']).read_bytes());x['parameters']['receiver']='wrong-original-receiver';p=Q/(family+'-wrong-receiver.json');p.write_text(json.dumps(x)+'\n');run(family+'-wrong-receiver',row['id'],p,False)
row=rows[0];orig=(R/row['positive']['path']).read_text().strip();p=Q/'duplicate-field.json';p.write_text('{"schema":"duplicate",'+orig[1:]);run('duplicate-field',row['id'],p,False)
p=Q/'nonfinite.json';p.write_text('{"schema":NaN}\n');run('nonfinite',row['id'],p,False)
p=Q/'oversize.json';p.write_text(' '*100001);run('oversize',row['id'],p,False)
assert pin(R/'theory425-search-current-v1.json')==initial
result=dict(schema='Theory425IndependentPublishedServiceControls-v1',status='PASS',current_configuration=initial,checks=checks,automatic_promotions=0,source_execution_credit=0,new_mathematical_proof=False,scope='Actual newly registered qualified dispatcher on3distinct changed receivers,3wrong receivers and3malformed-input controls. No inherited service computation replay.')
(O/'public-service-guard-review-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
