"""Root final installed receipt and actual373 metadata preparation; no owner imports."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json
import runpy
import sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
OWN=ROOT/'campaign-code/theory368/postchange'
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def save(p,v):
 with Path(p).open('x') as f:json.dump(v,f,sort_keys=True,indent=2,ensure_ascii=False);f.write('\n')
def require(t,m):
 if not t:raise ValueError(m)
pre=read(OWN/'current-runtime-output-v1/operator/installed-search-checks-preliminary.json')
op_path=OWN/'current-runtime-output-v1/operator/receipt.json';op=read(op_path)
require(op['status']=='PASS' and op['request_count']==15 and op['all_actual_owners_closed'] is True and op['actual_instance_closed'] is True,'Actual closed operator required')
require(op['failure'] is None and op['pending_request_ids']==[] and op['uncaptured_branches']==0 and op['unexpected_error_branches']==[],'Incomplete operator')
require(op['native_rule_count']==427 and op['native_interface_count']==439 and op['native_checker_calls']==op['native_constructor_calls']==op['automatic_promotions']==0,'Operator authority changed')
goal=OWN/'root-current-runtime-expected-goals-v1.json';ready=OWN/'root-installed-candidate-ready-v3.json';driver=OWN/'root_current_owner_controls_v3.py'
controls=[]
for kind in ['legacy-guard','snapshot-method','external-path','historical-inventory','source-code']:
 p=OWN/'current-runtime-output-v1'/('hostile-'+kind)/'receipt.json';r=read(p)
 require(r['schema']=='Theory368InstalledFreshOwnerHostile-v1' and r['kind']==kind and r['status']=='PASS','Actual hostile incomplete:'+kind)
 require(all(r[k] is True for k in ['restored_exactly','owner_failed','snapshot_poisoned','owner_closed']),'Incomplete hostile restoration/close:'+kind)
 require(r['first_rejection']['type']==r['restoration_rejection']['type']=='SnapshotRejected' and r['native_rules']==427 and r['native_interfaces']==439 and r['native_checker_calls']==r['full_questions_after_mutation']==r['automatic_promotions']==0,'Missing exact mutation guard:'+kind)
 require(r['goal']==pin(goal) and r['code']==pin(driver),'Unbound hostile:'+kind)
 freeze=p.parent/'freeze.json';fr=read(freeze);require(fr['goal']==pin(goal) and fr['code']==pin(driver) and fr['readiness']==pin(ready),'Unbound hostile freeze:'+kind)
 controls.append(dict(kind=kind,receipt=pin(p),freeze=pin(freeze)))
for ref in pre['evidence']:
 require(pin(ROOT/ref['path'])==ref,'Changed actual installed evidence')
final=deepcopy(pre);final.update(schema='Theory368RootFinalActualInstalledSearchChecks-v1',adjudicated_by='root',status='PASS',hostile_controls_completed=True,fresh_hostile_owner_count=5,all_actual_owners_closed=True,actual_operator=pin(op_path),fresh_hostile_controls=controls,root_compatibility_only_admissions=[pin(OWN/'root-readiness-pin-compatibility-admission-v1.json'),pin(OWN/'root-interpreter-AST-compatibility-admission-v1.json')],preliminary_receipt=pin(OWN/'current-runtime-output-v1/operator/installed-search-checks-preliminary.json'),root_finalizer_code=pin(__file__))
final['evidence'] += [c[k] for c in controls for k in ['receipt','freeze']]
final['default_activation_authorized']=False
finalpath=OWN/'root-final-actual-installed-search-checks-v1.json';save(finalpath,final)
C=runpy.run_path(str(OWN/'current-watch-draft-common-v3.py'))
require(C['definition_spec']()==read(OWN/'current-watch-draft-public-definitions-v5.json'),'Original system-Python public AST changed')
inp=dict(schema='Theory368PostpublicationMetadataInputs-v1',adjudicated_by='root',automatic_promotions=0,actual_receipts_verified_for_preparation=True,old_complete_Source293=pin(ROOT/'campaign-code/theory368/scope-design/runs/full-source-v1/receipt.json'),configuration=pin(ROOT/'theory368-search-current-v1.json'),root_scientific_adjudication=op['root_scientific_adjudication'],publication=op['publication'],installed_search=pin(finalpath),closed_current_operator=pin(op_path),expected_complete_metadata_index_digest=op['complete_metadata_index_digest'],existing_closed_warm_cache=op['existing_closed_warm_cache'],additional_metadata_portfolio=pin(OWN/'root-current-additional-metadata-portfolio-v1.json'),required_supplement_direction_count=4)
ip=OWN/'root-actual-current-watch-inputs-v1.json';save(ip,inp)
P=runpy.run_path(str(OWN/'current-watch-draft-prepare-v5.py'));P['prepare'](str(ip),'root-actual-v1')
rt=OWN/'current-watch-draft-ready-template-root-actual-v1.json';rr=read(rt);plan=read(ROOT/rr['plan']['path'])
require(plan['total_request_count']==373 and plan['query_limit']==373 and plan['display_cap']==4 and plan['native_checker_budget']==0,'Watch inventory/budget changed')
require(read(ROOT/plan['public_definition_spec']['path'])==read(OWN/'current-watch-draft-public-definitions-v5.json'),'Prepared original AST changed')
rr.update(authorized_by='/root',root_reviewed=True,exact_function_AST_closure_reviewed=True,current_closed_owner_and_cache_witnesses_reviewed=True,arm_execution_authorized=True,root_review=dict(actual_15query_operator_closed=True,actual_5fresh_hostiles_closed=True,manual_receiver_local_promotion_boundary=True,automatic_promotions=0),root_preparation=pin(__file__))
rp=OWN/'root-actual-current-watch-ready-v1.json';save(rp,rr)
print(json.dumps(dict(status='ACTUAL-READY',installed=pin(finalpath),inputs=pin(ip),ready=pin(rp),planned_metadata_requests=373,Source_calls=0)))
