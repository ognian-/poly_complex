"""Independent rational fences and noncertified high-precision diagnostics."""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory358_thorin as producer


def round_lower(x, scale=10**50): return Q((x.numerator*scale)//x.denominator,scale)
def round_upper(x, scale=10**50): return -round_lower(-x,scale)
def independent_exp_negative(x):
    """Alternating small-argument series, then outward-rounded squaring."""
    x=Q(x);assert x>=0
    divisions=0
    while x>Q(1,16):x/=2;divisions+=1
    term=total=Q(1)
    for k in range(1,41):term*=-x/k;total+=term
    next_term=term*(-x)/41
    lo,hi=total+next_term,total
    assert 0<lo<=hi
    lo,hi=round_lower(lo),round_upper(hi)
    for _ in range(divisions):lo,hi=round_lower(lo*lo),round_upper(hi*hi)
    return lo,hi
def independent_log_unit(x):
    y=(x-1)/(x+1);assert 0<=y<=Q(1,3)
    terms=[2*y**(2*k+1)/(2*k+1) for k in range(64)]
    lo=sum(terms,Q(0));hi=lo+2*y**129/(129*(1-y*y))
    return lo,hi
def independent_log(x):
    x=Q(x);assert x>=1
    k=0
    while x>=2:x/=2;k+=1
    lo,hi=independent_log_unit(x);l2,u2=independent_log_unit(Q(2))
    return lo+k*l2,hi+k*u2
def sqrt3_fence():
    scale=2**80;left,right=scale,2*scale
    while right-left>1:
        middle=(left+right)//2
        if middle*middle<=3*scale*scale:left=middle
        else:right=middle
    return Q(left,scale),Q(right,scale)
def enclosed(outer,inner):return Q(outer[0])<=inner[0]<=inner[1]<=Q(outer[1])


def main():
    primitive_checks=[]
    for x in map(Q,('0','1/1000','1/7','19/2','20')):
        outer=producer.exp_negative(x);inner=independent_exp_negative(x);assert enclosed(outer,inner)
        primitive_checks.append({'primitive':'exp_negative','input':str(x),'producer_interval':list(map(str,outer)),
            'independent_algorithm':'alternating order40 at x/2^k<=1/16, rounded positive squaring','contained_tighter_fence':True})
    for x in map(Q,('1','10001/10000','3/2','2','17/2','100000000')):
        outer=producer.logarithm(x);inner=independent_log(x);assert enclosed(outer,inner)
        primitive_checks.append({'primitive':'log','input':str(x),'producer_interval':list(map(str,outer)),
            'independent_algorithm':'64 exact atanh terms plus geometric tail and binary range reduction','contained_tighter_fence':True})
    finer_sqrt=sqrt3_fence();assert finer_sqrt[0]**2<3<finer_sqrt[1]**2
    cases=[]
    parameters=[('7/3',16,'1/128','9'),('1/7',12,'1/32','6'),('4',8,'1/16','10')]
    import mpmath as mp
    mp.mp.dps=70
    def m(q):q=Q(q);return mp.mpf(q.numerator)/q.denominator
    for atext,n,etatext,rtext in parameters:
        packet=producer.fixture();packet.update(a=atext,cells=n,near_zero=etatext,tail=rtext)
        result=producer.receive_packet(packet);assert result['accepted'] is True
        c=result['analysis']['result']['construction'];a,eta,R=map(Q,(atext,etatext,rtext))
        s0,s1=map(Q,c['sqrt3_interval']);assert s0**2<3<s1**2 and enclosed((s0,s1),finer_sqrt)
        c0,c1,b0,b1=s0/8,s1/8,s0/2,s1/2
        h=(R-eta)/n;psi_lo=psi_hi=Q(0)
        for i in range(n):
            left,right=eta+i*h,eta+(i+1)*h
            el,_=independent_exp_negative(b1*right);_,eu=independent_exp_negative(b0*left)
            ll,_=independent_log(1+a/right**2);_,lu=independent_log(1+a/left**2)
            psi_lo+=2*c0*h*el*ll;psi_hi+=2*c1*h*eu*lu
            atom=c['Thorin_atoms'][i]
            assert Q(atom['lambda_node'])==((left+right)/2)**2
            assert enclosed(atom['mass_interval'],(2*c0*h*el,2*c1*h*eu))
        _,near_log=independent_log(1+a/eta**2)
        near=2*c1*eta*(near_log+2)
        _,tail_exp=independent_exp_negative(b0*R)
        tail=2*c1*a*tail_exp/(b0*R**2)
        psi_hi+=near+tail
        assert enclosed(c['Psi_interval'],(psi_lo,psi_hi))
        assert near<=Q(c['near_zero_error']) and tail<=Q(c['tail_error'])
        width=R/n;prime_lo=prime_hi=Q(0)
        for i in range(n):
            left,right=i*width,(i+1)*width
            el,_=independent_exp_negative(b1*right);_,eu=independent_exp_negative(b0*left)
            prime_lo+=2*c0*width*el/(a+right**2)
            prime_hi+=2*c1*width*eu/(a+left**2)
        prime_tail=2*c1*tail_exp/(b0*(a+R**2));prime_hi+=prime_tail
        assert enclosed(c['Psi_prime_interval'],(prime_lo,prime_hi))
        assert prime_tail<=Q(c['prime_tail_error'])
        # This integration is only a diagnostic. The rational fences and
        # written integral inequalities are the certified evidence.
        cm,bm=mp.sqrt(3)/8,mp.sqrt(3)/2;am=m(a)
        psi=mp.quad(lambda r: 2*cm*mp.exp(-bm*r)*mp.log(1+am/(r*r)),[0,m(eta),1,m(R),mp.inf])
        prime=mp.quad(lambda r:2*cm*mp.exp(-bm*r)/(am+r*r),[0,m(eta),1,m(R),mp.inf])
        assert m(c['Psi_interval'][0])<=psi<=m(c['Psi_interval'][1])
        assert m(c['Psi_prime_interval'][0])<=prime<=m(c['Psi_prime_interval'][1])
        assert c['law_atomic_masses_supplied'] is False and c['first_moment_of_law_required'] is False
        cases.append({'input':packet,'output':result,'independent_rational_rectangle_and_error_checks':'PASS',
            'mpmath_diagnostic':{'decimal_precision':70,'Psi':mp.nstr(psi,55),'Psi_prime':mp.nstr(prime,55),
                'both_inside_rational_enclosures':True,'authority':'noncertified numerical diagnostic only'}})
    hostile=[]
    for key,value in [('a','0'),('a','101'),('a','0.1'),('cells',True),('cells',7),
                      ('near_zero','1/1000000'),('tail','13'),('automatic_promotions',1)]:
        bad=producer.fixture();bad[key]=value
        try:producer.receive_packet(bad)
        except (ValueError,ZeroDivisionError) as e:hostile.append({'case':key+'='+str(value),'status':'rejected','reason':str(e)})
        else:raise AssertionError('hostile Thorin packet accepted')
    pins=['apoly/theory358_thorin.py','apoly/theory353_levy.py']
    result={'schema':'Theory358IndependentThorinReview-v1','status':'PASS',
        'actual_measure':'nu(dlambda)=sqrt3/(8sqrtlambda)*exp(-sqrt3sqrtlambda/2)dlambda; r=sqrtlambda gives2c exp(-br)dr',
        'total_Thorin_mass_exact':'2c/b=1/2','independent_primitive_fences':primitive_checks,
        'changed_native_integral_cases':cases,'hostile_controls':hostile,
        'proof_ref':'thorin-proof.md','authority':'independent rational algorithms plus written integral bounds; mpmath diagnostic separate',
        'nonclaims':['No atomic approximation of actual infinitely divisible law',
            'No actual law atomic masses supplied','No broad Stein chart adapter','No law first moment required',
            'No certified status for numerical quadrature diagnostic'],
        'physical_pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in pins],
        'automatic_promotions':0}
    (OUT/'thorin-review.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'status':'PASS','independent_primitive_fences':len(primitive_checks),
        'changed_exact_integral_cases':len(cases),'hostile_controls':len(hostile),'automatic_promotions':0}))


if __name__=='__main__':main()
