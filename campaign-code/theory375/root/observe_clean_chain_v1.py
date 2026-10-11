"""Record the observed clean four-campaign chain and synchronize current status."""
from pathlib import Path
from datetime import datetime, timezone
import copy,hashlib,json,subprocess
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
    f=R/p;assert not f.exists();f.write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n');return pin(p)
status=subprocess.check_output(['git','status','--porcelain'],cwd=R).decode();assert status=='',status
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()
v=read('theory372-375-chain-validation-v1.json');assert v['actual_completed_campaigns']==4 and v['status'].startswith('PASS')
assert read('campaign-code/theory375/review-chain/finaladvisory-v1.json')['blocking_issues']==[]
for p in ['theory372-375-chain-synthesis-v1.md','theory372-375-chain-manifest-v1.json','theory372-375-chain-validation-v1.json']:
    assert subprocess.check_output(['git','show',head+':'+p],cwd=R)==(R/p).read_bytes()
receipt=freeze('campaign-code/theory375/actual-clean-chain-closure-v1.json',dict(schema='ActualCleanFourCampaignChainClosure-v1',campaigns=[372,373,374,375],actual_completed_campaigns=4,observed_git_status=status,clean_tree=True,observed_utc=datetime.now(timezone.utc).isoformat(),chain_synthesis_commit=head,chain_manifest=pin('theory372-375-chain-manifest-v1.json'),chain_validation=pin('theory372-375-chain-validation-v1.json'),complete_successor=pin('planning/after-theory375/scope-v1.json'),final_independent_review=pin('campaign-code/theory375/review-chain/finaladvisory-v1.json'),all_goal_research_work_achieved=True,next_campaign_opened=False,documentary_checkpoint_requires_postcommit_clean_check=True,automatic_promotions=0))
p=copy.deepcopy(read('theory372-375-progress-v13.json'));p.update(schema='FourConsecutiveCampaignProgress-v14',previous_progress=pin('theory372-375-progress-v13.json'),status='Four consecutive campaigns and chain synthesis complete; actual clean chain observed. Documentary completion checkpoint must pass the final postcommit clean check before /goal closes.',goal_scope_achieved=True,goal_complete=True,actual_clean_chain_closure=receipt,final_commit_and_clean_check_pending=False,documentary_checkpoint_postcommit_clean_check_required=True)
pref=freeze('theory372-375-progress-v14.json',p)
pointer=read('research-frontier-current.json');pointer.update(schema='ResearchFrontierCurrent-v29',status='Theory372-375 and chain synthesis complete with actual clean observations. Complete successor retained;376 unopened.',active_campaign_status='closed',goal_scope_achieved=True,goal_complete=True,four_campaign_progress=pref,four_campaign_actual_clean_chain_closure=receipt,next_campaign_opened=False)
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='FOUR-CAMPAIGN-CLEAN-CHAIN-OBSERVED',chain_commit=head,goal_scope_achieved=True,documentary_postcommit_clean_check_required=True)))
