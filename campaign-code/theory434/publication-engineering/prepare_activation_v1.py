"""Stage exact aliases and completed434/unopened435 pointer. No installation path.

Root supplies final installed-runtime, canonical-closure and synthesis receipts.
This helper only writes owned immutable history/staging; it never runs runtime,
ledger, native preparation, git, goal tools or alias mutations.
"""
from common_v1 import *
import argparse

ROLES=['configuration','manual','publication','successor_scope','successor_narrative','frontier_manifest','installed_runtime','campaign_closure','closure_review','final_synthesis','final_commitment_manifest']
ALIASES=['search-current.json','search-manual.md','research-frontier-current.json']

def frontier(previous,a,history,counts):
 f=copy.deepcopy(previous)
 f.update(schema='ResearchFrontierCurrent-v1',active_campaign=None,active_campaign_status='unopened-unauthorized-successor',last_published_campaign=434,next_campaign=435,next_campaign_authorized=False,next_campaign_opened=False,successor_requires_new_authorization=True,authorized_campaigns=[434],completed_campaigns_in_batch=[434],remaining_authorized_campaigns=[],campaign_index=1,requested_campaign_count=1,campaign_scope_achieved=True,complete_successor_freeze_pending=False,complete_successor_scope=a['successor_scope'],scope=a['successor_narrative'],commitment_scope=a['successor_scope'],current_execution_scope=None,active_publication=a['publication'],operational_search=a['configuration'],current_manual=a['manual'],frontier_manifest=a['frontier_manifest'],last_published_closure=a['campaign_closure'],current_logical_commitment_manifest=a['final_commitment_manifest'],canonical_commitment_counts=counts,goal_complete=None,goal_scope_achieved=True,enclosing_goal_still_active=None,goal_tool_is_authoritative=True,automatic_promotions=0)
 f['historical_theory434_precompletion_frontier']=history['research-frontier-current.json']
 f['historical_theory434_opening_execution_scope']=copy.deepcopy(previous.get('current_execution_scope'))
 f['historical_theory434_opening_goal']=copy.deepcopy(previous.get('current_goal'))
 f['current_goal']=None
 f['goal_completion_authority']='External goal tool is authoritative; current_goal/tool status are not inferred from historical snapshots or alias activation.'
 f['goal_tool_state_not_mirrored']=True
 f['status']='Theory434 research scope closed and installed runtime independently reviewed. Complete435 successor is frozen unopened and requires new authorization. Root final synchronization and goal-tool completion remain separate.'
 f['current_completion_qualification']=dict(schema='Theory434CurrentCompletionQualification-v1',installed_runtime=a['installed_runtime'],campaign_closure=a['campaign_closure'],installed_closure_review=a['closure_review'],final_synthesis=a['final_synthesis'],complete_unopened_successor=a['successor_scope'],earlier_preinstallation_or_adoption_pending_text_is_historical=True,does_not_claim_git_sync_or_goal_tool_completion=True,automatic_promotions=0)
 f['validate']='python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate --scope '+a['successor_scope']['path']
 return f

def prepare(path,version):
 need(type(version)is int and version>0,'Positive stage version required')
 s=Store();a=s.read(path)
 need(a.get('schema')=='Theory434FinalActivationAdmission-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root'and type(a.get('automatic_promotions'))is int and a['automatic_promotions']==0,'Explicit root activation admission required')
 need(a.get('campaign_scope_achieved')is True and a.get('installed_runtime_accepted')is True and a.get('canonical_closure_accepted')is True,'Final root scope/runtime/closure acceptance required')
 need(a.get('goal_tool_complete')is False and a.get('successor_authorized')is False,'Activation cannot complete goal tool or authorize435')
 need(a.get('implementation')==pin(OWN+'prepare_activation_v1.py'),'Exact reviewed helper pin required')
 for role in ROLES:need(type(a.get(role))is dict,'Missing final pin: '+role);s.observe(a[role])
 need(a['configuration']==pin('theory434-search-current-v1.json')and a['manual']==pin('theory434-search-manual-v1.md'),'Exact installed434 snapshots required')
 need(a['successor_scope']['path']=='planning/after-theory434/scope-v1.json','Canonical complete435 scope required')
 runtime=s.checked(a['installed_runtime']);need(runtime.get('status')=='PASS'and runtime.get('automatic_promotions')==0,'Final independent installed runtime must PASS')
 need(runtime.get('configuration',{}).get('sha256')==a['configuration']['sha256'],'Runtime receipt covers different configuration')
 close=s.checked(a['campaign_closure']);need(close.get('root_adjudicated')is True and close.get('adjudicated_by')=='root'and close.get('automatic_promotions')==0,'Root canonical campaign closure required')
 if 'complete_unopened_successor'in close:need(close['complete_unopened_successor']==a['successor_scope'],'Closure pins different successor')
 review=s.checked(a['closure_review']);need(review.get('status')=='PASS'and review.get('automatic_promotions')==0,'Final installed closure review must PASS')
 successor=s.checked(a['successor_scope']);need(successor.get('campaign')=='Theory435'and successor.get('campaign_opened')is False and successor.get('successor_requires_new_authorization')is True and successor.get('complete_successor_freeze_pending')is False,'Successor is not complete and unopened')
 need(successor.get('current_search_configuration')==a['configuration']and successor.get('current_manual')==a['manual'],'Successor uses different operational snapshots')
 counts=successor['canonical_commitment_counts'];need(counts['total']==485 and counts['pending']==275 and counts['pending_paper_facets']==75,'Final canonical485/275/75 count guard differs; root must review any changed totals')
 logical=s.read('discovery-frontier/commitments-current-v1.json');need(logical['manifest']==a['final_commitment_manifest'],'Installed logical ledger head differs')
 cfg=s.checked(a['configuration']);need(cfg['root_publication_admission']==s.checked(a['publication'])['root_publication_admission'],'Publication/config admission mismatch')
 previous=s.read('research-frontier-current.json');need(previous.get('next_campaign')==435 and previous.get('next_campaign_authorized')is False,'Unexpected existing frontier/authorization state')
 out=OWN+f'activation-v{version}/';history={}
 for alias in ALIASES:
  need(a.get('expected_previous',{}).get(alias)==pin(alias),'Alias changed since root admission: '+alias)
  history[alias]=write_owned(out+'history/'+alias,(ROOT/alias).read_bytes(),True)
 newfrontier=frontier(previous,a,history,counts)
 outputs=[]
 for destination,raw in [('search-current.json',(ROOT/a['configuration']['path']).read_bytes()),('search-manual.md',(ROOT/a['manual']['path']).read_bytes()),('research-frontier-current.json',canonical(newfrontier))]:
  p=write_owned(out+'outputs/'+destination,raw,True);outputs.append(dict(destination=destination,staged=p,expected_destination=dict(p,path=destination),expected_previous=a['expected_previous'][destination]))
 s.finish()
 return write_owned(out+'activation-plan.json',dict(schema='Theory434FinalActivationPlan-v1',root_admission=pin(path),implementation=pin(OWN+'prepare_activation_v1.py'),inputs=list(s.pins.values()),outputs=outputs,previous_aliases=history,root_exact_byte_install_required=True,aliases_activated=False,installed_public_runtime_not_replayed=True,goal_tool_completion_claimed=False,successor_opened=False,automatic_promotions=0,after_activation_native_recipe=dict(command='python3 -B campaign-code/theory424/review-publication-final/prepare_native_view_v1.py --directory ../poly_complex-theory434-search-view --config theory434-search-current-v1.json',requires='Exact434 alias activation, fresh absent directory, and unmodified policy checks.',historical_Source_view_supplied=False),root_install_instruction='Check every expected_previous and every staged pin before any write; install the three exact outputs; verify destination hashes. Do not edit immutable434 snapshots. Root records activation separately.'))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--admission',required=True);p.add_argument('--version',type=int,required=True);x=p.parse_args();print(json.dumps(prepare(x.admission,x.version),indent=2))
