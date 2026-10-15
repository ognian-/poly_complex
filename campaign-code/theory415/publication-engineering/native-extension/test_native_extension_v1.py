"""Changed serializer/admission guards only; fixtures confer no native authority."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,sys,ast
D=Path(__file__).resolve().parent;R=D.parents[3]
sys.path.insert(0,str(R/'campaign-code/theory415/publication-prep'))
sys.path.insert(0,str(D/'proposed-publication-prep'))
import native_admission_v2 as n

def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
objects={};blobs={}
def put(path,value):
 objects[path]=deepcopy(value);blobs[path]=canonical(value);return pin(path)
def pin(path):
 raw=blobs[path];return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def read(path):return deepcopy(objects[path])
for p in sorted(n.REQUIRED_DEPENDENCIES|{'AGENTS.md','discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md'}):put(p,{'fixture_path':p})
reviews=[put('campaign-code/theory415/root/test-'+role+'-v1.json',{'fixture_role':role})for role in ('mathematics','runtime','public-router')]
admission_path='campaign-code/theory415/root/native-composition-admission-v1.json'
a=dict(schema='Theory415NativeCompositionAdmission-v1',status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,component='RecorderPrincipal415',entrypoint=n.ENTRYPOINT,component_entrypoint=n.IMPLEMENTATION,rules=[r[0]for r in n.RULE_BINDINGS],interfaces=[n.INTERFACE],raw_types=n.RAWS,engine_contract_digest=n.ENGINE_CONTRACT,dependencies=[pin(p)for p in sorted(n.REQUIRED_DEPENDENCIES)],evidence=reviews,mathematical_review=reviews[0],runtime_review=reviews[1],public_router_review=reviews[2])
contract=dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=put(admission_path,a))
assert n.validate_native(contract,read,pin)==a
rules,interfaces=n.native_declarations(contract,a)
assert [r['arity']for r in rules]==[1,2] and interfaces[0]['arity']==2
assert interfaces[0]['expansion']=={'rule':'recorded-principal-power415','arguments':[{'rule':'literal-recorder-product415','arguments':[{'slot':0}]},{'slot':1}]}
assert all(r['semantic_executable'] is True and r['native_source_port']is False for r in rules+interfaces)
euler=put('campaign-code/theory389/root/native-composition-admission-v1.json',dict(schema='Theory389NativeCompositionAdmission-v1',status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,automatic_promotions=0,entrypoint='apoly/current_atlas_search_389.py',rules=['shared-Euler-factors388','shared-Euler-Beta388','interval-final-reciprocal388'],interfaces=['Euler-normalization388'],dependencies=[pin('apoly/current_atlas_search_389.py')],evidence=reviews[:1]))
euler_spec=dict(component='Euler389',admission=euler,new_native_rules=3,new_native_interfaces=1,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,automatic_promotions=0)
base=dict(entrypoint='apoly/current_atlas_search_389.py',runtime_revision=dict(native_rules=427,native_interfaces=439),native_composition_extension=euler_spec,policy_bound_native_search=dict(entrypoint='apoly/policy_bound_search_393.py',current_policy=pin('AGENTS.md'),historical_policy=pin('discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md'),native_rules=427,native_interfaces=439,automatic_promotions=0),reviewed_frontier=dict(operator_dependencies=[]))
capture=dict(native_rules=427,native_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,current_entrypoint='apoly/current_atlas_search_389.py',native_composition_extension=deepcopy(euler_spec))
oldvalidate=n.validate_native
installed=n.install_configuration(deepcopy(base),contract,a,capture,read,pin)
counts=n.installed_configuration_counts(installed,contract,a,capture,read,pin)
assert counts['current_entrypoint_rule_union']==432 and counts['current_entrypoint_interface_union']==441
assert installed['native_composition_extension']==base['native_composition_extension']
# New416 capture consumes BOTH extensions, preserving the original Euler display.
assert n.native_counts_from_config(installed,read,pin)['native_extensions']=={k:installed[k]for k in ('native_composition_extension',n.CONFIG_KEY)}
controls=[]
def reject(label,fn):
 try:fn()
 except (ValueError,KeyError,TypeError,AssertionError):controls.append(label);return
 raise AssertionError('Unexpected acceptance '+label)
for key,value in [('root_adjudicated',False),('adjudicated_by','subagent'),('status','CANDIDATE-NATIVE-COMPOSITION'),('automatic_promotions',False),('engine_contract_digest','0'*64),('rules',list(reversed(a['rules']))),('interfaces',['wrong']),('raw_types',['wrong']),('entrypoint','apoly/current_atlas_search_389.py'),('component','wrong'),('public_router_review',None),('runtime_review',reviews[0])]:
 changed=deepcopy(a);changed[key]=value;c=dict(contract,native_composition_admission=put(admission_path,changed))
 reject('admission-'+key,lambda:oldvalidate(c,read,pin))
for label,change in [('missing-policy',lambda x:x['dependencies'].pop(next(i for i,r in enumerate(x['dependencies'])if r['path']==n.POLICY))),('duplicate-dependency',lambda x:x['dependencies'].append(x['dependencies'][0])),('wrong-dependency-hash',lambda x:x['dependencies'][0].update(sha256='0'*64))]:
 changed=deepcopy(a);change(changed);c=dict(contract,native_composition_admission=put(admission_path,changed));reject(label,lambda:oldvalidate(c,read,pin))
put(admission_path,a)
for label,changed in [('boolean-count',dict(contract,new_native_rules=True)),('wrong-count',dict(contract,new_native_interfaces=2)),('unused-admission',dict(contract,new_native_rules=0,new_native_interfaces=0)),('wrong-version-role',dict(contract,native_composition_admission=put('campaign-code/theory415/root/native-composition-admission-v0.json',a)))]:reject(label,lambda:oldvalidate(changed,read,pin))
changed=deepcopy(contract);changed['native_composition_admission']['sha256']='0'*64;reject('wrong-admission-pin',lambda:oldvalidate(changed,read,pin))
for label,mutate in [('wrong-union',lambda c:c[n.CONFIG_KEY].update(current_entrypoint_rule_union=430)),('wrong-policy-pin',lambda c:c['policy_bound_native_search']['implementation'].update(sha256='0'*64)),('changed-Euler',lambda c:c['native_composition_extension'].update(new_native_rules=4)),('changed-Source',lambda c:c['runtime_revision'].update(native_rules=428)),('wrong-route',lambda c:c.update(entrypoint='apoly/current_atlas_search_389.py')),('unknown-extension',lambda c:c.update(native_unknown_extension={})),('wrong-component-count-type',lambda c:c[n.CONFIG_KEY].update(new_native_interfaces=True))]:
 changed=deepcopy(installed);mutate(changed);reject(label,lambda:n.installed_configuration_counts(changed,contract,a,capture,read,pin))
assert n.validate_native(dict(new_native_rules=0,new_native_interfaces=0),read,pin)is None
for p in D.rglob('*.py'):ast.parse(p.read_text(),str(p))
print(json.dumps(dict(schema='Theory415NativePublicationAdapterChecks-v1',status='PASS-ADVISORY',fictional_admission_fixtures_not_authority=True,positive_declarations={'rules':2,'interfaces':1,'arities':[1,2,2]},source_counts=[427,439],Euler_counts=[3,1],new_component_counts=[2,1],aggregate_counts=[432,441],future_capture_preserves_both_extensions=True,unchanged_Euler_config_bytes_semantics=True,hostile_controls=controls,actual_publication_performed=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0),sort_keys=True,indent=2))
