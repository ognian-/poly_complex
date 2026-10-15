"""Read actual415 private receipts through a nonpersisted admission fixture.

No runtime rerun, public execution, mathematical promotion or root admission.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import gzip,json,sys
D=Path(__file__).resolve().parent;R=D.parents[3]
sys.path.insert(0,str(R/'campaign-code/theory415/publication-prep'));sys.path.insert(0,str(D/'proposed-publication-prep'))
import native_admission_v2 as n
from publication_evidence_v2 import validate_component_probe_receipts,expected_native_counts
proposal=json.loads((R/'campaign-code/theory415/runtime/installed-path-pin-proposal-v1.json').read_bytes())
virtual={row['target']:(R/row['source']['path']).read_bytes()for row in proposal['copy_exact_bytes']}
def raw(path):return virtual[path]if path in virtual else(R/path).read_bytes()
def pin(path):
 b=raw(path);return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):
 b=raw(path);return json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
api_path='campaign-code/theory415/runtime/native-api-review-v1.json';native=read(api_path)
a=read('campaign-code/theory415/runtime/native/candidate-admission-v1.json')
reviews=[pin('campaign-code/theory415/root/native-composition/derivation-v1.md'),pin(api_path),pin('campaign-code/theory415/runtime/installed-path-pin-proposal-v1.json')]
a.update(status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root',dependencies=proposal['dependencies'],evidence=reviews,mathematical_review=reviews[0],runtime_review=reviews[1],public_router_review=reviews[2],fixture_only_no_actual_root_admission=True)
admission='campaign-code/theory415/root/native-composition-admission-v1.json';virtual[admission]=(json.dumps(a,sort_keys=True)+'\n').encode()
adoption=dict(native_composition_admission=pin(admission))
check=validate_component_probe_receipts(native,read,pin,adoption)
assert check==dict(private_component_cases=11,private_router_cases=1,checker_calls=17,public_execution_inferred=False)
assert expected_native_counts(adoption,read,pin,dict(native_rules=427,native_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440))['current_entrypoint_rule_union']==432
controls=[]
def reject(label,obj,reader=read):
 try:validate_component_probe_receipts(obj,reader,pin,adoption)
 except (ValueError,KeyError,TypeError,AssertionError):controls.append(label);return
 raise AssertionError('Unexpected acceptance '+label)
for key,value in [('actual_native_checker_calls',15),('engine_contract_digest','0'*64),('canonical_component_module','wrong'),('local_supporting_engine_rules',27),('separate_Euler_engine_rules',24)]:
 changed=deepcopy(native);changed[key]=value;reject(key,changed)
changed=deepcopy(native);changed['native_execution_probes']=changed['native_execution_probes'][:-1];reject('missing-hostile-probe',changed)
ref=native['native_execution_probes'][0]['receipt']['path']
for label,change in [('changed-actual-status',lambda x:x['execution'].update(status='budget-stop')),('changed-actual-calls',lambda x:x['execution'].update(checker_calls=1)),('changed-plan-contract',lambda x:x['plan'].update(rules_digest='0'*64)),('changed-primitive-cost',lambda x:x['measured_primitive_costs'].update(recorder_steps=0))]:
 changed=read(ref);change(changed)
 reject(label,native,lambda path:deepcopy(changed)if path==ref else read(path))
print(json.dumps(dict(schema='Theory415ActualPrivateNativeProjectionChecks-v1',status='PASS-ADVISORY',actual_native_api=pin(api_path),installed_path_proposal=pin('campaign-code/theory415/runtime/installed-path-pin-proposal-v1.json'),actual_receipt_projection=check,hostile_controls=controls,root_admission_fixture_not_persisted=True,public_execution_inferred=False,unchanged_receipts_not_reexecuted=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0),indent=2,sort_keys=True))
