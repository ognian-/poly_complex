from pathlib import Path
import json,subprocess,hashlib,concurrent.futures
D=Path(__file__).parent
specs=[('octic-pf','octic_pf_v1.py',{'rho':'7/2','k':2}, {'rho':'0'},{'k':True}),('gamma-selection','gamma_kernel_v1.py',{'alpha':'4/3','selection_shape':'1/3','s':'7/3','order':9},{'selection_shape':'0'},{'order':True}),('pd-derham','pd_derham_v1.py',{'c_coefficients':[1,0,0,2]},{'c_coefficients':[0,1,0]},{'c_coefficients':[True]}),('entropy-ancilla','entropy_ancilla_v1.py',{'epsilon':'1/96'},{'epsilon':'1/4'},{'epsilon':True}),('gem-cost','gem_cost_v1.py',{'alpha':'5/4','selection_shape':'1/3','last_attempt':12},{'selection_shape':'0'},{'last_attempt':True}),('af-metric','af_metric_v1.py',{'cut':2,'terms':[{'coefficient':'2/3','head':'X','word':'III'},{'coefficient':'1/32','head':'H','word':'ZIX'},{'coefficient':'1/8','head':'I','word':'IXI'}]},{'receiver':'original-Work2-geometric-metric'},{'tail_depth':True})]
tasks=[]
for name,py,change,bad,boolean in specs:
 base=json.loads((D/(name+'-request-v1.json')).read_text())
 for suffix,z,rc in [('original',base,0),('changed',dict(base,**change),0),('guard',dict(base,**bad),2),('boolean',dict(base,**boolean),2),('extra',dict(base,extra=1),2),('wrong-receiver',dict(base,receiver='unrelated-original-receiver'),2)]:
  path=D/f'{name}-public-{suffix}-request-v1.json';path.write_text(json.dumps(z)+'\n');tasks.append((name,py,suffix,path,rc))
 # Duplicate keys must be rejected before evaluation.
 path=D/f'{name}-public-duplicate-request-v1.json';path.write_text(json.dumps(base)[:-1]+',"schema":"duplicate"}\n');tasks.append((name,py,'duplicate',path,2))
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def go(row):
 name,py,suffix,p,rc=row;cmd=['bash','campaign-code/theory361/run-python.sh',str(D/py),str(p)];r=subprocess.run(cmd,capture_output=True,text=True,timeout=100)
 out=D/f'{name}-public-{suffix}-output-v1.json';err=D/f'{name}-public-{suffix}-stderr-v1.txt';out.write_text(r.stdout);err.write_text(r.stderr)
 assert r.returncode==rc,(name,suffix,r.returncode,r.stderr,r.stdout)
 d=json.loads(r.stdout);assert d['status']==('PASS'if rc==0 else'REJECT')
 return dict(service=name,case=suffix,command=cmd,returncode=r.returncode,request=pin(p),output=pin(out),stderr=pin(err))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:rows=list(ex.map(go,tasks))
(D/'public-checks-v1.json').write_text(json.dumps(dict(schema='Theory426AnalyticPublicChecks-v1',status='PASS',actual_CLI_calls=len(rows),positive=sum(x['returncode']==0 for x in rows),refusals=sum(x['returncode']==2 for x in rows),rows=rows,automatic_promotions=0,native_composable=False),indent=2)+'\n');print('PASS',len(rows))
