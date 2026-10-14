from review_native_v1 import *
view=str(R.parent/'poly_complex-theory408-native-review-v1')
s=verify_suite()
plan=save('policy-view-plan-v2.json',dict(schema='Theory408FreshPolicyView-v2',directory=view,root_authorization='Root authorized required bounded generated sibling after wrapper rejected in-repository directory.',predecessor_attempt=pin(D/'outputs/policy-view-prepare-receipt-v1.json'),guard='View must be a distinct nonsymlink sibling; no bypass.',configuration=pin(CFG),actual_policy=pin('AGENTS.md'),before_execution=True,automatic_promotions=0))
r,value,error,receipt=invoke('policy-view-prepare-v2',['python3','-B',WRAPPER,'prepare','--directory',view,'--config',CFG])
need(receipt['exit_code']==0,'Fresh view refused '+error)
meta=save('policy-view-metadata-v2.json',value)
f=s['retained_source_inputs'];cmd=['python3','-B',WRAPPER,'run','--directory',view,'--','native','--given',f['given']['path'],'--request',f['request']['path'],'--goal',f['goal']['path'],'--execute','--reviewer','Theory408-native-runtime-review','--evidence',plan['path'],'--checker-budget','1','--max-steps','1']
r,value,error,receipt=invoke('retained-source-native-v2',cmd,timeout=180)
status='RESOURCE-STOP'if receipt['timed_out']else'PASS'if receipt['exit_code']==0 else'ROUTE-ERROR'
checks={}
if status=='PASS':
 need(value['schema']=='PolicyBoundSearchResult-v1'and value['returncode']==0 and value['historical_verifiers_unmodified']is True,'Policy route mismatch')
 z=value['result']['result']['result'];checks=dict(native_status=z['status'],checker_calls=z['checker_calls'])
save('retained-source-review-v1.json',dict(schema='Theory408RetainedSourceObservation-v1',status=status,automatic_promotions=0,preparation=meta,plan=plan,native_receipt=r,frozen_configuration=pin(CFG),view_directory=view,no_producer_absence_inferred=True,no_mathematical_obstruction_inferred=True,**checks))
