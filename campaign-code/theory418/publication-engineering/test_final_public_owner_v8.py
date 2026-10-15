from pathlib import Path
from hashlib import sha256
import json,sys,importlib.util,copy
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;D='campaign-code/theory418/'
sys.path.insert(0,str(E));sys.path.insert(0,str(R/D/'publication-prep'));p=E/'proposed-helpers-v8/publication-engineering/finish_campaign_v7.py';sp=importlib.util.spec_from_file_location('final_public_owner_test',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
a=m.load_adoption(m.read,m.pin);cap=m.load_capture();n=m.read(a['roles']['native']['path']);r=m.read(a['roles']['runtime']['path']);public=dict(m.expected_native_counts(a,m.read,m.pin,cap),automatic_promotions=0,local_PrincipalProduct417_supporting_engine_rules=24,local_PrincipalProduct417_supporting_engine_interfaces=33)
out=m.runtime_with_native_counts(r,n,public,cap,a);assert out['current_entrypoint_rule_union']==436 and out['current_entrypoint_interface_union']==443;assert m.PUBLIC==D+'review-publication-final/review-v1.json';assert 'supporting_engine_component'not in n
hostiles=[]
for name,changed_native,changed_public in [('changed-public-support-count',n,dict(public,local_PrincipalProduct417_supporting_engine_rules=25)),('fictitious418-component',dict(n,supporting_engine_component='PrincipalProduct418'),public),('unadmitted-native-addition',dict(n,new_native_rules=2),public)]:
 try:m.runtime_with_native_counts(r,changed_native,changed_public,cap,a)
 except Exception as e:hostiles.append(dict(name=name,rejected=True,error=str(e)));continue
 raise AssertionError(name)
v=dict(schema='Theory418FinalPublicOwnerValidation-v1',status='PASS-ADVISORY',implementation=m.pin(str(p.relative_to(R))),actual_native_input=a['roles']['native'],actual_inherited_native_input=n['inherited_native_review'],actual_root_evidence_adoption=m.pin(D+'root/publication-evidence-adoption-v1.json'),projected_supporting_engine='PrincipalProduct417',unchanged_supporting_counts=[24,33],synthetic_public_metadata_fixture=True,actual_postactivation_public_execution_required=True,hostiles=hostiles,raw_native_review_changed=False,root_adjudicated=False,automatic_promotions=0);(E/'final-public-owner-validation-v1.json').write_text(json.dumps(v,indent=2)+'\n');print(json.dumps({'status':v['status'],'hostiles':len(hostiles),'actual_native_review_checked':True}))
