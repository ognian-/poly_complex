"""A transverse elliptic loop and its actual C49 radical monodromy."""
from sage.all import QQ, RealIntervalField, ComplexIntervalField, binomial
from pathlib import Path
import json
import ns_closed_lift_v1 as first

RF=RealIntervalField(160)
CF=ComplexIntervalField(160)
ii=CF.gen()


def values(theta,radius):
    z=RF(radius)*(CF(theta.cos())+ii*CF(theta.sin()))
    v=z+2*ii
    a,b,c=1+1/z**2,1+z/(3*ii),1+z/(5*ii)
    assert all(f.real().lower()>0 for f in (a,b,c))
    w=ii*RF(15).sqrt()*z*a.sqrt()*b.sqrt()*c.sqrt()
    t=((v**2+1)*w-8*v)/(16*v)
    return dict(v=v,w=w,t=t,t_plus_one=t+1,two_t_plus_one=2*t+1,
                h_square=(t+1)/v,s_cube=1/t,p_cube=(2*t+1)/t)


def certify(radius,subdivisions=2048):
    ends=[values(2*RF.pi()*k/subdivisions,radius) for k in range(subdivisions+1)]
    winding=dict.fromkeys(ends[0],0)
    for k in range(subdivisions):
        theta=RF((2*RF.pi()*k/subdivisions).lower(),
                 (2*RF.pi()*(k+1)/subdivisions).upper())
        boxes=values(theta,radius)
        for key in winding:
            assert first.avoids_zero(boxes[key]),(k,key)
            a,b=ends[k][key]*(1+ii/7),ends[k+1][key]*(1+ii/7)
            sa,sb=first.sign(a.imag()),first.sign(b.imag())
            if sa!=sb:
                sd=first.sign(a.real()*b.imag()-a.imag()*b.real())
                if sa<sb and sd>0:winding[key]+=1
                if sa>sb and sd<0:winding[key]-=1
    deck=[winding['h_square']%2,winding['s_cube']%3,winding['p_cube']%3]
    closure=[n for n in range(1,7) if all(n*d%m==0 for d,m in zip(deck,[2,3,3]))]
    assert closure
    return dict(radius=str(radius),subdivisions=subdivisions,windings=winding,
                deck_h_s_p=deck,least_closing_turns=min(closure),
                six_turn_closure_verified=6 in closure)


def bound(terms):
    a=[QQ(binomial(2*n,n)**2)/18**n for n in range(terms+1)]
    s=sum(a[:-1],QQ(0));e=9*a[-1]
    period=2*RF.pi()*RF(s,s+e)
    assert period.lower()>0
    return dict(terms=terms,partial=str(s),tail_upper=str(e),
                six_turn_real_period=[str(period.lower()),str(period.upper())],
                imaginary_period_exact=0)


rows=[certify(r) for r in [QQ((5,4)),QQ((4,3))]]
assert rows[0]['windings']==rows[1]['windings']
out=dict(schema='Theory423NSSecondClosedLift-v1',status='PASS',root_adjudicated=False,
         automatic_promotions=0,loops=rows,periods=[bound(240),bound(720)],
         geometric_loop='v=2i+R exp(i theta), counterclockwise enclosing i and3i',
         guard='Retain the displayed w branch and continuous h,s,p roots; original marking/tether comparison remains separate.')
p=Path('campaign-code/theory423/root/ns-second-loop-output-v1.json');assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',loop=rows[0],period=out['periods'][-1]['six_turn_real_period'])))
