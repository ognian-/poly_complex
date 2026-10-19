"""Changed-parameter and hostile public calls; verifies frozen research bytes survive."""
from pathlib import Path
import json,hashlib,subprocess,sys,concurrent.futures,tempfile
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;O=D/'service-validation';O.mkdir(exist_ok=True)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
files=[p for folder in ['analytic','integral-history','geometry','root'] for p in (R/'campaign-code/theory434'/folder).glob('*output*.json')]+[D/'observer-corrected-positive-v1.json']
before={str(p):hashlib.sha256(p.read_bytes()).hexdigest()for p in files}
services=[('hurwitz','hurwitz_service_v1.py','hurwitz-positive','hurwitz-changed','start'),('cable','analytic_service_v1.py','cable-pure-positive','cable-pure-changed','level'),('observer','analytic_service_v1.py','observer-corrected-positive','observer-corrected-changed','alpha'),('gamma','integral_service_v1.py','integral-gamma-positive','integral-gamma-changed','operation_index'),('smith','integral_service_v1.py','integral-smith-positive','integral-smith-changed','power')]
cases=[]
for name,script,positive,changed,key in services:
 base=json.loads((D/'requests'/(positive+'.json')).read_text())
 for label,req in [('positive',base),('changed',json.loads((D/'requests'/(changed+'.json')).read_text())),('boolean',dict(base,**{key:True})),('extra',dict(base,promote=True)),('wrongreceiver',dict(base,**{('service'if name in ['gamma','smith']else'receiver'):'wrong-receiver'}))]:
  cases.append((name,label,script,json.dumps(req),label in ['positive','changed']))
 raw=json.dumps(base)
 cases.extend([(name,'duplicate',script,raw[:-1]+',"'+key+'":true}',False),(name,'nonfinite',script,raw.replace('"'+key+'": '+json.dumps(base[key]),'"'+key+'": NaN'),False),(name,'oversize',script,' '*1000001+raw,False)])
def call(case):
 name,label,script,raw,ok=case
 # Large hostile request is a reproducible scratch fixture, not a corpus artifact.
 if label=='oversize':
  temp=tempfile.NamedTemporaryFile(mode='w',suffix='.json',delete=False);temp.write(raw);temp.close();req=Path(temp.name)
 else:
  req=O/(name+'-'+label+'-request.json');req.write_text(raw+'\n')
 cmd=[sys.executable,'-B',str(D/script),str(req)]if name=='hurwitz'else['bash','campaign-code/theory361/run-python.sh',str(D/script),str(req)]
 got=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=90)
 if label=='oversize':req.unlink()
 assert got.returncode==(0 if ok else 2),(name,label,got.returncode,got.stderr,got.stdout[:500])
 data=json.loads(got.stdout);assert data['status']==('PASS'if ok else'REFUSED'),(name,label,data)
 op=O/(name+'-'+label+'-output.json');op.write_text(got.stdout)
 return dict(service=name,case=label,command=[str(x)for x in cmd[:-1]]+['<scratchoversize>'if label=='oversize'else str(req.relative_to(R))],request_sha256=hashlib.sha256(raw.encode()).hexdigest(),exit_code=got.returncode,status=data['status'],output=pin(op))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(call,cases))
assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==digest for p,digest in before.items()),'Frozen research output mutation'
result=dict(schema='Theory434RootPublicServiceValidation-v1',status='PASS',rows=rows,services=5,calls=len(rows),changed_parameters_recomputed=True,frozen_research_outputs_unchanged=len(before),no_native_promotion=True,automatic_promotions=0)
(D/'public-service-validation-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',len(rows),'publiccalls; frozenoutputs',len(before),'unchanged')
