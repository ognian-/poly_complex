from pathlib import Path
import json,subprocess,sys,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];E=D/'experiments'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,z):
 p=E/(n+'.json');p.write_text(json.dumps(z,indent=2,sort_keys=True)+'\n');return p
p=dict(schema='Theory392PeriodicScaleInput-v1',axes=[0,1,2],origin=[0,0,0,0]);t=dict(schema='Theory392CylinderTowerInput-v1',depth=3,initial=['3/7','4/7'],transition=[['2/3','1/3'],['2/5','3/5']])
cases=[('periodic-positive',p,0),('periodic-changed',dict(p,axes=[1,3],origin=[2,2,1,2]),0),('periodic-hostile',dict(p,axes=[0,1,2,3]),2),('periodic-duplicate-axis',dict(p,axes=[1,1]),2),('periodic-bool',dict(p,origin=[False,0,0,0]),2),('tower-positive',t,0),('tower-changed',dict(t,depth=4,initial=['1/3','2/3'],transition=[['1/4','3/4'],['4/5','1/5']]),0),('tower-hostile',dict(t,transition=[['1','0'],['1/2','1/2']]),2),('tower-float',dict(t,initial=[0.5,0.5]),2),('tower-normalization',dict(t,initial=['1/3','1/3']),2),('tower-extra',dict(t,physical_event=True),2)]
rows=[]
for name,z,code in cases:
 inp=put('service-'+name+'-input-v1',z);r=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(D/'retained_scale_service_v1.py'),'--input',str(inp)],capture_output=True,text=True,timeout=60);assert r.returncode==code,(name,r.stderr,r.stdout);out=json.loads(r.stdout);o=put('service-'+name+'-output-v1',out);rows.append(dict(name=name,input=pin(inp),output=pin(o),returncode=code,status=out['status']))
p=E/'service-validation-v1.json';p.write_text(json.dumps(dict(schema='Theory392RootScaleServiceValidation-v1',rows=rows,automatic_promotions=0,checks=len(rows),status='PASS'),indent=2,sort_keys=True)+'\n');print('PASS',len(rows),'current input/changed/hostile CLI cases')
