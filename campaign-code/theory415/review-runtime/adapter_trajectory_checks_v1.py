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
proposal=read('campaign-code/theory415/runtime/installed-path-pin-proposal-v1.json')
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

# Actual runtime roles are preserved at the authored paths. Root's separate
# service-contract projection and this review fixture are never persisted.
map_path='campaign-code/theory415/runtime/publication-role-map-v1.json';mapping=read(map_path)
roles=deepcopy(mapping['roles']);rc='campaign-code/theory415/root/candidate-service-contracts-v1.json'
roles['root_contracts']=put(rc,dict(fixture_only=True))
review_path='campaign-code/theory415/review-runtime/advisory-review-v1.json'
review=dict(status='PASS-ADVISORY',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,reviewed_publication_role_map=pin(map_path),reviewed_adapter_manifest=pin(str((D/'installation-manifest-v1.json').relative_to(R))))
rr=put(review_path,review)
adoption=dict(schema='Theory415PublicationEvidenceAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
 arithmetic_or_execution_changed=False,new_mathematical_authority=False,roles=roles,role_owners={k:'root'if k=='root_contracts'else'runtime'for k in roles},runtime_role_map=pin(map_path),independent_runtime_review=rr,
 implementation=pin('campaign-code/theory415/publication-prep/publication_evidence_v2.py'))
put(E.ADOPTION,adoption);assert E.load_adoption(read,pin)==adoption
for label,change in [('false-independent',lambda x:x.update(independent_of_primary=False)),('wrong-role-map',lambda x:x.update(reviewed_publication_role_map=pin('campaign-code/theory415/runtime/advisory-packet-v1.json'))),('review-self-admitted',lambda x:x.update(root_adjudicated=True))]:
 rv=deepcopy(review);change(rv);ad=deepcopy(adoption);ad['independent_runtime_review']=put(review_path,rv);put(E.ADOPTION,ad)
 reject(label,lambda:E.load_adoption(read,pin))
put(review_path,review);put(E.ADOPTION,adoption)
bad=deepcopy(adoption);bad['role_owners']['native']='root';put(E.ADOPTION,bad)
reject('wrong-native-role-owner',lambda:E.load_adoption(read,pin));put(E.ADOPTION,adoption)

# Reconstruct all counts from actual immutable traces. Version2 is a lossless
# metadata projection, never a new run or independent sample.
evaluation=read(mapping['roles']['evaluation']['path']);index=read(mapping['roles']['canonical']['path'])
summary=E.trajectory_v2_check(evaluation,read,pin)
assert summary['canonical_trajectory_states']==45 and summary['symbolic_trajectory_traces']==90 and summary['actual_policy_checker_calls']==48
by_state={}
for row in index['records']:
 t=read(row['trace']['path']);assert pin(row['trace']['path'])==row['trace']
 old=read(t['original_execution_trace']['path']);expected=deepcopy(old)
 expected['original_execution_trace']=t['original_execution_trace'];expected['selection_cost_semantics']=t['selection_cost_semantics']
 expected['state_after']['terminal_class']=expected['terminal_class'];expected['state_after_sha256']=sha256(json.dumps(expected['state_after'],sort_keys=True).encode()).hexdigest()
 assert t==expected
 assert t['state_before_sha256']==sha256(json.dumps(t['state_before'],sort_keys=True).encode()).hexdigest()
 # Schema-hostile binary requests reject before recorder invocation, so the
 # absent cost record is not an asserted zero-cost recorder execution.
 if row['family']in ('binary-multiplication','recorder-principal')and t['checker_calls'] and t['primitive_costs']:
  assert 'recorder_steps'in t['primitive_costs'] and 'source_steps'in t['primitive_costs']
 by_state.setdefault((row['case'],row['family']),[]).append(t)
for key,ts in by_state.items():
 assert len(ts)==2
 a,b=ts
 for f in ('terminal_class','checker_calls','primitive_costs','selection_cost','useful_partial_count'):assert a[f]==b[f],(key,f)
 if isinstance(a['execution'],dict)and 'output_sha256'in a['execution']:assert a['execution']['output_sha256']==b['execution']['output_sha256']
 assert a['decoding_budget']==b['decoding_budget']
assert len(by_state)==45 and all(p['actual_checker_calls']==24 for p in evaluation['policy_results'].values())
assert evaluation['training_effective_sample_size']==0 and evaluation['readiness_gate']is False

old=read('atlas-deltas/theory414/checked-source-services-v1.json')['services']
new=read('campaign-code/theory415/runtime/proposed-service-registry-v1.json')['services']
assert len(old)==263 and len(new)==270 and new[:263]==old
assert new[263:]==read(mapping['roles']['reviewed_contracts']['path'])['services']
assert len({s['id']for s in new})==270 and all(s['native_composable']is False and s['native_source_port']is False for s in new[263:])
out=dict(schema='Theory415IndependentAdapterTrajectoryReview-v1',status='PASS',guards=guards,trajectory=summary,
 exact_prefix=dict(inherited=263,added=7,total=270,preserved=True),actual_source_counts=[427,439],actual_aggregate_counts=[432,441],
 all_90_projection_traces_lossless=True,primitive_counts_distinct=True,nonbinary_primitive_costs_not_complete=True,
 positive_admission_fixtures_only_in_memory=True,root_admission_performed=False,automatic_promotions=0,
 policy_interpreter_correctness='Separate actual-runtime finding; virtual adapter compatibility cannot certify the launcher.')
(O/'adapter-trajectory-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',adapter_controls=len(guards),canonical_states=45,traces=90)))
