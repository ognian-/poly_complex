"""Serialize the root's narrow Euler-component admission; public activation stays separate."""
from pathlib import Path
from hashlib import sha256
import json,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory389/';sys.path.insert(0,str(R/'apoly'))
from theory389_interval_native import engine,RULES,INTERFACES
B=R/D/'root'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,d):
 b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
math=pin(D+'review-analytic-scale/native-admission-conditions-v1.json')
runtime=pin(D+'review-analytic-scale/prototype-review-results-v1.json')
pins=engine([])._pins
paths=set(pins)|{'apoly/current_atlas_search_389.py','apoly/theory389_interval_native.py','apoly/theory368_search.py','apoly/reviewed_frontier_qualified.py'}
for p,h in pins.items():assert pin(p)['sha256']==h
receipt=dict(schema='Theory389NativeCompositionAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,status='ADMITTED-NATIVE-COMPOSITION',
 rules=[r.name for r in RULES],interfaces=[s.name for s in INTERFACES],raw_types=['EulerRequest388'],entrypoint='apoly/current_atlas_search_389.py',
 mathematical_review=math,runtime_review=runtime,dependencies=[pin(p) for p in sorted(paths)],
 evidence=[math,runtime,pin(D+'review-analytic-scale/record-verdicts-v1.json'),pin(D+'root/native-probes/summary-v1.json')],
 scope='Partial exact arithmetic enclosure through the actual current-entrypoint Euler component; no probability law or physical state.',
 activation='Immutable root admission; live configuration activation requires all publication and fresh public-route checks. This receipt does not mutate current aliases.',
 authority='Receiver-local root acceptance of independently checked mathematics, exact arithmetic-body AST comparison, private runtime guards and budget behavior; public-route validation is a separate closure input.',
 component='Euler389',inherited_Source_native_rules=427,inherited_Source_native_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,
 new_native_rules=3,new_native_interfaces=1,cross_component_casts=0,all_intermediates_constructed=True,
 rule_signatures=[dict(name=r.name,inputs=list(r.inputs),output=r.output,origin_contract=r.contract_id) for r in RULES])
ref=put(D+'root/native-composition-admission-v1.json',receipt)
config=json.loads((R/'theory388-search-current-v1.json').read_bytes());config.update(entrypoint='apoly/current_atlas_search_389.py',native_composition_extension={'admission':ref,'automatic_promotions':0},schema='Theory389PrepublicationNativeConfiguration-v1',draft_only=True,manual='theory388-search-manual-v1.md')
put(D+'root/native-probes/configuration-v1.json',config)
print(json.dumps({'admission':ref,'dependencies':len(paths),'current_aliases_changed':False}))
