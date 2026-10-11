"""Observe the actual clean synthesis; append its documentary receipt."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
status=subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True);assert not status,status
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip();assert read('theory378-validation-v1.json')['status']=='PASS-WITH-EXPLICIT-GUARDS'
p='campaign-code/theory378/actual-clean-closure-v1.json';assert not (R/p).exists()
receipt=dict(schema='ActualCleanCampaignClosure-v1',campaign=378,clean_tree=True,status_porcelain=status,synthesis_commit=head,observed_utc=datetime.now(timezone.utc).isoformat(),validation=pin('theory378-validation-v1.json'),closure=pin('theory378-closure-v1.json'),complete_successor=pin('planning/after-theory378/scope-v2.json'),next_campaign_unopened=True,automatic_promotions=0)
(R/p).write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
f=read('research-frontier-current.json');f.update(active_campaign_status='actual-clean-closed',status='Theory378 actual clean synthesis observed; enclosing documentary receipt commit and final clean check finish the requested campaign. Theory379 remains unopened.',actual_clean_closure=pin(p),actual_Theory378_clean_closure=pin(p),next_campaign_opened=False,goal_scope_achieved=True,goal_complete=True,tool_goal_completion_boundary='After enclosing documentary receipt commit and final clean Git check.')
(R/'research-frontier-current.json').write_text(json.dumps(f,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='ACTUAL-CLEAN-CLOSURE-OBSERVED',synthesis_commit=head,receipt=pin(p))))
