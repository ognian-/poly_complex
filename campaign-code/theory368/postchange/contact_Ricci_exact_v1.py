"""Fresh Koszul/Ricci reconstruction on the actual contact receiver.

No Source/backend imports. Expected goal precedes this finite symbolic check.
The written all-time and all-sector arguments remain separate.
"""
import json
from hashlib import sha256
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
k = s.symbols('k', positive=True)
a,b,c,h,ell,t = s.symbols('a b c h ell t', positive=True)
C = [[[s.Integer(0) for q in range(3)] for j in range(3)] for i in range(3)]
C[0][1][2], C[1][0][2] = k, -k
Gamma = [[[s.simplify((C[i][j][q]-C[j][q][i]+C[q][i][j])/2)
           for q in range(3)] for j in range(3)] for i in range(3)]

# R(E_i,E_j)E_q, using actual constant left-invariant coefficients.
R = [[[[s.simplify(sum(Gamma[j][q][m]*Gamma[i][m][v]
            -Gamma[i][q][m]*Gamma[j][m][v]-C[i][j][m]*Gamma[m][q][v]
            for m in range(3))) for v in range(3)] for q in range(3)]
            for j in range(3)] for i in range(3)]
Ric = s.Matrix(3,3,lambda i,j:s.simplify(sum(R[q][i][j][q] for q in range(3))))
assert Ric == s.diag(-k*k/2,-k*k/2,k*k/2)
coordinate_Ric = s.diag(a,b,c)*Ric.subs(k*k,c/(a*b))
ode = [-2*coordinate_Ric[i,i] for i in range(3)]
assert ode == [c/b,c/a,-c*c/(a*b)]

# Parametrize the clock h=(1+12t)^(1/3) by h'=4/h^2, h(0)=1.
metric = [ell**2*h,ell**-2*h,4/h]
subst = dict(zip((a,b,c),metric))
ode_checks = [s.simplify(s.diff(metric[i],h)*4/h**2-ode[i].subs(subst)) for i in range(3)]
assert ode_checks == [0,0,0]
assert s.simplify(s.prod(metric)-4*h) == 0
assert s.simplify(metric[0]/metric[1]-ell**4) == 0
curvature = Ric.subs(k*k,s.simplify(c/(a*b)).subs(subst))
assert curvature == s.diag(-2/h**3,-2/h**3,2/h**3)

# Actual n=1 theta summands: no finite truncation proves the infinite series.
x,y = s.symbols('x y',real=True);m = s.symbols('m',integer=True)
term=s.exp(2*s.pi*s.I*m*y-s.pi*ell**2*(x+m)**2)
Dx=lambda f:s.diff(f,x)
Dy=lambda f:s.diff(f,y)+2*s.pi*s.I*x*f
ann=s.simplify(Dx(term)/ell-s.I*ell*Dy(term))
assert ann == 0
Hmag=-(Dx(Dx(term))/ell**2+ell**2*Dy(Dy(term)))/h
assert s.simplify(Hmag-2*s.pi*term/h) == 0
assert s.simplify(term.subs(x,x+1)-s.exp(-2*s.pi*s.I*y)*term.subs(m,m+1)) == 0
base1=4*s.pi**2/h;central=s.pi**2*h+2*s.pi/h
assert s.simplify((base1-central)*h/s.pi**2-(4-2/s.pi-h**2)) == 0
assert s.pi**2+2*s.pi < 4*s.pi**2
assert s.pi**2 < s.pi**2+2*s.pi

def pin(p):
 raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
out=HERE/'contact-Ricci-exact-receipt-v1.json'
assert not out.exists()
record=dict(schema='Theory368ContactRicciExactReceipt-v1',status='PASS',automatic_promotions=0,
 goal=pin(HERE/'contact-Ricci-independent-goal-v1.json'),code=pin(Path(__file__)),
 actual_receiver='Same compact Heisenberg nilmanifold, shear seams and contact form',
 connection_nonzero=[dict(i=i,j=j,q=q,value=str(Gamma[i][j][q])) for i in range(3) for j in range(3) for q in range(3) if Gamma[i][j][q]!=0],
 orthonormal_Ricci=[str(v) for v in Ric],metric_coefficients=[str(v) for v in metric],
 Ricci_ODE=[str(v) for v in ode],ODE_residuals=[str(v) for v in ode_checks],
 determinant='4*h',total_volume='2*sqrt(h)',normalized_probability='dx dy dc',
 evolving_orthonormal_Ricci=[str(v) for v in curvature],
 exact_gap='min(4*pi^2*min(ell^2,ell^-2)/h, pi^2*h+2*pi/h)',
 theta_summand_annihilator=str(ann),theta_seam_checked=True,
 all_time_proof_is_written=True,all_sector_lower_and_series_convergence_are_written=True,
 limits=['Finite symbolic reconstruction corroborates written geometry, not a Lean kernel proof.',
 'Unnormalized Ricci time t differs from Gamma channel time u.',
 'No original angular/deck isometry or nonscalar fixed-expectation match.'])
out.write_text(json.dumps(record,sort_keys=True,indent=2)+'\n')
print('PASS contact Koszul/Ricci, all-time metric ODE and theta summand/seam checks')
