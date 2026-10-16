'Capture committed Theory422 authority, preserving exact versioned roles.\n\nAdvisory outputs only. Single423 follows the completed418–422 batch; the old live-goal status snapshot remains historical.\n'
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
assert observation['clean_tree'] is True and observation['head']==observation['upstream_head']==observation['remote_head']==COMMIT
assert observation['predecessor_campaign']==422 and observation['new_campaign_files_created'] is False
# A published actual422 readiness receipt and fresh clean/live-remote observation
# are distinct evidence. Do not relabel its older documentary HEAD as current.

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
old=read('campaign-code/theory422/publication-engineering/predecessor-input-pins-v1.json')
rootroles=read(pointer['root_input_versions']['path'])
validation=checked(pointer['current_validation']);contract=checked(validation['publication_contract'])
decision_ref=contract['root_publication_decisions'];decisions=checked(decision_ref)
assert args.continuity_inputs.startswith('campaign-code/theory422/review-continuity/advisory-packet-v') and '..' not in Path(args.continuity_inputs).parts
continuity_ref=pin(args.continuity_inputs)
assert read(continuity_ref['path'])['root_selected']==rootroles['inputs']['selected_records'],'Explicit continuity proposal differs from actual root selection'
continuity=read(continuity_ref['path']);preservation=read(continuity['successor_preservation']['path'])
ctx_ref=old['context_role_map'];ctx=read(ctx_ref['path']) # inherited historical roles, explicitly qualified below
adoption=checked(decisions['publication_evidence_adoption'])
scope=checked(pointer['commitment_scope'])
assert scope['complete_current_inputs']['portfolio']==scope['root_theory422_successor_test_portfolio']==rootroles['inputs']['successor_portfolio']
role={
 'prior_batch_scope_completion':pointer['batch_scope_completion'],
 'prior_batch_independent_final_audit':pointer['batch_independent_final_audit'],
 'prior_batch_synthesis':pointer['batch_synthesis'],
 'actual_final_readiness':pin('campaign-code/batch418-422-audit/theory422-actual-final-readiness-v1.json'),
 'actual_final_clean_helper':pin('campaign-code/theory422/publication-engineering/finish_campaign_v9.py'),
 'actual_clean_closure':pointer['actual_clean_closure'],
 'actual_final_closure_implementation':checked(pointer['current_count_semantics_qualification'])['qualified_helper'],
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
 'opening_execution_scope':pin('campaign-code/theory422/root/execution-scope-v1.json'),
 'local_debt_lifecycle':rootroles['inputs']['local_debt_lifecycle'],
 'final_public_validation':pointer['current_manual_validation'],
 'effort_unit_qualification':pointer['protected_effort'],
 'current_producer_precedence':continuity['current_producer_precedence'],
 'current_crosslane_donor_joins':continuity['current_crosslane_donor_joins'],
 'source_identity_merge_audit':continuity['source_identity_merge_audit'],
 'public_execution_adoption':pin('campaign-code/theory422/root/public-execution-adoption-v1.json'),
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
 'ledger_encoding_admission':pin('campaign-code/theory422/root/ledger-encoding-admission-v1.json'),
 'ledger_encoding_validation':pin('campaign-code/theory422/root/ledger-encoding-validation-v1.json'),
 'ledger_compact_implementation':pin('campaign-code/theory422/publication-engineering/compact_ledger_events_v1.py'),
 'binding_completion_admission':decisions['binding_completion_admission'],
}
for ref in role.values():
 if ref is not None:assert pin(ref['path'])==ref
assert role['binding_completion_admission'] is None and decisions['new_whole_binding_closures']==0
assert 'native_composition_admission' not in adoption and 'native_composition_admission' not in decisions
assert decisions['new_native_rules']==decisions['new_native_interfaces']==0
assert checked(pointer['actual_clean_closure'])['campaign']==422 and checked(pointer['actual_clean_closure'])['clean_tree'] is True
assert checked(pointer['current_validation'])['status']=='PASS-WITH-EXPLICIT-GUARDS'
portfolio=read(role['successor_portfolio']['path']);scope=read(role['complete_successor']['path'])
allrefs={v['path']:pin(v['path']) for v in role.values() if v is not None}
for ref in ctx['roles'].values():
 if ref is not None:allrefs[ref['path']]=pin(ref['path'])
for ref in rootroles['inputs'].values():
 if ref is not None:allrefs[ref['path']]=pin(ref['path'])
for path in ['research-frontier-current.json','search-current.json','search-manual.md',ctx_ref['path'],'campaign-code/theory422/root/operative-successor-view-v1.json']:
 allrefs[path]=pin(path)
ledger=blob('discovery-frontier/commitments-v1.jsonl');ledgerpin=pin('discovery-frontier/commitments-v1.jsonl')
assert len(ledger)<100_000_000
assert pointer['active_campaign']=='Theory422' and pointer['active_campaign_status']=='actual-clean-closed'
assert pointer['goal_scope_achieved'] is True and pointer['batch_research_scopes_achieved']==[418,419,420,421,422]
assert checked(pointer['batch_scope_completion'])['status']=='ADOPTED-COMPLETE-FIVE-CAMPAIGN-SCOPE'
assert checked(pointer['batch_independent_final_audit'])['status']=='PASS-INDEPENDENT-FIVE-CAMPAIGN-SCOPE-AUDIT'
assert pointer['authorized_campaigns']==[418,419,420,421,422] and pointer['campaign_index']==5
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
out=dict(schema='Theory423ExactPredecessorInputs-v1',repository_commit=COMMIT,
 authorized_campaigns=[423],campaign_index=1,requested_campaign_count=1,
 predecessor_goal_scope_achieved=True,predecessor_goal_status_snapshot_only=True,new_active_goal_required=True,same_active_enclosing_goal_required=False,
 predecessor_active_goal=pointer['active_goal'],roles=role,inputs=allrefs,context_role_map=ctx_ref,
 context_role_map_semantics='The inherited415 noncyclic role map is historical provenance only. Current422 authority comes from the exact published root-role map, contract-pinned publication decisions, explicit continuity advisory, producer precedence and current roles. No synthetic422 context role map is asserted.',
 additional_context_roles=ctx['roles'],counts=portfolio['counts'],reconstructed_counts=counts,tests=len(portfolio['tests']),services=len(services['services']),qualification_count=len(qualifications),native_installation=native,
 publication_counts={k:pub[k] for k in ['cumulative_reviewed_records','cumulative_scoped','cumulative_pending']},
 ledger_prefix=dict(**ledgerpin,events=len(ledger.splitlines())),
 historical_official_checker_implementations=old['official_checker_implementations'],
 official_checker_implementations={k:helpers['helpers'][v] for k,v in [('original_checker','canonical_checker'),('cached_canonical_wrapper','cached_canonical_wrapper')]},
 operational_helper_inventory=str((D/'operational-helper-inventory-v1.json').relative_to(R)),
 root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
verify_native(cfg,out,checked,pin)
coverage=verify_coverage_qualification(role,checked)
out['coverage_qualification']=coverage
out['historical_scope_header_counts']=scope['counts']
out['scope_header_semantics']='Frozen422 scope header is retained exactly. Current423 opening derives counts from the actual422 final portfolio and exact consumers; no sealed header is rewritten.'
out['public_execution_completion']=dict(installed_frontend=role['public_execution_adoption'],final_public_validation=role['final_public_validation'],early_remaining_text_is_historical=True)
freeze('operational-helper-inventory-v1.json',helpers)
freeze('predecessor-input-pins-v1.json',out)
p=D/'predecessor-current-pointer-snapshot-v1.json';raw=blob('research-frontier-current.json')
if p.exists():assert p.read_bytes()==raw
else:p.write_bytes(raw)
print(json.dumps({'status':'ADVISORY-CAPTURED','inputs':len(allrefs),'ledger':out['ledger_prefix'],'counts':out['counts'],'publication':out['publication_counts']}))
