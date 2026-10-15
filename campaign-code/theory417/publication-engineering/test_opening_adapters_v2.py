"""Bounded hostile controls and nonpersisted full opening fixtures only."""
from pathlib import Path
import argparse, ast, contextlib, copy, io, json
from types import SimpleNamespace
import prepare_opening_scope_v2 as opening
import prepare_baseline_advisory_v1 as baseline
import verify_predecessor_v1 as predecessor
from opening_count_partition_v1 import derive
from predecessor_invariants_v1 import verify_native
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory417/publication-engineering/'
CONTROL=[]
def reject(name,call):
 try:call()
 except (ValueError,AssertionError,KeyError,FileNotFoundError):CONTROL.append(name)
 else:raise AssertionError('Hostile accepted: '+name)
def main():
 valid_clients=[dict(client_id=x) for x in ['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']]
 assert len(opening.validate_blind_clients(valid_clients))==4
 reject('duplicate-blind-client',lambda:opening.validate_blind_clients(valid_clients[:3]+valid_clients[:1]))
 reject('missing-blind-client',lambda:opening.validate_blind_clients(valid_clients[:3]))
 reject('old-string-client-shape',lambda:opening.validate_blind_clients([row['client_id'] for row in valid_clients]))
 before={p:predecessor.pin(p) for p in ('research-frontier-current.json','search-current.json','search-manual.md','discovery-frontier/commitments-v1.jsonl')}
 actual=predecessor.verify();capture=predecessor.read(D+'predecessor-input-pins-v1.json');cfg=predecessor.checked(capture['roles']['configuration'])
 for name,change in [
  ('missing-RecorderContinuation114_416',lambda c:c.pop('native_recorder_continuation_extension')),
  ('change-continuation-contract',lambda c:c['native_recorder_continuation_extension'].update(engine_contract_digest='0'*64)),
  ('missing-RecorderPrincipal415',lambda c:c.pop('native_recorder_principal_extension')),
  ('rename-native-component-to416',lambda c:c['native_recorder_principal_extension'].update(component='RecorderPrincipal416')),
  ('route-to-inherited414-frontend',lambda c:c.update(entrypoint='apoly/current_atlas_search_414.py')),
  ('change-native-engine-contract',lambda c:c['native_recorder_principal_extension'].update(engine_contract_digest='0'*64)),
  ('change-policy-implementation',lambda c:c['policy_bound_native_search']['implementation'].update(sha256='0'*64)),
  ('Source-count-equals-aggregate',lambda c:c['runtime_revision'].update(native_rules=434)),
 ]:
  wrong=copy.deepcopy(cfg);change(wrong);reject(name,lambda:verify_native(wrong,capture,predecessor.checked,predecessor.pin))
 contexts=[dict(commitment_id='p',facet_id='a'),dict(commitment_id='p',facet_id='b')]
 view=dict(all_historical_pairs=[['p','a'],['p','b']],operative_pairs=[['p','a']],completed_local_pairs=[['p','b']])
 assert derive(contexts,view)['active_contexts']==1
 for name,change in [('overlapping-binding-partition',lambda v:v['completed_local_pairs'].append(['p','a'])),('duplicate-pending-binding',lambda v:v['operative_pairs'].append(['p','a'])),('lost-completed-binding',lambda v:v.update(completed_local_pairs=[]))]:
  wrong=copy.deepcopy(view);change(wrong);reject(name,lambda:derive(contexts,wrong))
 # Nonpersisted fixture documents never constitute root approval or a fresh blind pass.
 raw=lambda obj:(json.dumps(obj,indent=2,sort_keys=True)+'\n').encode()
 base=predecessor.read(D+'baseline-proposal-v1.json')['baseline']
 opening.PLANNED={'theory417-baseline.json':raw(base)}
 contract=predecessor.read('campaign-code/theory416/root/prospective-research-contract-v1.json')
 contract.update(schema='Theory417ProspectiveResearchContract-v1',campaign=417,campaign_index=4,baseline=opening.pin('theory417-baseline.json'),complete_scope=capture['roles']['complete_successor'],inherited_test_portfolio=capture['roles']['successor_portfolio'])
 packet=dict(schema='Theory417SealedBlindAdvisory-v1',baseline_commit=capture['repository_commit'],automatic_promotions=0,corpus_reads=0,standing_clients=[dict(client_id=x) for x in ['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']],blind_ledger='NONPERSISTED-TEST-FIXTURE')
 for path,obj in [('campaign-code/theory417/halo-blind/test-packet.json',packet),('campaign-code/theory417/halo-blind/test-seal.json',dict(test_fixture=True))]:opening.PLANNED[path]=raw(obj)
 blind=dict(schema='Theory417BlindRootAdjudication-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,source_phase_may_begin=True,all_four_clients_received_fresh_sentinel=True,blind_packet=opening.pin('campaign-code/theory417/halo-blind/test-packet.json'),blind_seal=opening.pin('campaign-code/theory417/halo-blind/test-seal.json'),blindness=dict(corpus_consulted=False,new_campaign_expected_conclusions_read=False,successor_mathematical_recommendations_read=False),basis='NONPERSISTED-TEST-FIXTURE')
 opening.ARGS=SimpleNamespace(baseline='theory417-baseline.json',capture=D+'predecessor-input-pins-v1.json',contract='campaign-code/theory417/root/test-contract.json',blind='campaign-code/theory417/root/test-blind.json',goal='campaign-code/theory417/root/goal-opening-v1.json')
 opening.PLANNED[opening.ARGS.contract]=raw(contract);opening.PLANNED[opening.ARGS.blind]=raw(blind)
 fixture=copy.deepcopy(opening.PLANNED)
 # Verify once above; repeated guard cases use its unchanged read-only result.
 real_verify=predecessor.verify;predecessor.verify=lambda:actual
 try:
  for name,key,obj,change in [
   ('missing-blind',opening.ARGS.blind,None,None),
   ('missing-contract',opening.ARGS.contract,None,None),
   ('unadjudicated-blind',opening.ARGS.blind,blind,lambda o:o.update(root_adjudicated=False)),
   ('wrong-blind-baseline','campaign-code/theory417/halo-blind/test-packet.json',packet,lambda o:o.update(baseline_commit='0'*40)),
   ('source-conditioned-blind',opening.ARGS.blind,blind,lambda o:o['blindness'].update(corpus_consulted=True)),
   ('wrong-batch-index',opening.ARGS.contract,contract,lambda o:o.update(campaign_index=2)),
   ('under-quarter-protected-effort',opening.ARGS.contract,contract,lambda o:o.update(planned_effort=dict(protected_implementation_units=1,total_substantive_units=5))),
   ('inherited-stale-execution-portfolio',opening.ARGS.contract,contract,lambda o:o.update(inherited_test_portfolio=predecessor.checked(capture['roles']['complete_successor'])['current_execution_test_portfolio'])),
  ]:
   opening.PLANNED=copy.deepcopy(fixture)
   if obj is None:opening.PLANNED.pop(key)
   else:
    changed=copy.deepcopy(obj);change(changed);opening.PLANNED[key]=raw(changed)
   reject(name,lambda:opening.prepare_inventory(base))
  opening.PLANNED=copy.deepcopy(fixture);opening.APPLY=False
  output=io.StringIO()
  with contextlib.redirect_stdout(output):opening.main()
  summary=json.loads(output.getvalue())
  scope=opening.read('campaign-code/theory417/root/execution-scope-v1.json')
  assert scope['successor_campaign']==418 and scope['campaign_index']==4
  assert scope['historical_theory416_assignments']==predecessor.checked(capture['roles']['complete_successor'])['assignments']
  assert scope['service_metadata_maintenance_question']==predecessor.checked(capture['roles']['public_execution_adoption'])['future_schema_question']
  assert scope['predecessor_coverage_semantics']['qualified']==capture['roles']['operative_coverage']
  assert scope['historical_theory416_scope_header_counts']==capture['historical_scope_header_counts']
  assert summary['tests']==89 and summary['contexts']==5353 and summary['source_consumer_pairs']==950 and summary['discovery_consumer_pairs']==4604
 finally:predecessor.verify=real_verify;opening.PLANNED={}
 assert before=={p:predecessor.pin(p) for p in before},'Test changed a global input'
 parsed=[]
 for path in sorted((R/D).glob('*.py')):ast.parse(path.read_text());parsed.append(str(path.relative_to(R)))
 return dict(schema='Theory417OpeningAdaptersAdvisoryValidation-v2',status='PASS-ADVISORY',hostile_controls=CONTROL,hostile_controls_passed=len(CONTROL),full_preview_uses_only_nonpersisted_fixtures=True,fixture_preview_summary=summary,actual_predecessor_reconstructed=capture['reconstructed_counts'],global_input_pins_unchanged=before,parsed_implementations=parsed,root_adjudicated=False,root_adoption_required=True,actual_opening_performed=False,actual_fresh_blind_pass_claimed=False,actual_prospective_contract_claimed=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
if __name__=='__main__':
 print(json.dumps(main(),indent=2,sort_keys=True))
