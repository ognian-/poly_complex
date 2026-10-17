"""Independent CLI/API checks; no geometric theorem is inferred from PASS."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import importlib.util
import copy
import json
import subprocess
import sys

D=Path(__file__).resolve().parent;R=D.parents[2]
def load(path,name):
    spec=importlib.util.spec_from_file_location(name,R/path)
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
service_path='campaign-code/theory428/root/c49_geometric_maps_service_v1.py'
graph_path='campaign-code/theory428/trajectory/actual_maps_v1.py'
service=load(service_path,'reviewed_service');graph=load(graph_path,'reviewed_graph')
raw=json.loads((D/'independent-push-matrices-v1.json').read_bytes())
def rowmul(v,m):
    return [str(sum((Fraction(v[i])*Fraction(m[i][j]) for i in range(len(v))),Fraction(0)))for j in range(len(m[0]))]
v=[str(Fraction(((7*i*i+5*i+3)%23)-11,11+(i%5)))for i in range(98)]
q=dict(schema='Theory428C49GeometricMapRequest-v1',receiver=service.RECEIVER,
       operation='elliptic-push',vector=v,claim='evaluate-declared-geometric-map')
records=[]
for op,mat in [('elliptic-push','push'),('algebraic-envelope-projector','projector'),('elliptic-transfer','transfer')]:
    req=copy.deepcopy(q);req['operation']=op
    if op=='elliptic-transfer':req['vector']=['-17/13','23/19']
    ans=service.execute(req)
    assert ans['vector']==rowmul(req['vector'],raw[mat])
    assert ans['automatic_promotions']==0 and ans['native_execution']is False
    records.append(dict(name='changed-'+op,status='PASS',output=ans))
g=dict(schema='Theory428ActualMapGraph-v1',receiver=service.RECEIVER,input_vector=v,
    nodes=[dict(id=2,action='project',source='input'),dict(id=0,action='push',source=2),
           dict(id=3,action='transfer',source=0),dict(id=1,action='project',source=3)],
    output=1,budget=dict(checker_calls=4,primitive_operations=19600),claim='evaluate-actual-map-composition')
ans=graph.execute(g)
assert ans['output']['vector']==rowmul(rowmul(v,raw['push']),raw['transfer'])
assert ans['checker_calls']==4 and ans['primitive_operations']==19600
records.append(dict(name='changed-four-node-roundtrip',status='PASS',output=ans))
def refused(name,call,req):
    try:call(req)
    except (ValueError,KeyError,TypeError,OSError,ZeroDivisionError)as e:
        records.append(dict(name=name,status='REFUSED',reason=str(e)));return
    raise AssertionError('Accepted hostile: '+name)
for x in [True,0,0.1,'-0','+1','2/4','1/01','0/2','1e2','1/0','1000000000001','1/1000000000001']:
    req=copy.deepcopy(q);req['vector'][7]=x;refused('scalar-'+repr(x),service.execute,req)
for field,value in [('receiver','actual-C49-cohomology98-Theory424'),('receiver','original-Work2-homology98'),
                    ('claim','prove-theta-irreducible'),('operation','elliptic-pullback'),('vector',['0']*97)]:
    req=copy.deepcopy(q);req[field]=value;refused('service-'+field+'-'+str(value)[:35],service.execute,req)
for field,value in [('output',True),('output',4),('budget',dict(checker_calls=True,primitive_operations=19600)),
                    ('budget',dict(checker_calls=3,primitive_operations=19600)),
                    ('budget',dict(checker_calls=4,primitive_operations=19599)),
                    ('claim','prove-all-octic-Hodge-algebraic')]:
    req=copy.deepcopy(g);req[field]=value;refused('graph-'+field+'-'+str(value),graph.execute,req)
for name,nodes in [('wrong-variance',[dict(id=0,action='transfer',source='input')]),
                   ('cycle',[dict(id=0,action='project',source=0)]),
                   ('bool-source',[dict(id=0,action='push',source='input'),dict(id=1,action='transfer',source=False)]),
                   ('bool-node',[dict(id=True,action='project',source='input')]),
                   ('extra-claim',[dict(id=0,action='project',source='input',Hodge=True)])]:
    req=copy.deepcopy(g);req['nodes']=nodes;req['output']=nodes[-1]['id'];refused(name,graph.execute,req)
# Successful arithmetic has no written-theorem input flag to be supplied by
# the caller. A forged flag is an extra field and is rejected.
req=copy.deepcopy(q);req['theorem_proved']=True;refused('forged-theorem-flag',service.execute,req)
# Operation budget is exact matrix scalar-term count, not bit complexity.
# The parser also handles malformed JSON and duplicate keys in CLI mode.
cases={'duplicate-key':'{"receiver":0,"receiver":1}',
       'nonfinite-number':'{"value":NaN}',
       'oversize':' '*30001,'malformed':'{"schema":'}
for name,txt in cases.items():
    reqpath=D/(name+'-request.json');reqpath.write_text(txt)
    for label,path in [('service',service_path),('graph',graph_path)]:
        run=subprocess.run([sys.executable,str(R/path),str(reqpath)],capture_output=True,text=True)
        result=json.loads(run.stdout);assert result['status']=='REFUSED'
        records.append(dict(name=name+'-'+label,status='REFUSED',result=result,exit_code=run.returncode))
pins=[]
for path in [service_path,graph_path,'campaign-code/theory428/trajectory/README.md',
             'campaign-code/theory428/trajectory/implementation-pins-v1.json',
             'campaign-code/theory428/root/c49-geometric-maps-service-pins-v1.json']:
    b=(R/path).read_bytes();pins.append(dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest()))
out=dict(schema='Theory428IndependentServiceReview-v1',status='PASS',checks=records,inputs=pins,
    changed_inputs_compared_to_independent_matrices=True,
    arithmetic_and_written_theorem_authorities_separate=True,
    declared_budget_unit='one matrix-entry scalar multiply-accumulate term; not bit or wall cost',
    original_in_house_marking=False,existence_certified=False,native_execution=False,
    automatic_promotions=0,atlas_mutations=0)
(D/'service-review-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(records),positive=sum(x['status']=='PASS'for x in records),refused=sum(x['status']=='REFUSED'for x in records))))
