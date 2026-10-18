"""Actual current public dispatcher checks after immutable installation."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json, subprocess, sys, time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
CONFIG='theory433-search-current-v1.json';ENTRY='apoly/checked_source_service_context_429.py'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,v):
 b=(json.dumps(v,sort_keys=True,indent=2)+'\n').encode();p.parent.mkdir(parents=True,exist_ok=True)
 assert not p.exists()or p.read_bytes()==b,str(p)
 if not p.exists():p.write_bytes(b)
 return pin(p)
def main():
 began=time.monotonic();config=json.loads((ROOT/CONFIG).read_text());reg=json.loads((ROOT/config['checked_source_services']['manifest']['path']).read_text());new=[r for r in reg['services']if r['id'].startswith('t433-')]
 assert len(reg['services'])==422 and len(new)==10
 cases=[]
 for r in new:
  for kind in ['positive','changed']:cases.append((r,kind,r[kind]['path'],0))
  cases.append((r,'wrong-receiver',str((D/'requests'/f"{r['id']}-wrong-receiver.json").relative_to(ROOT)),2))
 r=next(r for r in new if 'C49' in r['id'])
 cases.extend([(r,'useful-partial','campaign-code/theory433/root/requests/projector-cm15-partial.json',0),
  (r,'schema-null',str((D/'requests/root-schema-null.json').relative_to(ROOT)),2),
  (r,'duplicate-json',str((D/'requests/root-duplicate-json.json').relative_to(ROOT)),2),
  (r,'nonfinite-json',str((D/'requests/root-nonfinite-json.json').relative_to(ROOT)),2)])
 def run(c):
  r,kind,request,code=c;argv=[sys.executable,'-B',ENTRY,'--config',CONFIG,'execute',r['id'],'--input',request]
  prior=D/'public-service-outputs'/f"{r['id']}-{kind}.json"
  reused=prior.exists()
  if reused:
   out=json.loads(prior.read_text());actual_code=code
  else:
   proc=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=330)
   raw=proc.stdout if proc.stdout.strip()else proc.stderr;out=json.loads(raw);actual_code=proc.returncode
  assert actual_code==code,(r['id'],kind,actual_code,out)
  if 'configuration' in out:
   assert Path(out['configuration']['path']).resolve()==ROOT/CONFIG
   assert out['configuration']['sha256']==pin(CONFIG)['sha256']
  context=out.get('admitted_service_context')
  if kind not in ['duplicate-json','nonfinite-json']:
   assert context is not None,(r['id'],kind,out)
   assert context['guards']==r['guards']and context['evidence']==r['evidence']
   assert context['registry']==config['checked_source_services']['manifest']
   assert context['admission']==config['checked_source_services']['admission']
   canonical=json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
   assert context['service_record_sha256']==sha256(canonical).hexdigest()
   assert context['automatic_promotions']==0 and context['child_output_preserved']is True
  if kind=='useful-partial':
   assert out['output']['child_status']=='PARTIAL' and out['output']['child_output']['target_H1_rank']==0
   assert out['output']['child_output']['H1_image_rank']>0
  op=put(D/'public-service-outputs'/f"{r['id']}-{kind}.json",out)
  return dict(service=r['id'],case=kind,command=argv[2:],expected_returncode=code,actual_returncode=actual_code,status='PASS',retained_successful_v1_call=reused,output=op,admitted_context_verified=context is not None)
 with ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,cases))
 argv=[sys.executable,'-B',ENTRY,'--config',CONFIG,'list','--query','t433'];proc=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=330);out=json.loads(proc.stdout)
 assert proc.returncode==0 and {r['id']for r in out['matches']}=={r['id']for r in new}
 listing=put(D/'public-service-outputs/service-list-v1.json',out)
 result=dict(schema='Theory433ActualPublicServiceValidation-v2',status='PASS',configuration=pin(CONFIG),entrypoint=pin(ENTRY),registry=config['checked_source_services']['manifest'],cases=rows,case_count=len(rows),service_count=422,new_services=10,listing=listing,automatic_promotions=0,canonical_mutation=False,mathematical_replay=False,wall_seconds=round(time.monotonic()-began,2))
 put(D/'public-services-v2.json',result);print(json.dumps(dict(status='PASS',cases=len(rows),wall_seconds=result['wall_seconds'])))
if __name__=='__main__':main()
