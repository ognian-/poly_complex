"""Update mutable publication status from the actual validated409 publication."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
v=json.loads((R/'theory409-validation-v1.json').read_text());assert v['status']=='PASS-WITH-EXPLICIT-GUARDS'
p=R/'research-frontier-current.json';j=json.loads(p.read_text());assert j['active_campaign']=='Theory409'
old=j['last_published_campaign'];assert old in [408,409]
j['last_published_campaign']=409
p.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
r=dict(schema='Theory409CurrentPublicationStatusReceipt-v1',automatic_promotions=0,adjudicated_by='root',root_adjudicated=True,previous_last_published_campaign=408,current_last_published_campaign=409,publication=pin('theory409-scoped-math-publication-v1.json'),validation=pin('theory409-validation-v1.json'),reason='Mutable current status now follows the actual reviewed409 publication; historical opening snapshot remains unchanged. Actual clean/push observation is separate.')
o=R/'campaign-code/theory409/root/frontier-publication-status-v1.json';b=(json.dumps(r,sort_keys=True,indent=2)+'\n').encode()
if o.exists():assert o.read_bytes()==b
else:o.write_bytes(b)
print('Current last_published_campaign409')
