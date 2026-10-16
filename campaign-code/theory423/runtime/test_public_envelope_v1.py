from common_v1 import *
import subprocess,concurrent.futures
base=read(D/'base-requests-v1.json');base['ns-period']=read(D/'requests/ns-period-changed-valid-v1.json');jobs=[]
for family,r in base.items():
 for kind,service in [('valid',family),('wrong-service','unprovided')]:
  p=D/'requests'/('public-'+family+'-'+kind+'-v1.json');put(p,dict(schema='Theory423CheckedServiceRequest-v1',service=service,parameters=r));jobs.append((family,kind,p))
def run(j):
 f,k,p=j;cmd=['python','-B',str((D/'published_candidates_v1.py').relative_to(ROOT)),f,str(p.relative_to(ROOT))];r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=150);rp=D/'responses'/p.name;rp.write_text(r.stdout);o=json.loads(r.stdout);assert(o['status']=='CHECKED-INSTANCE')==(k=='valid'),(j,o)
 return dict(service=f,case=k,command=cmd,exit_code=r.returncode,request=pin(p),response=pin(rp),status=o['status'])
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(run,jobs))
put('public-envelope-tests-v1.json',dict(schema='Theory423PublicEnvelopeTests-v1',tests=rows,count=len(rows),wrapper=pin(D/'published_candidates_v1.py'),all_expected=True,automatic_promotions=0));print('PASS',len(rows),'public envelope calls')
