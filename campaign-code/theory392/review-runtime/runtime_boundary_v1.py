from common_v1 import *
import sys
sys.path.insert(0,str(R/'apoly'))
import current_atlas_search_389 as router
import theory389_interval_native as native
import policy_bound_search as policy
cfg=read(str((T/'search-current-frozen-v1.json').relative_to(R)));policy.policy();admission=router.extension(cfg)
case=next(c for c in read(str((T/'prospective-cases-v1.json').relative_to(R)))['cases']if c['id']=='new-euler-positive')
eng=native.engine(case['literal_input']);router.verify_engine_admission(eng,admission)
counts=dict(local_supporting_engine_rules=len(eng._rules),local_supporting_engine_interfaces=len(eng._interfaces),inherited_Source_rules=cfg['runtime_revision']['native_rules'],inherited_Source_interfaces=cfg['runtime_revision']['native_interfaces'],current_entrypoint_rule_union=cfg['native_composition_extension']['current_entrypoint_rule_union'],current_entrypoint_interface_union=cfg['native_composition_extension']['current_entrypoint_interface_union'])
assert list(counts.values())==[25,33,427,439,430,440]
try:
 owner=router.frozen.load_backend(cfg).AtlasObjectBoundSearch(given=[],use_catalogue=False,config=cfg['data'])
 owner.close();raise AssertionError('Live Source owner unexpectedly admitted historical-policy root')
except (ValueError,OSError) as e:
 rejection=str(e);assert 'AGENTS.md'in rejection,('unexpected earlier failure',rejection)
traces=[]
raw=read(str((T/'evaluation-v1.json').relative_to(R)))
for policyrow in raw['policy_results'].values():
 for o in policyrow['outcomes']:
  if o['family']=='Euler-enclosure':traces.append(dict(case=o['case'],checker_calls=o['checker_calls'],terminal_class=o['terminal_class'],trace=o['trace']))
freeze('current-native-review-v1.json',dict(schema='Theory392CurrentNativeBoundaryReview-v1',status='PASS',**counts,actual_current_router_native_invocations=len(traces),actual_current_router_native_callbacks=sum(o['checker_calls']for o in traces),execution_traces=traces,current_runtime=pin('apoly/current_atlas_search_389.py'),native_admission=cfg['native_composition_extension']['admission'],native_implementation=pin('apoly/theory389_interval_native.py'),configuration=pin(T/'search-current-frozen-v1.json'),policy_binding=pin('apoly/policy_bound_search.py'),current_and_historical_policy_hash_checks='PASS',live_root_historical_policy_rejection=rejection,policy_bound_explicit_view_required=True,new_policy_view_prepared=False,reason_no_view_replay='No Source dependency or implementation changed; root will validate final operational recipes after publication. Existing policies verified and actual live-root rejection rechecked.',full_public_cli_postactivation_required=True,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0))
print(__import__('json').dumps(dict(status='PASS',counts=counts,live_root_rejection=rejection)))
