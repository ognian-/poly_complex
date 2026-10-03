"""Local rational controls only; no analytic rigidity theorem certified."""
from fractions import Fraction as F
from itertools import product
import json

psi_cases = 0
for p, theta in product((F(5,4), F(3,2), F(7,4)), (F(i,8) for i in range(9))):
    b = p-1+(2-p)*theta
    psi = b*(2-b)/2
    assert psi >= (p-1)*(3-p)/2 > 0
    psi_cases += 1

exponent_cases = 0
for p, alpha in product((F(5,4), F(3,2), F(7,4)),
                        (F(9,8), F(3,2), F(2))):
    left = (9-p)*(1+alpha-p)-(1+alpha)*(3-p)**2
    assert left == p*(alpha*(5-p)-4)
    # Both denominators are positive precisely in the stated range.
    assert 1+alpha-p > 0 and 3-p > 0
    assert (left <= 0) == (alpha <= 4/(5-p))
    exponent_cases += 1

absorption_cases = 0
for k1, k2 in product((F(1), F(2), F(3)), repeat=2):
    lam = min(k1,k2)/(k1+k2)
    rho = lam/2
    for a in (F(0), F(1,4), F(1,2), F(3,4), F(1)):
        nu = a*k1+(1-a)*k2
        tangent = (1-a)*k1+a*k2
        assert nu >= lam*(k1+k2) >= 2*rho*tangent
        absorption_cases += 1

# u=cos(theta): exact polynomial antiderivatives on [0,1].
i_cos3 = F(1,4)
i_cos = F(1,2)
i_sin2cos = F(1,2)-F(1,4)
fermi_linear = 4*(-i_cos3-i_cos+2*i_cos-5*i_sin2cos)
assert fermi_linear == -4  # coefficient of pi H_boundary r

# Every nonnegative component is constrained by total mass convergence.
for a,b in product(range(4), repeat=2):
    mass = a+b
    assert all(x<=mass for x in (a,b))
# If a boundary term is erased, mass balance alone cannot infer A's limit.
A_eps, B_eps, L_eps = F(1), F(1), F(2)
assert A_eps+B_eps == L_eps
assert A_eps != L_eps-F(0)

cone_cases = 0
ratios = []
for r in (F(1),F(2),F(4),F(8),F(16)):
    radial = 4/r**6
    tangential = 1/r**6-F(1,4)/r**10
    scalar = radial+2*tangential
    assert radial > 0 and tangential > 0
    assert min(radial,tangential) >= scalar/8
    k1 = 1/r**3-F(1,2)/r**7
    k2 = 1/r-F(1,2)/r**7
    assert k1>0 and k2>0
    ratio = k1/(k1+k2)
    assert ratio <= 2/r**2
    ratios.append(ratio)
    cone_cases += 1
assert all(a>b for a,b in zip(ratios,ratios[1:]))

# Weak reflection can have a derivative jump; smoothness cannot be assumed.
one_sided_metric_derivatives = (F(-2),F(2))
assert one_sided_metric_derivatives[0] != one_sided_metric_derivatives[1]
# A reflection preserves distance from a fixed seam point; midpoint fixed.
for x,y,z in product(range(-2,3), repeat=3):
    reflected=(x,y,-z)
    assert x*x+y*y+z*z == sum(t*t for t in reflected)
    assert F(z+reflected[2],2)==0

print(json.dumps({'schema':'SeptemberFiniteControls-v1','phase':'PhaseGI',
    'passed':True,'psi_floor_cases':psi_cases,'volume_exponent_cases':exponent_cases,
    'boundary_absorption_cases':absorption_cases,'fermi_linear_coefficient':str(fermi_linear),
    'conformal_cone_cases':cone_cases,'retained_boundary_separator':True,
    'weak_vs_smooth_reflection_separator':True,'automatic_promotions':0,'native_checker_calls':0,
    'scope':'Exact local identities and hostile projections only; no PDE, curvature limit, RCD theorem, Ricci flow or halfspace classification certified.'},indent=2))
