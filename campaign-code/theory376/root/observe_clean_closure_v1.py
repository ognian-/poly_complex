"""Observe the actual clean synthesis, then append its documentary receipt."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,subprocess
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
status=subprocess.check_output(['git','status','--porcelain'],cwd=R).decode();assert not status,status
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()
assert read('theory376-validation-v1.json')['status'].startswith('PASS')
p='campaign-code/theory376/actual-clean-closure-v1.json';f=R/p;assert not f.exists()
f.write_text(json.dumps(dict(schema='ActualCleanCampaignClosure-v1',campaign=376,clean_tree=True,status_porcelain=status,synthesis_commit=head,observed_utc=datetime.now(timezone.utc).isoformat(),validation=pin('theory376-validation-v1.json'),closure=pin('theory376-closure-v1.json'),complete_successor=pin('planning/after-theory376/scope-v1.json'),next_campaign_unopened=True,automatic_promotions=0),sort_keys=True,indent=2)+'\n')
receipt=pin(p)
pointer=read('research-frontier-current.json')
pointer.update(active_campaign_status='actual-clean-closed',status='Theory376 actual clean synthesis observed; the enclosing documentary receipt commit and final clean check finish the requested one-campaign goal. Theory377 remains unopened.',actual_clean_closure=receipt,actual_Theory376_clean_closure=receipt,next_campaign_opened=False,goal_scope_achieved=True,goal_complete=True,tool_goal_completion_boundary='After the enclosing documentary receipt commit and final clean Git check.')
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='ACTUAL-CLEAN-CLOSURE-OBSERVED',synthesis_commit=head,receipt=receipt)))
