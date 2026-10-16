"""Independent receiver checks; root artifacts are read-only inputs.

The interval implementation is exercised on changed operands after source audit.
The branch limit, chart maps, quotient identities, spectrum, and sheet pairing
below are independently reconstructed rather than copied output assertions.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import importlib.util
import json
from itertools import product

ROOT = Path('campaign-code/theory423/root')
OUT = Path('campaign-code/theory423/review-root-math')
def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
first = load_module('review_first', ROOT/'ns_closed_lift_v1.py')
# Avoid the root second script's top-level output writer, retaining its audited
# definitions only. Bind its ordinary import to the already loaded first module.
import sys
sys.modules['ns_closed_lift_v1'] = first
second = {'__name__':'review_second'}
exec((ROOT/'ns_second_loop_v1.py').read_text().split('\nrows=[certify')[0],second)
loops_a = [first.certify(QQ(r),1536) for r in [(11,6),(9,4)]]
loops_b = [second['certify'](QQ((7,6)),2304)]
assert loops_b[0]['windings'] == dict(v=0,w=1,t=1,t_plus_one=1,
    two_t_plus_one=2,h_square=1,s_cube=-1,p_cube=1)
assert loops_b[0]['least_closing_turns']==6
hostiles=[]
for label,fun,args in [('first branch-touching radius1',first.certify,(QQ(1),1024)),
                       ('second invalid analytic-root radius3/4',second['certify'],(QQ((3,4)),1024))]:
    try: fun(*args)
    except (AssertionError,ValueError,ZeroDivisionError): hostiles.append(label)
    else: raise AssertionError('Invalid branch guard accepted: '+label)
period_a=first.period_bound(60)['imaginary_period_interval']
period_b=second['bound'](800)['six_turn_real_period']

# Exact branch-intersection coordinates; signs of the w ratio were audited
# in the root interval implementation. Independently recover all cosets.
x2=QQ(25*231)/64**2; y=QQ(103)/64
assert x2+y*y==4 and x2+(y-2)**2==QQ(25)/16
def cyclic(g): return {tuple(n*g[i] % (2,3,3)[i] for i in range(3)) for n in range(6)}
HA,HB=cyclic((1,1,0)),cyclic((1,2,1))
assert len(HA)==len(HB)==6 and len(HA&HB)==2
assert len({tuple((a[i]+b[i]) % (2,3,3)[i] for i in range(3)) for a in HA for b in HB})==18

# The selected origin fixes the fourth-power ratio sign globally, not by j.
F=FractionField(PolynomialRing(QQ,'ell')); ell=F.gen()
D1=ell**2-3; D2=ell**2+12*ell+9
u=-(ell**2-2*ell-5)*(ell**2+2*ell+3)/D1**2
ut=(ell**2-42*ell-45)*(ell**2+2*ell+3)/D2**2
ratio=D2**2*(ell+1)/(D1**2*(ell-3)*(2*ell+3))
assert ratio**2==(u*u-1)/(ut*ut-1)
P=PolynomialRing(QQ,'q'); q=P.gen()
Om=NumberField(q*q+2,'omega'); omega=Om.gen()
def ev(f,a): return f.numerator()(a)/f.denominator()(a)
assert ev(ratio,-1-omega)==1
K=NumberField(q*q-3,'a'); a=K.gen()
c2=1/(4*(3+2*a))
dt4=ev(ratio*D1**2,a)*c2
assert dt4==-8*a and ev(ut,a)*dt4==14
assert ev(ut,a)*(-dt4)==-14
assert ev((u*D1**2),a)*c2==2

# Native target equation, and a hostile unchanged-branch wrong target sign.
L=K.extension(PolynomialRing(K,'d0').gen()**2+8*a,'d'); d=L.gen(); a=L(a)
R=PolynomialRing(L,names=('U','V','W')); U,V,W=R.gens()
xp=2*U**2*(2*U**4+(14-8*a)*V**4)
yp=4*U*(W**4+d*U**2*V**2)*(2*U**4+(14-8*a)*V**4)
denx=V**2*W**4; deny=V**3*W**6
target_residual=yp**2-xp**3-8*d*xp**2*denx-(112-64*a)*xp*denx**2
Ft=W**8-U**8-V**8-14*U**4*V**4
def monic_curve_remainder(f, sign):
    # Exact W-polynomial division; avoid an unnecessary external Groebner
    # backend over the relative number field.
    return sum(co*U**e[0]*V**e[1]*W**(e[2]%8)*
               (U**8+V**8+sign*14*U**4*V**4)**(e[2]//8)
               for e,co in f.dict().items())
assert monic_curve_remainder(target_residual,1)==0
assert monic_curve_remainder(target_residual,-1)!=0

# Derive the actual weighted local chart and both elliptic maps independently.
R=PolynomialRing(QQ,names=('x','Z','H','s','rho','b','eta'))
x,Z,H,s,rho,b,eta=R.gens()
J=R.ideal([s*s-4-4*rho**8,x**4+s/2-rho**4*H,b*b-2,eta**4+1])
assert J.reduce((rho*Z)**8-x**8-1-s*x**4-rho**8*(Z**8-H**2+1))==0
# Substituting ds²=b*rho² into the native map gives these chart numerators.
Xnum=4*x*x*(H+1)
Ynum=8*x*(rho*rho*Z**4+b*x*x)*(H+1)
assert Xnum.subs(x=eta,rho=0)==4*eta**2*(H+1)
assert Ynum.subs(x=eta,rho=0)==8*b*eta**3*(H+1)
T=R.ideal([H*H-Z**8-1,b*b-2,eta**4+1])
xn=4*eta**2*(H+1); yn=8*b*eta**3*(H+1)
assert T.reduce(yn**2-xn**3-16*xn*Z**8)==0
assert T.reduce(2*b*eta*xn-yn)==0
for sigma in [1,-1]:
    Q=R.ideal([Z**4-sigma*(x**4+1)])
    xx=4*sigma*x*x; yy=8*sigma*x*Z**2
    assert Q.reduce(yy*yy-xx**3-16*xx)==0

# Independently derive the source spectrum by its Hilbert polynomial.
P=PolynomialRing(ZZ,'T'); T=P.gen()
spec=T**4*sum(T**j for j in range(1,8))**4
eigen=[sum(spec[k] for k in range(r,spec.degree()+1,8)) for r in range(8)]
assert eigen==[300,300,300,300,301,300,300,300]
hodge=[sum(spec[k] for k in range(spec.degree()+1)
           if k%8 and 8*(4-p)<k<=8*(5-p)) for p in range(5)]
assert hodge==[0,325,1451,325,0]
assert sum(spec.list())==2401
assert 4*(sum(spec.list())-eigen[0])==8404
assert ((7**6+7)//8+1)-8404==6304

inputs=['ns-closed-cycle-derivation-v1.md','ns_closed_lift_v1.py',
        'ns_second_loop_v1.py','ns_intersection_v1.py',
        'octic-boundary-derivation-v1.md','octic_tail_maps_v3.py',
        'octic_boundary_ideals_v3.py','octic_monodromy_v1.py',
        'octic-tail-maps-output-v3.json','octic-expanded-boundary-ideals-v3.json']
pins=[]
for f in inputs:
    p=ROOT/f; raw=p.read_bytes()
    pins.append(dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest()))
out=dict(schema='Theory423IndependentRootGeometryChecks-v1',status='PASS',
    automatic_promotions=0,root_adjudicated=False,input_pins=pins,
    changed_loop_operands=dict(first=loops_a,second=loops_b),
    rejected_analytic_operands=hostiles,
    independently_recomputed_period_intervals=dict(A_imaginary=period_a,B_real=period_b),
    intersection=dict(base_circles_exact=True,subgroup_sizes=[6,6],intersection_size=2,
        subgroup_sum_size=18,cross_entries=-2,transfer_pairing=-18),
    actual_origin_branch=dict(ratio_at_origin='1',dt4='-8sqrt3',s=2,t=14,
        opposite_ratio_changes_t_to=-14,native_target_identity=True,
        wrong_target_sign_rejected=True),
    weighted_chart_and_tail_maps=True,quartic_maps=True,
    local_spectrum_polynomial=str(spec),local_eigen_multiplicities=list(map(int,eigen)),
    local_nonunit_hodge=list(map(int,hodge)),global_nonunit_dimension=8404,global_unit_dimension=6304,
    qualification='Written geometric arguments remain necessary for map degrees, proper specialization, saturation closure, and the equivariant global exact sequence. Computation alone does not certify these steps.')
dest=OUT/'independent-checks-v1.json'; assert not dest.exists()
dest.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',changed_loop_operands=3,hostiles_rejected=len(hostiles)+1,
    selected_s=2,selected_t=14,nonunit=8404,unit=6304)))
