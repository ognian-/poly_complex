'Capture committed Theory419 authority, preserving exact versioned roles.\n\nAdvisory outputs only. Campaign three continues the same active418–422 goal after actual closed419.\n'
from pathlib import Path
from hashlib import sha256
import argparse, gzip, json, subprocess
from predecessor_invariants_v1 import helper_inventory, reconstruct_counts, verify_native, verify_coverage_qualification, NATIVE_KEYS
R=next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir() and (p/'AGENTS.md').is_file())
D=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repository-commit',required=True);ap.add_argument('--observation',required=True);ap.add_argument('--continuity-inputs',required=True);args=ap.parse_args()
COMMIT=args.repository_commit
assert len(COMMIT)==40 and all(c in '0123456789abcdef' for c in COMMIT),'Explicit real committed predecessor required'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==COMMIT
assert subprocess.check_output(['git','rev-parse','@{upstream}'],cwd=R,text=True).strip()==COMMIT
observation=json.loads((R/args.observation).read_bytes())
assert observation['clean_at_campaign_baseline_inspection'] is True and observation['repository_commit']==observation['upstream_head']==observation['live_remote_head']==COMMIT
readiness_ref=observation['actual_final_readiness'];readiness=json.loads((R/readiness_ref['path']).read_bytes())
readiness_raw=(R/readiness_ref['path']).read_bytes()
assert len(readiness_raw)==readiness_ref['bytes'] and sha256(readiness_raw).hexdigest()==readiness_ref['sha256']
assert readiness['status']=='PASS' and readiness['clean_tree'] is True and readiness['head']==readiness['upstream_head']==readiness['remote_head']==COMMIT
assert readiness['campaign']==419 and readiness['successor_campaign']==420 and readiness['goal_complete'] is False and readiness['enclosing_goal_still_active'] is True
assert readiness['actual_clean_receipt_verified'] and readiness['complete_successor_verified'] and readiness['documentary_receipt_committed']

def blob(path):return subprocess.check_output(['git','show',COMMIT+':'+path],cwd=R)
def pin(path):
 raw=blob(path)
 assert (R/path).read_bytes()==raw, 'Current immutable predecessor differs: '+path
 return {'path':path,'bytes':len(raw),'sha256':sha256(raw).hexdigest()}
def read(path):
 raw=blob(path);return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
def checked(ref):
 assert ref is not None and pin(ref['path'])==ref
 return read(ref['path'])
def freeze(name,obj):
 raw=(json.dumps(obj,indent=2,sort_keys=True)+'\n').encode();p=D/name
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)
pointer=read('research-frontier-current.json');cfg=read(pointer['operational_search']['path'])
old=read('campaign-code/theory419/publication-engineering/predecessor-input-pins-v1.json')
rootroles=read(pointer['root_input_versions']['path'])
validation=checked(pointer['current_validation']);contract=checked(validation['publication_contract'])
decision_ref=contract['root_publication_decisions'];decisions=checked(decision_ref)
assert args.continuity_inputs.startswith('campaign-code/theory419/review-continuity/advisory-packet-v') and '..' not in Path(args.continuity_inputs).parts
continuity_ref=pin(args.continuity_inputs)
assert read(continuity_ref['path'])['root_selected']==rootroles['inputs']['selected_records'],'Explicit continuity proposal differs from actual root selection'
continuity=read(continuity_ref['path']);preservation=read(continuity['successor_preservation']['path'])
ctx_ref=old['context_role_map'];ctx=read(ctx_ref['path']) # inherited historical roles, explicitly qualified below
adoption=checked(decisions['publication_evidence_adoption'])
scope=checked(pointer['commitment_scope'])
assert scope['complete_current_inputs']['portfolio']==scope['root_theory419_successor_test_portfolio']==rootroles['inputs']['successor_portfolio']
role={
 'actual_clean_closure':pointer['actual_clean_closure'],
 'actual_final_closure_implementation':pin('campaign-code/theory419/publication-engineering/finish_campaign_v7.py'),
 'checked_services':pointer['checked_source_services'],
 'complete_context_inventory':preservation['all_historical_contexts'],
 'complete_successor':pointer['commitment_scope'],
 'configuration':pointer['operational_search'],
 'continuity_advisory':continuity_ref,
 'continuity_authority':decisions['continuity_authority'],
 'count_semantics_qualification':pointer['current_count_semantics_qualification'],
 'current_atlas':cfg['current_written_atlas'],
 'current_grammar':cfg['current_written_grammar'],
 'current_role_map':pointer['root_input_versions'],
 'current_validation':pointer['current_validation'],
 'discovery_identity_merges':old['roles']['discovery_identity_merges'],
 'evidence_adoption':decisions['publication_evidence_adoption'],
 'historical_owner_reconciliation':old['roles']['historical_owner_reconciliation'],
 'late_discovery_reconciliation':old['roles']['late_discovery_reconciliation'],
 'manual':pointer['current_manual'],
 'native_composition_admission':cfg['native_composition_extension']['admission'],
 'native_recorder_principal_admission':cfg['native_recorder_principal_extension']['admission'],
 'native_policy_repair_admission':old['roles']['native_policy_repair_admission'],
 'native_recorder_continuation_admission':cfg['native_recorder_continuation_extension']['admission'],
 'native_principal_product_admission':cfg['native_principal_product_extension']['admission'],
 'predecessor_active_goal':pointer['active_goal'],
 'opening_execution_scope':pin('campaign-code/theory419/root/execution-scope-v1.json'),
 'local_debt_lifecycle':rootroles['inputs']['local_debt_lifecycle'],
 'final_public_validation':pointer['current_manual_validation'],
 'effort_unit_qualification':pointer['protected_effort'],
 'current_producer_precedence':continuity['current_producer_precedence'],
 'current_crosslane_donor_joins':continuity['current_crosslane_donor_joins'],
 'source_identity_merge_audit':continuity['source_identity_merge_audit'],
 'public_execution_adoption':pin('campaign-code/theory419/root/public-execution-adoption-v1.json'),
 'optional_search_admission':decisions.get('optional_search_admission'),
 'question_resolver':scope['question_resolver'],
 'operative_coverage':pointer['current_receiver_coverage'],
 'publication':pointer['active_publication'],
 'publication_decisions':decision_ref,
 'qualification_backend':old['roles']['qualification_backend'],
 'qualifications':pointer['current_qualified_record_manifest'],
 'runtime_role_map':adoption['runtime_role_map'],
 'selected_records':rootroles['inputs']['selected_records'],
 'successor_portfolio':rootroles['inputs']['successor_portfolio'],
 'successor_preservation':continuity['successor_preservation'],
 'ledger_encoding_admission':pin('campaign-code/theory419/root/ledger-encoding-admission-v1.json'),
 'ledger_encoding_validation':pin('campaign-code/theory419/root/ledger-encoding-validation-v1.json'),
 'ledger_compact_implementation':pin('campaign-code/theory419/publication-engineering/compact_ledger_events_v1.py'),
 'binding_completion_admission':decisions['binding_completion_admission'],
}
for ref in role.values():
 if ref is not None:assert pin(ref['path'])==ref
assert role['binding_completion_admission'] is None and decisions['new_whole_binding_closures']==0
assert 'native_composition_admission' not in adoption and 'native_composition_admission' not in decisions
assert decisions['new_native_rules']==decisions['new_native_interfaces']==0
assert checked(pointer['actual_clean_closure'])['campaign']==419 and checked(pointer['actual_clean_closure'])['clean_tree'] is True
assert checked(pointer['current_validation'])['status']=='PASS-WITH-EXPLICIT-GUARDS'
portfolio=read(role['successor_portfolio']['path']);scope=read(role['complete_successor']['path'])
allrefs={v['path']:pin(v['path']) for v in role.values() if v is not None}
for ref in ctx['roles'].values():
 if ref is not None:allrefs[ref['path']]=pin(ref['path'])
for ref in rootroles['inputs'].values():
 if ref is not None:allrefs[ref['path']]=pin(ref['path'])
for path in ['research-frontier-current.json','search-current.json','search-manual.md',ctx_ref['path'],'campaign-code/theory419/root/operative-successor-view-v1.json']:
 allrefs[path]=pin(path)
ledger=blob('discovery-frontier/commitments-v1.jsonl');ledgerpin=pin('discovery-frontier/commitments-v1.jsonl')
assert len(ledger)<100_000_000
assert pointer['active_campaign']=='Theory419' and pointer['active_campaign_status']=='actual-clean-closed'
assert pointer['goal_complete'] is False and pointer['enclosing_goal_still_active'] is True
assert checked(pointer['active_goal'])['goal']['status']=='active'
assert pointer['authorized_campaigns']==[418,419,420,421,422] and pointer['campaign_index']==2
pub=read(role['publication']['path']);services=read(role['checked_services']['path'])
qualifications=read(role['qualifications']['path'])['qualifications']
counts=reconstruct_counts(scope,portfolio,checked)
assert len(services['services'])==cfg['checked_source_services']['services']==pub['total_checked_services']
assert len({q['record_id'] for q in qualifications})==len(qualifications)
assert pub['cumulative_reviewed_records']==pub['cumulative_scoped']+pub['cumulative_pending']
# Preserve historical helper captures; select the already admitted397v2 operational route explicitly.
helpers=helper_inventory(pin)
for ref in helpers['helpers'].values():allrefs[ref['path']]=ref
for ref in cfg['policy_bound_native_search'].values():
 if isinstance(ref,dict) and set(ref)=={'path','bytes','sha256'}:allrefs[ref['path']]=pin(ref['path'])
for native_role in ('native_recorder_principal_admission','native_recorder_continuation_admission','native_principal_product_admission'):
 for ref in read(role[native_role]['path'])['dependencies']:
  assert pin(ref['path'])==ref;allrefs[ref['path']]=ref
native=dict(entrypoint=cfg['entrypoint'],extensions={k:cfg[k] for k in NATIVE_KEYS},policy_bound_native_search=cfg['policy_bound_native_search'],current_entrypoint_rule_union=cfg['runtime_revision']['native_rules']+sum(len(cfg[k]['rules']) for k in NATIVE_KEYS),current_entrypoint_interface_union=cfg['runtime_revision']['native_interfaces']+sum(len(cfg[k]['interfaces']) for k in NATIVE_KEYS))
out=dict(schema='Theory420ExactPredecessorInputs-v1',repository_commit=COMMIT,
 authorized_campaigns=[418,419,420,421,422],campaign_index=3,requested_campaign_count=5,
 predecessor_goal_complete=False,new_active_goal_required=False,same_active_enclosing_goal_required=True,
 predecessor_active_goal=pointer['active_goal'],roles=role,inputs=allrefs,context_role_map=ctx_ref,
 context_role_map_semantics='The inherited415 noncyclic role map is historical provenance only. Current419 authority comes from the exact published root-role map, contract-pinned publication decisions, explicit continuity advisory, producer precedence and current roles. No synthetic419 context role map is asserted.',
 additional_context_roles=ctx['roles'],counts=portfolio['counts'],reconstructed_counts=counts,tests=len(portfolio['tests']),services=len(services['services']),qualification_count=len(qualifications),native_installation=native,
 publication_counts={k:pub[k] for k in ['cumulative_reviewed_records','cumulative_scoped','cumulative_pending']},
 ledger_prefix=dict(**ledgerpin,events=len(ledger.splitlines())),
 historical_official_checker_implementations=old['official_checker_implementations'],
 official_checker_implementations={k:helpers['helpers'][v] for k,v in [('original_checker','canonical_checker'),('cached_canonical_wrapper','cached_canonical_wrapper')]},
 operational_helper_inventory=str((D/'operational-helper-inventory-v1.json').relative_to(R)),
 root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
verify_native(cfg,out,checked,pin)
for final_ref in [readiness['actual_clean_receipt'],readiness['validation'],readiness['complete_successor'],readiness['final_check_implementation']]:assert pin(final_ref['path'])==final_ref
assert readiness['actual_clean_receipt']==role['actual_clean_closure'] and readiness['complete_successor']==role['complete_successor']
coverage=verify_coverage_qualification(role,checked)
out['coverage_qualification']=coverage
out['historical_scope_header_counts']=scope['counts']
out['scope_header_semantics']='Frozen419 scope header retains opening419 source/discovery counts. Current420 opening derives all counts from actual419 final portfolio and exact consumers; no sealed header is rewritten.'
out['public_execution_completion']=dict(installed_frontend=role['public_execution_adoption'],final_public_validation=role['final_public_validation'],early_remaining_text_is_historical=True)
freeze('operational-helper-inventory-v1.json',helpers)
freeze('predecessor-input-pins-v1.json',out)
p=D/'predecessor-current-pointer-snapshot-v1.json';raw=blob('research-frontier-current.json')
if p.exists():assert p.read_bytes()==raw
else:p.write_bytes(raw)
print(json.dumps({'status':'ADVISORY-CAPTURED','inputs':len(allrefs),'ledger':out['ledger_prefix'],'counts':out['counts'],'publication':out['publication_counts']}))
