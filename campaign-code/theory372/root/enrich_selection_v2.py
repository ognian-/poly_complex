from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
x=read('campaign-code/theory372/root/selected-records-input-v1.json')
refs={
 'analytic':['campaign-code/theory372/review-analytic/independent-reconstruction-v1.json'],
 'geometry':['campaign-code/theory372/review-geometry/exact-reconstruction-v1.json','campaign-code/theory372/review-geometry/formula-reconstruction-v1.json','campaign-code/theory372/review-geometry/ramification-reconstruction-v1.json'],
 'integral-history':['campaign-code/theory372/review-integral/independent-reconstruction-v1.json','campaign-code/theory372/review-integral/corrected-source-action-query-bindings-v1.json','campaign-code/theory372/review-integral/relevant-mechanism-variant-inspection-v1.json','campaign-code/theory372/review-integral/complete-nonidentical-mechanism-variant-index-v1.json.gz']}
for r in x['records']:
 r['evidence']+=[pin(p) for p in refs[r['integration_lane']]]
 if r['formal_verification_claimed']:
  r['evidence']+=[pin('campaign-code/theory372/integral-history/'+p) for p in ['CubicFormalInverseV3.lean','cubic-formal-lean-output-v3.txt']]
  r['evidence'].append(pin('campaign-code/theory372/review-integral/lean-independent-output-v1.txt'))
x['previous_selection']=pin('campaign-code/theory372/root/selected-records-input-v1.json')
x['qualification']='Directly pin independently corrected computations, source bindings/variant guards and limited formal kernel/output in every affected installed record.'
p=R/'campaign-code/theory372/root/selected-records-input-v2.json';assert not p.exists();p.write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='ENRICHED',records=len(x['records']))))
