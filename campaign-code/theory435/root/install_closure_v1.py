"""Root exact installation of the positively checked Theory435 suffix."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory435/continuity'))
from detour_gate_v2 import all_pins,read_pin
from segmented_ledger_v1 import LedgerSnapshot,prepare_append,install,root_lock,need,pin_bytes
p='campaign-code/theory435/closure-engineering/staged-v1/staging-manifest.json';raw=(R/p).read_bytes();report=json.loads(raw)
need(report['status']=='STAGED-CLOSURE-GATE-PASS' and report['actual_attempt_count']==4 and report['deferred']==275,'Wrong closure stage')
review_path='campaign-code/theory435/review-runtime/actual-closure-review-v1.json'
review=json.loads((R/review_path).read_bytes())
need(review.get('status')=='PASS-SCOPED-CONSERVATION-AND-HANDOFF','Actual independent closure review required')
# Root consumes the review, and exact review evidence pins are rechecked.
all_pins(R,review)
all_pins(R,report['root_plan']);all_pins(R,json.loads(read_pin(R,report['root_plan'])));all_pins(R,report['builder']);all_pins(R,report['reviewed_gate'])
for ref in report['artifacts']:read_pin(R,ref)
suffix=(R/'campaign-code/theory435/closure-engineering/staged-v1/events.jsonl').read_bytes()
with root_lock(R) as lock:
 base=LedgerSnapshot(R,report['baseline_manifest']);plan=prepare_append(base,suffix)
 need(plan.manifest_ref==report['proposed_manifest'],'Closure suffix/manifest mismatch')
 for dest,b in plan.outputs.items():
  staged=R/report['staged_publication_directory']/dest
  need(staged.read_bytes()==b,'Staged closure differs')
 base.finish();plan.snapshot.finish();result=install(plan,lock)
 # The exact positive canonical/gate proof above is reused, not credited twice.
 snap=LedgerSnapshot(R,report['proposed_manifest']);events=list(snap.iter_events());need(len(events)==6047,'Wrong installed count');snap.finish()
receipt=dict(schema='Theory435RootClosureInstallation-v1',status='INSTALLED',adjudicated_by='root',stage=pin_bytes(p,raw),coverage_review=pin_bytes(review_path,(R/review_path).read_bytes()),installation=result,event_count=len(events),positive_gate_reused=True,full_frontier_executed=False,user_paper_acceptance=False,automatic_promotions=0)
print(json.dumps(receipt,indent=2))
