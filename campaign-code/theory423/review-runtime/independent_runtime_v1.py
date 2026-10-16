from pathlib import Path
from hashlib import sha256
import json,sys,copy,subprocess,concurrent.futures,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
from checked_source_service import execute
registry=json.loads((R/'campaign-code/theory423/runtime/proposed-service-registry-v1.json').read_text())
rows={r['family']:r for r in registry['services'][-5:]}
base=json.loads((R/'campaign-code/theory423/runtime/base-requests-v1.json').read_text())
base['ns-period']=json.loads((R/'campaign-code/theory423/runtime/requests/ns-period-changed-valid-v1.json').read_text())
base['moment5']['g']='17/23'
base['gamma-quantile'].update(shape='7/4',probability='2/5',width='1/4294967296')
base['gem-rational'].update(alpha='5/2',selection_shape='3/4')
base['central-divisor'].update(a=13,b=9)
base['ns-period'].update(radius='13/6',orientation=1,terms=24,subdivisions=1024)
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,d):p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
jobs=[]
for f,p in base.items():
 for case in ['changed','wrong-receiver','boolean-integer']:
  q=copy.deepcopy(p)
  if case=='wrong-receiver':q['receiver']+='-unprovided'
  if case=='boolean-integer':
   k={'moment5':'arity','gamma-quantile':'shape','gem-rational':'attempt','central-divisor':'a','ns-period':'turns'}[f];q[k]=True
  data=dict(schema='Theory423CheckedServiceRequest-v1',service=f,parameters=q)
  jobs.append((f,case,data))
def run(j):
 f,case,data=j;out,code=execute(rows[f],data);p=D/(f+'-'+case+'-output-v1.json');put(p,out)
 expected='checked' if case=='changed' else 'guard-rejected'
 return dict(service=f,case=case,request=data,response=pin(p),status=out['status'],expected=expected,passed=out['status']==expected,code=code)
t=time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(run,jobs))
# Malformed bytes must be tested before the dispatcher consumes JSON.
malformed=[('duplicate','{"schema":"Theory423CheckedServiceRequest-v1","schema":"Theory423CheckedServiceRequest-v1","service":"moment5","parameters":{}}'),('nan','{"schema":"Theory423CheckedServiceRequest-v1","service":"moment5","parameters":{"g":NaN}}'),('array','[]'),('malformed','{"'),('oversize',' '*100001+'{}')]
for case,raw in malformed:
 p=D/('malformed-'+case+'-v1.json');p.write_text(raw)
 c=subprocess.run([sys.executable,'-B','campaign-code/theory423/runtime/published_candidates_v4.py','moment5',str(p)],cwd=R,capture_output=True,text=True,timeout=20)
 out=json.loads(c.stdout);op=D/('malformed-'+case+'-output-v1.json');put(op,out)
 results.append(dict(service='moment5',case=case,response=pin(op),request=pin(p),status=out['status'],expected='guard-rejected',passed=out['status']=='guard-rejected' and c.returncode==2,code=c.returncode))
put(D/'independent-runtime-tests-v1.json',dict(schema='Theory423IndependentRuntimeReviewChecks-v1',tests=results,total=len(results),all_passed=all(x['passed'] for x in results),seconds=time.time()-t,implementation=pin(__file__),actual_dispatcher=pin('apoly/checked_source_service.py'),registry=pin('campaign-code/theory423/runtime/proposed-service-registry-v1.json'),authority='Independent runtime check only; underlying mathematical review is separate',automatic_promotions=0))
print(json.dumps(dict(total=len(results),all_passed=all(x['passed']for x in results),seconds=time.time()-t,changed=[dict(service=x['service'],status=x['status'])for x in results if x['case']=='changed'])))
