"""Original N3 marginal inversions using explicit integer comparisons.

The arithmetic program is external; no native instruction admission follows.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json
OUT=Path(__file__).parent; ROOT=OUT.parents[2]
def numerator(a,d,degree):
    if degree==5:return a**3*(10*d*d-15*a*d+6*a*a)
    if degree==3:return a*a*(3*d-2*a)
    raise ValueError('degree')
def invert(q,bits,degree):
    q=Q(q)
    if not 0<=q<=1 or not isinstance(bits,int) or not 1<=bits<=80:raise ValueError('bounded probability and precision required')
    den=2**bits;lo=0;hi=den;steps=[]
    while hi-lo>1:
        mid=(lo+hi)//2
        left=numerator(mid,den,degree)*q.denominator
        right=q.numerator*den**degree
        takeleft=left<=right
        steps.append(dict(mid=mid,left=str(left),right=str(right),takeleft=takeleft))
        if takeleft:lo=mid
        else:hi=mid
    assert numerator(lo,den,degree)*q.denominator<=q.numerator*den**degree<=numerator(hi,den,degree)*q.denominator
    return dict(probability=str(q),degree=degree,interval=[str(Q(lo,den)),str(Q(hi,den))],comparisons=steps)
rows=[]
for u,v,b in [(Q(4,9),Q(5,9),36),(Q(2,7),Q(11,13),40),(Q(1,1000),Q(999,1000),44)]:
    a=invert(u,b,5);c=invert(v,b,3)
    l1,h1=map(Q,a['interval']);l2,h2=map(Q,c['interval'])
    F=lambda x:10*x**3-15*x**4+6*x**5
    G=lambda x:3*x**2-2*x**3
    low=F(l1)*G(l2);high=F(h1)*G(h2)
    assert low<=u*v<=high
    bound=Q(15,8)*(h1-l1)+Q(3,2)*(h2-l2)
    assert high-low<=bound
    rows.append(dict(first=a,second=c,joint_rectangle_mass_interval=list(map(str,[low,high])),
                     exact_target_mass=str(u*v),joint_error_bound=str(bound)))
pins=[]
for s in ['campaign-code/theory401/analytic/native-arithmetic-output-v1.json',
          'campaign-code/theory401/integral-history/native-force-guards-v1.json']:
    b=(ROOT/s).read_bytes();pins.append(dict(path=s,bytes=len(b),sha256=sha256(b).hexdigest()))
out=dict(schema='Theory401N3IntegerBranchConsumer-v1',automatic_promotions=0,inputs=pins,cases=rows,
    original_density='Fprime(t1)Gprime(t2) with F=10t^3-15t^4+6t^5 and G=3t^2-2t^3; independent uniform third coordinate',
    branch_bound='For any affine raw output a*u+b, F(a*u+b)-u is a nonzero polynomial of degree5 when a!=0 (leading coefficient6a^5), or degree1 when a=0. A fixed finite branch agrees with F^-1 on at most5 inputs. The cubic inverse has at most3.',
    finite_program_consequence='Countably many finite original affine branches cannot return the exact inverse as a raw affine coordinate on an uncountable fixed-auxiliary input set.',
    retained_routes=['Integer-encoded finite brackets above','Infinite/limit outputs','Changed nonlinear readout or changed instructions'],
    initialized_event_mass='20/81 in the first case',
    guards=['The two marginal sources must be independent; addresses alone do not prove this.',
            'Host bisection scheduling/comparison/arbitrary-precision storage have not been compiled to the original machine.',
            'Finite brackets and atomic midpoint samples do not realize an exact diffuse law in total variation.',
            'The raw-coordinate obstruction is not an obstruction to ordinary Turing computation or encoded approximation.',
            'Original physical initialization, force and9/81 anisotropic clocks remain separate.'],
    native_composable=False,whole_parent_closed=False)
p=OUT/'n3-integer-branch-consumer-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS actual quintic/cubic integer branches and joint-event bounds; native compilation remains pending')
