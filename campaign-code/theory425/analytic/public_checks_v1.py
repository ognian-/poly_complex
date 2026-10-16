from pathlib import Path
import json,subprocess,hashlib,concurrent.futures
D=Path(__file__).parent
base=dict(schema='Theory425OcticTransportRequest-v1',receiver='actual-octic-selected-x2-form-two-sheet-cycle',rho='1/2',base_rho='1/4',k=1)
cases=[('lower-bound',dict(base,rho='1/8',base_rho='2',k=2),0),('upper-bound',dict(base,rho='2',base_rho='1/8',k=1),0),('valid',base,0),('changed',dict(base,rho='3/4',base_rho='1/2',k=2),0),('identity',dict(base,rho='1/4'),0),('zero',dict(base,rho='0'),2),('boolean',dict(base,k=True),2),('wrong-receiver',dict(base,receiver='original24-period-matrix'),2),('nonfinite',dict(base,rho='NaN'),2),('extra',dict(base,automatic_promotion=True),2),('duplicate',json.dumps(base)[:-1]+',"rho":"1"}',2)]
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def run(row):
 name,request,want=row;p=D/f'octic-public-{name}-request-v1.json';p.write_text((request if isinstance(request,str)else json.dumps(request,indent=2))+'\n');cmd=['bash','campaign-code/theory361/run-python.sh',str(D/'octic_transport_v1.py'),str(p)];r=subprocess.run(cmd,capture_output=True,text=True);out=D/f'octic-public-{name}-output-v1.json';out.write_text(r.stdout);err=D/f'octic-public-{name}-stderr-v1.txt';err.write_text(r.stderr);assert r.returncode==want,(name,r.returncode,r.stderr);return dict(case=name,expected_returncode=want,actual_returncode=r.returncode,command=cmd,request=pin(p),output=pin(out),stderr=pin(err))
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(run,cases))
for name,args in [('missing-argument',[]),('extra-argument',['unused','extra'])]:
 cmd=['bash','campaign-code/theory361/run-python.sh',str(D/'octic_transport_v1.py')]+args;r=subprocess.run(cmd,capture_output=True,text=True);assert r.returncode==2;out=D/f'octic-public-{name}-output-v1.json';out.write_text(r.stdout);rows.append(dict(case=name,expected_returncode=2,actual_returncode=r.returncode,command=cmd,output=pin(out)))
(D/'public-checks-v1.json').write_text(json.dumps(dict(schema='Theory425AnalyticPublicChecks-v1',rows=rows,status='PASS-CHANGED-AND-HOSTILE',automatic_promotions=0),indent=2)+'\n');print('PASS publicoctic',[(r['case'],r['actual_returncode'])for r in rows])
