#!/usr/bin/env python3
"""Exact contact heat/frame/factorization. Infinite spectral proof is separate."""
from pathlib import Path
from hashlib import sha256
import datetime
import json
import sympy as S

HERE=Path(__file__).resolve().parent
def pin(p):
    b=Path(p).read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
    goals=HERE/'contact-heat-independent-goals-v1.json'
    assert json.loads(goals.read_text())['automatic_promotions']==0
    x,y,c=S.symbols('x y c',real=True)
    l=S.symbols('ell',positive=True)
    n=S.symbols('n',integer=True,positive=True)
    m=S.symbols('m',integer=True)
    alpha=S.Matrix([0,-x,1])
    g=S.diag(l*l,l**-2,0)+4*alpha*alpha.T
    E=S.Matrix([[1/l,0,0],[0,l,0],[0,l*x,S.Rational(1,2)]])
    assert S.simplify(E.T*g*E)==S.eye(3)
    assert S.simplify(g.det())==4
    assert S.simplify(g.inv()-E*E.T)==S.zeros(3)
    coords=S.Matrix([x,y,c])
    for field in E.columnspace():
        assert sum(S.diff(field[j],coords[j]) for j in range(3))==0
    e1,e2,e3=[E[:,j] for j in range(3)]
    assert e2.jacobian(coords)*e1-e1.jacobian(coords)*e2==2*e3
    shear=S.Matrix([x+1,y,c+y]);J=shear.jacobian(coords)
    nextalpha=S.Matrix([0,-x-1,1])
    nextg=S.diag(l*l,l**-2,0)+4*nextalpha*nextalpha.T
    assert S.simplify(J.T*nextg*J-g)==S.zeros(3)
    u=S.Function('u')(x,y)
    Dx=lambda f:S.diff(f,x)
    Dy=lambda f:S.diff(f,y)+2*S.pi*S.I*n*x*f
    H=lambda f:-Dx(Dx(f))/l**2-l**2*Dy(Dy(f))
    A=lambda f:Dx(f)/l-S.I*l*Dy(f)
    Astar=lambda f:-Dx(f)/l-S.I*l*Dy(f)
    assert S.simplify(Astar(A(u))-H(u)+2*S.pi*n*u)==0
    assert S.simplify(Dx(Dy(u))-Dy(Dx(u))-2*S.pi*S.I*n*u)==0
    f=S.exp(2*S.pi*S.I*n*c)*u
    Lf=-(S.diff(f,x,2)/l**2+l**2*(S.diff(f,y,2)+2*x*S.diff(f,y,c)+
          x*x*S.diff(f,c,2))+S.diff(f,c,2)/4)
    assert S.simplify(S.exp(-2*S.pi*S.I*n*c)*Lf-H(u)-S.pi**2*n*n*u)==0
    term=S.exp(2*S.pi*S.I*m*y)*S.exp(-S.pi*l*l*(x+m)**2)
    A1=lambda f:S.diff(f,x)/l-S.I*l*(S.diff(f,y)+2*S.pi*S.I*x*f)
    assert S.simplify(A1(term))==0
    shifted=term.subs(x,x+1)
    reindexed=S.exp(-2*S.pi*S.I*y)*term.subs(m,m+1)
    assert S.simplify(shifted-reindexed)==0
    # Fourier mode exp(2pi i x) is a globally defined base function.
    base=S.exp(2*S.pi*S.I*x)
    assert S.simplify(-S.diff(base,x,2)/4-S.pi**2*base)==0
    out=dict(schema='Theory368ContactHeatExactSymbolicReceipt-v1',
             created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             status='PASS',automatic_promotions=0,authoritative=False,
             goals_pin=pin(goals),code_pin=pin(__file__),
             full_metric_determinant='4 for every ell>0',metric_shear_invariant=True,
             dual_frame=['ell^-1 d_x','ell(d_y+x d_c)','(1/2)d_c'],
             all_frame_divergences='0',bracket_E1_E2='2 E3',
             normalized_probability='dx dy dc on fundamental unit cube',
             unnormalized_volume='2 dx dy dc',
             full_positive_Laplacian='-sum_i E_i^2, absolute metric units',
             central_sector='-ell^-2 d_x^2-ell^2(d_y+2 pi i n x)^2+pi^2 n^2',
             factorization_n_positive='A_n* A_n=Hmag_n-2 pi n',
             theta_terms_annihilated=True,theta_seam_shift='u(x+1,y)=exp(-2pi i y)u(x,y)',
             written_spectral_claim='gap=min(4pi^2 min(ell^2,ell^-2),pi^2+2pi)',
             same_carrier_examples={'ell1':'pi^2+2pi','ell2':'pi^2'},
             same_volume_and_periods_with_unequal_gap=True,
             original_clock_subordination='Psi of the declared new positive generator',
             old_angular_normalization_or_81_fixed_expectation_inferred=False,
             infinite_theta_convergence_or_compact_spectral_theorem_checked_by_finite_code=False,
             formal_kernel_verified=False)
    with (HERE/'contact-heat-symbolic-receipt-v1.json').open('x') as stream:
        json.dump(out,stream,indent=2,sort_keys=True);stream.write('\n')
    print('PASS: actual contact Laplacian/frame, magnetic factorization, theta term and seam')
if __name__=='__main__':main()
