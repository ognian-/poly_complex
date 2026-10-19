"""Admit the independently reviewed Theory438 opening, not its mathematics."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3]
P='campaign-code/theory438/'
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
 (ROOT/p).parent.mkdir(parents=True,exist_ok=True)
 (ROOT/p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
review=P+'review-continuity/opening-check-output-v1.json'
r=json.loads((ROOT/review).read_bytes())
assert r['status']=='PASS'
contract=json.loads((ROOT/P/'continuity/prospective-contract-v1.json').read_bytes())
for p in ['research-frontier-current.json','discovery-frontier/commitments-current-v1.json']:
 q=ROOT/P/'root/baseline-snapshots'/Path(p).name
 assert not q.exists();q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((ROOT/p).read_bytes())
opening=dict(schema='Theory438Opening-v1',baseline_commit=contract['baseline_commit'],goal_created=True,
 user_authorization='Next recommended campaign; paper detour and regular push authorization persist.',
 execution_scope=pin(P+'continuity/execution-scope-v1.json'),independent_opening_review=pin(review),
 prospective_contract=pin(P+'continuity/prospective-contract-v1.json'),
 blind_packet=pin(P+'blind-halo/manifest-v1.json'),
 active_commitments=sorted(contract['active_commitments']),deferred_pending=275,
 status='ROOT-ADMITTED-OPENING-ONLY',automatic_promotions=0)
write(P+'root/opening-v1.json',opening)
f=json.loads((ROOT/'research-frontier-current.json').read_bytes())
f.update(active_campaign=438,active_campaign_status='active-paper-detour',authorized_campaigns=[438],
 completed_campaigns_in_batch=[],remaining_authorized_campaigns=[438],campaign_scope_achieved=False,
 goal_scope_achieved=False,current_execution_scope=pin(P+'continuity/execution-scope-v1.json'),
 opening_completion=pin(review),prospective_contract=pin(P+'root/opening-v1.json'),
 status='Theory438 active: three mathematical paper questions plus native policy migration;275 original deferred questions conserved.',
 next_campaign=438,next_campaign_authorized=True,next_campaign_opened=True,successor_requires_new_authorization=False)
f['canonical_commitment_counts']={**contract['canonical_summary'],
 'note':'Derived exact6060event projection; supersedes stale historical current-frontier count cache only.'}
f['active_research_detour']['status']='active-in-theory438'
f['historical_theory437_final_frontier']=pin(P+'root/baseline-snapshots/research-frontier-current.json')
write('research-frontier-current.json',f)
print('Theory438 reviewed opening recorded; no mathematical promotion.')
