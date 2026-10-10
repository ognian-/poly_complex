from pathlib import Path
from collections import defaultdict
import json,sys
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
p=json.load(open(O/'native-singular-triangulation-receipt-v2.json'))
def canonical(vs):
 shift=tuple(3*(a//3)for a in vs[0]);return tuple(tuple(a-b for a,b in zip(v,shift))for v in vs)
J={(z['degree'],z['address']):{tuple(map(tuple,s['vertices'])):s['coefficient']for s in z['affine_simplex_lifts']}for z in p['columns']}
checks=0
for (n,a),terms in J.items():
 v,I=C.decode_cell(n,a)
 for ax in range(4):
  vv=tuple((x+int(k==ax))%3 for k,x in enumerate(v));b=C.cell_address(vv,I)
  rhs=defaultdict(int)
  for vs,c in terms.items():
   shifted=tuple(tuple(x+int(k==ax)for k,x in enumerate(v))for v in vs)
   rhs[canonical(shifted)]+=c
  assert dict(rhs)==J[(n,b)];checks+=1
out=dict(schema='theory370-finite-deck-native-J-equivariance-v1',status='PASS',actual_map='Kuhn native cubical→singular J on original T4 three-skeleton',action='four commuting geometric translations by1/3 with order3: actual C3^4 action',source='native cellular chains degrees0..3 with1215actualaddresses',target='full affine singular maps modulo constant integer deck translations',exact_generator_cell_squares=checks,expected_standing_client_action='property-T/ICC arithmetic lattice, actual boundary/building and marked subgroup coefficients',standing_action_map_supplied=False,standing_EquivariantChainMap=False,authority='receiver-local exact finite geometric equivariance',automatic_promotions=0)
(O/'finite-deck-J-equivariance-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',actual_finite_deck_squares=checks,standing_hard_gate=False)))
