"""Exercise public CLI structure privately; fixture records confer no authority."""
from pathlib import Path
import importlib.util,json,gzip
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;BASE=ROOT/'campaign-code/theory438/policy-migration';FIX=HERE/'UNADMITTED-fixtures-v3'
s=importlib.util.spec_from_file_location('public_test_v3',BASE/'policy_bound_search_438_v3.py');p=importlib.util.module_from_spec(s);s.loader.exec_module(p);m=p.migration_validator();VIEW=ROOT.parent/'poly_complex-theory438-UNADMITTED-fixture-v3'
rows=[]
for n in [415,416,417]:
 args=['native','--request',str(HERE.relative_to(ROOT)/f'input-{n}-request-v1.json'),'--given',str(HERE.relative_to(ROOT)/f'input-{n}-given-v1.json'),'--goal',str(HERE.relative_to(ROOT)/f'input-{n}-goal-v1.json'),'--execute','--checker-budget','2','--max-steps','2','--reviewer','UNADMITTED-private-structural-review','--evidence','campaign-code/theory438/policy-migration/policy-delta-review-v2.json']
 out,code=p.run(VIEW,args)
 assert code==0,(n,out['stderr'])
 native=out['result']['result']['result'];assert native['status']=='constructed';assert native['checker_calls']==2
 value=native['certificate']['result']['value']
 if n in [415,416]:assert value['product']=={415:133,416:1357}[n]
 else:assert value['sort']=='OriginalProductPullback417' and value['factor']==1 and len(value['cycle_coefficients'])==352
 assert out['argv'][0]==p.SYSTEM_PYTHON and out['execution_cwd']==str(ROOT)
 path=HERE/f'UNADMITTED-public-native-{n}-v3.json.gz';path.write_bytes(gzip.compress(json.dumps(dict(unadmitted_private_fixture_only=True,public_authority=False,output=out),sort_keys=True).encode(),mtime=0))
 rows.append(dict(name=f'public-subprocess-native-{n}',status='PASS-UNADMITTED-PRIVATE-FIXTURE',evidence=m.pin(path)))
 print(n,'public structural PASS',flush=True)
# Runtime after-check rejection using an actual changed private fixture review file.
review=FIX/'root_admission.json';before=review.read_bytes();original_run=p.subprocess.run
changed=False

def mutate_after_execution(*args,**kwargs):
 global changed
 output=original_run(*args,**kwargs)
 # Restrict injection to the actual native subprocess (identity checks use subprocess.run internally too).
 command=args[0] if args else kwargs.get('args',[])
 if p.QUALIFIED_ENTRYPOINT in command:
  review.write_bytes(before+b'\n');changed=True
 return output
try:
 p.subprocess.run=mutate_after_execution
 try:p.run(VIEW,['interfaces','--output-sort','OriginalProductPullback417','--given',str(HERE.relative_to(ROOT)/'input-417-given-v1.json')])
 except ValueError as exc:
  assert changed and 'Changed migration dependency' in str(exc),str(exc)
  rows.append(dict(name='actual-private-review-mutated-between-before-after',status='EXPECTED-REJECTION',reason=str(exc),restored=True))
 else:raise AssertionError('Mutation not rejected')
finally:
 p.subprocess.run=original_run;review.write_bytes(before)
# The fixture bytes and the exact live binding must be restored.
p.live_native_binding(str((FIX/'configuration.json').relative_to(ROOT)))
output=dict(schema='Theory438IndependentPublicStructurePrivateTests-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,current_policy=m.POLICY,wrapper=m.pin(m.WRAPPER),validator=m.pin(m.VALIDATOR),tests=rows,qualification='Actual public parser/subprocess and runtime before-after checks using isolated UNADMITTED test fixtures only. No production root admission, current alias, or public authorization is supplied.')
(HERE/'public-structure-results-v3.json').write_text(json.dumps(output,sort_keys=True,indent=2)+'\n');print('PASS',len(rows),'private structural public checks',flush=True)
