from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
assert json.loads((D/'final-validation-v1.json').read_bytes())['status']=='PASS'
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and '__pycache__'not in p.parts and p.name!='seal-v1.json']
out=dict(schema='Theory414RuntimeAdvisorySeal-v1',status='SEALED-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_review_required=True,files=files,files_count=len(files),total_bytes=sum(x['bytes']for x in files),publication_role_map=pin(D/'publication-role-map-v1.json'),final_validation=pin(D/'final-validation-v1.json'))
(D/'seal-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('SEALED',len(files),'files',out['total_bytes'],'bytes')
