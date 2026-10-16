from common_v1 import *
import subprocess
b=dict(receiver='actual-C49-E0-annular-A',radius='11/6',orientation=-1,turns=6,terms=35,subdivisions=768)
rows=[]
for kind,req in [('changed-valid',b),('turns',dict(b,turns=3)),('receiver',dict(b,receiver='original-K3-134-integral-marking')),('radius',dict(b,radius='1')),('boolean',dict(b,orientation=True)),('extra',dict(b,original_marking=True)),('noncanonical',dict(b,radius='4/2'))]:
 p=D/'requests'/('ns-period-'+kind+'-v1.json');put(p,req);cmd=['python','-B',str((D/'checked_ns_period_v1.py').relative_to(ROOT)),str(p.relative_to(ROOT))];r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=150);out=json.loads(r.stdout);rp=D/'responses'/p.name;rp.write_text(r.stdout);assert(out['status']=='CHECKED-INSTANCE')==(kind=='changed-valid'),(kind,out);rows.append(dict(case=kind,request=pin(p),response=pin(rp),command=cmd,exit_code=r.returncode,status=out['status']))
put('ns-service-tests-v1.json',dict(schema='Theory423NSServiceTests-v1',scope_addendum='New actual C49 period service arrived after initial four-service freeze; fresh11/6 reversed orientation35terms768boxes and six hostile controls frozen in this script before execution.',tests=rows,wrapper=pin(D/'checked_ns_period_v1.py'),automatic_promotions=0));print('PASS NS',len(rows))
