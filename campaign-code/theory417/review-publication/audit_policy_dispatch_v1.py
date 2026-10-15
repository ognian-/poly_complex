#!/usr/bin/env python3
"""Actual installed policy/parser dispatch checks; no execution route inferred."""
from pathlib import Path
from hashlib import sha256
import sys,json,io,importlib.util
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/'apoly'))
import current_atlas_search_417 as router
import policy_bound_search_417 as wrapper
checks=[]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def dispatch(argv,request=None):
 old=sys.stdin;sys.stdin=io.StringIO(request or '')
 try:return wrapper.dispatch_request(router,argv)
 finally:sys.stdin=old
for generation,interface,sort in [(417,router.INTERFACE,router.OUTPUT),(416,router.previous.INTERFACE,router.previous.OUTPUT),(415,router.previous.previous.INTERFACE,router.previous.previous.OUTPUT)]:
 request=json.dumps(dict(interface=interface))
 result=dispatch(['native','--request','-','--given','UNOPENED'],request)
 assert result==('native',True,request),result
 checks.append(dict(name=str(generation)+' actual native stdin dispatch and complete byte preservation',passed=True))
 result=dispatch(['interfaces','--given','UNOPENED','--output-sort',sort])
 assert result==('interfaces',True,None),result
 checks.append(dict(name=str(generation)+' actual output-sort discovery dispatch',passed=True))
for name,argv,request in [('unrecognized interface',['native','--request','-','--given','UNOPENED'],json.dumps(dict(interface='unknown'))),('historical Source interface',['interfaces','--given','UNOPENED','--output-sort','unknown'],None),('inherited info',['info'],None)]:
 result=dispatch(argv,request);assert result[1]is False;checks.append(dict(name=name+' delegates to historical route',passed=True))
for name,argv,request in [('multiple stdin paths',['native','--request','-','--given','-'],'{}'),('duplicate request keys',['native','--request','-','--given','UNOPENED'],'{"interface":"x","interface":"y"}'),('nonfinite request',['native','--request','-','--given','UNOPENED'],'{"interface":NaN}')]:
 try:dispatch(argv,request)
 except(ValueError,TypeError,KeyError)as e:checks.append(dict(name=name,expected='reject',passed=True,error=str(e)))
 else:raise AssertionError('hostile accepted: '+name)
assert (R/'apoly/policy_bound_search_417.py').read_bytes()==(R/D/'publication-engineering/policy_bound_search_417.py').read_bytes()
identity=wrapper.system_python_identity()
r=dict(schema='Theory417IndependentInstalledPolicyDispatchReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,installed_wrapper=pin('apoly/policy_bound_search_417.py'),reviewed_candidate=pin(D+'publication-engineering/policy_bound_search_417.py'),installed_frontend=pin('apoly/current_atlas_search_417.py'),audit_program=pin(O+'audit_policy_dispatch_v1.py'),checks=checks,pinned_interpreter=identity,actual_public_execution_performed=False,scope='Real installed417/416/415 parser delegation and stdin preservation only. Full policy preparation, snapshot verification and actual native/public execution remain separate root receipts.',substantive_research_effort=0,protected_paper_to_execution_effort=0)
(R/O/'policy-dispatch-review-v1.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=r['status'],checks=len(checks))))
