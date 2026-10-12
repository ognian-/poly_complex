"""Fresh public execution-function probes; no forged root admission or global writes."""
from pathlib import Path
from hashlib import sha256
import json,sys,gzip,concurrent.futures,os,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
os.environ['OPENBLAS_NUM_THREADS']='1'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
x=json.loads((D/'proposed-checked-service-registry-v1.json').read_bytes());rows=x['services'][134:]
# Read the actual live admitted prefix through its public qualified loader.
old,_,_,qual=qualified.load(str(R/'search-current.json'));assert old==x['services'][:134]
cases=[(row,role,row[role+'_example'])for row in rows for role in ['positive','changed','hostile']]
# Newly discovered useful partials, preserving their true budget meanings.
for sid,path in [('t388-analytic-interval','interval-partial-input-v1.json'),('t388-analytic-halfstein','halfstein-partial-input-v1.json'),('t388-analytic-moving','moving-reviewed-exhaustion-input-v2.json')]:
 cases.append((next(r for r in rows if r['id']==sid),'partial',pin(R/'campaign-code/theory388/review-analytic'/path)))
def job(t):
 row,role,ref=t;out,code=core.execute(row,qualified.strict_input(core.read_pin(ref)));out=qualified.qualify_result(out,None)
 p=D/'service-probes'/(row['id']+'-'+role+'-v1.json.gz');p.write_bytes(gzip.compress(json.dumps(out,sort_keys=True,separators=(',',':')).encode(),mtime=0))
 expected='guard-rejected'if role=='hostile'else 'checked-partial'if role=='partial'else 'checked'
 passed=out['status']==expected and code==(2 if role=='hostile'else 0)
 extra={}
 if row['id']=='t388-analytic-interval':
  o=out.get('output',{});e=o.get('local_typed_engine',{})
  if role!='hostile':
   extra=dict(engine_status=e.get('status'),engine_checker_calls=e.get('checker_calls'),engine_success_only=o.get('engine_success_only'),direct_comparison_counts_as_engine_success=o.get('direct_comparison_counts_as_engine_success'))
   passed=passed and o.get('direct_comparison_counts_as_engine_success')is False
   if role=='partial':passed=passed and e['checker_calls']==1 and e['status']=='budget-stop' and o['engine_success_only']is False
 return dict(service=row['id'],case=role,input=ref,output=pin(p),returncode=code,status=out['status'],expected=expected,pass_contract=passed,**extra)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(job,cases))
controls=[]
for raw,label in [(b'{"schema":"x","schema":"y"}','duplicate'),(b'{"schema":"x","x":NaN}','nan')]:
 try:qualified.strict_input(raw);ok=False
 except ValueError:ok=True
 controls.append(dict(case=label,passed=ok))
for label,ref in [('changed-pin',dict(x['services'][-1]['implementation'],sha256='0'*64)),('missing-producer',dict(path='campaign-code/theory388/review-runtime/absent.json',bytes=0,sha256='0'*64))]:
 try:core.read_pin(ref);ok=False
 except ValueError:ok=True
 controls.append(dict(case=label,passed=ok))
# Geometry producer digest controls without touching either real producer artifact.
g=next(r for r in rows if r['id']=='t388-cm11-integral-pairing')
for ref in [p for p in g['dependencies']if p['path'].endswith(('CM11-order-pairing-v1.json','CM11-integral-composition-v1.json'))]:
 try:core.read_pin(dict(ref,sha256='0'*64));ok=False
 except ValueError:ok=True
 controls.append(dict(case='changed-declared-producer-pin',producer=ref['path'],passed=ok))
assert all(r['pass_contract']for r in results),[(r['service'],r['case'],r['status'])for r in results if not r['pass_contract']]
assert all(r['passed']for r in controls)
report=dict(schema='Theory388PublicContractAudit-v1',status='PASS',automatic_promotions=0,registry=pin(D/'proposed-checked-service-registry-v1.json'),probe_results=results,strict_parser_and_pin_controls=controls,inherited_services_loaded=134,inherited_qualification_count=len(qual),new_services=21,public_execution_function=True,root_admission_forged=False,public_config_load_pending_root_admission=True,unchanged_inherited_services_not_reexecuted=True)
(D/'service-audit-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',probes=len(results),controls=len(controls),new_services=21)))
