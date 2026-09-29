"""Complete two-boundary integral elimination with noncyclic residual memory."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from theory257_adjudication import ROOT, install, json_data, file_sha

D=((48,-16),(-16,20))

def nearest(v):
    a=v.numerator//v.denominator
    xs=[a,a+1]; m=min(abs(Q(x)-v) for x in xs)
    return [x for x in xs if abs(Q(x)-v)==m]

def center(b):
    p,q=b
    return [Q(-5*p-4*q,176),Q(-p-3*q,44)]

def energy(u,b):
    x,y=u;p,q=b
    return 48*x*x-32*x*y+20*y*y+2*x*p+2*y*q+p*p+q*q

def quotient(b):
    p,q=b;k=q//4
    return [(p-32*k)%176,q%4]

def minimize(b,order='joint'):
    p,q=b;cx,cy=center(b); candidates=set()
    if order=='x-first':
        for r in range(3):
            for k in nearest((cy-r)/3):
                y=r+3*k
                for x in nearest(Q(16*y-p,48)):candidates.add((x,y))
    elif order=='y-first':
        for r in range(5):
            for k in nearest((cx-r)/5):
                x=r+5*k
                for y in nearest(Q(16*x-q,20)):candidates.add((x,y))
    elif order=='joint':
        floors=[v.numerator//v.denominator for v in (cx,cy)]
        candidates=set(product(*(range(k-3,k+4) for k in floors)))
    else:raise ValueError('unknown elimination order')
    m=min(energy(u,b) for u in candidates)
    lifts=sorted(u for u in candidates if energy(u,b)==m)
    real=Q(p*p+q*q)+p*cx+q*cy
    return {'minimum':m,'minimizers':[list(u) for u in lifts],
            'continuous_minimum':str(real),'correction':str(m-real)}

def receive_packet(packet):
    if type(packet) is not dict or set(packet)!={'receiver','coefficient','boundary'}:
        raise ValueError('exact two-boundary packet fields required')
    if packet['receiver']!='two-boundary-integral-response' or packet['coefficient']!='Z':
        raise ValueError('named integral receiver required')
    b=packet['boundary']
    if type(b) is not list or len(b)!=2 or any(type(x) is not int or abs(x).bit_length()>128 for x in b):
        raise ValueError('two bounded literal integers required')
    a=minimize(b);x=minimize(b,'x-first');y=minimize(b,'y-first')
    if not a==x==y:raise ArithmeticError('complete partitions disagree')
    return {'schema':'NativeTwoBoundaryIntegralResponse-v1','input':deepcopy(packet),**a,
      'quotient_representative':quotient(b),'Smith_invariants':[4,176],
      'quotient_order':704,'period_lattice_columns':[[176,0],[32,4]],
      'all_minimizers_certified':True,'orders_agree':True,
      'automatic_promotions':0}

def fixture():return {'receiver':'two-boundary-integral-response','coefficient':'Z','boundary':[1,1]}

def certificate():
    rows=[receive_packet({**fixture(),'boundary':[p,q]}) for p in range(176) for q in range(4)]
    for row in rows:
        b=row['input']['boundary'];assert (row['correction']=='0')==(b==[0,0])
        for shift,lift in [([48,-16],[1,0]),([-16,20],[0,1])]:
            new=minimize([b[i]+shift[i] for i in range(2)])
            assert new['correction']==row['correction']
            assert new['minimizers']==[[u[i]-lift[i] for i in range(2)] for u in row['minimizers']]
    from theory317_metric import minimize as old
    for n in range(-22,23):
        a=minimize([16*n,-10*n]);r=old(n,'joint')
        assert a['minimum']-331*n*n==r['minimum']
        assert a['correction']==r['correction']
        assert [u+[n] for u in a['minimizers']]==r['minimizers']
    return {'schema':'Theory318TwoBoundaryMetric-v1','Gram':[[48,-16,1,0],[-16,20,0,1],[1,0,1,0],[0,1,0,1]],
      'Smith_invariants':[4,176],'quotient_order':704,'residues':rows,
      'inherited_line_checks':45,'written_proof':'theory318-metric.md',
      'authority':'written complete residue proof plus exact finite companions','automatic_promotions':0}

if __name__=='__main__':
    r=certificate();r['producer']={'path':'apoly/theory318_metric.py','sha256':file_sha(ROOT/'apoly/theory318_metric.py')}
    install('theory318-metric.json',json_data(r));print('PASS 704 quotient classes and inherited line comparison')
