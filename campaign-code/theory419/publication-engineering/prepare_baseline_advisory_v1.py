"""Print a419 baseline proposal for campaign two of the same active five-campaign goal."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re,subprocess
R=next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir() and (p/'AGENTS.md').is_file())
D='campaign-code/theory419/publication-engineering/'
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
 need(goal['status']==prior['status']=='active' and all(goal[k]==prior[k] for k in ('threadId','createdAt','objective')),'Same active enclosing goal required')
 need(all(str(n) in goal['objective'] for n in (418,422)),'Existing418–422 goal required')
 return True
def proposal(commit,goal_path,observation_path,pointer_path,scope_path):
 cap=read(D+'predecessor-input-pins-v1.json');need(commit==cap['repository_commit'] and re.fullmatch('[0-9a-f]{40}',commit),'Exact captured commit required')
 observation=read(observation_path);need(observation['repository_commit']==commit and observation['clean_at_campaign_baseline_inspection'] is True,'Actual clean baseline observation required')
 need(observation['upstream_head']==observation['live_remote_head']==commit,'Pushed baseline required')
 pointer=read(pointer_path);need(pointer['active_campaign']=='Theory418' and pointer['active_campaign_status']=='actual-clean-closed','Exact actual-clean-closed418 predecessor required')
 need(pointer['goal_complete'] is False and pointer['enclosing_goal_still_active'] is True,'Same enclosing batch must remain active')
 need(literal(pointer_path).read_bytes()==literal(D+'predecessor-current-pointer-snapshot-v1.json').read_bytes(),'Exact pointer snapshot required')
 goal=read(goal_path)['goal'];prior=checked(pointer['active_goal'])['goal']
 validate_goal_transition(goal,prior)
 need(pointer['authorized_campaigns']==[418,419,420,421,422] and pointer['campaign_index']==1,'Immediate predecessor must be campaign one of this batch')
 roles=cap['roles'];need(roles['complete_successor']==pin(scope_path),'Complete successor differs')
 for path,ref in cap['inputs'].items():need(pin(path)==ref,'Changed predecessor input: '+path)
 need(pointer['operational_search']==roles['configuration'] and pointer['current_manual']==roles['manual'],'Current search/manual differ')
 frontier=checked(pointer['frontier_manifest']);need(frontier['successor']==pin(scope_path),'Published successor differs')
 ledger=literal(cap['ledger_prefix']['path']).read_bytes();pre=cap['ledger_prefix'];need(sha256(ledger[:pre['bytes']]).hexdigest()==pre['sha256'],'Frozen ledger prefix changed')
 baseline=dict(schema='Theory419CampaignBaseline-v1',automatic_promotions=0,repository_commit=commit,
 goal=pin(goal_path),baseline_observation=pin(observation_path),predecessor_scope=pin(scope_path),ledger_prefix=pre,
 current_search=roles['configuration'],current_manual=roles['manual'],current_atlas=roles['current_atlas'],current_grammar=roles['current_grammar'],
 operative_coverage=roles['operative_coverage'],pending_discussion_supplements=pointer['pending_discussion_supplements'],
 authorized_campaigns=[418,419,420,421,422],campaign_index=2,requested_campaign_count=5,
 predecessor_active_goal=pointer['active_goal'],same_active_enclosing_goal=True,
 opening_status='Actual clean418 predecessor pinned. Same418–422 goal active; root opens complete419 only after fresh frozen blind pass and complete continuity adoption.')
 return dict(status='ADVISORY-ONLY',root_adjudicated=False,automatic_promotions=0,intended_root_destination='theory419-baseline.json',
 exact_predecessor_pointer=pin(pointer_path),exact_predecessor_inputs=pin(D+'predecessor-input-pins-v1.json'),baseline=baseline,
 root_adoption_required=True,filesystem_writes=0,mathematical_execution_credit=0,source_execution_credit=0)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 for x in ['repository-commit','goal','observation','pointer','scope']:p.add_argument('--'+x,required=True)
 a=p.parse_args();print(json.dumps(proposal(a.repository_commit,a.goal,a.observation,a.pointer,a.scope),sort_keys=True,indent=2))
