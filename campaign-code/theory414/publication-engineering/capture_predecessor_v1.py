"""Freeze exact committed 413 inputs; engineering-only outputs, no authority edits."""
from pathlib import Path
from hashlib import sha256
import json, subprocess
R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
COMMIT='9056be6c15796728de44d4b54763416ec1ea1f48'
def blob(path):
 return subprocess.check_output(['git','show',COMMIT+':'+path],cwd=R)
def pin(path):
 raw=blob(path)
 assert (R/path).read_bytes()==raw, 'Current immutable predecessor differs: '+path
 return {'path':path,'bytes':len(raw),'sha256':sha256(raw).hexdigest()}
def read(path):return json.loads(blob(path))
def freeze(name,obj):
 raw=(json.dumps(obj,indent=2,sort_keys=True)+'\n').encode(); p=D/name
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)
pointer=read('research-frontier-current.json');cfg=read(pointer['operational_search']['path'])
old=read('campaign-code/theory413/publication-engineering/predecessor-input-pins-v1.json')
role={k:pin(v['path'].replace('theory412','theory413')) for k,v in old['roles'].items() if k not in {'publication_decisions','runtime_role_map','complete_context_inventory','successor_preservation','historical_owner_reconciliation','late_discovery_reconciliation','discovery_identity_merges'}}
role['publication_decisions']=pin('campaign-code/theory413/root/publication-decisions-v1.json')
role['runtime_role_map']=pin('campaign-code/theory413/review-runtime/publication-role-map-v1.json')
ctx=read('campaign-code/theory413/root/successor-context-role-map-v1.json')
role.update(ctx['roles']);role['operative_coverage']=pointer['current_receiver_coverage']
role['count_semantics_qualification']=pointer['current_count_semantics_qualification']
role['four_campaign_completion']=pointer['batch_aggregate_completion']
role['goal_completion']=pointer['actual_goal_completion']
role['current_atlas']=cfg['current_written_atlas'];role['current_grammar']=cfg['current_written_grammar']
portfolio=read(role['successor_portfolio']['path']);scope=read(role['complete_successor']['path'])
allrefs={v['path']:pin(v['path']) for v in role.values()}
for ref in ctx['additional_roles'].values():allrefs[ref['path']]=pin(ref['path'])
for ref in read(role['current_role_map']['path'])['inputs'].values():allrefs[ref['path']]=pin(ref['path'])
for p in ['research-frontier-current.json','search-current.json','search-manual.md','campaign-code/theory413/root/operative-successor-view-v1.json','campaign-code/theory413/root/binding-completion-admission-v1.json','campaign-code/theory413/root/recovered-input-consumer-associations-v1.json']:
 allrefs[p]=pin(p)
ledger=blob('discovery-frontier/commitments-v1.jsonl');ledgerpin=pin('discovery-frontier/commitments-v1.jsonl')
assert len(ledger)==98052278 and len(ledger)<100_000_000
assert portfolio['counts']['bindings']==2287 and portfolio['counts']['completed_inputs']==143
assert portfolio['counts']['active_contexts']==5119 and portfolio['counts']['completed_contexts']==234
assert pointer['active_campaign']=='Theory413' and pointer['active_campaign_status']=='closed'
assert pointer['goal_complete'] is True and pointer['enclosing_goal_still_active'] is False
pub=read(role['publication']['path']);services=read(role['checked_services']['path'])
assert len(services['services'])==255
assert len(read(role['qualifications']['path'])['qualifications'])==50
out=dict(schema='Theory414ExactPredecessorInputs-v1',repository_commit=COMMIT,
 authorized_campaigns=[414,415,416,417],campaign_index=1,requested_campaign_count=4,
 predecessor_goal_complete=True,new_active_goal_required=True,
 roles=role,inputs=allrefs,context_role_map=pin('campaign-code/theory413/root/successor-context-role-map-v1.json'),
 additional_context_roles=ctx['additional_roles'],counts=portfolio['counts'],tests=89,services=255,qualification_count=50,
 publication_counts={k:pub[k] for k in ['cumulative_reviewed_records','cumulative_scoped','cumulative_pending']},
 ledger_prefix=dict(**ledgerpin,events=len(ledger.splitlines())),
 official_checker_implementations=old['official_checker_implementations'],
 root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
freeze('predecessor-input-pins-v1.json',out)
p=D/'predecessor-current-pointer-snapshot-v1.json';raw=blob('research-frontier-current.json')
if p.exists():assert p.read_bytes()==raw
else:p.write_bytes(raw)
observation=dict(schema='Theory414CleanBaselineObservationAdvisory-v1',repository_commit=COMMIT,
 clean_at_campaign_baseline_inspection=True,upstream_head=COMMIT,live_remote_head=COMMIT,
 branch='audit-4-continuation',remote='origin',remote_ref='refs/heads/audit-4-continuation',
 observed_commands=[{'argv':['git','status','--short'],'stdout':'','exit_code':0},
 {'argv':['git','rev-parse','HEAD'],'stdout':COMMIT+'\n','exit_code':0},
 {'argv':['git','rev-parse','@{u}'],'stdout':COMMIT+'\n','exit_code':0},
 {'argv':['git','ls-remote','--exit-code','origin','refs/heads/audit-4-continuation'],'stdout':COMMIT+'\trefs/heads/audit-4-continuation\n','exit_code':0}],
 chronology='Actual read-only command observations before this agent wrote files and before root announced new414 root artifact writes. Later working-tree changes do not retroactively change this observation.',
 exact_predecessor_inputs={'path':str((D/'predecessor-input-pins-v1.json').relative_to(R)),'bytes':(D/'predecessor-input-pins-v1.json').stat().st_size,'sha256':sha256((D/'predecessor-input-pins-v1.json').read_bytes()).hexdigest()},
 root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
freeze('baseline-observation-advisory-v1.json',observation)
print(json.dumps({'status':'ADVISORY-CAPTURED','inputs':len(allrefs),'ledger':out['ledger_prefix'],'counts':out['counts'],'publication':out['publication_counts']}))
