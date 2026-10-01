"""Actual marked toric fan recovery and a finite duality obstruction control.

The finite formal character check is not execution of a sheaf category. It
separates two observer levels without claiming a new categorical functor.
"""
from copy import deepcopy
from fractions import Fraction as F
import theory344_overlap as guard
from theory316_services import literal

SCHEMA='Theory345ToricDualityInput-v1'
INPUT_SORT=SCHEMA
OUTPUT_SORT='NativeMarkedFanAndDualitySeparator'
MODES=('marked-toric-fan','categorical-duality-control')

def dual_basis(v,w):
    a,b=v;c,d=w;det=a*d-b*c
    if abs(det)!=1:raise ValueError('smooth complete regular fan unimodular cone')
    return ((d//det,-c//det),(-b//det,a//det))

def rays(a):return ((1,0),(0,1),(-1,a),(0,-1))

def fan_packet(a):
    vs=rays(a)
    return tuple(sorted(tuple(sorted(dual_basis(vs[i],vs[(i+1)%4]))) for i in range(4)))

def recover_fan(packet):
    cones=[]
    for weights in packet:
        # weights are covectors (rows); inverse columns recover primitive rays.
        columns=dual_basis(*weights)
        cones.append(tuple(sorted(columns)))
    return tuple(sorted(cones))

def dual_object(obj):
    dual={'Js':'Js','Jst':'Jts','Jts':'Jst'}
    return tuple(sorted((dual[name],-weight,-shift) for name,weight,shift in obj))

def categorical_control():
    obj=(('Jst',0,0),('Js',-1,1),('Js',1,-1))
    dual=dual_object(obj)
    return dict(formal_object=[list(x) for x in sorted(obj)],formal_dual=[list(x) for x in dual],
        self_dual=tuple(sorted(obj))==dual,
        K0_character='j_st-(t+t^-1)j_s',
        source='2609.39721v1:SL3 middle two-sided cell',
        rejection='A functor preserving this supplied duality cannot send self-dual L_s to this non-self-dual object',
        native_sheaf_or_module_category_constructed=False,automatic_promotions=0)

def fixture(mode=MODES[0]):
    if mode not in MODES:raise ValueError('named toric/duality mode')
    return dict(schema=SCHEMA,mode=mode,a=2,
        fan='complete-smooth-marked-Hirzebruch-fan;four-rays-in-cyclic-order',
        observer='formal-independent-tangent-weight-monomials;positive-complex-fixed-signs',
        coefficient='Z-character-lattice;ordinary-rational-Betti-separate',
        authority='actual2D-fan-reconstruction;categorical-example-source-scoped',automatic_promotions=0)

def receive_packet(p):
    literal(p)
    if type(p) is not dict:raise ValueError('literal toric packet')
    e=fixture(p.get('mode'))
    if set(p)!=set(e) or any(not guard.exact_literal(p[k],v) for k,v in e.items() if k!='a'):
        raise ValueError('complete marked fan and observer guards')
    a=guard.strict_int(p['a'],-8,8);vs=rays(a);packet=fan_packet(a)
    recovered=recover_fan(packet)
    expected=tuple(sorted(tuple(sorted((vs[i],vs[(i+1)%4]))) for i in range(4)))
    if recovered!=expected:raise ArithmeticError('tangent covectors reconstruct actual maximal cones')
    result=dict(output_sort=OUTPUT_SORT,mode=p['mode'],a=a,rays=[list(v) for v in vs],
        tangent_weight_monomials=[[list(w) for w in term] for term in packet],
        recovered_maximal_cones=[[list(v) for v in cone] for cone in recovered],
        ordinary_Betti=[1,2,1],ordinary_Betti_cannot_recover_marked_fan=True,
        complete_smooth_fan=True,arbitrary_quasitoric_or_local_resolution_cast=False,
        categorical=categorical_control(),automatic_promotions=0)
    return dict(accepted=True,analysis=dict(input=deepcopy(p),result=result),automatic_promotions=0)

certificate=lambda:{m:receive_packet(fixture(m))['analysis']['result'] for m in MODES}
