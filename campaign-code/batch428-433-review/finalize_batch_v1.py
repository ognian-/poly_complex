"""Root batch adjudication; final push/live-remote equality and goal tool remain external."""
import json,sys,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OWN=ROOT/'campaign-code/batch428-433-review'
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,v):
 p=ROOT/p;assert not p.exists();p.write_text(json.dumps(v,indent=2)+'\n');return pin(p)
assert len(sys.argv)==2
review=pin(sys.argv[1]);r=read(review['path'])
assert r['status'].startswith('PASS')
rows=[]
for n in range(428,434):
 d=f'campaign-code/theory{n}/root/'
 c=read(d+'canonical-closure-install-v1.json');e=read(d+'effort-final-v2.json')
 assert c['status']=='INSTALLED-CANONICAL-CLOSURE-PASS' and c['canonical_closure']['attempted']==63 and c['canonical_closure']['status']=='PASS'
 assert e['fraction']>=.25 and e['final_reconciliation_pending'] is False
 rows.append(dict(campaign=n,closure=pin(d+'canonical-closure-install-v1.json'),effort=pin(d+'effort-final-v2.json')))
sc=read('planning/after-theory433/scope-v2.json')
assert sc['successor_campaign']==434 and sc['successor_opened'] is False and sc['remaining_authorized_campaigns']==[]
assert sc['completed_campaigns']==list(range(428,434)) and sc['successor_requires_new_authorization'] is True
s=(OWN/'root-batch-synthesis-draft-v1.md').read_text()
s=s.replace('Draft pending the final independent closure review and clean remote verification.','The six campaign closures and final independent aggregate review have passed. Final publication commit, live-remote equality and the goal-tool completion are recorded by the enclosing session after this immutable synthesis.')
s+='\nEvidence: [independent aggregate review]('+review['path']+'), [current search manual](search-manual.md), [complete unopened Theory434 scope](planning/after-theory433/scope-v2.json), [Theory433 closure](campaign-code/theory433/root/campaign-close-v1.json).\n'
p=ROOT/'theory428-433-batch-synthesis-v1.md';assert not p.exists();p.write_text(s)
m=write('campaign-code/batch428-433-review/root-batch-completion-v1.json',dict(schema='Theory428433RootBatchCompletion-v1',status='SIX-CAMPAIGN-SCOPE-ACHIEVED-INDEPENDENTLY-REVIEWED',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,completed_campaigns=list(range(428,434)),remaining_authorized_campaigns=[],campaigns=rows,aggregate_review=review,synthesis=pin(p),complete_unopened_successor=pin('planning/after-theory433/scope-v2.json'),source_followup_candidate=pin('campaign-code/theory433/root/source-followup-admission-v1.json'),changed_Prym_candidate_qualification=pin('campaign-code/theory433/root/cm19-prym-adapter-source-admission-v1.json'),counts=dict(new_written_views=222,new_checked_services=82,current_written_records=4286,current_checked_services=422,native_rules=436,native_interfaces=443),authority='Scoped written results, exact computations and separately callable checkers; no additional native constructors, Lean theorems, external novelty certification or broad Hodge conclusion.',goal_scope_achieved=True,tool_goal_status_not_changed_by_script=True,final_commit_and_live_remote_verification_pending=True))
p=ROOT/'research-frontier-current.json';old=p.read_bytes();q=OWN/'precompletion-frontier-pointer-v1.json';assert not q.exists();q.write_bytes(old)
f=json.loads(old);f.update(status='All six authorized campaigns428–433 closed and independently reviewed. Complete434 successor frozen unopened. Research scope achieved; enclosing session performs final commit/push/live-remote equality and authoritative goal-tool completion.',goal_scope_achieved=True,campaign_scope_achieved=True,batch_completion=m,batch_synthesis=pin('theory428-433-batch-synthesis-v1.md'),aggregate_review=review,historical_precompletion_pointer=pin(q),final_commit_and_live_remote_verification_pending_at_snapshot=True,goal_tool_is_authoritative=True)
f['current_goal'].update(scope='Six-campaign scope achieved and independently reviewed. Final commit/push/live-remote check and goal tool are external to this immutable snapshot;434 remains unopened and requires new authorization.',goal_scope_achieved=True)
p.write_text(json.dumps(f,indent=2)+'\n')
roadmap=ROOT/'global-relation-complex-roadmap.md'
with roadmap.open('a')as handle:
 handle.write('\n### Theory428–433 completed research scope\n\nAll six campaign closures and the independent aggregate review are complete; see `theory428-433-batch-synthesis-v1.md`. The complete unopened successor is `planning/after-theory433/scope-v2.json`, including all persistent commitments and three late source-executed candidate questions. Standard fibre-product imports supply larger Prym donors, but the selected hyperelliptic CM19 factor is H1-incompatible with the old exceptional CM19 target. The complementary Prym and higher tensors remain open. These candidates and guards do not increase the frozen current atlas/service counts. Final commit/push and authoritative goal completion are checked by the enclosing session.\n')
print(json.dumps(dict(status='ROOT-BATCH-SCOPE-ACHIEVED',completion=m,synthesis=pin('theory428-433-batch-synthesis-v1.md')),indent=2))
