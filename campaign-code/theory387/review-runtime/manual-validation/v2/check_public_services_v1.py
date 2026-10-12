"""Check newly admitted contracts through the actual public maintained config."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,concurrent.futures,copy
D=Path(__file__).resolve().parent;R=next(p for p in D.parents if (p/'apoly/checked_source_service_qualified.py').is_file())

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);return json.loads((p if p.is_absolute()else R/p).read_bytes())
def payload(x):
 if isinstance(x,dict):return {k:payload(v)for k,v in x.items()if k!='elapsed_seconds'}
 if isinstance(x,list):return[payload(v)for v in x]
 return x

def main():
 for alias,snapshot in [('search-current.json','theory387-search-current-v2.json'),('search-manual.md','theory387-search-manual-v2.md')]:assert(R/alias).read_bytes()==(R/snapshot).read_bytes()
 registry=read('atlas-deltas/theory387/checked-source-services-v1.json');old=read('atlas-deltas/theory386/checked-source-services-v1.json');new=registry['services'][len(old['services']):];assert registry['services'][:len(old['services'])]==old['services']
 frozen=dict(schema='Theory387ActualPublicServicesFreeze-v1',config=pin('theory387-search-current-v2.json'),maintained_config=pin('search-current.json'),registry=pin('atlas-deltas/theory387/checked-source-services-v1.json'),admission=pin('campaign-code/theory387/root/checked-service-admission-v2.json'),services=[dict(id=r['id'],positive=r['positive_example'])for r in new],purpose='Actual public route and dependency validation after root admission; repeated core examples are not new mathematical evidence.',automatic_promotions=0)
 p=D/'public-services-frozen-v1.json';assert not p.exists();p.write_text(json.dumps(frozen,indent=2,sort_keys=True)+'\n')
 def call(row):
  sid=row['id'];ref=row['positive_example'];assert pin(ref['path'])==ref
  cmd=['python3','apoly/checked_source_service_qualified.py','execute',sid,'--input',ref['path']]
  p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=360);op=D/(sid+'-public-output.json');ep=D/(sid+'-public-stderr.txt');assert not op.exists();op.write_text(p.stdout);ep.write_text(p.stderr)
  out=json.loads(p.stdout);assert p.returncode==0 and out['status']in('checked','checked-partial'),(sid,p.returncode,p.stderr)
  assert out['configuration']['sha256']==frozen['maintained_config']['sha256']and not out['atlas_mutated']and not out['native_source_port']
  prior='campaign-code/theory387/review-runtime/service-probes/'+sid+('-v2'if sid=='t387-integral-chain-metric'else'')+'-positive.json';expected=read(prior)
  assert payload(out['output'])==payload(expected['output']),(sid,'Changed mathematical payload beyond elapsed instrumentation')
  return dict(service=sid,status=out['status'],nested_status=out['output'].get('status'),native_ports=0,input=ref,stdout=pin(op),stderr=pin(ep),returncode=p.returncode,command=cmd,supplied_input_sha256=out['supplied_input_sha256'],mathematical_payload_equal_to_prior_core_receipt=True,prior_core_receipt=pin(prior))
 with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(call,new))
 for key in ['config','maintained_config','registry','admission']:assert pin(frozen[key]['path'])==frozen[key]
 out=dict(schema='Theory387ActualPublicServiceValidation-v1',status='PASS',freeze=pin(D/'public-services-frozen-v1.json'),actual_public_invocations=len(rows),new_services_tested=len(rows),inherited_services_replayed=0,rows=rows,all_mathematical_payloads_unchanged=True,comparison_quotient='Only elapsed_seconds instrumentation omitted; all mathematical data retained.',admission_forged=False,automatic_promotions=0)
 (D/'public-services-review-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',actual_public_invocations=len(rows))))
if __name__=='__main__':main()
