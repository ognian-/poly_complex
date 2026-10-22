from pathlib import Path
import subprocess,json,sys
P=Path(__file__).resolve().parent
rows=[]
for f in sorted((P/'requests').glob('*.json')):
 r=subprocess.run([sys.executable,str(P/'period_integrality_v1.py'),'--input',str(f)],text=True,capture_output=True)
 out=json.loads(r.stdout);name=f.stem
 valid=name in ['positive','changed-integral','changed-rational','projective-hostile','algebraic-pairing-hostile']
 assert r.returncode==(0 if valid else 2),(name,r.stdout,r.stderr)
 if valid:
  want={'positive':1,'changed-integral':1,'changed-rational':6,'projective-hostile':2,'algebraic-pairing-hostile':2}[name]
  assert out['least_positive_integral_multiplier']==want and out['integral']==(want==1)
  if name=='projective-hostile':assert out['all_affine_periods_integral']and out['separating_integral_cycle']['cycle_type']=='degree-one-plane'
  if name=='algebraic-pairing-hostile':assert out['all_pairings_with_residual_algebraic_basis_integral']and out['separating_integral_cycle']['cycle_type']=='integral-Pham-translate'
 rows.append({'case':name,'status':out['status'],'exit_code':r.returncode,'integral':out.get('integral'),'multiplier':out.get('least_positive_integral_multiplier'),'witness':out.get('separating_integral_cycle')})
print(json.dumps({'schema':'Theory442OcticPeriodAdapterValidation-v1','status':'PASS','cases':rows,'automatic_promotions':0},indent=2))
