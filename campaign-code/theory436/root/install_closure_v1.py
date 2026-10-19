"""Root installation of the independently reviewed exact Theory436 suffix."""
from pathlib import Path
from hashlib import sha256
import sys,json
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory424/ledger-engineering'))
from segmented_ledger_v1 import LedgerSnapshot,prepare_append,root_lock,install
P='campaign-code/theory436/'
def pin(p):
    b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_bytes())
stage=read(P+'continuity/staged-v1/staging-manifest.json')
review=read(P+'review-runtime/closure-review-v1.json')
assert review['status']=='PASS' and review['staging']==pin(P+'continuity/staged-v1/staging-manifest.json')
assert review['root_plan']==stage['root_plan']==pin(P+'root/closure-plan-v1.json')
base=LedgerSnapshot(ROOT,stage['baseline_manifest'])
plan=prepare_append(base,(ROOT/P/'continuity/staged-v1/events.jsonl').read_bytes())
assert plan.manifest_ref==stage['proposed_manifest']
for path,b in plan.outputs.items():
    assert (ROOT/stage['staged_publication_directory']/path).read_bytes()==b
with root_lock(ROOT) as lock:
    result=install(plan,lock)
receipt=dict(schema='Theory436RootClosureInstallation-v1',status=result['status'],adjudicated_by='root',stage=pin(P+'continuity/staged-v1/staging-manifest.json'),coverage_review=pin(P+'review-runtime/closure-review-v1.json'),installation=result,event_count=6051,positive_gate_reused=True,full_frontier_executed=False,user_paper_acceptance=False,automatic_promotions=0)
(ROOT/P/'root/closure-installation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
