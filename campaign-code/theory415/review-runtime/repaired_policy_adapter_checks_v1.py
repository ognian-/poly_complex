"""Independent adapter fixtures and frozen-trajectory consistency checks.

All positive authority fixtures exist only in memory and authorize nothing.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import gzip,importlib.util,json,sys
R=Path.cwd();O=Path(__file__).resolve().parent
D=R/'campaign-code/theory415/publication-engineering/native-extension'
sys.path.insert(0,str(R/'campaign-code/theory415/publication-prep'))
sys.path.insert(0,str(D/'proposed-publication-prep'))
import native_admission_v2 as N
import publication_evidence_v2 as E
virtual={}
def raw(path):return virtual[path]if path in virtual else(R/path).read_bytes()
def read(path):
 b=raw(path);return json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
def pin(path):
 b=raw(path);return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def put(path,value):virtual[path]=(json.dumps(value,sort_keys=True)+'\n').encode();return pin(path)
proposal=read('campaign-code/theory415/publication-engineering/native-extension/followup/policy-installation-proposal-v1.json')
for row in proposal['copy_exact_bytes']:virtual[row['target']]=raw(row['source']['path'])
manifest=read(str((D/'installation-manifest-v1.json').relative_to(R)))
for row in manifest['copy_exact_bytes']:virtual[row['target']]=raw(row['source']['path'])
for row in manifest['frozen_predecessor_helpers']:assert pin(row['path'])==row
for row in manifest['copy_exact_bytes']:assert pin(row['source']['path'])==row['source']

native=read('campaign-code/theory415/runtime/native/candidate-admission-v1.json')
reviewrefs=[pin('campaign-code/theory415/review-geometry-marking/advisory-packet-v1.json'),pin('campaign-code/theory415/runtime/native-api-review-v1.json'),pin('campaign-code/theory415/runtime/policy-binding-audit-v1.json')]
native.update(status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root',dependencies=proposal['dependencies'],evidence=reviewrefs,
 mathematical_review=reviewrefs[0],runtime_review=reviewrefs[1],public_router_review=reviewrefs[2],fixture_only=True)
ap='campaign-code/theory415/root/native-composition-admission-v1.json';aref=put(ap,native)
contract=dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=aref)
assert N.validate_native(contract,read,pin)==native
assert N.validate_native(dict(new_native_rules=0,new_native_interfaces=0),read,pin)is None
rules,interfaces=N.native_declarations(contract,native)
assert len(rules)==2 and len(interfaces)==1 and [r['arity']for r in rules]==[1,2] and interfaces[0]['arity']==2
assert all(r['semantic_executable']is True and r['native_source_port']is False for r in rules+interfaces)
cfg=read('theory414-search-current-v1.json')
capture=dict(current_entrypoint=cfg['entrypoint'],native_composition_extension=deepcopy(cfg['native_composition_extension']),native_rules=427,native_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440)
installed=N.install_configuration(deepcopy(cfg),contract,native,capture,read,pin)
counts=N.native_counts_from_config(installed,read,pin)
assert counts['current_entrypoint_rule_union']==432 and counts['current_entrypoint_interface_union']==441
assert installed['native_composition_extension']==cfg['native_composition_extension'] and installed['runtime_revision']==cfg['runtime_revision']
guards=[]
def reject(label,fn):
 try:fn()
 except (ValueError,TypeError,KeyError,AssertionError)as e:guards.append(dict(case=label,reason=str(e)));return
 raise AssertionError('Unexpected acceptance '+label)
for label,mutate in [
 ('candidate-status',lambda a:a.update(status='CANDIDATE-NATIVE-COMPOSITION')),
 ('missing-root-owner',lambda a:a.pop('adjudicated_by')),
 ('same-review-three-times',lambda a:a.update(runtime_review=a['mathematical_review'],public_router_review=a['mathematical_review'])),
 ('wrong-fixed-contract',lambda a:a.update(engine_contract_digest='f'*64)),
 ('boolean-zero',lambda a:a.update(automatic_promotions=False)),
 ('missing-installed-policy',lambda a:a.update(dependencies=[p for p in a['dependencies']if p['path']!='apoly/policy_bound_search_415.py']))]:
 changed=deepcopy(native);mutate(changed);c=dict(contract,native_composition_admission=put(ap,changed))
 reject(label,lambda c=c:N.validate_native(c,read,pin))
put(ap,native)
for label,c in [('one-rule',dict(contract,new_native_rules=1)),('boolean-rule-count',dict(contract,new_native_rules=True)),('zero-with-admission',dict(contract,new_native_rules=0,new_native_interfaces=0))]:reject(label,lambda c=c:N.validate_native(c,read,pin))
bad=deepcopy(installed);bad['native_composition_extension']['component']='SubstituteEuler'
reject('changed-Euler',lambda:N.installed_configuration_counts(bad,contract,native,capture,read,pin))
bad=deepcopy(installed);bad['native_unreviewed_extension']={}
reject('unknown-native-component',lambda:N.native_counts_from_config(bad,read,pin))
bad=deepcopy(installed);bad[N.CONFIG_KEY]['current_entrypoint_rule_union']=430
reject('stale-aggregate',lambda:N.native_counts_from_config(bad,read,pin))


out=dict(schema='Theory415IndependentRepairedPolicyAdapterProjection-v1',status='PASS',guards=guards,installed_policy=pin('apoly/policy_bound_search_415.py'),fixed_contract=native['engine_contract_digest'],aggregate_rules=counts['current_entrypoint_rule_union'],aggregate_interfaces=counts['current_entrypoint_interface_union'],old_euler_unchanged=installed['native_composition_extension']==cfg['native_composition_extension'],positive_admission_fixtures_only_in_memory=True,automatic_promotions=0)
(O/'repaired-policy-adapter-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',changed_policy_guards=len(guards))))
