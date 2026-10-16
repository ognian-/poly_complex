"""Read-only baseline proposal: single Theory423 after the completed418–422 batch."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re
R=next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir() and (p/'AGENTS.md').is_file())
D='campaign-code/theory423/opening-engineering/'
def need(ok,msg):
 if not ok:raise ValueError(msg)
def literal(path):
 need(type(path)is str and path and not Path(path).is_absolute() and '..'not in Path(path).parts and str(Path(path))==path,'Literal relative path required')
 p=R/path;need(p.resolve()==p and not p.is_symlink(),'Symlinked input');return p
def pin(path):
 raw=literal(path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def read(path):return json.loads(literal(path).read_bytes())
def checked(ref):
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'} and pin(ref['path'])==ref,'Exact changed input');return read(ref['path'])
def validate_goal_transition(goal,prior):
 need(goal['status']=='active','Current goal must be active')
 need(goal['threadId']==prior['threadId'] and goal['createdAt']!=prior['createdAt'] and goal['objective']!=prior['objective'],'Explicit newly authorized goal required')
 need('Theory423' in goal['objective'] and 'Authorize only423' in goal['objective'],'Single423 goal required')
 return True
def proposal(commit,goal_path,observation_path,pointer_path,scope_path):
 cap=read(D+'predecessor-input-pins-v1.json');need(commit==cap['repository_commit'] and re.fullmatch('[0-9a-f]{40}',commit),'Exact captured commit required')
 observation=read(observation_path);need(observation['head']==commit and observation['clean_tree'] is True,'Actual clean baseline observation required')
 need(observation['upstream_head']==observation['remote_head']==commit and observation['new_campaign_files_created'] is False,'Pre-campaign pushed baseline required')
 pointer=read(pointer_path);need(pointer['active_campaign']=='Theory422' and pointer['active_campaign_status']=='actual-clean-closed','Exact actual-clean-closed422 predecessor required')
 need(pointer['goal_scope_achieved'] is True,'Completed preceding mathematical batch required; old goal status is only a historical snapshot')
 need(literal(pointer_path).read_bytes()==literal(D+'predecessor-current-pointer-snapshot-v1.json').read_bytes(),'Exact pointer snapshot required')
 goal=read(goal_path)['goal'];prior=checked(pointer['active_goal'])['goal'];validate_goal_transition(goal,prior)
 need(pointer['authorized_campaigns']==[418,419,420,421,422] and pointer['campaign_index']==5,'Immediate predecessor must be final418–422 campaign')
 roles=cap['roles'];need(roles['complete_successor']==pin(scope_path),'Complete successor differs')
 for path,ref in cap['inputs'].items():need(pin(path)==ref,'Changed predecessor input: '+path)
 need(pointer['operational_search']==roles['configuration'] and pointer['current_manual']==roles['manual'],'Current search/manual differ')
 need(checked(pointer['frontier_manifest'])['successor']==pin(scope_path),'Published successor differs')
 ledger=literal(cap['ledger_prefix']['path']).read_bytes();pre=cap['ledger_prefix'];need(sha256(ledger[:pre['bytes']]).hexdigest()==pre['sha256'],'Frozen ledger prefix changed')
 baseline=dict(schema='Theory423CampaignBaseline-v1',automatic_promotions=0,repository_commit=commit,
 goal=pin(goal_path),baseline_observation=pin(observation_path),predecessor_scope=pin(scope_path),ledger_prefix=pre,
 current_search=roles['configuration'],current_manual=roles['manual'],current_atlas=roles['current_atlas'],current_grammar=roles['current_grammar'],
 operative_coverage=roles['operative_coverage'],pending_discussion_supplements=pointer['pending_discussion_supplements'],
 authorized_campaigns=[423],campaign_index=1,requested_campaign_count=1,successor_campaign=424,successor_opened=False,
 predecessor_active_goal=pointer['active_goal'],same_active_enclosing_goal=False,new_goal_authorization=True,
 predecessor_goal_status_qualification='Published old active snapshot predates the goal-tool completion transition. Current goal receipt is a new single-campaign authorization; this baseline does not infer old live goal status.',
 prior_batch_scope_completion=roles['prior_batch_scope_completion'],prior_batch_independent_final_audit=roles['prior_batch_independent_final_audit'],
 opening_status='Actual clean422 and completed418–422 batch pinned. New single423 goal active; root opens complete423 only after fresh frozen blind pass and complete continuity adoption.')
 return dict(status='ADVISORY-ONLY',root_adjudicated=False,automatic_promotions=0,intended_root_destination='theory423-baseline.json',
 exact_predecessor_pointer=pin(pointer_path),exact_predecessor_inputs=pin(D+'predecessor-input-pins-v1.json'),baseline=baseline,
 root_adoption_required=True,filesystem_writes=0,mathematical_execution_credit=0,source_execution_credit=0)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 for x in ['repository-commit','goal','observation','pointer','scope']:p.add_argument('--'+x,required=True)
 a=p.parse_args();print(json.dumps(proposal(a.repository_commit,a.goal,a.observation,a.pointer,a.scope),sort_keys=True,indent=2))
