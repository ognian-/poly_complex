from pathlib import Path
import subprocess,json,time,hashlib,concurrent.futures
P=Path(__file__).parent;cmd=['./campaign-code/theory361/run-python.sh',str(P/'k3_clifford_v1.py')]
base=json.loads((P/'k3-clifford-positive-input-v1.json').read_text())
cases={'positive':(base,0),'changed':(json.loads((P/'k3-clifford-changed-input-v1.json').read_text()),0),'hostile-bool':({**base,'d':True},2),'hostile-extra':({**base,'extra':1},2),'hostile-float':({**base,'d':1.0},2),'hostile-array':([],2),'hostile-range':({**base,'d':33},2),'hostile-length':({**base,'t':[0]*17},2),'hostile-duplicate':('{"d":1,"d":2,"t":[],"u":0,"epsilon":1}',2),'hostile-size':(' '*16385,2)}
def run(item):
 name,(data,rc)=item;ip=P/f'k3-clifford-{name}-input-v1.json';ip.write_text(data if isinstance(data,str)else json.dumps(data));op=P/f'k3-clifford-{name}-output-v1.json';start=time.monotonic();p=subprocess.run(cmd+[str(ip)],capture_output=True,text=True,timeout=310);op.write_text(p.stdout);assert p.returncode==rc,(name,p.returncode,p.stderr);a=json.loads(p.stdout);assert a['status']==('accepted'if rc==0 else'rejected');return dict(case=name,command=cmd+[str(ip)],exit_code=p.returncode,expected_exit=rc,elapsed_seconds=time.monotonic()-start,input=str(ip),output=str(op),output_sha256=hashlib.sha256(p.stdout.encode()).hexdigest(),stderr=p.stderr)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as e:rows=list(e.map(run,cases.items()))
(P/'public-service-tests-v1.json').write_text(json.dumps(dict(rows=rows,checks=len(rows),automatic_promotions=0),indent=2));print('PASS',len(rows))
