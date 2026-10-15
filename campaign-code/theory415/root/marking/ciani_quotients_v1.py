"""Actual tau-quartic elliptic quotients and exact isogeny obstructions."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).parent
K=QuadraticField(2,'rt2');rt2=K.gen()
R=PolynomialRing(K,['s','r','u','alpha','d']);s,r,u,alpha,d=R.gens()
A=B=R(1);C=32*d**2*alpha**2;DD=-34;EE=4*rt2*d**2*alpha;FF=-EE
F=s**4+r**4+C*u**4+DD*s*s*r*r+EE*s*s*u*u+FF*r*r*u*u
t=(s+r)/2;z=(s-r)/(2*rt2)
Q=t**4-5*t*t*z*z+4*z**4-d*d*alpha*u*u*t*z-d*d*alpha*alpha*u**4
assert F==-32*Q
assert F(s=-s)==F and F(r=-r)==F and F(u=-u)==F
conic_matrix=matrix(R,[[1,-17,EE/2],[-17,1,FF/2],[EE/2,FF/2,C]])
conic_det=conic_matrix.det()
quotients=[]
for name,v,x,y,aa,bb,cc,ll,mm,nn in [
    ('u',u,s,r,C,A,B,EE,FF,DD),
    ('r',r,s,u,B,A,C,DD,FF,EE),
    ('s',s,r,u,A,B,C,DD,EE,FF)]:
    # F = aa*v^4 + (ll*x^2+mm*y^2)*v^2 + bb*x^4+nn*x^2*y^2+cc*y^4.
    YY=2*aa*v*v+ll*x*x+mm*y*y
    disc=(ll*ll-4*aa*bb)*x**4+(2*ll*mm-4*aa*nn)*x*x*y*y+(mm*mm-4*aa*cc)*y**4
    assert YY**2-disc==4*aa*F
    co=[ll*ll-4*aa*bb,2*ll*mm-4*aa*nn,mm*mm-4*aa*cc]
    field=R.fraction_field();a,b,c=map(field,co)
    discr=16*a*c*(b*b-4*a*c)**2
    j=16*(b*b+12*a*c)**3/(a*c*(b*b-4*a*c)**2)
    quotients.append(dict(name=name,numerator=str(YY),affine_x=str(x/y),coefficients=list(map(str,co)),
        j_expression=str(j),discriminant_expression=str(discr),j=j,discriminant=discr))

def val(x,p):return None if x==0 else int(x.valuation(p))
def integral(x,p):return x==0 or x.valuation(p)>=0
def separation(a,b):
    primes=sorted(set(a.denominator().prime_divisors()+b.denominator().prime_divisors()))
    for p in primes:
        if integral(a,p)!=integral(b,p):return dict(prime=int(p),left_valuation=val(a,p),right_valuation=val(b,p),
            zero_valuation_convention='null means j=0 and hence integral',conclusion='NOT-ISOGENOUS-OVER-QBAR-OR-C')
    return dict(conclusion='NO-SEPARATOR-FOUND',guard='Matching integrality places do not prove isogeny.')

old=json.load(open('campaign-code/theory414/root/marking/quartic-elliptic-quotients-output-v1.json'))
cases=[];js={}
for dd in (1,3):
    assert conic_det(d=dd,alpha=1)!=0
    branch_disc=[(EE**2-4*C)(d=dd,alpha=1),(FF**2-4*C)(d=dd,alpha=1),R(DD**2-4)(d=dd,alpha=1)]
    assert all(x!=0 for x in branch_disc)
    qrows=[]
    for q in quotients:
        # j is independent of alpha; evaluate at alpha1 only after exact
        # derivative zero, so this does not substitute a wrong actual curve.
        assert q['j'].derivative(alpha)==0
        j=QQ(q['j'](d=dd,alpha=1,s=1,r=1,u=1))
        assert q['discriminant'](d=dd,alpha=1,s=1,r=1,u=1)!=0
        qrows.append({k:v for k,v in q.items() if k not in ('j','discriminant')}|dict(j_invariant=str(j),map_degree=2,branch_points=4,quotient_genus=1))
    assert qrows[1]['j_invariant']==qrows[2]['j_invariant']
    assert qrows[0]['j_invariant']==str(QQ(old['rows'][0 if dd==1 else 1]['j_invariant']))
    for name,q in [('E0',qrows[0]),('E1',qrows[1])]:js[f'd{dd}-{name}']=QQ(q['j_invariant'])
    cases.append(dict(d=dd,alpha_constraint=f'alpha^3=-1/{dd**2}',
        all_three_cube_root_branches=True,both_graph_sheets=True,
        quotient_conic_determinant_at_alpha1=str(conic_det(d=dd,alpha=1)),
        branch_binary_discriminants_at_alpha1=list(map(str,branch_disc)),quotients=qrows,
        second_third_quotient_isomorphism='Their normalized quartics differ only in the middle sign: x -> i*x, Y unchanged.',
        Jacobian_isogeny='Jac(Q) <- E0 x E1 x E1, sum of actual degree2 pullbacks; degree8 with kernel(Z/2)^3.',
        retained_geometry='Ciani coordinates s=t+sqrt2*z, r=t-sqrt2*z; square-root/complex place and ordered branch paths are retained.'))
# This monic cubic differs by a scalar y-coordinate change from the actual
# fixed Eplus V²=(4/3)U³+9U²−6U+1; its j is therefore identical.
Eplus=EllipticCurve([0,QQ(27)/4,0,QQ(-9)/2,QQ(3)/4])
js['compiler-Eplus']=Eplus.j_invariant();js['compiler-Eomega']=QQ(0)
separations=[]
names=list(js)
for i,left in enumerate(names):
    for right in names[i+1:]:
        w=separation(js[left],js[right]);assert w['conclusion']=='NOT-ISOGENOUS-OVER-QBAR-OR-C'
        separations.append(dict(left=left,right=right,left_j=str(js[left]),right_j=str(js[right]),witness=w))
# A matching valuation-support control must abstain, even though this pair
# happens to be identical. The test is deliberately one-sided.
assert separation(js['d1-E0'],js['d1-E0'])['conclusion']=='NO-SEPARATOR-FOUND'
def pin(p):
    p=Path(p);p=p.relative_to(Path.cwd()) if p.is_absolute() else p
    b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory415ActualCianiQuotientsAndIsogenySeparators-v1',status='PASS',automatic_promotions=0,
    source_plan=pin(D/'source-prym-valuation-probe-freeze-v1.json'),implementation=pin(__file__),
    geometry_input=pin('campaign-code/theory414/root/marking/tau-quartic-smoothness-output-v1.json'),
    original_quotient_input=pin('campaign-code/theory414/root/marking/quartic-elliptic-quotients-output-v1.json'),
    actual_Eplus_input=pin('campaign-code/theory414/analytic/elliptic_reduction_v1.py'),
    integral_cover_maps=pin(D/'v4-cover-homology-output-v1.json'),
    Ciani_equation=str(F),invariant_conic_determinant=str(conic_det),cases=cases,
    named_j_invariants={k:str(v)for k,v in js.items()},pairwise_isogeny_separators=separations,
    consequence='The actual quartic Jacobians have no nonzero homomorphism to the existing compiler Eplus x Eomega, despite containing three elliptic H1 factors.',
    guards=['Smooth connected actual quartics d1/d3 only; do not extend K3 embedding to arbitrary d.',
        'Source monic modular polynomial theorem is an imported proved kernel, followed by this exact valuation argument.',
        'No isogeny existence is inferred from equal valuation data.',
        'Curve-to-K3 H1 pushforward and marked H2 comparison are different questions.',
        'No claim about every possible compiler receiver, nonlinear correspondence or future enlarged factor family.'])
(D/'ciani-quotients-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',cases=2,isogeny_degree=8,named_j=out['named_j_invariants'],pairwise_separators=len(separations))))
