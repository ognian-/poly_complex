"""Read-only exact opening proposal for the new424–427 authorization."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re
R=next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir() and (p/'AGENTS.md').is_file())
D='campaign-code/theory424/opening-engineering/'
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
def validate_goal_transition(capture,prior,commit):
 goal=capture['observed_active_goal']['goal']
 need(capture['schema']=='Theory424To427ActiveGoalCapture-v1','Exact actual root goal schema required')
 need(capture['authorized_campaigns']==[424,425,426,427] and capture['requested_campaign_count']==4,'Four-campaign authorization required')
 need(capture['baseline_commit']==commit and capture['automatic_promotions']==0,'Goal baseline/authority differs')
 need(goal['status']=='active' and 'Theory424–427' in goal['objective'],'Active new four-campaign goal required')
 need(goal['threadId']==prior['threadId'] and goal['createdAt']!=prior['createdAt'] and goal['objective']!=prior['objective'],'Explicit newly authorized goal required')
 old=capture['previous_goal_observation'];need(old['status']=='complete' and old['objective_campaign']==423 and old['source'],'Actual root-observed predecessor goal completion required')
 return True
def proposal(commit,goal_path,observation_path,pointer_path,scope_path):
 cap=read(D+'predecessor-input-pins-v1.json');need(commit==cap['repository_commit'] and re.fullmatch('[0-9a-f]{40}',commit),'Exact captured commit required')
 observation=read(observation_path);need(observation['head']==commit and observation['clean_tree'] is True,'Actual clean baseline observation required')
 need(observation['upstream_head']==observation['remote_head']==commit and observation['new_campaign_files_created'] is False,'Pre-campaign pushed baseline required')
 pointer=read(pointer_path);need(pointer['active_campaign']=='Theory423' and pointer['active_campaign_status']=='actual-clean-closed','Exact actual-clean-closed423 predecessor required')
 need(pointer['authorized_campaigns']==[423] and pointer['campaign_index']==1,'Single completed423 predecessor required')
 need(literal(pointer_path).read_bytes()==literal(D+'predecessor-current-pointer-snapshot-v1.json').read_bytes(),'Exact pointer snapshot required')
 goal=read(goal_path);prior=checked(pointer['active_goal'])['goal'];validate_goal_transition(goal,prior,commit)
 roles=cap['roles'];need(roles['complete_successor']==pin(scope_path),'Complete successor differs')
 for path,ref in cap['inputs'].items():need(pin(path)==ref,'Changed predecessor input: '+path)
 need(pointer['operational_search']==roles['configuration'] and pointer['current_manual']==roles['manual'],'Current search/manual differ')
 need(checked(pointer['frontier_manifest'])['successor']==pin(scope_path),'Published successor differs')
 closure=checked(pointer['actual_clean_closure']);need(closure['campaign']==423 and closure['clean_tree'] is True,'Actual423 closure required')
 need(checked(pointer['current_validation'])['status']=='PASS-WITH-EXPLICIT-GUARDS','Actual423 final validation required')
 ledger=literal(cap['ledger_prefix']['path']).read_bytes();pre=cap['ledger_prefix'];need(sha256(ledger[:pre['bytes']]).hexdigest()==pre['sha256'],'Frozen ledger prefix changed')
 baseline=dict(schema='Theory424CampaignBaseline-v1',automatic_promotions=0,repository_commit=commit,
 goal=pin(goal_path),baseline_observation=pin(observation_path),predecessor_scope=pin(scope_path),ledger_prefix=pre,
 current_search=roles['configuration'],current_manual=roles['manual'],current_atlas=roles['current_atlas'],current_grammar=roles['current_grammar'],
 operative_coverage=roles['operative_coverage'],pending_discussion_supplements=pointer['pending_discussion_supplements'],
 authorized_campaigns=[424,425,426,427],campaign_index=1,requested_campaign_count=4,successor_campaign=425,successor_opened=False,
 successor_authorized_in_current_batch=True,predecessor_active_goal=pointer['active_goal'],same_active_enclosing_goal=False,new_goal_authorization=True,
 predecessor_goal_completion_observation=pin(goal_path),
 predecessor_goal_status_qualification='The published423 false goal booleans and active snapshot predate its actual goal-tool completion. The root capture reports the observed complete423 goal and the newly created424–427 goal. Historical fields remain unchanged.',
 predecessor_actual_clean_closure=pointer['actual_clean_closure'],predecessor_actual_validation=pointer['current_validation'],
 opening_status='Actual clean423 with complete successor pinned. New424–427 goal active; root opens complete424 only after fresh frozen blind pass and complete continuity adoption.')
 return dict(status='ADVISORY-ONLY',root_adjudicated=False,automatic_promotions=0,intended_root_destination='theory424-baseline.json',
 exact_predecessor_pointer=pin(pointer_path),exact_predecessor_inputs=pin(D+'predecessor-input-pins-v1.json'),baseline=baseline,
 root_adoption_required=True,filesystem_writes=0,mathematical_execution_credit=0,source_execution_credit=0)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 for x in ['repository-commit','goal','observation','pointer','scope']:p.add_argument('--'+x,required=True)
 a=p.parse_args();print(json.dumps(proposal(a.repository_commit,a.goal,a.observation,a.pointer,a.scope),sort_keys=True,indent=2))
