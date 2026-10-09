"""Actual product cycles, Chow projector and section chambers on pinned F1."""
from fractions import Fraction as Q
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory328_compiler import rational

RECEIVER='theory329-scroll-receiver.json'
G=((Q(3),Q(3)),(Q(3),Q(7)))
C=((Q(7,12),Q(-1,4)),(Q(-1,4),Q(1,4)))

def mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))

def sections(a,b):
    if type(a)!=int or type(b)!=int: raise ValueError('integral Picard coordinates')
    if a<0 or b<0:
        return {'a':a,'b':b,'h0':0,'basis':[], 'fixed_e':None,
                'chamber':'not effective','section_producer':False}
    basis=[{'fibre_exponent':j,'base_monomial':[b-j-k,k]}
           for j in range(min(a,b)+1) for k in range(b-j+1)]
    n=(a+1)*(b+1)-a*(a+1)//2 if a<=b else (b+1)*(b+2)//2
    assert len(basis)==n
    return {'a':a,'b':b,'h0':n,'basis':basis,'fixed_e':max(a-b,0),
            'moving_class':[min(a,b),b],
            'chamber':'nef' if a<=b else 'exceptional fixed component',
            'section_producer':True,
            'basis_scope':'weighted local projective-bundle monomials; not unweighted P1xP1'}

def product_cycles():
    """Actual subvariety equations, in X_x x X_y (ambient equations separate)."""
    ideals={'h2':['F','x0','x2'],
            'S':['x5','x0*x2-x1^2','x0*x4-x1*x3','x1*x4-x2*x3']}
    names=['h2','S']; out=[]
    for i,a in enumerate(names):
        for j,b in enumerate(names):
            left=[s.replace('F','F_x') for s in ideals[a]]
            right=[s.replace('F','F_y').replace('x','y') for s in ideals[b]]
            # F_y is already named; x→y leaves it untouched.
            out.append({'factors':[a,b],'coefficient':str(C[i][j]),
                        'ambient':['F_x','F_y'],'left_ideal':left,
                        'right_ideal':right,'codimension_in_product':4})
    return out

def fixture(mode='correspondence'):
    common={'receiver':'PinnedSmoothCubicScroll','equation_sha256':file_sha(ROOT/RECEIVER),
            'coefficient':'Q','mode':mode,'authority':'scoped actual producers; no target exhaustion'}
    if mode=='correspondence':
        return {**common,'cycle_coefficients':['-1','1'],
                'target':'supplied actual signed cycle in produced span'}
    if mode=='sections':return {**common,'Picard_coordinates':[1,2],
                               'chart':'F1=P(O(2) plus O(1)); e^2=-1'}
    if mode=='PDE':return {**common,'certificate':'all-degree Fischer-Koszul induction',
                           'ideal':'single pinned cubic F; degree3 in six variables'}
    raise ValueError('unknown actual receiver mode')

def receive_packet(p):
    if type(p)!=dict:raise ValueError('literal dictionary required')
    f=fixture(p.get('mode'))
    varying={'correspondence':'cycle_coefficients','sections':'Picard_coordinates','PDE':None}[p['mode']]
    if set(p)!=set(f) or any(p[k]!=v for k,v in f.items() if k!=varying):
        raise ValueError('pinned producer, coefficient and scope guards required')
    if p['mode']=='sections':
        v=p[varying]
        if type(v)!=list or len(v)!=2:raise ValueError('two Picard coordinates required')
        return {'schema':'Theory330ScrollSections-v1',**sections(*v),
                'equation_sha256':f['equation_sha256'],'automatic_promotions':0}
    if p['mode']=='PDE':
        return {'schema':'Theory330AllDegreePDE-v1','distinguished_root':'-2',
                'all_degree_argument':'gradient regular sequence and Fischer duality induction',
                'gradient_hypothesis':'inherited actual smooth projective cubic implies isolated affine cone critical point',
                'finite_prefix_authorizes_root':False,
                'authority':'written induction plus source-scoped Bernstein-Sato criterion',
                'native_P1_certificate':'theory330-PDE-first-step.json',
                'applies_to_mixed_degree_scroll_ideal':False,'automatic_promotions':0}
    v=p[varying]
    if type(v)!=list or len(v)!=2:raise ValueError('two signed cycle coefficients required')
    a,b=map(rational,v)
    assert mul(mul(C,G),C)==C
    pair=[3*a+3*b,3*a+7*b]
    recovered=[sum(C[i][j]*pair[j] for j in range(2)) for i in range(2)]
    assert recovered==[a,b]
    return {'schema':'Theory330ChowCorrespondence-v1','actual_product_cycles':product_cycles(),
            'gram':[list(map(str,r)) for r in G],'coefficients':[list(map(str,r)) for r in C],
            'chow_idempotent':True,'self_transpose':True,'codimension':4,
            'cycle_action':list(map(str,recovered)),'pairings':list(map(str,pair)),
            'authority':'Chow correspondence composition theorem plus actual cycle intersections',
            'full_target_membership_supplied':True,'membership_scope':'only supplied actual signed cycle',
            'pairing_only_membership_allowed':False,'exact_fibre_exhaustion':False,
            'rational_Chow_comparison':'injectivity on CH2(X)_Q; does not construct rational-equivalence chains',
            'automatic_promotions':0}

def certificate():
    table=[sections(a,b) for a,b in [(1,2),(3,1),(0,0),(-1,2),(2,-1)]]
    return {'schema':'Theory330GeometryEvidence-v1',
            'correspondence':receive_packet(fixture()),'chambers':table,
            'PDE':receive_packet(fixture('PDE')),
            'hostile':{'pairings_do_not_determine_membership_outside_span':True,
                       'Euler_characteristic_can_differ_from_h0':{'class':[4,0],'chi':-5,'h0':1}},
            'inherited_receiver':{'path':RECEIVER,'sha256':file_sha(ROOT/RECEIVER)},
            'automatic_promotions':0}

if __name__=='__main__':
    install('theory330-geometry.json',json_data(certificate()))
    print('PASS actual product correspondence and integral Picard chambers')
