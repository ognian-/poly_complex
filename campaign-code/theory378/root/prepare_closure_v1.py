from pathlib import Path
import json,hashlib,subprocess
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(p,d):
 b=(json.dumps(d,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
assert read('theory378-validation-v1.json')['status']=='PASS-WITH-EXPLICIT-GUARDS'
commits=subprocess.check_output(['git','log','-4','--format=%H'],cwd=R,text=True).splitlines()
assert commits[0]=='ab2599ef38d514b2b923c382ed98a64c2640deff'
cl=put('theory378-closure-v1.json',dict(schema='Theory378CampaignClosureGate-v1',status='Validated scope complete by enclosing synthesis commit; actual clean observation still required',adjudicated_by='root',validation=pin('theory378-validation-v1.json'),full_successor=pin('planning/after-theory378/scope-v2.json'),successor_instructions=pin('next-campaign-after-theory378.md'),synthesis=pin('theory378-synthesis-v1.md'),semantic_phase_commits=list(reversed(commits)),all_broad_original_parents_pending=True,complete_by_enclosing_synthesis_commit=True,actual_commit_and_clean_check_pending=True,automatic_promotions=0))
m=read('discovery-frontier/manifest-v36.json');m.update(schema='ResearchFrontierManifest-v37',parent_manifest=pin('discovery-frontier/manifest-v36.json'),status='Validated Theory378 closure; actual synthesis commit and clean observation pending',closure=cl,complete_campaign_claimed=False,closure_validation=pin('theory378-validation-v1.json'))
mr=put('discovery-frontier/manifest-v37.json',m)
p=read('research-frontier-current.json');p.update(frontier_manifest=mr,campaign_closure=cl,current_validation=pin('theory378-validation-v1.json'),current_synthesis=pin('theory378-synthesis-v1.md'),active_campaign_status='validated-awaiting-clean-closure',status='Theory378 scope validated and full successor conserved; enclosing synthesis commit and actual clean observation finish the campaign.',next_campaign_opened=False,goal_scope_achieved=False,goal_complete=False)
(R/'research-frontier-current.json').write_text(json.dumps(p,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='CLOSURE-READY',closure=cl)))
