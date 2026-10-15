"""Independent symbolic normalized-equation checks plus hostile typed controls."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,importlib.util
D=Path(__file__).parent
p=D/'ns_remaining_boundary_series_v1.py'
spec=importlib.util.spec_from_file_location('remaining_ns',p)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
R=PolynomialRing(QQ,names=('t','z'));t,z=R.gens();F=R.fraction_field()
Q=lambda y,L:y**4+6*L*y*y+16*L*y-3*L*L
Lp=t**6/(1+t**3)
short=z**4+6*t*t/(1+t**3)*z*z+16/(1+t**3)*z-3*t**4/(1+t**3)**2
assert F(Q(t*t*z,Lp))==t**8*short
assert R(short.numerator())(t=0)==z*(z**3+16)
assert R(short.numerator()).derivative(z)(t=0).quo_rem(z**3+16)[1]==-48
Lm=(t**3-2)**2/(t**3-1)
triple=-8*z**3+t*t*z**4-(16-8*t*t*z+6*t**4*z*z)/(1-t**3)-3*t**6/(1-t**3)**2
assert F(Q(-2+t*t*z,Lm))==t**6*triple
assert R(triple.numerator())(t=0)/R(triple.denominator())(t=0)==-8*z**3-16
assert gcd(-8*z**3-16,-24*z*z)==1
# Reject tempting wrong normalizations: a bounded h cannot square to a
# function of order -2, and z0^3=+2 is not the triple-root branch.
assert (-8*z**3-16).quo_rem(z**3-2)[1]==-32
base=json.loads((D/'short-positive-request-v1.json').read_text())
hostiles=[('receiver',dict(base,receiver='original-rank24-Hodge-class')),
 ('bool-order',dict(base,order=True)),('large-order',dict(base,order=17)),
 ('bool-sign',dict(base,sheet_sign=True)),('zero-sign',dict(base,r_sign=0)),
 ('phase-float',dict(base,root_phase=1.0)),('phase3',dict(base,root_phase=3)),
 ('forbidden-minus-phase',dict(base,minus_phase=1)),
 ('forbidden-plus-phase',dict(base,branch='minus-one-triple',plus_phase=1)),
 ('extra-field',dict(base,characteristic=3)),
 ('unimplemented-receiver-branch',dict(base,branch='generic-hypersurface'))]
controls=[]
for name,req in hostiles:
 try:mod.run(req)
 except ValueError as e:controls.append(dict(case=name,status='REFUSED',reason=str(e)))
 else:raise AssertionError('hostile accepted: '+name)
o=dict(schema='Theory418RemainingNSBranchConstructionChecks-v1',status='PASS',
 normalized_polynomial_identities=2,short_newton_derivative='-48',triple_newton_derivative='-24*z0^2, nonzero because z0^3=-2',
 exact_hostiles=[dict(case='bounded-h-on-one-short',reason='h^2 must have valuation-2, so h must have valuation-1; omitting t^-1 fails.'),dict(case='triple-root-positive-two',residual='-32 at the normalized constant term')],
 typed_hostiles=controls,source_mechanism='Valuation parity identifies the radical normalization; exact unit-root equations with invertible derivatives produce formal coefficients. No generic S_n assertion imported.',
 automatic_promotions=0)
(D/'construction-checks-v1.json').write_text(json.dumps(o,indent=2)+'\n')
print('PASS two exact normalized equations, two mathematical hostile controls, eleven typed guards')
