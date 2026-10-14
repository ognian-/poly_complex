import json,hashlib,subprocess
from pathlib import Path
R=Path('campaign-code/theory399-402/synthesis-review')
def load(p):return json.loads(Path(p).read_bytes())
def pin(p):
 b=Path(p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def check(p):
 q=pin(p['path']);assert q==p,(q,p);return q
rows=[]
for n,v in ((399,3),(400,3),(401,4)):
 nextn=n+1;fp=f'campaign-code/theory399-402/engineering/captures-v{v}/theory{nextn}/predecessor-final-verification-v1.json';f=load(fp)
 for k in ('actual_clean_receipt','validation','complete_successor','final_check_implementation'):check(f[k])
 assert f['status']=='PASS' and f['campaign_scope_achieved'] and f['clean_tree'] and f['head']==f['remote_head']==f['upstream_head']
 b=load(f'theory{nextn}-baseline.json');assert b['repository_commit']==f['head'];check(b['actual_predecessor_closure']);check(b['complete_predecessor_scope'])
 a=load(f['actual_clean_receipt']['path']);c=load(a['closure']['path']);val=load(f['validation']['path'])
 for p in (a['closure'],a['validation'],a['complete_successor'],c['synthesis'],c['validation'],c['full_successor']):check(p)
 # Documentary commits only: no old checker or mathematical computation replay.
 for h in (val['baseline_commit'],a['synthesis_commit']):
  assert subprocess.run(['git','merge-base','--is-ancestor',h,f['head']],timeout=10).returncode==0
 for path in (a['closure']['path'],f['actual_clean_receipt']['path']):
  assert subprocess.check_output(['git','show',f['head']+':'+path],timeout=10)==Path(path).read_bytes()
 rows.append({'campaign':n,'baseline':val['baseline_commit'],'synthesis_commit':a['synthesis_commit'],'documentary_final_head':f['head'],'final_capture':pin(fp),'actual_clean':pin(f['actual_clean_receipt']['path']),'synthesis':pin(c['synthesis']['path']),'validation':pin(f['validation']['path']),'next_baseline':pin(f'theory{nextn}-baseline.json'),'record_count':val['scoped_records'],'library':val['current_library'],'scoped_library':val['current_scoped'],'checked_services':val['checked_services_total'],'new_services':val['new_checked_services'],'local_closures':val['new_whole_binding_closures'],'pending_bindings':val['bindings'],'completed_bindings':val['completed_inputs'],'facets':val['facets'],'paper_effort':val['paper_execution_fraction'],'native_rules':val['native_rules'],'native_interfaces':val['native_interfaces']})
d={'schema':'Theory399402DocumentaryChainReview-v1','status':'PASS-399-401-DOCUMENTARY-CHAIN;402-FINAL-CLOSURE-PENDING','automatic_promotions':0,'mathematical_replays':0,'remote_contact_performed_by_this_audit':False,'authority':'Pins and historical commit ancestry checked against already captured live remote observations. No assertion that the current dirty402 publication tree is clean or that402 is closed.','campaigns':rows,'completed_first_three_totals':{'new_scoped_records':sum(x['record_count']for x in rows),'new_checked_services':sum(x['new_services']for x in rows),'new_exact_local_binding_closures':sum(x['local_closures']for x in rows)},'402_reviewed_inputs':[pin(p)for p in ['campaign-code/theory402/root/selected-records-input-v1.json','campaign-code/theory402/root/current-field-qualifications-v1.json','campaign-code/theory402/root/mathematical-adjudication-v1.md','campaign-code/theory402/review-integral/review-packet-v1.json','campaign-code/theory402/review-analytic-root/advisory-packet-v1.json','campaign-code/theory402/review-geometry/review-packet-v1.json','campaign-code/theory402/review-continuity/semantic-review-v1.md','campaign-code/theory402/review-continuity/exact-plane-binding-review-v1.json']]}
(R/'documentary-chain-review-v1.json').write_text(json.dumps(d,indent=2)+'\n');print(d['status'],d['completed_first_three_totals'])
