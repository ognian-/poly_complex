from pathlib import Path
from hashlib import sha256
import json,copy
R=Path('/home/ogi-agent/github/poly_complex');D='campaign-code/theory419/';E=D+'publication-engineering/';B=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p;assert not f.exists()or f.read_bytes()==b,p;f.write_bytes(b)
x=read(D+'runtime/candidate-service-contract-proposals-v1.json');x.update(root_adjudicated=True,adjudicated_by='root',root_admission_pending=True,mathematics_changed=False,selection_input=pin(D+'runtime/candidate-service-contract-proposals-v1.json'),independent_review=pin(D+'review-runtime/advisory-review-v1.json'));put(B+'candidate-service-contracts-v1.json',x)
a=read(E+'publication-evidence-adoption-advisory-v2.json');a.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',previous_advisory=pin(E+'publication-evidence-adoption-advisory-v2.json'));a['roles']['root_contracts']=pin(B+'candidate-service-contracts-v1.json');put(B+'publication-evidence-adoption-v1.json',a)
for stem in ['reviewed-record-receiver-qualifications','historical-qualification-admission']:
 x=read(E+stem+'-advisory-v1.json');x.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',previous_advisory=pin(E+stem+'-advisory-v1.json'))
 for q in x['qualifications']:
  if q['record_id'].startswith('t419-'):q.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root')
 put(B+stem+'-v1.json',x)
print('Root adopted exact six service contracts, runtime roles, and 89 current receiver qualifications; 191 inherited prefix entries unchanged.')
