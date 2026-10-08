"""Bounded exact unit-slope opposed poles, not analytic continuation."""
from fractions import Fraction
from collections import defaultdict
from theory213_mellin import fox_packet,separation_strip

def rational(x):
    if not isinstance(x,list) or len(x)!=2 or any(type(v) is not int for v in x):
        raise ValueError('exact rational pair [integer numerator,positive denominator] required')
    n,d=x
    if abs(n)>32 or not 1<=d<=32:raise ValueError('rational bounds exceeded')
    return Fraction(n,d)
def encode(x):return None if x is None else [x.numerator,x.denominator]
def receiver(p):
    if not isinstance(p,dict) or set(p)!={'left','right','contour','branch','coefficient'}:raise ValueError('exact fields required')
    if p['coefficient']!='Q':raise ValueError('coefficient Q required')
    if type(p['branch']) is not int or not -4<=p['branch']<=4:raise ValueError('bounded integer branch required')
    if not isinstance(p['left'],list) or not isinstance(p['right'],list) or not 1<=len(p['left'])+len(p['right'])<=8:
        raise ValueError('one to eight ordered numerator gamma factors required')
    left=list(map(rational,p['left']));right=list(map(rational,p['right']));c=rational(p['contour'])
    lo=max(left) if left else None;hi=min(right) if right else None
    nonempty=lo is None or hi is None or lo<hi
    valid=(lo is None or lo<c) and (hi is None or c<hi)
    # All opposite-side collisions are finite: alpha-beta=n+m>=0.
    collisions=defaultdict(lambda:{'left':set(),'right':set()})
    for i,a in enumerate(left):
        for j,b in enumerate(right):
            d=a-b
            if d.denominator!=1 or d<0:continue
            for n in range(d.numerator+1):
                x=a-n;m=d.numerator-n
                collisions[x]['left'].add((i,n));collisions[x]['right'].add((j,m))
    groups=[{'position':encode(x),'left_occurrences':[list(q) for q in sorted(v['left'])],
      'right_occurrences':[list(q) for q in sorted(v['right'])],
      'multiplicity':len(v['left'])+len(v['right'])} for x,v in sorted(collisions.items())]
    packet=fox_packet(a=[(1-b,1) for b in right],b=[(-a,1) for a in left],m=len(left),n=len(right),
      contour=str(c),branch=p['branch'],sector='not supplied: exact pole geometry only',name='Theory283 supplied unit-slope packet')
    inherited=separation_strip(packet)
    assert inherited['contour_separates']==valid
    return {'left':list(map(encode,left)),'right':list(map(encode,right)),'branch':p['branch'],
      'lower':encode(lo),'upper':encode(hi),'vertical_strip_nonempty':nonempty,'supplied_vertical_contour_valid':valid,
      'opposed_collisions':groups,'all_opposed_collisions_enumerated':True,
      'factor_occurrences':packet['factors'],'inherited_packet_digest':packet['digest'],
      'analytic_continuation_executed':False,'convergence_certified':False,'general_contour_exists':None,
      'parameter_singularity_order':None,'source_record_binding':False}
