"""Pure dispatch/admission boundary tests; subprocess mathematics is separate."""
from pathlib import Path
import copy,importlib.util,json,sys,types
D=Path(__file__).resolve().parent;R=D.parents[4]
def load(path,name):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
policy=load(D/'policy_bound_search_415_v2.py','proposal_policy415');router=load(R/'campaign-code/theory415/runtime/current_atlas_search_415.py','test_router415')
doc=json.loads((R/'campaign-code/theory415/runtime/native/candidate-admission-v1.json').read_bytes())
base=dict(configuration='explicit-fixture-config.json',qualified_entrypoint=dict(path=policy.QUALIFIED_ENTRYPOINT),launcher_sha256='literal-fixture-launcher-pin')
policy.verify=lambda directory:copy.deepcopy(base)
live_calls=[]
def live(configuration):live_calls.append(configuration);return router,copy.deepcopy(doc)
policy.live_native_binding=live
calls=[]
original_run=policy.subprocess.run
def fake_run(command,**kwargs):
 if 'cwd'not in kwargs:return original_run(command,**kwargs)
 calls.append(dict(command=command,cwd=str(kwargs['cwd']),stdin=kwargs.get('input')))
 return types.SimpleNamespace(returncode=0,stdout=json.dumps(dict(result={})),stderr='')
policy.subprocess.run=fake_run
controls=[]
def reject(label,args):
 before=len(calls)
 try:policy.run(R/'irrelevant-view',args)
 except(ValueError,TypeError,KeyError):controls.append(label);assert len(calls)==before;return
 raise AssertionError('Unexpected acceptance '+label)
for prefix in ['--c','--co','--con','--conf','--confi','--config']:
 reject(prefix,['--',prefix,'other-config.json','info']);reject(prefix+'=',['--',prefix+'=other-config.json','info'])
inputs=R/'campaign-code/theory415/runtime/native'
native=['native','--given',str(inputs/'public-ready-given-v1.json'),'--request',str(inputs/'public-ready-request-v1.json')]
packet,code=policy.run(R/'irrelevant-view',native)
assert packet['execution_route']=='RecorderPrincipal415-live-current-policy'and packet['execution_cwd']==str(R)
assert calls[-1]['command'][:4]==[policy.SYSTEM_PYTHON,'-I','-B',policy.QUALIFIED_ENTRYPOINT]and len(live_calls)==2
packet,code=policy.run(R/'irrelevant-view',['info']);assert calls[-1]['command'][:2]==['./'+policy.LAUNCHER,policy.INHERITED_ENTRYPOINT]
assert packet['result']['result']['native_recorder_principal_extension']['current_entrypoint_rule_union']==432
assert packet['execution_route']=='Source-Euler389-historical-policy-view'and len(live_calls)==4
packet,code=policy.run(R/'irrelevant-view',['interfaces','--output-sort',router.OUTPUT,'--given',str(inputs/'public-ready-given-v1.json')]);assert packet['execution_route'].startswith('Recorder')
packet,code=policy.run(R/'irrelevant-view',['interfaces','--output-sort','DirichletInterval388','--given',str(inputs/'public-ready-given-v1.json')]);assert packet['execution_route'].startswith('Source')
oldlive=policy.live_native_binding
policy.live_native_binding=lambda configuration:(_ for _ in()).throw(ValueError('changed or missing live native admission'))
reject('live-admission-checked-before-inherited',['info']);policy.live_native_binding=oldlive
oldsha=policy.SYSTEM_PYTHON_SHA256;policy.SYSTEM_PYTHON_SHA256='0'*64
reject('wrong-pinned-native-interpreter',native);policy.SYSTEM_PYTHON_SHA256=oldsha
count=[0]
def changed_live(configuration):
 count[0]+=1;out=copy.deepcopy(doc)
 if count[0]%2==0:out['rules']=['changed']
 return router,out
policy.live_native_binding=changed_live
try:policy.run(R/'irrelevant-view',['info'])
except ValueError:controls.append('live-admission-checked-after-inherited')
else:raise AssertionError('After-admission change accepted')
print(json.dumps(dict(schema='Theory415PolicyDispatchGuardTests-v1',status='PASS-ADVISORY',hostile_controls=controls,simulated_child_calls=len(calls),simulation_not_public_execution=True,actual_parser_used=True,actual_native_interpreter_identity_checked=True,automatic_promotions=0),indent=2))
