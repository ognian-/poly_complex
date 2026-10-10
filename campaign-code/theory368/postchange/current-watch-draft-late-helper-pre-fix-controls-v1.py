"""Fresh rebound synthetic controls only. No Source/cache/global/Git use."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import json
import sys
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent;ROOT=O.parents[2]
s=(O/'publication-late-backlog-engineering-test-v2.py').read_text().split('\nf=fixture();')[0]
ns={'__file__':str(O/'publication-late-backlog-engineering-test-v2.py')}
exec(compile(s,'reviewed-pure-fixture-prefix','exec'),ns)
M,fixture,run=ns['M'],ns['fixture'],ns['run']
checks=[]
def record_case(label,change):
 f=fixture();change(f)
 #Rebind every changed syntheticreceipt so failures test predicates, not stale pins.
 f[0][f[6]['path']]=M.data(f[5]);f[6].update(M.pin(f[6]['path'],f[0][f[6]['path']]))
 f[7]['closed_owners_receipt']=deepcopy(f[6]);f[7]['full_source293']=deepcopy(f[5]['full_source293'])
 f[0][f[8]['path']]=M.data(f[7]);f[8].update(M.pin(f[8]['path'],f[0][f[8]['path']]))
 try:
  result=run(f);observed='ACCEPTED'
 except ValueError as e:result=None;observed='REJECTED';reason=str(e)
 checks.append(dict(case=label,observed=observed,reason=None if result else reason))
 require(observed=='ACCEPTED','Pre-fix concrete acceptance was not reproduced: '+label)
 return result

def require(c,m):
 if not c:raise AssertionError(m)
def bad_pub_bytes(f):
 p=json.loads(f[1][M.PUBLICATION]);p['final_atlas']['bytes']+=1;p['question_context']['bytes']+=1;f[1][M.PUBLICATION]=M.data(p)
r=record_case('Same SHA but incorrect byte-count canonical pins accepted and rebased',bad_pub_bytes)
hist=json.loads(r[0][M.HISTORY_PUBLICATION])
require(hist['final_atlas']['bytes']!=len(r[0][M.HISTORY]),'Badhistoryatlasbytecount not retained')
require(hist['question_context']['bytes']!=len(r[0][M.HISTORY_CONTEXT]),'Badcontextbytecount not retained')
def mutate_full(f,change):
 r=f[5]['full_source293'];p=json.loads(f[0][r['path']]);change(p,f);f[0][r['path']]=M.data(p);r.update(M.pin(r['path'],f[0][r['path']]))
record_case('Different complete293 ordered IDs accepted',lambda f:mutate_full(f,lambda p,f:p.update(requests=[dict(request_id='OTHER-'+str(i)) for i in range(293)])))
record_case('Actual historical v1 portfolio physicalpin accepted instead of requiredv2',lambda f:mutate_full(f,lambda p,f:p.update(portfolio=ns['actual_pin']('campaign-code/theory368/scope-design/prospective-portfolio-v1.json'))))
record_case('Nonzero old Source native-checker calls accepted',lambda f:mutate_full(f,lambda p,f:p.update(native_checker_calls=1)))
result=dict(schema='Theory368LateHelperConcretePreFixControls-v1',advisory_only=True,actual_Source_queries=0,actual_global_publication=False,automatic_promotions=0,actual_closed_owner_receipt_supplied=False,helper=ns['actual_pin']('campaign-code/theory368/postchange/publication-late-backlog-extension-v2.py'),fixture=ns['actual_pin']('campaign-code/theory368/postchange/publication-late-backlog-engineering-test-v2.py'),cases=checks,status='FOUR-concrete-synthetic-uncovered-cases-confirmed',authority='Synthetic root closure/full receipts are explicit fixtures, never actual execution evidence.')
p=O/'current-watch-draft-late-helper-pre-fix-controls-v1.json'
with p.open('xb') as f:f.write(json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False).encode()+b'\n')
print(json.dumps(dict(status=result['status'],cases=checks)))
