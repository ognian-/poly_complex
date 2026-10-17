from pathlib import Path
from hashlib import sha256
import json, subprocess, concurrent.futures
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;O=D/'geometry-service-validation-v2';O.mkdir(exist_ok=True)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
cases=[]
for kind in ['support','octic']:
 for mode in ['positive','changed','hostile']:
  p=R/f'campaign-code/theory428/geometry/requests/{kind}-{mode}-v1.json';cases.append((kind+'-'+mode,p,mode!='hostile'))
raws={
'duplicate':'{"kind":"sheetflip","kind":"octic-class"}',
'nonfinite':'{"kind":NaN}',
'not-object':'[]',
'wrong-branch-boolean':json.dumps(dict(kind='octic-class',weights64=['0']*64,branch_k=True)),
'extra-key':json.dumps(dict(kind='sheetflip',catalog_id='branch-0-sheet1',surface='V2=tz(t2-z2)(t2-4z2)-u6',claim='all132')),
'wrong-coeff-bool':json.dumps(dict(kind='octic-class',weights64=[True]+['0']*63,branch_k=1)),
'oversize':' '*100001,
}
for name,raw in raws.items():
 p=O/(name+'-request.json');p.write_text(raw);cases.append((name,p,False))
def check(case):
 name,p,accept=case
 cmd=['bash','campaign-code/theory361/run-python.sh','campaign-code/theory428/root/geometry_service_v2.py',str(p)]
 proc=subprocess.run(cmd,cwd=R,capture_output=True,text=True)
 out=O/(name+'-output.json');err=O/(name+'-stderr.txt');out.write_text(proc.stdout);err.write_text(proc.stderr)
 body=json.loads(proc.stdout);assert proc.returncode==(0 if accept else 2),(name,proc.returncode,proc.stderr)
 assert body['status']==('PASS' if accept else 'REJECT')
 equality=None
 if accept:
  version='v2' if name=='octic-changed' else 'v1'
  old=json.load(open(R/f'campaign-code/theory428/geometry/{name.split("-")[0]}-service-{name.split("-")[1]}-output-{version}.json'))
  new=dict(body);new.pop('adapter');assert new==old,(name,'mathematical output changed');equality=True
 return dict(case=name,accepted=accept,exit_code=proc.returncode,output=pin(out),stderr=pin(err),sealed_mathematical_output_equal=equality)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(check,cases))
# Mutation checks do not change any repository dependency.
import importlib.util
sp=importlib.util.spec_from_file_location('strictgeometry',D/'geometry_service_v2.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from unittest.mock import patch
original=Path.read_bytes;target=R/'campaign-code/theory428/geometry/octic-higher-jets-output-v1.json'
def mutated(path):
 data=original(path)
 return data+b' ' if path==target else data
with patch.object(Path,'read_bytes',mutated):
 try:m.verify()
 except ValueError as e:assert 'digest mismatch' in str(e);mutation=True
 else:raise AssertionError('mutation not refused')
obj=dict(schema='Theory428GeometryAdapterValidation-v2',status='PASS',calls=len(rows),positive_calls=4,hostile_calls=9,rows=rows,dependency_mutation_refused=mutation,mutation_method='in-memory Path.read_bytes boundary corruption; no repository bytes changed',implementation=pin(D/'geometry_service_v2.py'),dependencies=pin(D/'geometry-service-dependencies-v2.json'),automatic_promotions=0,root_registration_pending=True)
(D/'geometry-service-checks-v2.json').write_text(json.dumps(obj,indent=2)+'\n');print('PASS',len(rows),'CLI; 4 positive equality, 9 hostile; dependency mutation refused')
