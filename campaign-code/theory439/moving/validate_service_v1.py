from pathlib import Path
import json,subprocess,sys,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[2]
base=json.loads((H/'requests/positive.json').read_text());cases=[]
for d in range(8):cases.append((f'component-{d}',dict(base,component_delta=d),True))
cases += [('changed-rational',dict(base,p='2/3',q='5/7',component_delta=3),True),('integral-displayed-recipe',dict(base,p='128',require_integral_cycle_coefficients=True),True),('zero',dict(base,p='0',q='0',require_integral_cycle_coefficients=True),True),('integral-class-fractional-recipe',dict(base,p='8',require_integral_cycle_coefficients=True),False),('boolean-component',dict(base,component_delta=True),False),('float-component',dict(base,component_delta=1.0),False),('out-of-range-component',dict(base,component_delta=8),False),('wrong-domain',dict(base,domain='all-octic-Hodge-classes'),False),('numeric-rational',dict(base,p=1),False),('zero-denominator',dict(base,p='1/0'),False),('oversized-rational',dict(base,p='1025'),False),('false-authority',dict(base,automatic_promotions=0),False),('numeric-integral-flag',dict(base,require_integral_cycle_coefficients=0),False)]
checks=[]
for name,request,expected in cases:
 f=H/'requests'/f'{name}.json';f.write_text(json.dumps(request,indent=2)+'\n')
 proc=subprocess.run([sys.executable,str(H/'compressed_recipe_checker_v1.py'),'--input',str(f)],capture_output=True,text=True)
 out=json.loads(proc.stdout);assert out['accepted'] is expected and proc.returncode==(0 if expected else 2)
 if expected:
  assert out['automatic_promotions']==0 and out['optimality_claimed']is False
  assert out['common_coefficient_denominator']%out['ambient_necessary_denominator']==0
 (H/f'service-{name}-output-v1.json').write_text(proc.stdout)
 checks.append(dict(case=name,expected_accept=expected,accepted=out['accepted'],exit_code=proc.returncode,error=out.get('error'),denominator=out.get('common_coefficient_denominator')))
for name,raw in [('duplicate-json-key','{"schema":"x","schema":"y"}'),('nonfinite-json','{"p":NaN}'),('oversized','x'*65537)]:
 f=H/'requests'/f'{name}.json';f.write_text(raw)
 p=subprocess.run([sys.executable,str(H/'compressed_recipe_checker_v1.py'),'--input',str(f)],capture_output=True,text=True);out=json.loads(p.stdout);assert p.returncode==2 and out['accepted']is False
 checks.append(dict(case=name,expected_accept=False,accepted=False,exit_code=2,error=out['error']))
(H/'service-validation-v1.json').write_text(json.dumps(dict(schema='Theory439CompressedRecipeValidation-v1',status='PASS',checks=checks,accepted=sum(x['accepted']for x in checks),rejected=sum(not x['accepted']for x in checks),automatic_promotions=0),indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(checks),accepted=sum(x['accepted']for x in checks))))
