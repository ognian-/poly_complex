from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,subprocess
R=Path('.');D=R/'campaign-code/theory439/review-k3';child='campaign-code/theory439/root/k3/integral_gluing_checker_v1.py';raw=(R/child).read_bytes()
cases=[('generic2','2','gluing',True),('changed7over4','7/4','gluing',True),('actualCM','1/3','cm',True),('singular0','0','gluing',False),('singular1','1','gluing',False),('singularminus1','-1','gluing',False),('wrongCM','2','cm',False),('unmarkednegativeCM','-1/3','cm',False),('nonrational','nonsense','gluing',False)]
def run(c):
 label,a,mode,ok=c;p=subprocess.run(['bash','campaign-code/theory361/run-python.sh',child,'--a='+a,'--mode',mode],capture_output=True,timeout=90)
 d=json.loads(p.stdout);assert p.returncode==(0 if ok else 2) and d['status']==('PASS' if ok else 'REJECT')
 assert type(d['automatic_promotions']) is int and d['automatic_promotions']==0
 if ok:assert d['old_H1_comparison_verified_by_this_finite_checker'] is False and d['arithmetic_Y_isomorphism'] is False
 if label=='actualCM':assert d['cm']['kummer_determinant']==108
 if label=='changed7over4':assert d['parameter']=='7/4'
 f=D/(label+'-output-v1.json');f.write_bytes(p.stdout)
 return dict(case=label,accepted=ok,exit_code=p.returncode,output=dict(path=str(f),bytes=len(p.stdout),sha256=sha256(p.stdout).hexdigest()))
with ThreadPoolExecutor(max_workers=2) as pool:out=list(pool.map(run,cases))
assert (R/child).read_bytes()==raw
r=dict(schema='Theory439K3IndependentChildExecution-v1',status='PASS',child=dict(path=child,bytes=len(raw),sha256=sha256(raw).hexdigest()),accepted=3,rejected=6,cases=out,native_dispatch=False,root_admission=False,automatic_promotions=0)
(D/'independent-child-execution-v1.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({'status':'PASS','accepted':3,'rejected':6}))
