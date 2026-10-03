"""Exact finite identities/hostiles; no graph, PDE or trace theorem certified."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
import json

# A maximal independent set need not support maximum-set replacement.
star_edges={(0,1),(0,2)}
assert all(any(tuple(sorted((0,v)))==edge for edge in star_edges) for v in (1,2))
assert (1,2) not in star_edges
assert len({1,2})>len({0})

# Nonlinear three-vote expectation need not equal the average message.
vote_cases=0
for u in [Q(1,16),Q(1,8),Q(1,4)]:
    means=[u,u,-2*u];expectation=Q(0)
    for signs in product((-1,1),repeat=3):
        probability=Q(1)
        for sign,mean in zip(signs,means):probability*= (1+sign*mean)/2
        expectation+=probability*(1 if sum(signs)>0 else -1)
        vote_cases+=1
    assert sum(means)==0 and expectation==u**3
# Fresh independent difference noise persists at identical inputs.
noise=sum(Q(1,4)*(a-b)**2 for a,b in product((-1,1),repeat=2))
assert noise==2
# A retained negative energy can only be dropped with a nonnegative coefficient.
coef=lambda eta:1-eta-2*eta*eta
assert coef(Q(1,4))>0 and coef(Q(1))<0

# Commuting gradient terms cancel in every load channel, not just one.
for force in range(-5,6):
    assert -force+force==0
    if force:assert (-force+force)+force!=0
# Broken divergence zero alone leaves an interior jump boundary term.
assert 1-2!=0
# Equal-volume local sums lose the supposed surviving sqrt(volume) gain.
volume_cases=0
for rtN in range(1,16):
    N=rtN*rtN;vol=Q(1,N);err=Q(1,N)
    actual=N*Q(1,rtN)*Q(1,rtN**3)
    assert actual==Q(1,N)
    if N>1:assert actual!=Q(1,N*rtN)
    volume_cases+=1
for denominator in range(2,12):
    h=Q(1,denominator)
    assert h**4/h**3==h
    assert Q(1)**4/h**3==denominator**3

# Exact determinant-one diagonal reciprocal encoding, and its hostile failure.
for a,b in product(range(1,7),repeat=2):
    stretches=[Q(a),Q(b),Q(1,a*b)]
    determinant=stretches[0]*stretches[1]*stretches[2]
    assert determinant==1
    cofactor=[determinant/z for z in stretches]
    assert cofactor==[1/z for z in stretches]
assert [Q(3),Q(2),Q(6)] != [Q(1,2),Q(1,3),Q(1)]
# Logarithmic null gauge on trace-free triples is not off-constraint equality.
for a,b in product(range(-3,4),repeat=2):assert a+b+(-a-b)==0
assert 1+1+1!=0

# Product divergence correction: longitudinal primitive and transverse Neumann.
def value(coeff,z):return sum(c*z**i for i,c in enumerate(coeff))
ur=[Q(-1,2),0,Q(1,2)]
uz=[0,Q(1),0,Q(-1)]
dur=[Q(0),Q(1)];duz=[Q(1),0,Q(-3)]
assert value(ur,Q(-1))==value(ur,Q(1))==0
assert value(uz,Q(-1))==value(uz,Q(1))==0
div_cases=0
for r,z in product([Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)],repeat=2):
    assert value(dur,r)+value(duz,z)==r+1-3*z*z
    div_cases+=1
assert 2*(1-3*Q(0)**2)!=0  # omitted mean breaks the upper face.
for n in range(1,6):assert Q(1,n+2)!=Q(1,n)

# Quadratic convolution fibers with separated residues over odd prime powers.
fiber_items=0
for j in range(1,5):
    mod=3**j
    for r1,r2 in product(range(3),repeat=2):
        if r1==r2:continue
        counts={}
        for x,y in product(range(r1,mod,3),range(r2,mod,3)):
            key=((x+y)%mod,(x*x+y*y)%mod)
            counts[key]=counts.get(key,0)+1;fiber_items+=1
        assert max(counts.values())==1
# Modulus four loses invertibility of two even with separated parity.
assert ((0+1)%4,(0*0+1*1)%4)==((2+3)%4,(2*2+3*3)%4)

# Endoscopic slope denominator: gcd two precludes a proper equal block.
gcd_cases=0
for r in range(1,15):
    for t in range(r+1,17):
        N=r+t;g=gcd(t-r,N)
        if g==2:
            assert not any((k*(t-r))%N==0 for k in range(1,N//2))
            gcd_cases+=1
assert gcd(9-3,9+3)==6 and (2*(9-3))%(9+3)==0
# Rational quotient data alone can erase a finite torsion coordinate.
assert (Q(0),0)!=(Q(0),1) and Q(0)==Q(0)

print(json.dumps({'status':'PASS','vote_outcomes':vote_cases,
 'local_volume_sums':volume_cases,'product_divergence_tests':div_cases,
 'separated_residue_fiber_items':fiber_items,'gcd_two_obstructions':gcd_cases,
 'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Finite local algebra and hostility diagnostics only; no source theorem certified.'}))
