"""Finite literal arithmetic of the reviewed projective Raynaud cones."""
from pathlib import Path
import json, math

def integer(x,lo,hi,name):
    if type(x)is not int or not lo<=x<=hi:raise ValueError(name+' literal integer guard')

def guard(p,d,r,s):
    integer(p,2,97,'p');integer(d,0,12,'d');integer(r,1,24,'r');integer(s,1,12,'s')
    if any(p%q==0 for q in range(2,math.isqrt(p)+1)):raise ValueError('prime coefficient')

def construct(p,d,r,s,torsion_exponent=None):
    guard(p,d,r,s)
    if torsion_exponent is not None:integer(torsion_exponent,1,24,'torsion exponent')
    rows=[]
    for i in range(d+1):
        a=s*max(r-i,0);m=p**a
        row=dict(internal_degree=i,external_degree=i,total_degree=2*i,cone_degrees=[2*i-1,2*i],differential=m,valuation=a,scalar_twist='sigma_*^s below r',raynaud_F='sigma',raynaud_V='p sigma^-1',crystalline_F='p^i sigma')
        if torsion_exponent is None:row.update(kernel_order=1,cokernel_order=m,cokernel_length=a)
        else:
            n=p**torsion_exponent;g=math.gcd(m,n)
            row.update(sector_modulus=n,kernel_order=g,cokernel_order=g,kernel_length=min(a,torsion_exponent),cokernel_length=min(a,torsion_exponent),kernel_generator=n//g)
        rows.append(row)
    return dict(schema='Theory367FiniteProjectiveRaynaudCones-v1',input=dict(p=p,d=d,r=r,s=s,torsion_exponent=torsion_exponent),rows=rows,authority='Exact finite integer/cone arithmetic; actual geometry requires separately supplied reviewed antecedents.',automatic_promotions=0)

def reduction(p,d,r,s,rr,ss):
    guard(p,d,r,s);guard(p,d,rr,ss)
    if rr<r or ss<s:raise ValueError('componentwise larger Nygaard indices')
    return [dict(i=i,source_exponent=ss*max(rr-i,0),target_exponent=s*max(r-i,0),source_degree_multiplier=p**(ss*max(rr-i,0)-s*max(r-i,0)),target_degree_multiplier=1)for i in range(d+1)]

def main():
    checks=0;fixtures=[]
    for p in (2,3,5,7):
        for d in range(5):
            for r in range(1,7):
                for s in range(1,4):
                    x=construct(p,d,r,s)
                    for z in reduction(p,d,r,s,r+1,s+1):
                        assert p**z['target_exponent']*z['source_degree_multiplier']==p**z['source_exponent'];checks+=1
                    for A in (1,2,3):
                        y=construct(p,d,r,s,A)
                        if p**A<=343:
                            for z in y['rows']:
                                n=z['sector_modulus'];m=z['differential']
                                assert sum(m*t%n==0 for t in range(n))==z['kernel_order'];checks+=1
                                assert len({m*t%n for t in range(n)})*z['cokernel_order']==n;checks+=1
                    fixtures.append(dict(p=p,d=d,r=r,s=s,lengths=[z['cokernel_length']for z in x['rows']]))
    bad=[(True,1,1,1),(4,1,1,1),(2,-1,1,1),(2,1,0,1),(2,1,1,0),(2,13,1,1)]
    errors=[]
    for x in bad:
        try:construct(*x)
        except ValueError as e:errors.append(str(e))
        else:raise AssertionError('hostile accepted')
    q=construct(2,1,3,2);assert[z['cokernel_length']for z in q['rows']]==[6,4]
    tors=construct(2,0,2,1,3);assert tors['rows'][0]['kernel_order']==4
    receipt=dict(schema='Theory367ProjectiveNygaardExactReceipt-v1',status='PASS',checks=checks,fixtures=fixtures,hostile_rejections=errors,actual_P1_r3_s2=q,derived_torsion_hostile=tors,authority='Finite arithmetic independently distinct from written actual geometry.',automatic_promotions=0)
    p=Path(__file__).with_name('projective-Nygaard-exact-receipt-v1.json');assert not p.exists();p.write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print('PASS',checks,'finite free/cone/reduction and exhaustive torsion controls')
if __name__=='__main__':main()
