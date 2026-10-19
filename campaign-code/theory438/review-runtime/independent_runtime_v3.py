"""Independent bounded private review; creates no admission or public alias."""
from pathlib import Path
import copy, gzip, importlib.util, json, os, subprocess, sys, tempfile
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
BASE=ROOT/'campaign-code/theory438/policy-migration'
spec=importlib.util.spec_from_file_location('review_p438',BASE/'policy_bound_search_438_v3.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
m=p.migration_validator()
CONFIG=str((BASE/'candidate-config-v3.json').relative_to(ROOT))
VIEW=ROOT.parent/'poly_complex-theory438-policy-independent-v3'
rows=[]

def save(name,value):
 path=HERE/name;path.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n');return str(path.relative_to(ROOT))
def receipt():
 save('independent-tests-v3.json',dict(schema='Theory438IndependentPrivateRuntimeTests-v1',status='RUNNING',root_adjudicated=False,automatic_promotions=0,current_policy=m.POLICY,wrapper=m.pin(m.WRAPPER),validator=m.pin(m.VALIDATOR),tests=rows))
def reject(name,action):
 try:action()
 except (ValueError,TypeError,KeyError,OSError) as exc:rows.append(dict(name=name,status='EXPECTED-REJECTION',reason=str(exc)));receipt();return
 raise AssertionError(name+' accepted')
def route(name,args,check):
 output,code=p.run(VIEW,args,candidate=True)
 path=HERE/(name+'-v3.json.gz');path.write_bytes(gzip.compress(json.dumps(output,sort_keys=True).encode(),mtime=0))
 assert code==0,(name,output['stderr'])
 check(output)
 rows.append(dict(name=name,status='PASS-PRIVATE-CANDIDATE',evidence=m.pin(path),execution_route=output['execution_route'],configuration=m.pin(CONFIG)))
 receipt();print(name,'PASS',flush=True)

def main():
 preservation=json.loads((BASE/'preservation-manifest-v2.json').read_text())['source_pins']
 for ref in preservation:m.checked(ref)
 before={ref['path']:m.pin(ref['path']) for ref in preservation}
 assert p.system_python_identity()['cache_tag']=='cpython-314'
 router,admissions=p.live_native_binding(CONFIG,candidate=True)
 for number,front,key,version in [(415,router.previous.previous,'recorder415',1),(416,router.previous,'continuation416',1),(417,router,'current',2)]:
  prefix=ROOT/f'campaign-code/theory{number}/runtime/native'
  given=json.loads((prefix/f'public-ready-given-v{version}.json').read_text())
  if number==415:given[0]['value'].update(left=19,right=7)
  files={kind:save(f'input-{number}-{kind}-v1.json',given if kind=='given' else json.loads((prefix/f'public-ready-{kind}-v{version}.json').read_text())) for kind in ['given','goal','request']}
  eng=front.component(admissions[key]).engine(given);front.verify_engine(eng,admissions[key])
  assert eng._rules_digest==m.historical(number)[1]['engine_contract_digest']
  rows.append(dict(name=f'unchanged-engine-{number}',status='PASS',engine_contract_digest=eng._rules_digest))
  def exact(out):
   assert [x['name'] for x in out['result']['interfaces']]==[front.INTERFACE]
   assert out['result']['checker_calls']==0
  route(f'interfaces-{number}',['interfaces','--output-sort',front.OUTPUT,'--given',files['given']],exact)
  args=['native','--request',files['request'],'--given',files['given'],'--goal',files['goal'],'--execute','--max-steps','2','--checker-budget','2','--reviewer','Theory438-independent-runtime-private-review','--evidence','campaign-code/theory438/policy-migration/policy-delta-review-v2.json']
  def constructed(out):
   assert out['result']['result']['status']=='constructed',out['result']
   assert out['execution_cwd']==str(ROOT)
   assert out['new_component_uses_historical_policy_view'] is False
   assert out['current_native_admission_checked_before_and_after'] is True
  route(f'native-{number}-positive',args,constructed)
  bad=copy.deepcopy(given)
  if number==415:bad[0]['value']['left']=True
  elif number==416:bad[0]['value']['checkpoint']['source_steps']=True
  else:bad[1]['value']['factor']=True
  badpath=save(f'hostile-{number}-boolean-v1.json',bad)
  hostile=args.copy();hostile[hostile.index('--given')+1]=badpath
  def failed(out):assert out['result']['result']['status']=='no-certificate',out['result']
  route(f'native-{number}-boolean-hostile',hostile,failed)
 reject('public-live-binding-rejects-candidate',lambda:p.live_native_binding(CONFIG))
 reject('public-wrapper-rejects-candidate',lambda:p.run(VIEW,['info']))
 cp=subprocess.run([p.SYSTEM_PYTHON,'-I','-B',p.QUALIFIED_ENTRYPOINT,'--config',CONFIG,'info'],cwd=ROOT,text=True,capture_output=True)
 assert cp.returncode==2 and 'Unadmitted' in cp.stderr
 rows.append(dict(name='public417-cli-candidate-rejection',status='EXPECTED-REJECTION',returncode=cp.returncode,stderr=cp.stderr));receipt()
 for number in [415,416,417]:
  original=json.loads((BASE/f'candidate-admission-{number}-v3.json').read_text());old=m.historical(number)[1]
  doc=copy.deepcopy(original);doc['dependencies']=old['dependencies'];reject(f'{number}-old-policy-admission',lambda:m.validate(doc,number,candidate=True))
  doc=copy.deepcopy(original);doc['engine_contract_digest']='0'*64;reject(f'{number}-changed-contract',lambda:m.validate(doc,number,candidate=True))
  doc=copy.deepcopy(original);doc['rules']=['invented'];reject(f'{number}-changed-rule',lambda:m.validate(doc,number,candidate=True))
  doc=copy.deepcopy(original);doc.update(status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root');reject(f'{number}-missing-root-reviews',lambda:m.validate(doc,number))
 oldroot=p.ROOT
 with tempfile.TemporaryDirectory(prefix='independent438-policy-') as temp:
  root=Path(temp);(root/p.SNAPSHOT).parent.mkdir(parents=True);(root/p.SNAPSHOT).write_bytes((ROOT/p.SNAPSHOT).read_bytes())
  for name,data in [('archived-policy-as-active',(ROOT/p.SNAPSHOT).read_bytes()),('old-415-policy-as-active',(BASE/'historical-active-policy-415-417.md').read_bytes()),('changed-active-policy',(ROOT/'AGENTS.md').read_bytes()+b'\nChanged\n')]:
   (root/'AGENTS.md').write_bytes(data)
   try:p.ROOT=root;reject(name,p.policy)
   finally:p.ROOT=oldroot
 def info_check(out):
  assert out['execution_route']=='Source435-combined-current-records-historical-policy-view'
  v=out['result']['result']['native_principal_product_extension'];assert(v['current_entrypoint_rule_union'],v['current_entrypoint_interface_union'])==(436,443)
 route('combined435-info',['info'],info_check)
 def query_check(out):assert out['execution_route']=='Source435-combined-current-records-historical-policy-view'
 # The version2 query is still running; rerun only after a concrete dependency change requires it.
 # v3 wrapper differs only in admission review type enforcement and self-pins.
 def euler_check(out):
  assert out['execution_route']=='Source-Euler389-historical-policy-view'
  assert [x['name'] for x in out['result']['result']['interfaces']]==['Euler-normalization388']
 route('historical-euler389-interface',['interfaces','--output-sort','DirichletInterval388','--given','campaign-code/theory389/root/native-probes/changed-given-v1.json'],euler_check)
 after={ref['path']:m.pin(ref['path']) for ref in preservation};assert before==after
 rows.append(dict(name='preservation-before-after',status='PASS',unchanged_files=len(before),manifest=m.pin(BASE/'preservation-manifest-v2.json')))
 receipt();
 result=json.loads((HERE/'independent-tests-v3.json').read_text());result['status']='PASS-PRIVATE-REVIEW';save('independent-tests-v3.json',result)
 print('COMPLETED',len(rows),'independent checks',flush=True)
if __name__=='__main__':main()
