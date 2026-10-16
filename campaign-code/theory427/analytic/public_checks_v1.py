from pathlib import Path
import json,subprocess,hashlib,concurrent.futures
D=Path(__file__).parent
specs=[('octic-continuation','octic_continuation_v1.py',{'sector':2,'start_t':'1/16','target_t':'1/8','terms':20},{'target_t':'16'},{'sector':True}),('selected-normalizer','selected_normalizer_v1.py',{'alpha':'7/3','s':'2/3','cutoff':64},{'selection_shape':'1'},{'cutoff':True}),('pd-choice-map','pd_choice_map_v1.py',{'source_c':[1,0,0,1],'target_c':[2,0,0,2]},{'d_scale':1},{'t_scale':True}),('entropy-domain','entropy_domain_v1.py',{'level':5,'epsilon':'1/7'},{'ancilla':'arbitrary-typeIII'},{'level':True}),('gamma-prefix-cost','gamma_prefix_cost_v1.py',{'shape':'3/2','mesh_power':3,'bits':'01101001010100101100101011010101'},{'mesh_power':0},{'mesh_power':True}),('af-energy','af_energy_v1.py',{'level':6,'coefficient':'1/64'},{'receiver':'original-Work2-geometric-metric'},{'level':True})]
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
 name,py,suffix,p,rc=row;cmd=['bash','campaign-code/theory361/run-python.sh',str(D/py),str(p)];r=subprocess.run(cmd,capture_output=True,text=True,timeout=240)
 out=D/f'{name}-public-{suffix}-output-v1.json';err=D/f'{name}-public-{suffix}-stderr-v1.txt';out.write_text(r.stdout);err.write_text(r.stderr)
 assert r.returncode==rc,(name,suffix,r.returncode,r.stderr,r.stdout)
 d=json.loads(r.stdout);assert d['status']==('PASS'if rc==0 else'REJECT')
 return dict(service=name,case=suffix,command=cmd,returncode=r.returncode,request=pin(p),output=pin(out),stderr=pin(err))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:rows=list(ex.map(go,tasks))
(D/'public-checks-v1.json').write_text(json.dumps(dict(schema='Theory427AnalyticPublicChecks-v1',status='PASS',actual_CLI_calls=len(rows),positive=sum(x['returncode']==0 for x in rows),refusals=sum(x['returncode']==2 for x in rows),rows=rows,automatic_promotions=0,native_composable=False),indent=2)+'\n');print('PASS',len(rows))
