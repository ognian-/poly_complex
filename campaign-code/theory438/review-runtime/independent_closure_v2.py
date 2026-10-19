"""Independent guard and delegation review, with no full closure claim."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import json,sys
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory438/continuity'))
import detour_closure_gate_v2 as gate
import detour_gate_v1 as original
import stage_closure_v2 as stager
base=gate.decode((ROOT/'campaign-code/theory438/continuity/execution-scope-v1.json').read_bytes())
class Boundary:
 def __init__(self,overlay):self.overlay=overlay
 def iter_events(self):raise RuntimeError('INDEPENDENT_UNCHANGED_V1_DELEGATION')
def sample(credit,promotion):
 scope=deepcopy(base);path='campaign-code/theory438/review-runtime/UNADMITTED-successor-guard-fixture.json';raw=gate.encode(dict(automatic_promotions=promotion))
 scope['closure']=dict(deferred_execution_credit=credit,successor_scope=gate.pin_bytes(path,raw));return scope,Boundary({path:raw})
rows=[]
for field in ['deferred_execution_credit','successor_promotions']:
 for value in [False,True,0.0,1,-1,'0',None,[],{}]:
  scope,snapshot=sample(value if field=='deferred_execution_credit' else 0,value if field=='successor_promotions' else 0)
  try:gate.check(ROOT,scope,snapshot,'closure',canonical=object())
  except ValueError as exc:rows.append(dict(field=field,value=value,status='EXPECTED-REJECTION',reason=str(exc)))
  else:raise AssertionError((field,value))
scope,snapshot=sample(0,0)
try:gate.check(ROOT,scope,snapshot,'closure',canonical=object())
except RuntimeError as exc:
 assert str(exc)=='INDEPENDENT_UNCHANGED_V1_DELEGATION';rows.append(dict(case='integer-zero-delegates-real-v1',status='PASS'))
else:raise AssertionError('Missing unchanged v1 delegation')
assert gate.opening is original and stager.check is gate.check
rows.append(dict(case='stager-imports-v2-check-and-v2-delegates-v1',status='PASS'))
try:stager.stage('campaign-code/theory438/continuity/closure-plan-template-v1.json','campaign-code/theory438/continuity/independent-must-not-exist')
except ValueError as exc:rows.append(dict(case='unapproved-template-rejected',status='EXPECTED-REJECTION',reason=str(exc)))
else:raise AssertionError('Template staged')
assert not (ROOT/'campaign-code/theory438/continuity/independent-must-not-exist').exists()

def pin(name):
 raw=(ROOT/name).read_bytes();return dict(path=name,bytes=len(raw),sha256=sha256(raw).hexdigest())
out=dict(schema='Theory438IndependentClosureTypeReview-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,tests=rows,full_closure_executed=False,scope='Strict integer-zero closure credits and successor promotions, unchanged v1 delegation, correct stager import and template rejection only',gate=pin('campaign-code/theory438/continuity/detour_closure_gate_v2.py'),stager=pin('campaign-code/theory438/continuity/stage_closure_v2.py'),unchanged_opening_gate=pin('campaign-code/theory438/continuity/detour_gate_v1.py'))
(HERE/'independent-closure-review-v2.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=out['status'],checks=len(rows))))
