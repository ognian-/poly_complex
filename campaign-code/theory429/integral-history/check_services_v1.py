from pathlib import Path
import json,subprocess,hashlib,copy,tempfile,shutil
D=Path(__file__).resolve().parent;R=D.parents[2];(D/'requests').mkdir(exist_ok=True)
cases=[('q8','original-H3-84-affine-Q8','q8-integral-section',{'choices':[0]*10},{'choices':[3,0,1,2,3,4,5,6,7,1]}),('boundary','original-P2-Q2-boundary','actual-boundary-density',{'word':'g','point':[1,0,0]},{'word':'hggL','point':[2,1,3]}),('history','initialized411-two-history-couplings','retained-history-pair-prefix',{'case':0,'bits':'01010101010101010101010101010101'},{'case':1,'bits':'10101010101010101010101010101010'}),('pi5','original-U-universal-cover-pi5','original-pi5-action',{'group':1,'torsion':[[0,0,0,0,0]],'pairs':[[[1,0,0,0,0],[9,1,-1,0,2],3]]},{'group':6,'torsion':[[1,0,0,0,0],[1,0,0,0,0],[80,1,0,0,0]],'pairs':[[[1,0,0,0,0],[40,0,0,0,0],-2]]})]
rows=[]
for key,receiver,op,a,b in cases:
 q=dict(schema='Theory429IntegralServiceRequest-v1',receiver=receiver,operation=op,input=a,claim='scoped-checked-instance');qs=[('valid',q,'PASS'),('changed',dict(q,input=b),'PASS'),('receiver',dict(q,receiver='original-arithmetic-V'),'REFUSED'),('claim',dict(q,claim='full-Hodge-and-native-proof'),'REFUSED'),('input',dict(q,input={}), 'REFUSED')]
 for suffix,z,status in qs:
  path=D/'requests'/f'{key}-{suffix}.json';path.write_text(json.dumps(z)+'\n');p=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(D/'checked_services_v1.py'),str(path)],cwd=R,capture_output=True,text=True);o=json.loads(p.stdout);assert o['status']==status,(key,suffix,o);rows.append(dict(id=key+'-'+suffix,request=str(path.relative_to(R)),expected=status,response=o,returncode=p.returncode));print(key,suffix,status,flush=True)
for key,raw in [('duplicate','{"schema":"x","schema":"y"}'),('nonfinite','{"x":NaN}'),('oversized',' '*16385)]:
 path=D/'requests'/f'hostile-{key}.json';path.write_text(raw);p=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(D/'checked_services_v1.py'),str(path)],cwd=R,capture_output=True,text=True);o=json.loads(p.stdout);assert o['status']=='REFUSED';rows.append(dict(id=key,request=str(path.relative_to(R)),expected='REFUSED',response=o,returncode=p.returncode))
# Dependency mutation is isolated; authoritative inputs are never modified.
with tempfile.TemporaryDirectory(prefix='t429-service-hostile-')as td:
 root=Path(td);sd=root/D.relative_to(R);sd.mkdir(parents=True)
 for name in ['checked_services_v1.py','service-pins-v1.json']:shutil.copy2(D/name,sd/name)
 for pin in json.load(open(D/'service-pins-v1.json'))['pins']:
  dst=root/pin['path'];dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/pin['path'],dst)
 target=root/json.load(open(D/'service-pins-v1.json'))['pins'][0]['path'];target.write_bytes(target.read_bytes()+b' ')
 p=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(sd/'checked_services_v1.py'),str(D/'requests/q8-valid.json')],cwd=R,capture_output=True,text=True);o=json.loads(p.stdout);assert o['status']=='REFUSED'and'changed dependency'in o['reason'];rows.append(dict(id='isolated-dependency-mutation',expected='REFUSED',response=o,returncode=p.returncode))
(D/'public-service-checks-v1.json').write_text(json.dumps(dict(schema='Theory429IntegralServiceChecks-v1',status='PASS',calls=rows,actual_CLI_calls=len(rows),automatic_promotions=0),indent=2)+'\n')
