"""Hostile literal CLI controls for the newly scoped composition boundary."""
from pathlib import Path
from hashlib import sha256
import copy,json,subprocess,datetime
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
def call(name,code,request,expected,launcher=None,raw=None):
 p=D/'requests'/(name+'.json');p.write_text(raw if raw is not None else json.dumps(request,indent=2)+'\n')
 cmd=(launcher or ['python3','-B'])+[code,str(p)]
 x=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=120)
 o=D/'responses';o.mkdir(exist_ok=True);out=o/(name+'.json');out.write_text(x.stdout)
 (o/(name+'.stderr')).write_text(x.stderr)
 response=json.loads(x.stdout)
 ok=(x.returncode==0)==expected
 if expected and 'composition' in code:
  ok=ok and response['existence_certified'] is False and response['primitive_service_calls']==2 and response['roundtrip_coefficients_verified'] is True and len(response['retained_guards'])==4
 rows.append(dict(name=name,expected_accept=expected,returncode=x.returncode,status=response['status'],passed=ok,request=pin(p),response=pin(out),primitive_service_calls=response.get('primitive_service_calls',int(expected))))
 if not ok:raise AssertionError(name+': '+x.stdout[:500])

base=json.loads((D/'requests/c49-seed37.json').read_text());code='campaign-code/theory427/runtime/conditional_composition_v1.py'
call('c49-new-roundtrip',code,base,True)
a=copy.deepcopy(base);a['nodes'][0]['coefficients']=[-x for x in a['nodes'][0]['coefficients']];call('c49-changed-class',code,a,True)
a=copy.deepcopy(base);a['nodes'].reverse();call('c49-order-independent',code,a,True)
mutations={
 'boolean':lambda a:a['nodes'][0]['coefficients'].__setitem__(0,True),
 'extra':lambda a:a.update(extra='forbidden'),
 'node-extra':lambda a:a['nodes'][1].update(existence_certified=False),
 'wrong-receiver':lambda a:a.update(receiver='original-Work2'),
 'node-wrong-receiver':lambda a:a['nodes'][1].update(receiver='actual-C49-six-cycle'),
 'false-existence':lambda a:a.update(terminal_claim='existence-certified'),
 'cycle':lambda a:a['nodes'][0].update(depends_on=['invert']),
 'self-cycle':lambda a:a['nodes'][1].update(depends_on=['invert']),
 'missing-producer':lambda a:a['nodes'][1].update(depends_on=['missing']),
 'wrong-binding':lambda a:a['nodes'][1]['bindings'].update(period_boxes='observe.result.geometric98'),
 'extra-binding':lambda a:a['nodes'][1]['bindings'].update(existence='observe.result.exists'),
 'duplicate-node':lambda a:a['nodes'][1].update(id='observe'),
 'boolean-dependency':lambda a:a['nodes'][1].update(depends_on=[True]),
 'coefficient-cap':lambda a:a['nodes'][0]['coefficients'].__setitem__(0,1000001),
 'unsupported-operation':lambda a:a['nodes'][1].update(operation='original-marking-isomorphism'),
}
for label,mutate in mutations.items():
 a=copy.deepcopy(base);mutate(a);call('c49-'+label,code,a,False)
call('c49-duplicate-json',code,None,False,raw='{"schema":"first",'+json.dumps(base)[1:])
call('c49-nonfinite',code,None,False,raw=json.dumps(base).replace('"coefficients": [','"coefficients": [NaN,',1))
call('c49-byte-cap',code,None,False,raw=' '*24001)
for stem,script,launch in [('pd','campaign-code/theory427/analytic/pd_choice_map_v1.py',['bash','campaign-code/theory361/run-python.sh']),('norm','campaign-code/theory427/root/octic_signed_norm_service_v1.py',None)]:
 a=json.loads((D/'requests'/('pd-seed11.json' if stem=='pd'else'norm-seed19.json')).read_text())
 call(stem+'-new-literal',script,a,True,launch)
 for label in ['extra','wrong-receiver','boolean']:
  b=copy.deepcopy(a)
  if label=='extra':b['extra']=1
  elif label=='wrong-receiver':b['receiver']='original-Work2'
  elif stem=='pd':b['t_scale']=True
  else:b['target_coefficients'][0][1]=True
  call(stem+'-'+label,script,b,False,launch)
 if stem=='pd':
  b=copy.deepcopy(a);b['d_scale']=0;call('pd-noninvertible',script,b,False,launch)
  b=copy.deepcopy(a);b['d_scale']=1;call('pd-operation-defect',script,b,False,launch)
 else:
  b=copy.deepcopy(a);b['receiver']='original24-Pham';call('norm-original-marking',script,b,False,launch)
  b=copy.deepcopy(a);b['target_coefficients'].append([19,1]);call('norm-duplicate-index',script,b,False,launch)
result=dict(schema='Theory427RuntimeBoundaryControls-v1',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),controls=len(rows),passes=sum(x['passed']for x in rows),rows=rows,authority='Literal software boundary and exact service-instance checks only.',automatic_promotions=0)
(D/'boundary-controls-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items()if k!='rows'}))
