"""Exact cylinder overlap coefficients for the actual F2 boundary receiver."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json

OUT=Path(__file__).parent
ROOT=OUT.parents[2]
rows=[]
for n in range(1,257):
    p=[Q(3,4)]+[Q(1,2*3**j) for j in range(1,n)]+[Q(3,4*3**n)]
    assert sum(p)==1
    assert sum(p[j]*Q(3)**(2*j-n) for j in range(n+1))==1
    # After factoring 3^(-n/2), the square-root density coefficient is rational.
    a=sum(p[j]*3**j for j in range(n+1))
    assert a==1+Q(n,2)
    # Cauchy--Schwarz bounds require a_n<=1, with strict inequality n>0.
    assert a*a < 3**n
    rows.append(dict(word_length=n,square_root_density_coefficient=str(a),
                     exact_integral_density=1,probability_sum=1))
# With r^2=1/3, P_r + (r/2)d_r P_r has numerator2/9.
# Evaluate the symbolic numerator coefficient of cos(theta) after division by r.
u=Q(1,3)
assert -1+3*u==0 and 1-2*u-u*u==Q(2,9)
pins=[]
for s in ['campaign-code/theory399/af-source/constructions-and-bounds-v1.md',
          'campaign-code/theory400/root/boundary-heat-output-v1.json']:
    b=(ROOT/s).read_bytes();pins.append(dict(path=s,bytes=len(b),sha256=sha256(b).hexdigest()))
out=dict(schema='Theory401BoundaryCompactObstruction-v1',automatic_promotions=0,
    inputs=pins,exact_cases=rows,
    receiver='L2(X,nu;H_phi), U_g xi(x)=sqrt(r_g(x)) V_g xi(g^-1 x), actual uniform nonbacktracking boundary and PF fibre',
    all_length_formula='integral sqrt(r_(s^n)) dnu=(1+n/2)3^(-n/2), n>=0',
    weak_decay='|<U_(s^n)xi,eta>| <= ||xi||_infinity ||eta||_infinity (1+n/2)3^(-n/2) for bounded fibre sections; density and unitarity extend weak decay to all L2 sections',
    compact_obstruction='Any positive compact K commuting U_s is zero: a nonzero eigenvalue would give a nonzero finite-dimensional U_s-invariant eigenspace, contradicting weak decay.',
    heat_consequence='No nonzero trace-class positive heat operator can commute with U_s on this actual boundary representation; in particular no selfadjoint nonnegative generator with finite Hilbert heat trace can have this equivariance.',
    scalar_cyclic_spectral_density='With dtheta/(2pi), f(theta)=(2/9)/(4/3-2cos(theta)/sqrt(3))^2. This concerns the scalar boundary state vector, not arbitrary fibre states.',
    guards=['Exact equivariance with the canonical RN unitary representation is essential.',
            'The stationary UCP operator is not the symmetric average of these unitaries.',
            'Normalized algebra/state traces are not Hilbert-space heat traces.',
            'Changed generators without this equivariance, other representations/carriers and infinite Hilbert trace remain eligible.',
            'The full representation statement is a written argument; the finite coefficient checks do not themselves prove it.'],
    native_composable=False,whole_parent_closed=False)
p=OUT/'boundary-compact-obstruction-output-v1.json'; assert not p.exists()
p.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('PASS256 exact RN overlap cases and spectral density numerator; all-scale proof remains written')
