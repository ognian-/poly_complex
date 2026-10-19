"""Isolated wrapper hostile response tests; no production artifact mutation."""
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace
from unittest.mock import patch
import importlib.util,json,copy
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
P=ROOT/'campaign-code/theory440/runtime/publication';W=P/'services/checked_services_v1.py'
def load(p,name):
 spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
m=load(W,'independent_wrapper_contract')
spec=json.loads(m.SPEC.read_text());binding=json.loads((P/'service-bindings-v1.json').read_text());cases=[]
actual=m.SPEC.read_bytes();template=(P/'services/checked_services_template_v1.py').read_text()
assert W.read_text()==template.replace("SPEC_SHA256 = 'UNBOUND-UNTIL-RECEIVER-SPECIFICATIONS-ARE-FROZEN'","SPEC_SHA256 = '"+sha256(actual).hexdigest()+"'")
assert set(spec['services'])=={x['id']for x in binding['services']}
for row in binding['services']:
 s=spec['services'][row['id']]
 for key in ['input_schema','child_output_schema','required_input_keys','arguments','output_file']:
  assert s[key]==row[key]
 assert s['child']['path']==row['child'] and [x['path']for x in s['dependencies']]==row['dependency_paths']
 for ref in [s['child'],*s['dependencies']]:m.verify(ref)
sid='t440-k3-finite-count-checked-v1';request=ROOT/'campaign-code/theory440/root/k3/inputs/positive.json'
actual_run=json.loads((HERE/'actual-service-runs'/f'{sid}--positive--positive-stdout.json').read_text())
child=actual_run['child_output'];fixture=HERE/'wrapper-isolated-spec.json'
def case(name,*,mutate=None,code=0,alter_spec=None,alter_during=False,expected=False):
 body=copy.deepcopy(spec)
 if alter_spec:alter_spec(body)
 fixture.write_text(json.dumps(body));m.SPEC=fixture;m.SPEC_SHA256=sha256(fixture.read_bytes()).hexdigest()
 value=copy.deepcopy(child)
 if mutate:mutate(value)
 process=SimpleNamespace(returncode=code,stdout=json.dumps(value).encode(),stderr=b'')
 def fake(*a,**kw):
  if alter_during:fixture.write_bytes(fixture.read_bytes()+b' ')
  return process
 try:
  with patch.object(m.subprocess,'run',fake):out,exitcode=m.execute(sid,request)
 except (ValueError,TypeError,KeyError,OSError)as e:
  assert not expected,(name,str(e));cases.append({'case':name,'status':'REJECTED','reason':str(e)});return
 assert expected and exitcode==0,(name,out);cases.append({'case':name,'status':'PASS'})
case('mocked-valid-response',expected=True)
case('child-authority-bool',mutate=lambda x:x.update(automatic_promotions=False))
case('child-authority-one',mutate=lambda x:x.update(automatic_promotions=1))
case('child-status',mutate=lambda x:x.update(status='reviewed'))
case('child-schema',mutate=lambda x:x.update(schema='wrong'))
case('child-accepted-int',mutate=lambda x:x.update(accepted=1))
case('child-unknown-exit',code=1)
case('child-exit-response-mismatch',code=2)
case('changed-spec-during-execution',alter_during=True)
case('changed-child-pin',alter_spec=lambda s:s['services'][sid]['child'].update(bytes=0))
case('changed-dependency-pin',alter_spec=lambda s:s['services'][sid]['dependencies'][0].update(bytes=0))
case('path-traversal',alter_spec=lambda s:s['services'][sid]['dependencies'][0].update(path='../run-python.sh'))
case('wrong-input-placeholder',alter_spec=lambda s:s['services'][sid].update(arguments=['--input','bad']))
case('wrong-output-placeholder',alter_spec=lambda s:s['services'][sid].update(output_file=True))
case('unknown-output-channel',alter_spec=lambda s:s['services'][sid].update(child_success_channel='file'))
for name,raw in [('duplicate',b'{"a":1,"a":2}'),('nan',b'{"a":NaN}'),('infinite-exponent',b'{"a":1e999}')]:
 try:m.strict(raw)
 except ValueError as e:cases.append({'case':name,'status':'REJECTED','reason':str(e)})
 else:raise AssertionError(name)
fixture.unlink()
out={'schema':'Theory440WrapperContractReview-v1','status':'PASS','cases':cases,'bound_wrapper_matches_template_exactly':True,'bindings_match_generated_specifications':True,'scope':'isolated fake child-response and changed-pin controls; actual receiver calls recorded separately','automatic_promotions':0}
(HERE/'wrapper-contract-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','cases':len(cases)}))
