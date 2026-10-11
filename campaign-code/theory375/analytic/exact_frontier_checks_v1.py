"""Exact receiver checks; these do not verify the analytic operator proofs."""
from pathlib import Path
import json
from fractions import Fraction as F
import sympy as s

HERE=Path(__file__).resolve().parent
q=1139
r=s.symbols('r')
root_identity=s.expand((1+q*r*r)-(q+1)*r*r)
nonroot_identity=s.expand((1+q*r*r)*r-r*(1+q*r*r))
exp4_lower=sum(F(4**k,s.factorial(k)) for k in range(10))
beta_bound=F(2915,7744)
a=F(1,16384)
torus_error=(1+2*a/(1-a))**4-1
reset=F(3,8)*F(999,1000)
u=s.symbols('u')
psi=u/s.sinh(u)
coeffs=[s.expand(s.series(psi,u,0,10).removeO()).coeff(u,2*m) for m in range(5)]
heat_coeffs=[s.simplify(coeffs[m]*4**m*s.gamma(s.Rational(1,2)+m)/s.sqrt(s.pi)) for m in range(5)]
x,y,z=s.symbols('x y z')
b=F(15,8)**3*(1-x*x)**2*(1-y*y)**2*(1-z*z)**2
def expectation(polynomial):
    ans=0
    for powers,c in s.Poly(s.expand(polynomial),x,y,z).terms():
        if any(k%2 for k in powers):continue
        ans+=c/s.prod(k+1 for k in powers)
    return s.simplify(ans)
gradient=[s.diff(b,v) for v in (x,y,z)]
energy_expect=expectation(sum(w*w for w in gradient)+(sum(v*w for v,w in zip((x,y,z),gradient)))**2)
energy=s.simplify(486*energy_expect)
checks={
    'root_recurrence':str(root_identity),'nonroot_recurrence':str(nonroot_identity),
    'exp4_degree9_lower':str(exp4_lower),'exp4_lower_gt54':exp4_lower>54,
    'q_lt34_squared':q<34*34,'beta_rational_lower':str(beta_bound),
    'beta_gt3over8':beta_bound>F(3,8),
    'T4_whole_geometric_series_error_bound_at_coarser_a1over16384':str(torus_error),
    'T4_error_lt1over1000':torus_error<F(1,1000),
    'joint_floor_coarse_bound':str(reset),'joint_floor_gt1over3':reset>F(1,3),
    'Levy_t0quarter_y4to5_exponent_max':str(F(1,4)+F(4,3)*5*F(1,4)**2),
    'Levy_intensity_lower_prefactor':str(F(1,2)*F(1,4)*F(1,5)),
    'critical_trace_symbolic':str(s.simplify((1-s.Rational(1,q))*s.Rational(q,q-1))),
    'critical_floor':str(F(q-1,4*q)),
    'bump_face_uniform_average':str(expectation(b)),
    'bump_face_physical_integral':str(s.Rational(1,27)),
    'bump_state_trace':str(F(3,4)+27*3*F(1,324)),
    'bump_state_maximum':str(F(3,4)+27*F(15,8)**3),
    'bump_exact_intrinsic_and_radial_T4_energy':str(energy),
    'bump_boundary_value_zero':all(s.simplify(b.subs(v,sgn))==0 for v in (x,y,z) for sgn in (-1,1)),
    'bump_boundary_gradient_zero':all(s.simplify(w.subs(v,sgn))==0 for v in (x,y,z) for w in gradient for sgn in (-1,1)),
    'z_over_sinh_z_coefficients':[str(c) for c in coeffs],
    'full_local_heat_coefficients_b0throughb4':[str(c) for c in heat_coeffs],
    'integrated_P3_remainder':str(s.Rational(-31,63)+s.Rational(16,105)),
    'integrated_P4_remainder':str(s.Rational(127,180)-s.Rational(16,315)),
    'authority':'exact rational/symbolic checks only; analytic written proofs and root reconstruction required',
    'automatic_promotions':0}
assert checks['exp4_lower_gt54'] and checks['beta_gt3over8'] and checks['T4_error_lt1over1000'] and checks['joint_floor_gt1over3']
assert checks['bump_face_uniform_average']=='1' and checks['bump_state_trace']=='1'
assert checks['bump_boundary_value_zero'] and checks['bump_boundary_gradient_zero']
(HERE/'exact-frontier-checks-v1.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
