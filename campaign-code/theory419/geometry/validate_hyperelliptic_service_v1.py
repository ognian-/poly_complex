from hyperelliptic_cech_service_v1 import compute
from pathlib import Path
import json
D=Path(__file__).parent;outs=[compute(g,n)for g,n in [(2,4),(3,4),(2,1),(3,2)]];hostiles=[]
for req in [dict(genus=4),dict(genus=2,precision=5),dict(genus=2,prime=5),dict(genus=2,basis='abstract-symplectic'),dict(genus=True),dict(genus=2,prime=3.0),dict(genus=2,precision=True)]:
 try:compute(**req)
 except ValueError as e:hostiles.append(dict(request=req,rejection=str(e)))
assert len(hostiles)==7
raw=json.load(open(D/'hyperelliptic-precision-output-v1.json'))
for out,row in zip(outs,raw['rows']):assert out['F']==row['F_mod81'] and out['V']==row['V_mod81']
(D/'hyperelliptic-service-validation-v1.json').write_text(json.dumps(dict(status='PASS',valid=outs,hostile=hostiles,automatic_promotions=0),indent=2)+'\n');print('PASS4changedvalid7hostile')
