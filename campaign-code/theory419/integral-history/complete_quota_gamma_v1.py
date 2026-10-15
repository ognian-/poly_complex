from pathlib import Path
import json
from quota_recorder_v1 import execute
D=Path(__file__).parent;q=json.load(open(D/'quota-gamma-request-v1.json'));z=json.load(open(D/'quota-gamma-output-v1.json'));rows=[]
for i in range(20):
 rows.append(dict(segment=i,status=z['status'],source_steps=z['checkpoint']['source_steps'],recorder_steps=z['checkpoint']['recorder_steps']))
 if z['status']=='PASS':break
 assert z['status']=='BUDGET_EXHAUSTED';z=execute(q['bits'],q['quota'],1000000,z['checkpoint'])
else:raise RuntimeError('boundedsegments exhausted')
assert [len(z['allocated'][s])for s in['A','B']]==[12,12];z['segmented_execution']=rows
(D/'quota-gamma-completed-output-v1.json').write_text(json.dumps(z,indent=2)+'\n');print('PASS complete12+12 actualquota machine',rows[-1],len(rows))
