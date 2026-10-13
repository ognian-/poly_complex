"""Actual frozen blind namespace routing and immutable additive overlay controls."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import ast,importlib.util,json,sys
HERE=Path(__file__).resolve().parent;R=HERE.parents[2]
sys.path.insert(0,str(R/'campaign-code/theory397/publication-prep'));sys.path.insert(0,str(HERE))

def pin(path):
 raw=path.read_bytes();return dict(path=str(path.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

plan=json.loads((HERE/'candidate-plan-v2.json').read_bytes());old=json.loads((HERE/'seal-v2.json').read_bytes())
for row in old['files']:assert pin(R/row['path'])==row
assert pin(R/plan['blind_packet']['path'])==plan['blind_packet']
assert pin(R/plan['blind_namespace']['path'])==plan['blind_namespace']
preflight=load('actual_blind_v6',HERE/'preflight_v6.py')
packet='campaign-code/theory397/blind/advisory-packet-v1.json'
seen=preflight.check_declared_packet_refs(packet)
assert len(seen)==27
assert packet in preflight.REQUIRED and 'campaign-code/theory397/blind/advisory-v1.json'not in preflight.REQUIRED
results=[dict(name='actual frozen packet and namespace validate without alias',status='PASS',pins=len(seen)),dict(name='every previously sealed byte unchanged',status='PASS',files=len(old['files']))]
def reject(name,fn):
 try:fn()
 except (ValueError,KeyError,TypeError,FileNotFoundError):results.append(dict(name=name,status='HOSTILE-REJECTED'))
 else:raise AssertionError(name)
reject('historical guessed filename rejected',lambda:preflight.check_declared_packet_refs('campaign-code/theory397/blind/advisory-v1.json'))
declaration=json.loads((R/plan['blind_namespace']['path']).read_bytes())
wrong=deepcopy(declaration);wrong['packet']['path']='campaign-code/theory397/blind/advisory-v1.json'
reject('same bytes under alias cannot replace frozen packet identity',lambda:preflight.check_declared_packet_refs(packet,declaration=wrong))
wrong=deepcopy(declaration);wrong['packet']['sha256']='0'*64
reject('changed frozen blind digest rejected',lambda:preflight.check_declared_packet_refs(packet,declaration=wrong))
wrong=deepcopy(declaration);wrong['pin_occurrences'].pop()
reject('missing blind dependency rejected',lambda:preflight.check_declared_packet_refs(packet,declaration=wrong))
wrong=deepcopy(declaration);wrong['namespace_inferred_at_runtime']=True
reject('inferred namespace rejected',lambda:preflight.check_declared_packet_refs(packet,declaration=wrong))
for row in plan['outputs']:
 assert pin(R/row['candidate']['path'])==row['candidate'];ast.parse((R/row['candidate']['path']).read_text())
 if Path(row['candidate']['path']).name in('publish_scoped_math_v11.py','assemble_records_v13.py','finalize_continuity_v8.py','run_publication_v16.py'):
  text=(R/row['candidate']['path']).read_text();assert 'from preflight_v6 import'in text and 'preflight_v5'not in text
transition=load('actual_blind_transition_v2',HERE/'transition_exact_closure_v2.py')
outputs=transition.engine(398);assert len(outputs)==14
assert 'campaign-code/theory398/publication-prep/preflight_v6.py'in outputs
assert "D+'blind/advisory-packet-v1.json'"in outputs['campaign-code/theory398/publication-prep/preflight_v6.py'].decode()
for raw in outputs.values():ast.parse(raw)
results.append(dict(name='all dependent routes and14 successor engine roles use exact packet preflight',status='PASS'))
receipt=dict(schema='Theory397BlindRoutingControls-v2',status='PASS',automatic_promotions=0,authoritative_writes_performed=False,blind_evidence_changed=False,candidate_plan=pin(HERE/'candidate-plan-v2.json'),blind_packet=plan['blind_packet'],blind_namespace=plan['blind_namespace'],controls=results)
path=HERE/'blind-routing-controls-v2.json';raw=(json.dumps(receipt,indent=2)+'\n').encode()
if path.exists():assert path.read_bytes()==raw
else:path.write_bytes(raw)
print(json.dumps(dict(status='PASS',controls=len(results),blind_pins=len(seen))))
