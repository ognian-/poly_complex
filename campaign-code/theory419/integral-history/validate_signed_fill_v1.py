from sage.all import *
from pathlib import Path
import json,gzip,copy
from signed_cycle_fill_v1 import fill,unpack
D=Path(__file__).parent;raw=json.load(gzip.open('campaign-code/theory418/integral/signed-degree21-matrix-checkpoint-v1.json.gz','rt'));rows=[];requests=[]
for n in[4,5]:
 up=unpack(raw['maps'][str(n+1)]);x=vector(ZZ,[((i+5)**2%19)-9 for i in range(up.ncols())]);c=up*x
 q=dict(schema='Theory419SignedCycleRequest-v1',internal_strand=21,homological_degree=n,cycle=list(map(int,c)));z=fill(q);assert z['status']=='PASS';rows.append(dict(degree=n,cycle_support=sum(bool(x)for x in c),primitive_support=sum(bool(x)for x in z['primitive'])));requests.append(q)
 (D/f'signed-fill-degree{n}-request-v1.json').write_text(json.dumps(q)+'\n')
host=[]
for change in[dict(internal_strand=22),dict(internal_strand=True),dict(homological_degree=3),dict(extra=1),dict(cycle=[0])]:
 q=copy.deepcopy(requests[0]);q.update(change)
 try:fill(q)
 except ValueError:host.append(change)
 else:raise AssertionError('accepted hostile')
q=copy.deepcopy(requests[0]);q['cycle'][0]+=1
try:fill(q)
except ValueError:host.append('noncycle')
else:raise AssertionError('noncycle accepted')
(D/'signed-fill-validation-v1.json').write_text(json.dumps(dict(status='PASS',changed_inputs=rows,hostiles=len(host),automatic_promotions=0),indent=2)+'\n');print('PASS2changedcycles6hostiles')
