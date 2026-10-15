"""Print a418 baseline proposal for campaign one of the new418–422 goal."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re,subprocess
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory418/publication-engineering/'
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
 need(goal['status']=='active' and prior['status']=='complete','New active / completed predecessor goal required')
 need(goal['createdAt']>prior['createdAt'] and goal['objective']!=prior['objective'],'A genuinely new goal is required')
 need(type(goal['objective']) is str and all(str(n) in goal['objective'] for n in (418,422)),'Goal must identify authorized418–422 batch')
 return True
def proposal(commit,goal_path,observation_path,pointer_path,scope_path):
 cap=read(D+'predecessor-input-pins-v1.json');need(commit==cap['repository_commit'] and re.fullmatch('[0-9a-f]{40}',commit),'Exact captured commit required')
 observation=read(observation_path);need(observation['repository_commit']==commit and observation['clean_at_campaign_baseline_inspection'] is True,'Actual clean baseline observation required')
 need(observation['upstream_head']==observation['live_remote_head']==commit,'Pushed baseline required')
 pointer=read(pointer_path);need(pointer['active_campaign']=='Theory417' and pointer['active_campaign_status']=='four-campaign-goal-complete','Exact actual-clean-closed417 predecessor required')
 need(pointer['goal_complete'] is True and pointer['enclosing_goal_still_active'] is False,'Predecessor batch must be complete')
 need(literal(pointer_path).read_bytes()==literal(D+'predecessor-current-pointer-snapshot-v1.json').read_bytes(),'Exact pointer snapshot required')
 goal=read(goal_path)['goal'];prior=checked(pointer['actual_goal_completion'])['goal']
 validate_goal_transition(goal,prior)
 need(pointer['authorized_campaigns']==[414,415,416,417] and pointer['campaign_index']==4,'Immediate predecessor must be final prior batch campaign')
 roles=cap['roles'];need(roles['complete_successor']==pin(scope_path),'Complete successor differs')
 for path,ref in cap['inputs'].items():need(pin(path)==ref,'Changed predecessor input: '+path)
 need(pointer['operational_search']==roles['configuration'] and pointer['current_manual']==roles['manual'],'Current search/manual differ')
 frontier=checked(pointer['frontier_manifest']);need(frontier['successor']==pin(scope_path),'Published successor differs')
 ledger=literal(cap['ledger_prefix']['path']).read_bytes();pre=cap['ledger_prefix'];need(sha256(ledger[:pre['bytes']]).hexdigest()==pre['sha256'],'Frozen ledger prefix changed')
 baseline=dict(schema='Theory418CampaignBaseline-v1',automatic_promotions=0,repository_commit=commit,
 goal=pin(goal_path),baseline_observation=pin(observation_path),predecessor_scope=pin(scope_path),ledger_prefix=pre,
 current_search=roles['configuration'],current_manual=roles['manual'],current_atlas=roles['current_atlas'],current_grammar=roles['current_grammar'],
 operative_coverage=roles['operative_coverage'],pending_discussion_supplements=pointer['pending_discussion_supplements'],
 authorized_campaigns=[418,419,420,421,422],campaign_index=1,requested_campaign_count=5,
 predecessor_completed_goal=pointer['actual_goal_completion'],same_active_enclosing_goal=False,new_active_goal=True,
 opening_status='Actual completed417 predecessor pinned. New418–422 goal active; root opens complete418 only after fresh frozen blind pass, additive discussion adoption and complete continuity adoption.')
 return dict(status='ADVISORY-ONLY',root_adjudicated=False,automatic_promotions=0,intended_root_destination='theory418-baseline.json',
 exact_predecessor_pointer=pin(pointer_path),exact_predecessor_inputs=pin(D+'predecessor-input-pins-v1.json'),baseline=baseline,
 root_adoption_required=True,filesystem_writes=0,mathematical_execution_credit=0,source_execution_credit=0)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 for x in ['repository-commit','goal','observation','pointer','scope']:p.add_argument('--'+x,required=True)
 a=p.parse_args();print(json.dumps(proposal(a.repository_commit,a.goal,a.observation,a.pointer,a.scope),sort_keys=True,indent=2))
