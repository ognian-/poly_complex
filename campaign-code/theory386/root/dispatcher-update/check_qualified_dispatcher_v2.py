"""Synthetic boundary tests; no fixture is an admitted mathematical service."""
from pathlib import Path
from hashlib import sha256
import copy, importlib.util, json, tempfile, sys
R=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(R/"apoly"))
import checked_source_service_qualified as q
import checked_source_service as core
checks=[]
with tempfile.TemporaryDirectory(prefix='t386-qualified-dispatch-') as d:
 root=Path(d); core.ROOT=root
 def save(p,x):
  b=(json.dumps(x,sort_keys=True)+'\n').encode();(root/p).write_bytes(b)
  return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 def pin(p):
  b=(root/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 (root/'checker.py').write_text('import json\nprint(json.dumps(dict(schema="FixtureOutput-v1",reference="old",scalar=7,corner_ratio=2,automatic_promotions=0)))\n')
 row=dict(id='fixture',name='fixture',capability='checked-instance',native_source_port=False,automatic_promotions=0,max_input_bytes=1000,timeout_seconds=2,arguments=['--input','{input}'],implementation=pin('checker.py'),evidence=[],dependencies=[],environment='python',input_schema='FixtureInput-v1',output_schema='FixtureOutput-v1')
 h=sha256(core.canonical(row)).hexdigest()
 qualifier=dict(service_id='fixture',service_record_sha256=h,current_receiver_scope='Corner belongs only to changed depolarizing receiver; scalar retained.',affected_output_fields=['reference','corner_ratio'],historical_output_requires_qualification=True,original_cyclic_same_reference_claim_valid=False,evidence=[pin('checker.py')])
 qdoc=dict(schema='CheckedSourceReceiverQualifications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,qualifications=[qualifier])
 admission=dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,decisions=[dict(id='fixture',record_sha256=h)])
 manifest=dict(schema='CheckedSourceServiceRegistry-v2',services=[row],automatic_promotions=0,required_qualification_service_ids=['fixture'])
 def cfg(m=manifest,a=admission,qs=qdoc):
  m=copy.deepcopy(m);m['receiver_qualifications']=save('quals.json',qs)
  save('config.json',dict(checked_source_services=dict(manifest=save('manifest.json',m),admission=save('admission.json',a),automatic_promotions=0)))
  return root/'config.json'
 c=cfg(); rows,_,_,quals=q.load(c)
 result,code=core.execute(rows[0],dict(schema='FixtureInput-v1'))
 wrapped=q.qualify_result(result,quals['fixture'])
 assert code==0 and wrapped['output']['unchanged_scoped_fields']['scalar']==7
 assert 'reference' not in wrapped['output']['unchanged_scoped_fields']
 assert wrapped['output']['separately_scoped_receiver_fields']['reference']=='old'
 assert wrapped['historical_checker_output']==result['output']
 checks.append('real subprocess arithmetic retained, corrected fields separated')
 try:core.load(c)
 except ValueError:checks.append('legacy dispatcher rejects V2 current registry')
 else:raise AssertionError('legacy bypass')
 def reject(name,*,m=None,a=None,qs=None):
  c=cfg(m or manifest,a or admission,qs or qdoc)
  try:q.load(c)
  except (ValueError,KeyError,TypeError):checks.append(name)
  else:raise AssertionError(name)
 v=copy.deepcopy(qdoc);v['root_adjudicated']=False;reject('unadmitted correction',qs=v)
 v=copy.deepcopy(qdoc);v['automatic_promotions']=False;reject('boolean promotion flag',qs=v)
 v=copy.deepcopy(qdoc);v['qualifications']=[];reject('missing mandatory qualification',qs=v)
 v=copy.deepcopy(qdoc);v['qualifications']*=2;reject('duplicate qualification',qs=v)
 v=copy.deepcopy(qdoc);v['qualifications'][0]['service_id']='unknown';reject('unknown qualifier service',qs=v)
 v=copy.deepcopy(qdoc);v['qualifications'][0]['service_record_sha256']='0'*64;reject('stale service identity',qs=v)
 v=copy.deepcopy(qdoc);v['qualifications'][0]['affected_output_fields']=[];reject('empty corrected field set',qs=v)
 v=copy.deepcopy(qdoc);v['qualifications'][0]['current_receiver_scope']=' ';reject('empty current scope',qs=v)
 v=copy.deepcopy(qdoc);v['qualifications'][0]['original_cyclic_same_reference_claim_valid']=True;reject('original receiver assertion',qs=v)
 v=copy.deepcopy(manifest);v['required_qualification_service_ids']*=2;reject('duplicate required identity',m=v)
 v=copy.deepcopy(manifest);v['schema']='CheckedSourceServiceRegistry-v1';reject('wrong registry version',m=v)
 v=copy.deepcopy(admission);v['decisions'][0]['record_sha256']='1'*64;reject('unadmitted changed implementation',a=v)
 c=cfg();(root/'checker.py').write_text('changed')
 try:q.load(c)
 except ValueError:checks.append('changed evidence bytes')
 else:raise AssertionError('tampered evidence')
 denied=q.qualify_result(dict(result,status='guard-rejected',output=dict(status='rejected')),qualifier)
 assert denied['output']==dict(status='rejected');checks.append('guard rejection never promoted')
 assert q.qualify_result(result,None)['output']==result['output'];checks.append('unaffected arithmetic unchanged')
for payload in ['{"x":1,"x":2}', '{"x":{"y":1,"y":2}}', '{"x":NaN}', '{"x":Infinity}', '{"x":-Infinity}']:
 try:q.strict_input(payload)
 except ValueError:checks.append('strict public input rejected '+payload)
 else:raise AssertionError(payload)
assert q.strict_input('{"x":[1,true,null]}')==dict(x=[1,True,None])
checks.append('strict valid JSON preserved')
print(json.dumps(dict(status='PASS',checks=checks,count=len(checks),synthetic_fixtures_only=True,automatic_promotions=0),indent=2))
