"""PhaseFE: exact finite controls for selected algebraic proof transitions."""
from fractions import Fraction as F
from itertools import product, combinations
import json

# Mixed cochain decomposition over the actual finite groups C2 and C3.
cochain_cases=0; tensor_cases=0;counts=[]
for n in (2,3):
    pairs=list(product(range(n),repeat=2))
    def ev(bits,a,b):return bits[a*n+b]
    def delta(bits,a,b,c):
        return ev(bits,a,b)^ev(bits,(a+b)%n,c)^ev(bits,a,(b+c)%n)^ev(bits,b,c)
    cocycles=[z for z in product((0,1),repeat=n*n)
              if all(delta(z,a,b,c)==0 for a,b,c in product(range(n),repeat=3))]
    seen=set()
    for z,f in product(cocycles,product((0,1),repeat=n)):
        psi=tuple(ev(z,a,b)^f[a]^f[b]^f[(a+b)%n] for a,b in pairs)
        phi=tuple(ev(z,a,b)^f[a]^f[b] for a,b in pairs)
        assert all(ev(psi,a,b)^ev(phi,(a+b)%n,c)
                   ==ev(phi,a,(b+c)%n)^ev(psi,b,c)
                   for a,b,c in product(range(n),repeat=3))
        r=ev(psi,0,0)
        recovered_f=tuple(ev(phi,0,a)^r for a in range(n))
        recovered_z=tuple(ev(phi,a,b)^recovered_f[a]^recovered_f[b] for a,b in pairs)
        assert recovered_f==f and recovered_z==z
        seen.add((psi,phi));cochain_cases+=1
        for args in product(range(n),repeat=4):
            prefix=args[0];value=0;base=0
            for k,arg in enumerate(args[1:],1):
                value^=ev(phi if k==3 else psi,prefix,arg)
                base^=ev(z,prefix,arg)
                prefix=(prefix+arg)%n
            assert value==base^f[args[0]]^f[args[1]]^f[args[2]]^f[args[3]]
            tensor_cases+=1
    assert len(seen)==len(cocycles)*2**n
    counts.append({"group":f"C{n}","cocycles":len(cocycles),"pairs":len(seen)})
# On C2, independently enumerate every mixed pair to test onto, not only round-trip.
n=2
all_two=list(product((0,1),repeat=4))
mixed=[]
for psi,phi in product(all_two,repeat=2):
    if all(psi[a*2+b]^phi[((a+b)%2)*2+c]
           ==phi[a*2+(b+c)%2]^psi[b*2+c] for a,b,c in product(range(2),repeat=3)):
        mixed.append((psi,phi))
assert len(mixed)==counts[0]["pairs"]

# Exact tensor trace and Gram controls, not FEM stability certification.
D=((F(1,2),F(0)),(F(0),F(-1,2)))
S=((F(0),F(1,2)),(F(1,2),F(0)))
def inner(A,B):return sum(A[i][j]*B[i][j] for i,j in product(range(2),repeat=2))
assert inner(D,S)==0 and inner(D,D)==inner(S,S)==F(1,2)
assert D[0][1]==0 and S[0][1]==F(1,2)
n2=(F(3,5),F(4,5))
D2=tuple(tuple(n2[i]*n2[j]-(F(1,2) if i==j else 0) for j in range(2)) for i in range(2))
gram_cross=inner(D,D2)
gram_det=inner(D,D)*inner(D2,D2)-gram_cross**2
assert gram_cross==F(-7,50) and gram_det==F(144,625)>0

# Harmonic spectral ratio on the source's unit S2 scale.
ratios=[]
for ell in range(2,21):
    lam=ell*(ell+1);Q=F(lam*(lam-2)**2);R=F(lam*(lam-2),2)
    assert Q>=8*R
    ratios.append(Q/R)
assert ratios[0]==8
assert all(ell*(ell+1)*(ell*(ell+1)-2)**2==0 for ell in (0,1))
late_coefficient=-2*(F(4)-F(1,4))+(F(4)+F(1,4))
assert late_coefficient==F(-13,4)

# Quartic compensation and energy-minus-constraint cancellation.
quartic_cases=0
for x,y,b in product(range(1,5),repeat=3):
    energy_cross=F(b*(x+y)**2-b*x*x-b*y*y,4)
    constraint_cross=2*b*((x+y)**2-x*x-y*y)
    assert energy_cross==F(b*x*y,2)
    assert energy_cross-F(constraint_cross,8)==0
    quartic_cases+=1

# A fixed spectral linear algebra sign control: LH=-h yields -h after applying L.
h=(F(1),F(2));diag=(F(-1),F(-2))
H=tuple(-h[i]/diag[i] for i in range(2))
projected_forcing=tuple(diag[i]*H[i] for i in range(2))
assert projected_forcing==tuple(-x for x in h) and projected_forcing!=h
g1,g2=F(9,5),F(89,50)
assert F(3,2)<g1<2 and (3+9*g1)/11<g2<(-3+5*g1)/3 and g1>g2
center_exponent=(7-3*g1-g2)/2
assert center_exponent<0

# A finite last-crossing model, independent of the source's number-theory inputs.
window_cases=0
for points in combinations(range(1,13),4):
    if not all(b-a>2 for a,b in zip(points,points[1:])):continue
    def count(j):return sum(j<=x<=j+8 for x in points)
    if count(0)<3:continue
    last=max(j for j in range(14) if count(j)>=3)
    assert count(last+1)==count(last+2)==2
    window_cases+=1
assert window_cases>0
# Weak interval completion can add an isolated complement point.
def original(x):return -1<x<0 or 0<x<1
def completed(x):return -1<x<1
assert not original(F(0)) and completed(F(0))

print(json.dumps({
 "schema":"SeptemberFiniteDiagnosticReceipt-v1","phase":"PhaseFE",
 "cochain_groups":counts,"cochain_roundtrips":cochain_cases,"four_axis_gauge_cases":tensor_cases,
 "C2_all_mixed_pairs_checked":len(all_two)**2,"C2_compatible_pairs":len(mixed),
 "physical_tensor_basis":{"orthogonal_norm_square":"1/2","D_nt":"0","S_nt":"1/2",
                          "cross_Gram":str(gram_cross),"Gram_determinant":str(gram_det)},
 "spherical_modes":{"ell_range":[2,20],"min_Q_over_R":"8","low_modes_in_kernel":[0,1],
                    "late_unit_scale_coefficient":str(late_coefficient)},
 "quartic_compensation_cases":quartic_cases,
 "translation_sign":{"LH":"-h","projected_forcing":[str(x) for x in projected_forcing],
                     "scope":"Printed LH=-h and phi=L Phi produce -h, not +h; not a PDE theorem."},
 "center_growth_hostile":{"gamma1":str(g1),"gamma2":str(g2),"center_exponent":str(center_exponent),
                         "scope":"Relative localization does not imply center escape."},
 "last_crossing_models":window_cases,
 "isolated_completion_defect":{"point":"0","changed_membership":True,"perfectness_absent":True},
 "automatic_promotions":0,"native_checker_calls":0,
 "claim":"Bounded algebraic controls only; no sieve, PDE, FEM, reverse-mathematical or source theorem certification."
},indent=2))
