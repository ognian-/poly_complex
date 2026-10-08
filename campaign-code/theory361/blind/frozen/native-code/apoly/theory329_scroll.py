"""Receiver-pinned nonlinear cycles and complete comparison on their actual span."""
from fractions import Fraction as F
from theory257_adjudication import ROOT,file_sha
from theory328_compiler import rational

RECEIVER='theory329-scroll-receiver.json'
def fixture():
    return {'receiver':'PinnedSmoothCubicScroll','equation_sha256':file_sha(ROOT/RECEIVER),
            'coefficient':'Q','cycle_coefficients':['-1','1'],
            'target_authority':'actual signed combination of h2 and the pinned scroll',
            'comparison_scope':'produced two-dimensional span, not full fibre Hodge exhaustion'}

def receive_packet(p):
    f=fixture()
    if type(p)!=dict or set(p)!=set(f):raise ValueError('exact actual scroll receiver required')
    for k in set(f)-{'cycle_coefficients'}:
        if p[k]!=f[k]:raise ValueError('pinned receiver and produced-span authority required')
    c=p['cycle_coefficients']
    if type(c)!=list or len(c)!=2:raise ValueError('two exact signed producer coefficients required')
    a,b=map(rational,c);v=[3*a+3*b,3*a+7*b]
    recovered=[(7*v[0]-3*v[1])/12,(-3*v[0]+3*v[1])/12]
    assert recovered==[a,b]
    return {'schema':'Theory329Scroll-v1','cycle_coefficients':list(map(str,recovered)),
            'gram':[[3,3],[3,7]],'pairings':list(map(str,v)),'gram_determinant':12,
            'scroll_ideal':['x5','x0*x2-x1^2','x0*x4-x1*x3','x1*x4-x2*x3'],
            'hyperplane_square_ideal':['F','x0','x2'],
            'primitive_scroll_minus_h2':{'degree':0,'square':4},
            'native_producer_span':2,'prior_h2_span':1,'complete_on_produced_span':True,
            'full_exact_fibre_Hodge_exhaustion':False,'target_cycle_produced':True,
            'automatic_promotions':0}

def certificate():
    return {'schema':'Theory329ScrollEvidence-v1','case':receive_packet(fixture()),
            'surface':{'H_squared':3,'K_H':-5,'K_squared':8,'c2_TS':4},
            'normal_c2_formula':'6H^2+3HK+K^2-c2(TS)=7',
            'smoothness':'six finite-field polynomial nilpotence certificates plus proper critical-scheme transfer',
            'full_rational_Hodge_rank_of_this_exact_fibre':'unknown here',
            'automatic_promotions':0}
