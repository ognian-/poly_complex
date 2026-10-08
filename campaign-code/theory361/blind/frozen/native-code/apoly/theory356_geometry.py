"""Actual pinned residual surface and separate affine cube-cover component."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
INPUT_SORT='Theory356GeometricProducerInput'
OUTPUT_SORT='Theory356GeometricProducerConstruction'
SCHEMA='Theory356GeometricProducerInput-v1'
MODES=('residual-scroll','affine-cube-cover')
RECEIVER_SHA='52136f8d117b00f4398deafb2b879514986c0532301fab64cec8e523fe8aebaf'

def fixture(mode='residual-scroll'):
    return dict(schema=SCHEMA,mode=mode,receiver=RECEIVER_SHA if mode=='residual-scroll' else 'affine-cube-cover/char0',
        coefficient='Q then C',comparison='scoped class or abstract marked model',
        point=['3','0','0','2','1','0'] if mode=='residual-scroll' else ['-8','-7','5','9'],
        requested_claim='actual-producer-component',automatic_promotions=0)

def construct(packet):
    expected=fixture(packet.get('mode')) if type(packet) is dict else {}
    if type(packet) is not dict or set(packet)!=set(expected): raise ValueError('literal geometric producer fields')
    for key in ('schema','receiver','coefficient','comparison','requested_claim'):
        if packet[key]!=expected[key]: raise ValueError('changed '+key+' needs another producer/comparison proof')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0:
        raise ValueError('automatic_promotions=0')
    if packet['mode'] not in ('residual-scroll','affine-cube-cover'): raise ValueError('named geometric mode')
    n=6 if packet['mode']=='residual-scroll' else 4
    if type(packet['point']) is not list or len(packet['point'])!=n: raise ValueError('correct exact point arity')
    point=[]
    for x in packet['point']:
        if type(x) is not str or len(x)>64: raise ValueError('canonical rational coordinate')
        try: q=Q(x)
        except (ValueError, ZeroDivisionError):
            raise ValueError('canonical rational coordinate') from None
        if str(q)!=x or max(abs(q.numerator).bit_length(),q.denominator.bit_length())>32:
            raise ValueError('canonical rational32bits')
        point.append(q)
    out=dict(schema='Theory356GeometricProducerConstruction-v1',mode=packet['mode'],automatic_promotions=0,
        authority='pinned literal component plus root-adjudicated written geometry',
        full_rational_hodge_exhaustion=False,standing_octic_target=False)
    if packet['mode']=='residual-scroll':
        data=(ROOT/'theory329-scroll-receiver.json').read_bytes()
        if sha256(data).hexdigest()!=RECEIVER_SHA: raise ValueError('stale exact cubic receiver')
        d=json.loads(data);import sympy as s
        xs=s.symbols('x0:6'); x0,x1,x2,x3,x4,x5=xs
        q1=x0*x2-x1*x1;q2=x0*x4-x1*x3;q3=x1*x4-x2*x3
        L=[sum(c*x for c,x in zip(row,xs)) for row in d['linear_coefficients']]
        quad=sum(c*xs[i]*xs[j] for i,j,c in d['quadratic_coefficients'])
        F=s.sympify(d['integral_cubic'],locals=dict(zip(map(str,xs),xs)))
        l1,l2,l3=[f.subs(x5,0) for f in L]
        A=x0*l2+x1*l3;B=x1*l2+x2*l3
        assert s.expand(F-l1*q1-x4*A+x3*B-x5*(q1+2*q2-q3+quad))==0
        T=s.Matrix([[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[-1,2,-2,2,-1],[0,-1,-2,1,-2]])
        assert T.det()==-3
        subs=dict(zip(xs,map(s.Rational,point)))
        if not any(point) or any(f.subs(subs)!=0 for f in (x5,q1,A,B,F)):
            raise ValueError('supplied projective point must lie on actual residual scroll')
        gram=s.Matrix([[3,3],[3,7]]);coeff=s.Matrix([[2,-1]])
        assert coeff*gram==s.Matrix([[3,-1]]) and (coeff*gram*coeff.T)[0,0]==7
        out.update(receiver_sha256=RECEIVER_SHA,ideal=list(map(str,(x5,q1,A,B))),
            coordinate_change=[list(map(str,row)) for row in T.tolist()],determinant='-3',
            surface='actual smooth proper prime saturated cubic scroll over Q',
            scheme_union='V(x5,q1,F)=S union R, coefficient1 each',
            cycle_relation='[S]+[R]=2h^2 in CH^2(X)',coordinates_in_V=['2','-1'],
            pairings=['3','-1'],self_square='7',effective=True,rank_before=2,rank_after=2,rank_growth=False,
            negative_pairing_is_excess_curve=True,curve_characteristic='char0; characteristic2 hostile retained',
            point=list(map(str,point)),native_arbitrary_cycle_class_solver=False)
    else:
        if not all(point) or 1+sum(z**3 for z in point)!=0:
            raise ValueError('point lies on named torus affine cubic')
        w=[z**3 for z in point]
        assert 1+sum(w)==0 and all(3*z*z for z in point)
        monomials=[[a,b,c,d] for a in range(3) for b in range(3) for c in range(3) for d in range(3)]
        out.update(X='1+sum z_i^3=0 in(C*)^4',Y='1+sum w_i=0 in(C*)^4',map='w_i=z_i^3',
            point=list(map(str,point)),image=list(map(str,w)),finite_etale_degree=81,
            algebra_basis_exponents=monomials,deck='mu3^4',marked_pi1_image='3Z^4',connected=True,
            imported_model='Hattori generic arrangement theorem; meridian-marked homotopy model',
            abstract_lifted_cells=[81,324,486,324],abstract_betti=[1,4,6,84],C4=0,
            image_lattice_scales=dict(H1=3,H2=9,ambient_H3=27),extra_H3_kernel_rank=80,
            deck_equivariant_integral_H3_splitting=False,
            native_affine_chain_map=False,cell_metric_comparison=False,general_period_adapter=False,
            coordinate_log_identity='p* dlog(w_i)=3 dlog(z_i)',compactification='different Fermat cubic threefold with boundary')
    return out

def receive_packet(packet):
    from copy import deepcopy
    result=construct(packet)
    result['output_sort']=OUTPUT_SORT
    return {'accepted':True,'analysis':{'input':deepcopy(packet),'result':result},'automatic_promotions':0}
