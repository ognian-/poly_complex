"""Observe an actual clean enclosing synthesis; append documentary receipt."""
from pathlib import Path
from datetime import datetime, timezone
import copy, hashlib, json, subprocess
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
    f=R/p;assert not f.exists();f.write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n');return pin(p)
status=subprocess.check_output(['git','status','--porcelain'],cwd=R).decode();assert not status,status
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()
assert read('theory375-validation-v1.json')['status'].startswith('PASS')
assert read('theory372-375-progress-v11.json')['actual_completed_campaigns']==3
receipt=freeze('campaign-code/theory375/actual-clean-closure-v1.json',dict(schema='ActualCleanCampaignClosure-v1',campaign=375,clean_tree=True,status_porcelain=status,synthesis_commit=head,observed_utc=datetime.now(timezone.utc).isoformat(),validation=pin('theory375-validation-v1.json'),closure=pin('theory375-closure-v1.json'),complete_successor=pin('planning/after-theory375/scope-v1.json'),next_campaign_unopened=True,automatic_promotions=0))
progress=copy.deepcopy(read('theory372-375-progress-v11.json'))
progress.update(schema='FourConsecutiveCampaignProgress-v12',previous_progress=pin('theory372-375-progress-v11.json'),actual_clean_closure=receipt,actual_completed_campaigns=4,current_campaign=375,status='All four campaigns actual-clean-closed; enclosing chain synthesis and final clean Git observation remain required.',goal_complete=False)
progress['campaigns'][3].update(clean_tree=True,closed=True,synthesis_commit=head,actual_clean_closure=receipt)
pr=freeze('theory372-375-progress-v12.json',progress)
pointer=read('research-frontier-current.json')
pointer.update(schema='ResearchFrontierCurrent-v29',active_campaign_status='actual-clean-closed',status='Theory372-375 all actual-clean-closed; complete successor conserved. Final four-campaign synthesis and clean observation pending;376 unopened.',actual_clean_closure=receipt,actual_Theory375_clean_closure=receipt,four_campaign_progress=pr,next_campaign_opened=False,goal_complete=False)
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='ACTUAL-CLEAN-CLOSURE-OBSERVED',synthesis_commit=head,actual_completed=4,receipt=receipt)))
