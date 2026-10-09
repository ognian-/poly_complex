"""Publish typed advisory halo receipts after actual conditioned execution."""
from datetime import datetime,timezone
from pathlib import Path
import json
from run_conditioned_v2 import ROOT,OWNER,OUT,HALO,pin,read,write,SCOPE

def main():
 run=read('campaign-code/theory364/conditioned-halo/active-v2/run-manifest.json')
 candidates=read(run['client_candidates']['path'])['clients']
 closure=read('campaign-code/theory364/conditioned-halo/active-v2/backend-closed-v1.json')
 if closure['status']!='PASS'or not closure['closed_successfully']or closure['run']!=pin(OUT/'run-manifest.json'):raise ValueError('successful backend closure required before publication')
 registry=read('benchmark-clients/manifest.json')
 if len(candidates)!=4 or {c['client_id']for c in candidates}!={r['client_id']for r in registry['clients']}:raise ValueError('actual four-client coverage incomplete')
 actual_gates=actual_globals=0
 for c in candidates:
  spec=read(c['spec_ref']['path']);expected={(o['id'],o['expected_type'],'hard-gate')for o in spec['hard_obligations']}|{(c['client_id']+':global-target',spec['target_interface'],'global-target')}
  if {(r['obligation_id'],r['output_sort'],r['kind'])for r in c['results']}!=expected or len(c['results'])!=len(expected):raise ValueError('actual target coverage incomplete: '+c['client_id'])
  actual_gates+=sum(r['kind']=='hard-gate'for r in c['results']);actual_globals+=sum(r['kind']=='global-target'for r in c['results'])
 if actual_gates!=15 or actual_globals!=4:raise ValueError('required actual15/4 coverage incomplete')
 if not run['all_inherited_signatures_and_callable_identities_unchanged']:raise ValueError('changed native contracts require root trigger review')
 if not run['all_target_exact_producers_absent']or not run['all_targets_unreachable_from_empty_input']or run['new_exact_standing_output_declarations']:raise ValueError('new standing route/declaration requires root adjudication')
 scope=write(OWNER/'mathematical-scope-advisory-v1.json',dict(schema='Theory364ConditionedMathematicalScopeAdvisory-v1',clients=SCOPE,
  root_publication=pin('theory364-publication.json'),root_integration=pin('theory364-main-integration.md'),root_adjudication=pin('theory364-commitment-adjudication-v1.json'),authority='advisory; root alone admits',automatic_promotions=0))
 receipts=[]
 for c in candidates:
  cid=c['client_id'];s=SCOPE[cid]
  if c['typed_native_producer_trigger']or c['new_declaration_trigger']:raise ValueError('typed trigger requires root review: '+cid)
  receipts.append(write(HALO/(cid+'.json'),dict(schema='SentinelDelta-v1',campaign='Theory364',client_id=cid,role='fresh conditioned sentinel',spec_version=c['spec_version'],spec_ref=c['spec_ref'],baseline_digest=c['baseline_digest'],
   blind=c['blind'],actual_conditioned=pin(OUT/'run-manifest.json'),mathematical_scope_advisory=scope,change_class=s['class_'],reason_affected_or_no_change=s['reason'],
   guards_sha256=c['guards_sha256'],residual_before_sha256=c['residual_before_sha256'],residual_after_sha256=c['residual_after_sha256'],actual_new_native_inputs=[],results=c['results'],
   source_guard_delta=s['guards'],hostile_mismatches=s['falsifiers'],specific_reopening_conditions=s['reopen'],typed_deep_trigger=False,deep_attack_gate='closed: no exact named output/receiver map or standing residual reduction',
   hard_discharges=0,standing_spec_mutated=False,bounded_conclusion='Exact standing hard gates remain open in the activated current364 signatures/grammar, retained client guards, empty-input slice and stated budget. No permanent impossibility claim.',
   root_adjudication_required=True,automatic_promotions=0)))
 synthesis=write(HALO/'cross-client-advisory.json',dict(schema='CrossClientSynthesis-v1',campaign='Theory364',authority='advisory',
  shared_residual_signatures='missing-native-output retained per client with distinct coefficient/domain/variance/discharge guards',candidate_common_adapters=[],new_standing_grammar_requests=[],
  unaffected_clients=['categorical-kahler','condensed-perfectoid'],nearby_receiver_advances=['classical-hodge','discrete-lie'],hard_gate_discharges=0,deep_attacks_triggered=0,
  no_op_reason='New written/scoped exact families and source/index visibility supply no literal native standing output or comparison on the named receiver.',automatic_promotions=0))
 refs=[pin(p)for p in sorted(OUT.rglob('*'))if p.is_file()and '__pycache__'not in p.parts]
 refs+=[pin(Path(__file__)),pin(OWNER/'run_conditioned_v2.py'),scope,*receipts,synthesis]
 for r in refs:
  if pin(r['path'])!=r:raise ValueError('changed advisory artifact: '+r['path'])
 manifest=write(HALO/'manifest.json',dict(schema='HaloRunManifest-v1',campaign='Theory364',created_utc=datetime.now(timezone.utc).isoformat(),
  blind=pin('campaign-code/theory364/blind/freeze-manifest.json'),conditioned=pin(OUT/'run-manifest.json'),scope=scope,clients=receipts,cross_client_synthesis=synthesis,artifact_refs=refs,
  bounds=run['bounds'],backend_closed=pin(OUT/'backend-closed-v1.json'),affected_dependency_closure=run['affected_dependency_closure'],native_contracts_and_callable_identities_equal_blind=True,new_exact_standing_output_declarations=0,typed_deep_triggers=0,deep_attacks=0,hard_discharges=0,
  source_queries_executed_here=0,source_query_evidence='Root full-branch watched receipt consumed by the separate trajectory exporter; no redundant source query needed for the signature sentinel',automatic_promotions=0))
 validation=write(OWNER/'validation-v1.json',dict(schema='Theory364ConditionedAdvisoryValidation-v1',manifest=manifest,status='PASS',all_artifact_refs_match=True,
  four_clients=len(candidates)==4,hard_gates=actual_gates,global_targets=actual_globals,backend_closed_successfully=True,standing_guards_and_residuals_unchanged=True,native_checker_calls=0,source_queries=0,authoritative_edits=[],automatic_promotions=0))
 print(json.dumps(dict(manifest=manifest,validation=validation,clients=4,deep_attacks=0,hard_discharges=0),sort_keys=True))
if __name__=='__main__':main()
