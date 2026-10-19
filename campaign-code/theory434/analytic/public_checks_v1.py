from pathlib import Path
import subprocess,json,hashlib,sys
D=Path(__file__).parent;ROOT=Path.cwd();sys.path.insert(0,str(D));from public_service_v1 import SERVICES
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
rows=[]
for i,receiver in enumerate(SERVICES):
 good=dict(schema='Theory434AnalyticCheckedRequest-v1',receiver=receiver,case=0)
 cases={'original':good,'changed':dict(good,case=1),'guard':dict(good,case=-1),'boolean':dict(good,case=True),'extra':dict(good,extra=1),'wrong-receiver':dict(good,receiver='central-CMi-type1-9'),'duplicate':'{"schema":"Theory434AnalyticCheckedRequest-v1","receiver":"'+receiver+'","case":0,"case":1}','nonfinite':'{"schema":"Theory434AnalyticCheckedRequest-v1","receiver":"'+receiver+'","case":NaN}'}
 for name,z in cases.items():
  req=D/f'public-{i}-{name}-request-v1.json';out=D/f'public-{i}-{name}-output-v1.json';req.write_text(z if isinstance(z,str)else json.dumps(z));cmd=['/home/ogi-agent/.local/bin/glibc-local-run','/home/ogi-agent/.local/sage-10.9/bin/python',str(ROOT/D/'public_service_v1.py'),str(ROOT/req)];p=subprocess.run(cmd,capture_output=True,text=True);out.write_text(p.stdout);(D/f'public-{i}-{name}-stderr-v1.txt').write_text(p.stderr)
  data=json.loads(p.stdout);ok=(p.returncode==0 and data['status']=='PASS')if name in ['original','changed']else(p.returncode==2 and data['status']=='REJECT');assert ok,(name,p.stderr,p.stdout)
  rows.append(dict(receiver=receiver,case=name,request=pin(req),output=pin(out),returncode=p.returncode,passed=ok,command=cmd))
(D/'public-checks-v1.json').write_text(json.dumps(dict(schema='Theory434AnalyticPublicChecks-v1',calls=len(rows),rows=rows,all_pass=True,automatic_promotions=0),indent=2)+'\n');print('PASS public',len(rows))
