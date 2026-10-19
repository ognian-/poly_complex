from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,subprocess,sys
H=Path(__file__).resolve().parent;R=H.parents[2];C=R/'campaign-code/theory439/moving/compressed_recipe_checker_v1.py'
def pin(p):b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
base=json.loads((R/'campaign-code/theory439/moving/requests/positive.json').read_text());cases=[]
for label,changes,ok,den in [('basis',{},True,128),('changed',{'p':'1/2','q':'3/5','component_delta':7},True,1280),('integralrecipe',{'p':'128','require_integral_cycle_coefficients':True},True,1),('integralclass_not_recipe',{'p':'8','require_integral_cycle_coefficients':True},False,None),('booleancomponent',{'component_delta':False},False,None),('wrongdomain',{'domain':'all-branches'},False,None),('oversizedcoefficient',{'p':'1025'},False,None),('numericcoefficient',{'q':1},False,None)]:
 d=deepcopy(base);d.update(changes);f=H/(label+'-request-v1.json');f.write_text(json.dumps(d)+'\n');cases.append((label,f,ok,den))
rows=[];before=pin(C)
for label,f,ok,den in cases:
 proc=subprocess.run([sys.executable,str(C),'--input',str(f)],capture_output=True,timeout=40);value=json.loads(proc.stdout)
 assert proc.returncode==(0 if ok else 2) and value['accepted'] is ok and type(value['automatic_promotions']) is int and value['automatic_promotions']==0
 if ok:
  assert value['common_coefficient_denominator']==den and value['optimality_claimed'] is False
  if label=='changed':assert value['component']=={'xi_exponent':0,'target_parameter_sign':-1}
 out=H/(label+'-output-v1.json');out.write_bytes(proc.stdout);rows.append(dict(case=label,accepted=ok,request=pin(f),output=pin(out)))
assert before==pin(C)
result=dict(schema='Theory439IndependentMovingChild-v1',status='PASS',child=before,cases=rows,accepted=3,rejected=5,native_dispatch=False,root_admission=False,automatic_promotions=0)
(H/'independent-child-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'status':'PASS','accepted':3,'rejected':5}))
