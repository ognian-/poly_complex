"""Capture committed Theory415 authority, preserving exact versioned roles.

Advisory outputs only. This is campaign three of the SAME active414–417 goal.
"""
from pathlib import Path
from hashlib import sha256
import gzip, json, subprocess
from predecessor_invariants_v1 import helper_inventory, reconstruct_counts, verify_native, NATIVE_KEYS
R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
COMMIT='9f8c45d7229060f8a5b2d83d32fb60437cc2e61a'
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
old=read('campaign-code/theory415/publication-engineering/predecessor-input-pins-v1.json')
rootroles=read(pointer['root_input_versions']['path'])
decisions=read('campaign-code/theory415/root/publication-decisions-v1.json')
continuity_ref=next(r for r in decisions['reviews'] if r['path'].startswith('campaign-code/theory415/review-continuity/advisory-packet-'))
continuity=read(continuity_ref['path']);preservation=read(continuity['successor_preservation']['path'])
ctx_ref=continuity['current_context_role_map'];ctx=read(ctx_ref['path'])
adoption=checked(decisions['publication_evidence_adoption'])
scope=checked(pointer['commitment_scope'])
assert scope['complete_current_inputs']['portfolio']==scope['root_theory415_successor_test_portfolio']==rootroles['inputs']['successor_portfolio']
role={
 'actual_clean_closure':pointer['actual_clean_closure'],
 'actual_final_closure_implementation':pin('campaign-code/theory415/publication-engineering/finish_campaign_v6.py'),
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
 'discovery_identity_merges':continuity['discovery_view_identity_merges'],
 'evidence_adoption':decisions['publication_evidence_adoption'],
 'historical_owner_reconciliation':continuity['historical_analytic_owner_reconciliation'],
 'late_discovery_reconciliation':continuity['late_inherited_discovery_reconciliation'],
 'manual':pointer['current_manual'],
 'native_composition_admission':cfg['native_composition_extension']['admission'],
 'native_recorder_principal_admission':cfg['native_recorder_principal_extension']['admission'],
 'native_policy_repair_admission':adoption['policy_repair'],
 'optional_search_admission':decisions.get('optional_search_admission'),
 'question_resolver':scope['question_resolver'],
 'operative_coverage':pointer['current_receiver_coverage'],
 'publication':pointer['active_publication'],
 'publication_decisions':pin('campaign-code/theory415/root/publication-decisions-v1.json'),
 'qualification_backend':old['roles']['qualification_backend'],
 'qualifications':pointer['current_qualified_record_manifest'],
 'runtime_role_map':adoption['runtime_role_map'],
 'selected_records':rootroles['inputs']['selected_records'],
 'successor_portfolio':rootroles['inputs']['successor_portfolio'],
 'successor_preservation':continuity['successor_preservation'],
 'ledger_encoding_admission':old['roles']['ledger_encoding_admission'],
 'ledger_encoding_validation':old['roles']['ledger_encoding_validation'],
 'ledger_compact_implementation':old['roles']['ledger_compact_implementation'],
 'binding_completion_admission':decisions['binding_completion_admission'],
}
for ref in role.values():
 if ref is not None:assert pin(ref['path'])==ref
assert role['binding_completion_admission'] is None
assert adoption['native_composition_admission']==decisions['native_composition_admission']==role['native_recorder_principal_admission']
portfolio=read(role['successor_portfolio']['path']);scope=read(role['complete_successor']['path'])
allrefs={v['path']:pin(v['path']) for v in role.values() if v is not None}
for ref in ctx['roles'].values():
 if ref is not None:allrefs[ref['path']]=pin(ref['path'])
for ref in rootroles['inputs'].values():
 if ref is not None:allrefs[ref['path']]=pin(ref['path'])
for path in ['research-frontier-current.json','search-current.json','search-manual.md',ctx_ref['path'],'campaign-code/theory415/root/operative-successor-view-v1.json']:
 allrefs[path]=pin(path)
ledger=blob('discovery-frontier/commitments-v1.jsonl');ledgerpin=pin('discovery-frontier/commitments-v1.jsonl')
assert len(ledger)<100_000_000
assert pointer['active_campaign']=='Theory415' and pointer['active_campaign_status']=='actual-clean-closed'
assert pointer['goal_complete'] is False and pointer['enclosing_goal_still_active'] is True
assert pointer['authorized_campaigns']==[414,415,416,417] and pointer['campaign_index']==2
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
for ref in read(role['native_recorder_principal_admission']['path'])['dependencies']:
 assert pin(ref['path'])==ref;allrefs[ref['path']]=ref
native=dict(entrypoint=cfg['entrypoint'],extensions={k:cfg[k] for k in NATIVE_KEYS},policy_bound_native_search=cfg['policy_bound_native_search'],current_entrypoint_rule_union=cfg['runtime_revision']['native_rules']+sum(len(cfg[k]['rules']) for k in NATIVE_KEYS),current_entrypoint_interface_union=cfg['runtime_revision']['native_interfaces']+sum(len(cfg[k]['interfaces']) for k in NATIVE_KEYS))
out=dict(schema='Theory416ExactPredecessorInputs-v1',repository_commit=COMMIT,
 authorized_campaigns=[414,415,416,417],campaign_index=3,requested_campaign_count=4,
 predecessor_goal_complete=False,new_active_goal_required=False,same_active_enclosing_goal_required=True,
 enclosing_goal=pointer['active_goal'],roles=role,inputs=allrefs,context_role_map=ctx_ref,
 context_role_map_semantics='Noncyclic mathematical authority; final complete context/preservation/consumer roles are separately resolved from the admitted continuity v3 and current root role map.',
 additional_context_roles=ctx['roles'],counts=portfolio['counts'],reconstructed_counts=counts,tests=len(portfolio['tests']),services=len(services['services']),qualification_count=len(qualifications),native_installation=native,
 publication_counts={k:pub[k] for k in ['cumulative_reviewed_records','cumulative_scoped','cumulative_pending']},
 ledger_prefix=dict(**ledgerpin,events=len(ledger.splitlines())),
 historical_official_checker_implementations=old['official_checker_implementations'],
 official_checker_implementations={k:helpers['helpers'][v] for k,v in [('original_checker','canonical_checker'),('cached_canonical_wrapper','cached_canonical_wrapper')]},
 operational_helper_inventory=str((D/'operational-helper-inventory-v1.json').relative_to(R)),
 root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
verify_native(cfg,out,checked,pin)
freeze('operational-helper-inventory-v1.json',helpers)
freeze('predecessor-input-pins-v1.json',out)
p=D/'predecessor-current-pointer-snapshot-v1.json';raw=blob('research-frontier-current.json')
if p.exists():assert p.read_bytes()==raw
else:p.write_bytes(raw)
print(json.dumps({'status':'ADVISORY-CAPTURED','inputs':len(allrefs),'ledger':out['ledger_prefix'],'counts':out['counts'],'publication':out['publication_counts']}))
