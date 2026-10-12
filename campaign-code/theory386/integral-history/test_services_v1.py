from pathlib import Path
import json,subprocess,hashlib,concurrent.futures
D=Path(__file__).resolve().parent
spec={'composition':('signed_composition_v1.py',dict(schema='SignedCompositionInput-v1',m=2,n=3,character=[-1,1,1,1]),dict(schema='SignedCompositionInput-v1',m=3,n=3,character=[-1,1,1,1]),'m'),'derived':('exterior_derived_v1.py',dict(schema='ExteriorDerivedInput-v1',a=6,b=10,c=14,q=3),dict(schema='ExteriorDerivedInput-v1',a=4,b=8,c=4,q=3),'a'),'product-law':('initialized_product_law_v1.py',dict(schema='InfiniteRecorderCylinderInput-v1',probability=[2,5],steps=20,event=[[0,1],[2,0]]),dict(schema='InfiniteRecorderCylinderInput-v1',probability=[1,3],steps=14,event=[[1,0]]),'steps'),'sevenary-descent':('sevenary_service_v1.py',dict(schema='SevenaryDescentInput-v1',power=3,axes=[0,1,2],vertex=[2,2,2,0],characters=[[-1,1,1,1]]*7),dict(schema='SevenaryDescentInput-v1',power=3,axes=[0,1,3],vertex=[1,2,0,2],characters=[[1,-1,1,1]]*7),'power'),'tag-inverse':('tag_service_v1.py',dict(schema='ChangedTagInput-v1',state=8),dict(schema='ChangedTagInput-v1',state=15),'state')}
jobs=[]
for name,(script,pos,changed,key)in spec.items():
 tests=[('positive',pos,0),('changed',changed,0),('hostile-array',[],2),('hostile-bool',pos|{key:True},2),('hostile-float',pos|{key:float(pos[key])},2),('hostile-extra',pos|{'unregistered':1},2),('hostile-range',pos|{key:0},2)]
 if name=='derived':tests[-1]=('hostile-parity',pos|{'a':3},2)
 if name=='tag-inverse':tests[-1]=('hostile-seam',pos|{'state':3.999},2)
 for kind,z,code in tests:
  inp=D/f'{name}-{kind}-input-v1.json';inp.write_text(json.dumps(z));jobs.append((name,script,kind,inp,code))
def run(job):
 name,script,kind,inp,want=job;out=[]
 for mode,cmd in [('raw',['./campaign-code/theory361/run-python.sh',str(D/script),'--input',str(inp)]),('dispatcher',['python3',str(D/'services_v1.py'),'--service',name,'--input',str(inp)])]:
  r=subprocess.run(cmd,text=True,capture_output=True,timeout=200);file=D/f'{name}-{kind}-{mode}-output-v1.json';file.write_text(r.stdout);z=json.loads(r.stdout);assert r.returncode==want,(job,mode,r.returncode,r.stderr,r.stdout[:300]);assert z['status']==('checked'if want==0 else 'guard-rejected');out.append(dict(service=name,case=kind,mode=mode,command=cmd,exit=r.returncode,status=z['status'],input=str(inp),output=str(file),stderr=r.stderr))
 return out
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
 for result in ex.map(run,jobs):rows+=result
(D/'public-service-tests-v1.json').write_text(json.dumps(dict(status='PASS',tests=[r for r in rows if r['mode']=='raw']),indent=2));(D/'public-dispatcher-tests-v1.json').write_text(json.dumps(dict(status='PASS',tests=[r for r in rows if r['mode']=='dispatcher']),indent=2));print('PASS',len(rows),'actualraw/dispatcherchecks')
