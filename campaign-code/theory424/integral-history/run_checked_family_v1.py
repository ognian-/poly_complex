from pathlib import Path
import json,hashlib,subprocess
D=Path(__file__).parent
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
rows=[]
for name in ['original','changed','nonpositive','wrong-receiver']:
 p=D/f'central-effective-{name}-request-v1.json';argv=['bash','campaign-code/theory361/run-python.sh',str(D/'central_effective_check_v1.py'),'--request',str(p)];r=subprocess.run(argv,capture_output=True,text=True);o=json.loads(r.stdout);assert r.returncode==0 and o['status']==('PASS'if name in ['original','changed']else'REJECT');q=D/f'central-effective-{name}-check-v1.json';q.write_text(json.dumps(o,indent=2)+'\n');rows.append(dict(argv=argv,request=pin(p),result=pin(q),status=o['status'],returncode=r.returncode))
(D/'central-effective-check-runs-v1.json').write_text(json.dumps(dict(rows=rows,automatic_promotions=0),indent=2)+'\n');print('PASS central checked4runs')
