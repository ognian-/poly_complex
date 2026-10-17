from pathlib import Path
import json,re
from decimal import Decimal,localcontext
D=Path(__file__).parent
rows=[]
with localcontext()as ctx:
 ctx.prec=80
 independent=json.loads((D/'gamma-independent-output-v2.json').read_text())['rows']
 for name,r in zip(['gamma-public-original-output-v1.json','gamma-public-changed-output-v3.json'],independent):
  z=json.loads((D/name).read_text());m=re.fullmatch(r'\[([^ ]+) \+/- ([^ ]+)\]',z['density']);center,radius=map(Decimal,m.groups());v=Decimal(r['Bromwich_density']);assert abs(v-center)<radius
  m=re.fullmatch(r'\[([^ ]+) \+/- ([^ ]+)\]',z['base_score']);center,radius=map(Decimal,m.groups());score=Decimal(r['centered_difference_score']);difference=abs(score-center);assert difference<Decimal('1e-11')
  rows.append(dict(alpha=r['alpha'],x=r['x'],numerical_Bromwich_density_within_certified_interval=True,finite_difference_score_agreement_tolerance='1e-11',score_difference=str(difference),authority='Numerical corroboration only; finite-difference score has its own truncation error and is not interval authority.'))
refine=json.loads((D/'bits-refine-output-v1.json').read_text());assert refine['status']=='PASS'and refine['result_status']=='REFINE'and refine['retained_history'][0]['consumed_prefix']=='0'*16
prym=json.loads((D/'original-prym-map-output-v1.json').read_text());assert all(r['exact_CM_action_intertwining']and r['exact_restricted_polarization_pullback']and r['independent_period_composition_overlap']for r in prym['rows'])
z=dict(schema='Theory431AnalyticIndependentCorroboration-v1',status='PASS',Gamma_numerical_checks=rows,actual_nested_REFINE_preserved=True,original_Prym_integer_and_second_period_composition=True,automatic_promotions=0)
(D/'independent-checks-output-v1.json').write_text(json.dumps(z,indent=2)+'\n');print(json.dumps(z,indent=2))
