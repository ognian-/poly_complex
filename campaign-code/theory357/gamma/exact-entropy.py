"""A new faithful actual81-density witness; rational log enclosures, no optimum."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parents[3]

def log_interval(z, n=40):
    y = (z-1)/(z+1)
    partial = 2*sum((y**(2*k+1)/F(2*k+1) for k in range(n)), F(0))
    error = 2*abs(y)**(2*n+1)/(F(2*n+1)*(1-y*y))
    return partial-error, partial+error

def ratio(e):
    a, b = 1+e, 1-e/2
    assert a > 0 and b > 0 and e > 0
    la, lb = log_interval(a), log_interval(b)
    dlo, dhi = a*la[0]+2*b*lb[0], a*la[1]+2*b*lb[1]
    plo, phi = e*(la[0]-lb[1]), e*(la[1]-lb[0])
    assert dlo > 0 and plo > 0
    return plo/dhi, phi/dlo

new = ratio(F(249,500)); old = ratio(F(1,2))
assert new[1] < old[0] < 2
pin = lambda p: dict(path=p,sha256=sha256((ROOT/p).read_bytes()).hexdigest())
out = dict(schema='Theory357ExactEntropyWitness-v1',automatic_promotions=0,
           epsilon='249/500',eigenvalues=['749/500','751/1000'],multiplicities=[27,54],
           actual_receiver='M81 with tau=Tr/81; E rho=I; same native character',
           ratio_over_Psi3_interval=list(map(str,new)),
           old_ratio_over_Psi3_interval=list(map(str,old)),
           strictly_improves_half_witness=True,log_series_terms=40,
           proof='atanh series with geometric absolute tail; interval division of positive numbers',
           c_opt_lower='81q4',c_opt_upper='Psi(3)*R(249/500)',
           optimality_proved=False,stationary_point_numeric_only='0.49797628470156038',
           pins=[pin('theory356-gamma.md'),pin('theory354-clock.md'),pin('theory355-entropy.md'),
                 pin('campaign-code/theory357/gamma/exact-entropy.py')])
(ROOT/'campaign-code/theory357/gamma/exact-entropy.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact faithful entropy upper witness strictly improves epsilon1/2')
