"""Publish the active frontier pointer only after actual canonical432 opening."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_text())
def main():
 cr=pin(D/'canonical-opening-install-v1.json');c=read(cr['path']);assert c['status']=='INSTALLED-CANONICAL-PASS' and c['canonical']['status']=='PASS'
 scope=pin('campaign-code/theory432/opening-engineering/scope-v1.json');s=read(scope['path']);assert s['campaign']=='Theory432' and s['counts']['tests']==89
 x=dict(schema='Theory432ActualOpeningCompletion-v1',status='OPEN-RESEARCH',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,canonical_opening=cr,scope=scope,baseline=pin(D/'baseline-observation-v1.json'),blind=pin(D/'blind-adjudication-v1.json'),independent_projection=pin('campaign-code/theory432/review-opening/actual-projection-review-v4.json'),prospective_contract=pin(D/'prospective-contract-v1.json'),completed_campaigns=[428,429,430,431],active_campaign=432,remaining_authorized_campaigns=[432,433],goal_complete=False)
 p=D/'opening-completion-v1.json';assert not p.exists();p.write_text(json.dumps(x,indent=2)+'\n')
 f=read('research-frontier-current.json');f.update(status='Theory432 opened from clean pushed431; complete inherited frontier in research. Same six-campaign goal remains active.',active_campaign=432,active_campaign_status='research',current_execution_scope=scope,commitment_scope=scope,complete_successor_scope=None,campaign_index=5,next_campaign=433,next_campaign_opened=False,campaign_scope_achieved=False,current_goal=read('campaign-code/theory432/root/goal-v1.json'),current_logical_commitment_manifest=read('discovery-frontier/commitments-current-v1.json')['manifest'],historical_preopening_successor_scope=pin('planning/after-theory431/scope-v1.json'),complete_successor_freeze_pending=True,prospective_contract=x['prospective_contract'],opening_completion=pin(p),validate='python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate --scope campaign-code/theory432/opening-engineering/scope-v1.json')
 (R/'research-frontier-current.json').write_text(json.dumps(f,indent=2)+'\n');print(json.dumps(pin(p),indent=2))
if __name__=='__main__':main()
