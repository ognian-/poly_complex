"""New exact endpoint separation, using completed old moment bounds as inputs."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
source='campaign-code/theory372/analytic/outward-evaluator-v1.json'
raw=(R/source).read_bytes();x=json.loads(raw)['actual_strict_reset_choices']
p=Q(x['p']['lower']);plus=Q(x['seventh_moment_plus']['lower'])
minus=Q(x['seventh_moment_minus']['upper'])
assert 0<p<Q(x['p']['upper'])<1
assert plus>Q(7,10)>Q(1,6) and minus<Q(-7,10)<0
gaps=dict(plus=p*(plus-Q(1,6))/2,minus=p*(-minus)/2)
assert all(g>0 for g in gaps.values())
out=dict(schema='Theory378DegreeSevenFullLawProbe-v1',status='PASS',
         necessary_input=dict(path=source,bytes=len(raw),sha256=sha256(raw).hexdigest()),
         proof='degree7-original-law-proof-v1.md',
         physical_normalized_seventh_moment_open_interval=['0','1/6'],
         completed_choice_bounds=dict(plus_lower=str(plus),minus_upper=str(minus)),
         actual_density='1+(1/2) cos(14 pi theta1)',
         norm_difference_positive_lower_bounds={k:str(v) for k,v in gaps.items()},
         original_receiver='L(F570) tensor L-infinity(T3), original marked coefficient algebra',
         old_evaluator_replayed=False,original81_native_adapter=False,
         full_parent_closed=False,automatic_promotions=0)
(D/'degree7-original-law-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',positive_gaps={k:float(v) for k,v in gaps.items()})))
