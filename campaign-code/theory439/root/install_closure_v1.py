"""Install the independently reconstructed suffix, preserving all old segments."""
from pathlib import Path
from hashlib import sha256
import sys,json
R=Path(__file__).resolve().parents[3];P='campaign-code/theory439/'
sys.path.insert(0,str(R/'campaign-code/theory424/ledger-engineering'))
from segmented_ledger_v1 import LedgerSnapshot,prepare_append,root_lock,install
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
s=read(P+'continuity/staged-v1/staging-manifest.json')
review=read(P+'review-final/closure-review-v1.json')
assert review['status'].startswith('PASS')
for ref in review['input_pins']:assert pin(ref['path'])==ref
assert read(P+'review-runtime/configured-public-review-v2.json')['status'].startswith('PASS')
assert s['root_plan']==pin(P+'root/closure-plan-v1.json')
base=LedgerSnapshot(R,s['baseline_manifest'])
plan=prepare_append(base,(R/P/'continuity/staged-v1/events.jsonl').read_bytes())
assert plan.manifest_ref==s['proposed_manifest']
for name,raw in plan.outputs.items():assert (R/s['staged_publication_directory']/name).read_bytes()==raw
with root_lock(R) as lock:result=install(plan,lock)
out=dict(schema='Theory439RootClosureInstallation-v1',status=result['status'],adjudicated_by='root',stage=pin(P+'continuity/staged-v1/staging-manifest.json'),coverage_review=pin(P+'review-final/closure-review-v1.json'),installation=result,event_count=6069,full_frontier_executed=False,user_paper_acceptance=False,automatic_promotions=0)
(R/P/'root/closure-installation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
