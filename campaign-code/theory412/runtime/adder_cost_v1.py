from pathlib import Path
from hashlib import sha256
import json,subprocess,gzip,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
for n,shape in [(1,'zero'),(2,'carry'),(17,'unequal'),(257,'carry'),(4096,'max-carry')]:
 left='0'if shape=='zero'else'1'*n;right='0'if shape=='zero'else'1'if shape!='unequal'else'10110';request={'schema':'Theory412BinaryAdderRequest-v1','left':left,'right':right};p=D/'requests'/('adder-cost-'+str(n)+'-v1.json');p.write_text(json.dumps(request)+'\n');cmd=['python3','-B',str(D/'adder_service_v1.py'),'--input',str(p)];t=time.monotonic();r=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=45);o=json.loads(r.stdout);assert r.returncode==0 and o['status']=='PASS';assert o['recorder_steps']==6*n+8 and o['rule_counts']==[n+1,n+1,1,n+1,n+1,n+2,n+1]and int(o['sum'],2)==int(left,2)+int(right,2)
 out=D/'responses'/('adder-cost-'+str(n)+'-v1.json.gz');out.write_bytes(gzip.compress(r.stdout,mtime=0));rows.append(dict(n=n,shape=shape,input=pin(p),output=pin(out),command=cmd,exit_code=r.returncode,source_steps=o['source_steps'],recorder_steps=o['recorder_steps'],rule_counts=o['rule_counts'],elapsed_seconds=time.monotonic()-t));print(n,'PASS',flush=True)
(D/'adder-cost-output-v1.json').write_text(json.dumps(dict(schema='Theory412AdderExactRecorderCost-v1',status='PASS',automatic_promotions=0,rows=rows,source=pin(ROOT/'campaign-code/theory412/integral-history/unbounded_adder_v1.py'),formula='source_steps=n+1; literal recorder_steps=6*n+8; rule_counts=[n+1,n+1,1,n+1,n+1,n+2,n+1]',n_definition='Maximum input string length, including leading zeros; n>=1.',authority='Exact new length-independent derivation plus five changed public executions including4096-bit bound. Not Python wall-time or physical clock complexity.'),indent=2)+'\n')
