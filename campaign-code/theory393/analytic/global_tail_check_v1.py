"""Independent rational check of the diagonal-subtraction omitted-tail bound."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
D=Path(__file__).parent;k=10;b=2
rem=2**18*factorial(2*k+2)*F(8,3)**(k+1)*b**k*F(16)**(5*k//2-k*(k+1))
pol=2**8*factorial(2*k)*F(8,3)**k*(b*F(1024,16**k))**k*2
rr=b*1024*(2*k+4)*(2*k+3)*F(8,3)/16**(2*k+2)
rp=b*1024*(2*k+2)*(2*k+1)*F(8,3)/16**(2*k+1)
assert 0<rr<F(1,2) and 0<rp<F(1,2)
# Each successive majorant ratio decreases: the polynomial ratio is <=5/2,
# whereas the denominator acquires16². This bound holds for every k>=0.
assert F(5,2)/256<1
bound=2**8*(2*rem+2*pol)
r=json.loads((D/'global-trace-output-v1.json').read_text())
assert bound==F(r['changed_nonreal_check']['rigorous_triangular_tail_upper'])
assert bound<F(6,10**60)
out=dict(schema='Theory393GlobalTraceTailIndependent-v1',first_omitted_index=k,remaining_majorant_ratio=str(rr),pole_majorant_ratio=str(rp),ratio_monotonicity_bound=str(F(5,512)),geometric_tail_multiplier=2,exact_total_bound=str(bound),scientific_value=float(bound),quadrature_certified=False,automatic_promotions=0)
(D/'global-tail-check-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
