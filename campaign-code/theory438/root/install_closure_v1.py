"""Install only the exact independently reviewed canonical closure suffix."""
from pathlib import Path
from hashlib import sha256
import sys,json
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/'
sys.path.insert(0,str(R/'campaign-code/theory424/ledger-engineering'))
from segmented_ledger_v1 import LedgerSnapshot,prepare_append,root_lock,install
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
s=read(P+'continuity/staged-v2/staging-manifest.json');v=read(P+'review-closure/closure-review-v1.json')
assert v['status'].startswith('PASS')
assert v['staging']==pin(P+'continuity/staged-v2/staging-manifest.json')
assert v['root_plan']==s['root_plan']==pin(P+'root/closure-plan-v2.json')
assert read(P+'review-runtime/public-review-v2.json')['status'].startswith('PASS')
base=LedgerSnapshot(R,s['baseline_manifest']);plan=prepare_append(base,(R/P/'continuity/staged-v2/events.jsonl').read_bytes());assert plan.manifest_ref==s['proposed_manifest']
for p,b in plan.outputs.items():assert (R/s['staged_publication_directory']/p).read_bytes()==b
with root_lock(R) as lock:result=install(plan,lock)
v=dict(schema='Theory438RootClosureInstallation-v1',status=result['status'],adjudicated_by='root',stage=pin(P+'continuity/staged-v2/staging-manifest.json'),coverage_review=pin(P+'review-closure/closure-review-v1.json'),installation=result,event_count=6065,full_frontier_executed=False,user_paper_acceptance=False,automatic_promotions=0)
(R/P/'root/closure-installation-v1.json').write_text(json.dumps(v,indent=2)+'\n');print(json.dumps(v,indent=2))
