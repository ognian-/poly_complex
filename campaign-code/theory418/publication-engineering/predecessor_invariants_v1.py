"""Read-only invariants for the exact final417 predecessor; no new checker."""
from pathlib import Path
import sys
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory418/publication-engineering/'
sys.path.append(str(R/'campaign-code/theory417/publication-engineering'))
HELPERS={
 'canonical_checker':'apoly/research_commitments.py',
 'cached_canonical_wrapper':'campaign-code/theory397/commitment-checker-cache/research_commitments_cached_v2.py',
 'historical_root_admission':'campaign-code/theory397/root/commitment-cache-adoption-v1.md',
 'independent_review':'campaign-code/theory397/commitment-checker-cache-review/advisory-v1.json',
 'historical_invocations':'campaign-code/theory397/root/commitment-checker-invocations-v1.json',
 'last_invocation_freeze':'campaign-code/theory416/root/official-input-freeze-v1.json',
 'last_invocation_provenance':'campaign-code/theory416/root/official-freeze-verification-v1.json',
 'last_closure_result':'campaign-code/theory417/root/official-closure-check-v1.json',
 'last_successor_result':'campaign-code/theory417/root/official-successor-check-v1.json',
 'last_official_wrapper':'campaign-code/theory417/publication-engineering/official_commitment_check_v1.py',
}
NATIVE_KEYS=('native_composition_extension','native_recorder_principal_extension','native_recorder_continuation_extension','native_principal_product_extension')
def need(ok,message):
 if not ok:raise ValueError(message)
def verify_native(cfg,capture,checked,pin):
 expected=capture['native_installation']
 need(cfg['entrypoint']==expected['entrypoint']=='apoly/current_atlas_search_417.py','Installed417 frontend changed')
 need(cfg['policy_bound_native_search']==expected['policy_bound_native_search'],'Installed417 qualified policy route changed')
 need({k:cfg[k] for k in NATIVE_KEYS}==expected['extensions'],'Inherited native component identities changed')
 source=(cfg['runtime_revision']['native_rules'],cfg['runtime_revision']['native_interfaces'])
 need(source==(427,439),'Installed Source counts changed')
 rule_count,interface_count=source
 for key,component in zip(NATIVE_KEYS,('Euler389','RecorderPrincipal415','RecorderContinuation114_416','PrincipalProduct417')):
  row=cfg[key]
  need(row['component']==component and row['component_dispatch'] is True and row['replaces_source_owner'] is False,'Native component ownership changed')
  need(type(row['automatic_promotions'])is int and row['automatic_promotions']==row['cross_component_casts']==0,'Native authority boundary changed')
  need(row['new_native_rules']==len(row['rules']) and row['new_native_interfaces']==len(row['interfaces']),'Native declared additions differ')
  checked(row['admission'])
  rule_count+=len(row['rules']);interface_count+=len(row['interfaces'])
 need((rule_count,interface_count)==(expected['current_entrypoint_rule_union'],expected['current_entrypoint_interface_union'])==(436,443),'Actual native union differs')
 route=cfg['policy_bound_native_search']
 for key in ('implementation','qualified_entrypoint','current_policy','historical_policy'):need(pin(route[key]['path'])==route[key],'Native route implementation/policy changed')
 need(cfg[NATIVE_KEYS[1]]['admission']==capture['roles']['native_recorder_principal_admission'],'RecorderPrincipal415 admission changed')
 need(cfg[NATIVE_KEYS[0]]['admission']==capture['roles']['native_composition_admission'],'Euler389 admission changed')
 need(cfg[NATIVE_KEYS[2]]['admission']==capture['roles']['native_recorder_continuation_admission'],'RecorderContinuation114_416 admission changed')
 need(cfg[NATIVE_KEYS[3]]['admission']==capture['roles']['native_principal_product_admission'],'PrincipalProduct417 admission changed')
 return dict(Source_rules=source[0],Source_interfaces=source[1],current_entrypoint_rule_union=rule_count,current_entrypoint_interface_union=interface_count)
def reconstruct_counts(scope,portfolio,checked):
 sys.path.insert(0,str(R/'campaign-code/theory417/publication-prep'))
 from compact_questions_v1 import context_inventory,resolve_questions
 from opening_count_partition_v1 import derive
 contexts=context_inventory(scope)['contexts'];part=derive(contexts,checked(scope['operative_binding_view']))
 source=checked(portfolio['source_followups']);probes=checked(portfolio['source_consumer_probes']);discoveries=checked(portfolio['new_discovery_handoff'])
 tests=portfolio['tests'];need([t['ordinal'] for t in tests]==list(range(1,len(tests)+1)),'Current test ordinal partition differs')
 need(len({t['id'] for t in tests})==len(tests),'Duplicate current test identity')
 drows=discoveries['questions'];need(len({q['id'] for q in drows})==len(drows),'Duplicate canonical discovery identity')
 dc={(q['id'],int(n)) for q in drows for n in q['declared_primary_next_questions_by_consumer']}
 expected={(q['discovery_id'],t['ordinal']) for t in tests for q in t['inherited_discovery_consumer_followups']}
 expected|={(q['id'],t['ordinal']) for t in tests for q in t['additional_discovery_questions']}
 need(dc==expected,'Canonical discovery consumers differ from actual portfolio')
 need(probes['current_consumer_pairs']==len(probes['rows']),'Source consumer row count differs')
 actual_sources={(q['source_kind'],str(q['source_id']),q['consumer_test_ordinal']) for q in probes['rows']}
 test_sources={(q['source_kind'],str(q['source_id']),t['ordinal']) for t in tests for q in t['source_specific_consumer_followups']}
 need(len(actual_sources)==len(probes['rows']) and actual_sources==test_sources,'Current source consumers differ from actual portfolio; historical source-array routing is not current authority')
 counts=dict(part,tests=len(tests),parents=len(resolve_questions(scope)),literal_source_actions=len(source['source_actions']),supplemental_sources=len(source['additional_source_followups']),source_consumers=len(probes['rows']),discovery_identities=len(drows),discovery_consumers=len(dc))
 counts['source_identities']=counts['literal_source_actions']+counts['supplemental_sources']
 aliases={'tests':'total_tests','parents':'parents','pending_bindings':'bindings','completed_bindings':'completed_inputs','pending_facets':'facets','historical_contexts':'historical_contexts','active_contexts':'active_contexts','completed_contexts':'completed_contexts','literal_source_actions':'literal_source_actions','supplemental_sources':'supplemental_sources'}
 need(all(counts[k]==portfolio['counts'][v] for k,v in aliases.items()),'Actual reconstruction differs from current portfolio counts')
 return counts

def helper_inventory(pin):
 refs={k:pin(v) for k,v in HELPERS.items()}
 need(refs['canonical_checker']['sha256']=='fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb','Canonical checker digest changed')
 need(refs['cached_canonical_wrapper']['sha256']=='ec080fa48b7d365d8a1550247f736fcdeb62af84e21b998e77df7da89f10b339','Admitted397v2 wrapper digest changed')
 command=['python','-B',HELPERS['cached_canonical_wrapper']]
 return dict(schema='Theory418OperationalHelperInventory-v1',helpers=refs,
  future_commands=[command+['validate','--scope','campaign-code/theory418/root/execution-scope-v1.json'],command+['closure','--scope','campaign-code/theory418/executed-scope-v1.json'],command+['validate','--scope','planning/after-theory418/scope-v1.json']],
  invocation_condition='Run only when corresponding scope exists and root has frozen ledger, scope, pointer, evidence qualifications and all implementation inputs through completion. Validate and closure retain canonical semantics and final dependency audit.',
  command_status='FUTURE-NOT-EXECUTED',existing_historical_admission_retained=True,new_checker=False,
  historical_captures_preserved=True,freeze_provenance_semantics='Last separate outer freeze/provenance are416 historical inputs;417 actual results use the same sealed397v2 wrapper and unchanged417 invocation shim. No missing417 outer freeze is invented.',default_checker_alias_changed=False,unfinished_uncached_scan_is_not_pass=True,
  root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)

def verify_helper_inventory(checked,pin):
 actual=checked(pin(D+'operational-helper-inventory-v1.json'))
 need(actual==helper_inventory(pin),'Exact operational helper inventory differs')
 review=checked(actual['helpers']['independent_review'])
 need(review['canonical']==actual['helpers']['canonical_checker'] and review['candidate']==actual['helpers']['cached_canonical_wrapper'],'Historical independent review implementation changed')
 provenance=checked(actual['helpers']['last_invocation_provenance'])
 need(provenance['status']=='PASS' and provenance['all_frozen_pins_unchanged'] is True and provenance['actual_closure_exit_code']==provenance['actual_successor_exit_code']==0 and provenance['automatic_promotions']==0,'Last actual official invocation provenance differs')
 for key in ('last_closure_result','last_successor_result'):
  result=checked(actual['helpers'][key]);need(result['status']=='PASS' and result['automatic_promotions']==0,'Last official result differs')
 freeze=checked(actual['helpers']['last_invocation_freeze'])
 need(all(any(ref==actual['helpers'][key] for ref in freeze['pins']) for key in ('canonical_checker','cached_canonical_wrapper')),'Last official frozen implementation differs')
 return actual

def reconstruct_records(cfg,checked):
 from collections import Counter
 manifest=checked(cfg['reviewed_frontier']['manifest'])
 statuses=Counter();identities=set()
 for library in manifest['libraries']:
  records=checked(library['records'])['records']
  for row in records:
   need(row['id'] not in identities,'Duplicate cumulative reviewed record identity')
   identities.add(row['id']);statuses[row['status']]+=1
 pending={'pending','pending-question','accepted-pending'}
 scoped={'ADMITTED-SCOPED-WITH-GUARDS','admitted-scoped-with-receiver-guards','accepted-scoped-with-guards','scoped-accepted','scoped-result-with-guards'}
 need(set(statuses)<=pending|scoped,'Unrecognized current record status')
 return dict(cumulative_reviewed_records=len(identities),cumulative_scoped=sum(statuses[k] for k in scoped),cumulative_pending=sum(statuses[k] for k in pending))


def verify_coverage_qualification(role,checked):
 q=checked(role['count_semantics_qualification'])
 need(q['root_adjudicated'] is True and q['automatic_promotions']==0,'Coverage authority differs')
 need(q['qualified_coverage']==role['operative_coverage'] and q['qualified_helper']==role['actual_final_closure_implementation'],'Qualified coverage/helper differs')
 need(q['binding_completion_admission']==role['binding_completion_admission'],'Completion admission differs')
 old=checked(q['coverage']);new=checked(q['qualified_coverage']);header=q['qualified_investigation_header']
 need(header=={'active_contexts':5070,'completed_input_contexts':283},'Opening investigation header differs')
 need(all(k not in old for k in header),'Old absent headers rewritten')
 need(all(k in new and new[k]==v for k,v in old.items() if k!='count_header_semantics'),'Qualified coverage changes original mathematics')
 need(new['count_header_semantics']=='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.','Qualified header interpretation changed')
 need(all(new[k]==v for k,v in header.items()),'Qualified header differs')
 need(q['derived_counts']==dict(historical_bindings=2430,historical_contexts=5353,inherited_completed_bindings=155,inherited_completed_contexts=283,new_completed_bindings=3,new_completed_contexts=3,opening_investigated_bindings=2275,opening_investigated_contexts=5070,successor_active_contexts=5067,successor_completed_bindings=158,successor_completed_contexts=286,successor_pending_bindings=2272,successor_pending_facets=557),'Final partition differs')
 return dict(original_coverage=q['coverage'],qualified_coverage=q['qualified_coverage'],missing_headers=list(header),exact_rows_preserved=True,derived_counts=q['derived_counts'])
