"""Capture committed Theory414 authority, preserving exact versioned roles.

Advisory outputs only. This is campaign two of the SAME active414–417 goal.
"""
from pathlib import Path
from hashlib import sha256
import json, subprocess
R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
COMMIT='2b853d8aef25d522f9d224df51fee018d18729b2'
def blob(path):return subprocess.check_output(['git','show',COMMIT+':'+path],cwd=R)
def pin(path):
 raw=blob(path)
 assert (R/path).read_bytes()==raw, 'Current immutable predecessor differs: '+path
 return {'path':path,'bytes':len(raw),'sha256':sha256(raw).hexdigest()}
def read(path):return json.loads(blob(path))
def freeze(name,obj):
 raw=(json.dumps(obj,indent=2,sort_keys=True)+'\n').encode();p=D/name
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)
pointer=read('research-frontier-current.json');cfg=read(pointer['operational_search']['path'])
old=read('campaign-code/theory414/publication-engineering/predecessor-input-pins-v1.json')
rootroles=read(pointer['root_input_versions']['path'])
decisions=read('campaign-code/theory414/root/publication-decisions-v2.json')
continuity_ref=next(r for r in decisions['reviews'] if r['path'].startswith('campaign-code/theory414/review-continuity/advisory-packet-'))
continuity=read(continuity_ref['path']);preservation=read(continuity['successor_preservation']['path'])
ctx_ref=continuity['current_context_role_map'];ctx=read(ctx_ref['path'])
role={
 'actual_clean_closure':pointer['actual_clean_closure'],
 'actual_final_closure_implementation':pin('campaign-code/theory414/publication-engineering/finish_campaign_v5.py'),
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
 'native_composition_admission':old['roles']['native_composition_admission'],
 'operative_coverage':pointer['current_receiver_coverage'],
 'publication':pointer['active_publication'],
 'publication_decisions':pin('campaign-code/theory414/root/publication-decisions-v2.json'),
 'qualification_backend':old['roles']['qualification_backend'],
 'qualifications':pointer['current_qualified_record_manifest'],
 'runtime_role_map':pin('campaign-code/theory414/review-runtime/publication-role-map-v1.json'),
 'selected_records':rootroles['inputs']['selected_records'],
 'successor_portfolio':rootroles['inputs']['successor_portfolio'],
 'successor_preservation':continuity['successor_preservation'],
 'ledger_encoding_admission':pin('campaign-code/theory414/root/ledger-encoding-admission-v1.json'),
 'ledger_encoding_validation':pin('campaign-code/theory414/root/ledger-encoding-validation-v1.json'),
 'ledger_compact_implementation':pin('campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py'),
 'binding_completion_admission':decisions['binding_completion_admission'],
}
for ref in role.values():assert pin(ref['path'])==ref
portfolio=read(role['successor_portfolio']['path']);scope=read(role['complete_successor']['path'])
allrefs={v['path']:pin(v['path']) for v in role.values()}
for ref in ctx['roles'].values():allrefs[ref['path']]=pin(ref['path'])
for ref in rootroles['inputs'].values():allrefs[ref['path']]=pin(ref['path'])
for path in ['research-frontier-current.json','search-current.json','search-manual.md',ctx_ref['path'],'campaign-code/theory414/root/operative-successor-view-v1.json']:
 allrefs[path]=pin(path)
ledger=blob('discovery-frontier/commitments-v1.jsonl');ledgerpin=pin('discovery-frontier/commitments-v1.jsonl')
assert len(ledger)==98222983 and len(ledger.splitlines())==3924 and len(ledger)<100_000_000
assert portfolio['counts']['bindings']==2275 and portfolio['counts']['completed_inputs']==155
assert portfolio['counts']['active_contexts']==5070 and portfolio['counts']['completed_contexts']==283
assert portfolio['counts']['facets']==558 and portfolio['counts']['historical_contexts']==5353
assert pointer['active_campaign']=='Theory414' and pointer['active_campaign_status']=='actual-clean-closed'
assert pointer['goal_complete'] is False and pointer['enclosing_goal_still_active'] is True
assert pointer['authorized_campaigns']==[414,415,416,417] and pointer['campaign_index']==1
pub=read(role['publication']['path']);services=read(role['checked_services']['path'])
assert len(services['services'])==263 and pub['cumulative_reviewed_records']==3020
assert len(read(role['qualifications']['path'])['qualifications'])==50
out=dict(schema='Theory415ExactPredecessorInputs-v1',repository_commit=COMMIT,
 authorized_campaigns=[414,415,416,417],campaign_index=2,requested_campaign_count=4,
 predecessor_goal_complete=False,new_active_goal_required=False,same_active_enclosing_goal_required=True,
 enclosing_goal=pointer['active_goal'],roles=role,inputs=allrefs,context_role_map=ctx_ref,
 context_role_map_semantics='Noncyclic mathematical authority; final complete context/preservation/consumer roles are separately resolved from the admitted continuity v3 and current root role map.',
 additional_context_roles=ctx['roles'],counts=portfolio['counts'],tests=len(portfolio['tests']),services=263,qualification_count=50,
 publication_counts={k:pub[k] for k in ['cumulative_reviewed_records','cumulative_scoped','cumulative_pending']},
 ledger_prefix=dict(**ledgerpin,events=len(ledger.splitlines())),
 official_checker_implementations=old['official_checker_implementations'],
 root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
freeze('predecessor-input-pins-v1.json',out)
p=D/'predecessor-current-pointer-snapshot-v1.json';raw=blob('research-frontier-current.json')
if p.exists():assert p.read_bytes()==raw
else:p.write_bytes(raw)
print(json.dumps({'status':'ADVISORY-CAPTURED','inputs':len(allrefs),'ledger':out['ledger_prefix'],'counts':out['counts'],'publication':out['publication_counts']}))
