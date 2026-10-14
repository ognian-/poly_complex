from pathlib import Path
import subprocess,json,hashlib
D=Path(__file__).parent
base=dict(receiver='actual-cir-b0-A3over2-lower-exit-v1',a='1/3',z='1',B='2',**{'lambda':'1/8','q':'1/7'})
tests=[('positive',base,0),('changed',dict(base,a='2/7',z='4/5',B='7/4',**{'lambda':'3/10','q':'1/9'}),0),('endpoint',dict(base,a='0'),2),('negative',dict(base,q='-1/7'),2),('wrong-receiver',dict(base,receiver='original-geometric-force'),2),('float',dict(base,q=0.1),2),('zero-parameters',dict(base,**{'lambda':'0','q':'0'}),0)]
rows=[]
for name,x,want in tests:
 p=D/f'cir-{name}-input-v1.json';p.write_text(json.dumps(x,indent=2)+'\n')
 cmd=['./campaign-code/theory361/run-python.sh',str(D/'cir_joint_service_v1.py'),str(p)]
 r=subprocess.run(cmd,capture_output=True,text=True);o=D/f'cir-{name}-output-v1.json';o.write_text(r.stdout)
 assert r.returncode==want,(name,r.stdout,r.stderr)
 rows.append(dict(name=name,command=cmd,input=str(p),output=str(o),exit_code=r.returncode,sha256=hashlib.sha256(o.read_bytes()).hexdigest()))
(D/'service-tests-v1.json').write_text(json.dumps(dict(schema='Theory405CIRServiceTests-v1',automatic_promotions=0,rows=rows),indent=2)+'\n')
print('PASS7 separately callable CIR service positive, changed and guard cases')
