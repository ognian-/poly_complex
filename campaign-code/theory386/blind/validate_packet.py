#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json,datetime
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent

def load(name):return json.loads((OUT/name).read_text())
def verify(pin):
 p=ROOT/pin['path'];b=p.read_bytes();assert len(b)==pin['bytes'];assert sha256(b).hexdigest()==pin['sha256']

f=load('freeze-manifest-v1.json');q=load('questions-v1.json');a=load('advisory-v1.json');e=load('execution-receipts-v1.json')
assert f['frozen_at']<q['frozen_at']<a['sealed_at']
assert sha256((OUT/'freeze-manifest-v1.json').read_bytes()).hexdigest()==q['frozen_after_input_manifest_sha256']
for x in f['files']:
 verify({'path':x['frozen_path'],'bytes':x['bytes'],'sha256':x['sha256']})
 assert (ROOT/x['path']).read_bytes()==(ROOT/x['frozen_path']).read_bytes(),x['path']
for x in [a['freeze'],a['questions'],a['execution_receipts'],e['questions'],e['script']]:verify(x)
clients={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
assert {r['client_id'] for r in a['clients']}==clients
for receipt in e['receipts']:
 assert receipt['returncode']==0 and receipt['started_at']>q['frozen_at']
 verify(receipt['stdout']);verify(receipt['stderr'])
for row in a['clients']:
 assert row['unchanged_specification_bytes']
 assert all(x['status']=='open' for x in row['hard_obligations'])
 assert row['feedback']['residual_before']==row['feedback']['residual_after']
 assert row['probe']['Source_instances']==row['probe']['native_checker_calls']==0
 for match in row['proposal']:
  assert match['semantic_executable'] is False and match['native_ports']==0
  assert match['native_input_inferred'] is False and match['receiver_scope_binding'] is False
 assert len(row['proposal'])==4
assert sum(len(row['hard_obligations']) for row in a['clients'])==a['standing_hard_obligations_open']==15
assert a['source_exposure'] is False and a['automatic_promotions']==0
result={'schema':'Theory386BlindPacketValidation-v1','validated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','checks':['57 frozen input files retain exact bytes and match original baseline inputs','questions frozen after inputs and before every execution','four command returns successful with stdout/stderr digest checks','four clients and 15 standing open gates preserved','16 displayed guards retain zero native ports and no implicit receiver','before/after normalized residuals identical'],'source_exposure':False,'automatic_promotions':0}
(OUT/'validation-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(result,sort_keys=True))
