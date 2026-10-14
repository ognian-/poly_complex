"""Additive native receipt/schema repair; no command or mathematical replay."""
from pathlib import Path
import copy,gzip,importlib.util,json,sys
from independent_runtime_review_v1 import ROOT,D,read,pin,need
def save(p,x):
 p=D/p;b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode();p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():need(p.read_bytes()==b,'immutable '+str(p))
 else:p.write_bytes(b)
 return pin(p)
def module(name,p):
 spec=importlib.util.spec_from_file_location(name,ROOT/p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
if __name__=='__main__':
 oldseal=read(D/'seal-v1.json')
 for r in oldseal['artifacts']+oldseal['inputs']:need(pin(r['path'])==r,'old seal changed '+r['path'])
 oldnative=read(D/'native-api-review-v1.json');n=copy.deepcopy(oldnative);oldref=pin(D/'native-api-review-v1.json');receiptrefs=[]
 for i,p in enumerate(n['native_execution_probes']):
  # Check the existing recorded stdout before projecting the receipt envelope.
  raw=gzip.decompress((ROOT/p['stdout']['path']).read_bytes());o=json.loads(raw);v=o['result']['result']
  need(o['automatic_promotions']==0 and o['atlas_mutated']is False,'original authority');need(v['status']==p['result_status']and v['checker_calls']==p['actual_checker_calls']and len(v['partial_constructions'])==p['partial_construction_count'],'recorded result differs')
  need(p['exit_code']==p['expected_exit_code']==0 and p['passed']is True,'original exit')
  rec=dict(schema='Theory412NativeProcessReceipt-v1',automatic_promotions=0,command=p['command'],exit_code=p['exit_code'],elapsed_seconds=p['elapsed_seconds'],stdout=p['stdout'],stderr=p['stderr'],inputs=p['inputs'],recorded_result_status=p['result_status'],actual_checker_calls=p['actual_checker_calls'],derived_from_recorded_execution=True,new_execution_performed=False,original_inline_probe=dict(manifest=oldref,json_pointer='/native_execution_probes/'+str(i)),scope='Receipt envelope projected from the exact sealed original process record. No new process, timing, output or outcome is asserted.')
  p['receipt']=save('native/'+p['id']+'-receipt-v1.json',rec);receiptrefs.append(p['receipt'])
 n.update(schema='Theory412NativeAPIReview-v1',previous_revision=oldref,original_schema=oldnative['schema'],compatibility_only_revision=True,arithmetic_or_execution_changed=False,new_execution_performed=False,receipt_projection='Four exact original inline process records are additionally available as pinned receipt envelopes. All inline values and stdout/stderr pins remain unchanged.')
 nr=save('native-api-review-v2.json',n)
 scope=read(D/'trajectory/scope-qualification-v1.json');need(scope['native_api_review']==oldref,'old scope role');scope.update(native_api_review=nr,previous_revision=pin(D/'trajectory/scope-qualification-v1.json'));sr=save('trajectory/scope-qualification-v2.json',scope)
 qual=read(D/'trajectory/publication-qualification-v1.json');qual.update(scope_qualification=sr,previous_revision=pin(D/'trajectory/publication-qualification-v1.json'));qr=save('trajectory/publication-qualification-v2.json',qual)
 rv=read(D/'review-v1.json');rv.update(previous_revision=pin(D/'review-v1.json'),native_api_review=nr,compatibility_only_revision=True,arithmetic_or_execution_changed=False);rr=save('review-v2.json',rv)
 oldmap=read(D/'publication-role-map-v1.json');roles=copy.deepcopy(oldmap['roles']);roles.update(native=nr,scope=sr,qualification=qr,runtime=rr)
 rootref=pin(ROOT/oldmap['root_contracts_role']);prospective=dict(roles=dict(roles,root_contracts=rootref))
 bridgepath='campaign-code/theory412/publication-prep/publication_evidence_v1.py';bridge=module('actual_publication_evidence_repair',bridgepath)
 need(bridge.ADOPTION=='campaign-code/theory412/root/publication-evidence-adoption-v2.json','Wait for root-authorized explicit adoption constant migration')
 sys.path.insert(0,str(ROOT/'campaign-code/theory412/publication-prep'));context=module('actual_campaign_context_repair','campaign-code/theory412/publication-prep/campaign_context_v1.py');capture=context.load_capture(ROOT)
 services=bridge.service_contract_bridge(read,pin,prospective,rv,rootref)
 native=bridge.native_bridge(read,pin,prospective,rv,n,capture)
 trajectory,counts,tcheck=bridge.trajectory_publication_view(read,pin,prospective)
 # Original service and trace evidence must remain byte-identical across routing repair.
 for role in ['reviewed_contracts','evaluation','canonical','model_card']:need(roles[role]==oldmap['roles'][role],'unchanged role '+role)
 check=save('native-publication-compatibility-check-v1.json',dict(schema='Theory412NativePublicationCompatibilityCheck-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,implementation=pin(bridgepath),campaign_context_implementation=pin('campaign-code/theory412/publication-prep/campaign_context_v1.py'),capture=pin('campaign-code/theory412/publication-engineering/opening-capture-advisory-v1.json'),prospective_roles=prospective['roles'],service_contract_bridge=services,native_bridge=native,trajectory_publication_view=tcheck,qualified_native_counts=counts,scope='The actual repository service, native and full trajectory bridges were called against the prospective v2 role set and already root-adjudicated unchanged contracts. load_adoption was not forged or bypassed for publication; a new root adoption is still required.',new_executions=0,new_mathematical_authority=False))
 repair=save('native-publication-compatibility-repair-v1.json',dict(schema='Theory412NativePublicationCompatibilityRepair-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,previous_seal=pin(D/'seal-v1.json'),previous_role_map=pin(D/'publication-role-map-v1.json'),native_before=oldref,native_after=nr,runtime_before=oldmap['roles']['runtime'],runtime_after=rr,scope_before=oldmap['roles']['scope'],scope_after=sr,qualification_before=oldmap['roles']['qualification'],qualification_after=qr,receipt_envelopes=receiptrefs,bridge_check=check,all_original_bytes_preserved=True,new_execution_performed=False,arithmetic_or_execution_changed=False,mathematical_authority_changed=False,correction='The prior native packet used a reviewer-specific schema and inline process records. The actual publication bridge requires Theory412NativeAPIReview-v1 and pinned receipt envelopes. v2 supplies exactly that compatibility view without changing any old evidence, service, output, timing, count or mathematical conclusion.'))
 rolemap=dict(oldmap,roles=roles,previous_revision=pin(D/'publication-role-map-v1.json'),qualification=repair,compatibility_only_revision=True,arithmetic_or_execution_changed=False);mr=save('publication-role-map-v2.json',rolemap)
 adv=read(D/'advisory-review-v1.json');adv.update(previous_revision=pin(D/'advisory-review-v1.json'),native_api_review=nr,operative_publication_roles=mr,compatibility_repair=repair,publication_role_map_emitted_separately=False);save('advisory-review-v2.json',adv)
 oldpaths={r['path']for r in oldseal['artifacts']}|{str((D/'seal-v1.json').relative_to(ROOT))};newfiles=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and str(p.relative_to(ROOT))not in oldpaths and p.suffix!='.pyc'and p.name!='seal-v2.json']
 for r in oldseal['artifacts']+oldseal['inputs']:need(pin(r['path'])==r,'old evidence changed after repair')
 save('seal-v2.json',dict(schema='Theory412IndependentRuntimeReviewSupplementSeal-v1',status='SEALED-PASS-COMPATIBILITY-REPAIR',automatic_promotions=0,root_adjudicated=False,previous_seal=pin(D/'seal-v1.json'),artifacts=newfiles,artifact_count=len(newfiles),inputs=[pin(bridgepath),pin('campaign-code/theory412/publication-prep/campaign_context_v1.py'),rootref],operative_role_map=mr,compatibility_repair=repair,new_executions=0,old_artifacts_preserved=True,root_files_mutated=False,atlas_mutated=False))
 for name in ['native-api-review-v2.json','review-v2.json','publication-role-map-v2.json','advisory-review-v2.json','seal-v2.json']:print(json.dumps(pin(D/name)))
 print('PASS actual service/native/full trajectory bridges; no new executions')
