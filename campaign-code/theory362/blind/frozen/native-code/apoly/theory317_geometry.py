"""Actual threefold graph product, integral shuffle realization and obstruction.

This is a construction on named geometric generators, not arbitrary chains,
not the Theory316 nested simplex, and not a PL-to-Chow return.
"""
from collections import defaultdict
from copy import deepcopy
from functools import lru_cache
from itertools import product, permutations
from hashlib import sha256
import json
from theory313_geometry import sphere, product_chain, boundary, clean
from theory316_geometry import ThreeFaceComplex


def encoded(chain):
    return [{'simplex':[list(v) for v in s],'coefficient':c} for s,c in sorted(chain.items())]
def digest(chain): return sha256(json.dumps(encoded(chain),sort_keys=True,separators=(',',':')).encode()).hexdigest()
@lru_cache(maxsize=27)
def _product_chain(labels):
    factors=[sphere() if p==-1 else {(p,):1} for p in labels]
    old=product_chain(product_chain(factors[0],factors[1]),factors[2])
    return {tuple((a[0],a[1],b) for a,b in s):c for s,c in old.items()}
def geometric_chain(labels): return dict(_product_chain(tuple(labels)))
def thom(s,axis,pole):
    if len(s)!=3:return 0
    return (1 if pole==4 else -1) if tuple(v[axis] for v in s)==(0,1,pole) else 0
def cap(chain,axis,pole):
    out=defaultdict(int)
    for s,c in chain.items():
        if len(s)>=3:out[s[2:]]+=c*thom(s[:3],axis,pole)
    return clean(out)
@lru_cache(maxsize=1)
def _generator_checks():
    count=0
    for labels in product((-1,4,5),repeat=3):
        chain=geometric_chain(labels)
        assert not boundary(chain)
        for axis in range(3):
            if labels[axis]!=-1:continue
            for pole in (4,5):
                target=list(labels);target[axis]=pole
                assert cap(chain,axis,pole)==geometric_chain(target)
                count+=1
    assert count==54
    return count
def action_defect():
    model=ThreeFaceComplex()
    def act(c):
        out=defaultdict(int)
        for s,v in c.items():
            a=[1 if x==0 else 0 if x==1 else x for x in s]
            sign=(-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
            out[tuple(sorted(a))]+=sign*v
        return clean(out)
    c={(0,2,3,6):1}; lhs=model.differential({():act(c)})
    rhs={k:act(v) for k,v in model.differential({():c}).items()}
    result={}
    for k in set(lhs)|set(rhs):
        d=defaultdict(int,lhs.get(k,{}))
        for s,v in rhs.get(k,{}).items():d[s]-=v
        if clean(d):result[k]=clean(d)
    assert result=={(0,):{(3,6):1}}
    return model.encode(result)
def fixture():
    return {'schema':'Theory317TripleGraphInput-v1','coefficient':'Z','receiver':'three-Mobius-graphs-transverse-product',
            'endpoints':[[0,2],[3,5],[-1,4]],'selected_faces':[-1,-1,-1]}
def receive_packet(packet):
    if type(packet) is not dict or set(packet)!={'schema','coefficient','receiver','endpoints','selected_faces'}:
        raise ValueError('exact literal triple graph fields required')
    if packet['schema']!='Theory317TripleGraphInput-v1' or packet['coefficient']!='Z' or packet['receiver']!='three-Mobius-graphs-transverse-product':
        raise ValueError('named integral transverse graph receiver required')
    ends=packet['endpoints'];labels=packet['selected_faces']
    if type(ends) is not list or len(ends)!=3 or any(type(p) is not list or len(p)!=2 or any(type(x) is not int or abs(x)>100 for x in p) or p[0]==p[1] for p in ends):
        raise ValueError('three distinct bounded integer endpoint pairs required')
    if type(labels) is not list or len(labels)!=3 or any(type(p) is not int or p not in (-1,4,5) for p in labels):
        raise ValueError('three literal whole/zero/infinity labels required')
    # Reconstruct actual algebraic maps, not just a table of matching dimensions.
    from theory315_geometry import algebraic_local_comparison
    algebraic=[algebraic_local_comparison(*p) for p in ends]
    generator_checks=_generator_checks()
    eta=geometric_chain(labels); assert boundary(eta)=={}
    faces=[]
    for axis in range(3):
        if labels[axis]!=-1:continue
        for pole in (4,5):
            target=list(labels);target[axis]=pole
            image=cap(eta,axis,pole);expected=geometric_chain(target)
            assert image==expected
            faces.append({'axis':axis,'pole':pole,'top_simplices':len(image),'sha256':digest(image)})
    checks=0
    for poles in product((4,5),repeat=3):
        for order in permutations(range(3)):
            c=geometric_chain((-1,-1,-1))
            for axis in order:c=cap(c,axis,poles[axis])
            assert c=={(poles,):1};checks+=1
    periods=[sum(c*thom(tuple(tuple(v if j==i else 2 for j in range(3)) for v in s),i,4) for s,c in sphere().items()) for i in range(3)]
    assert periods==[1,1,1]
    fixed=sum(p!=-1 for p in labels)
    return {'schema':'NativeTransverseTripleGraphChains-v1','input':deepcopy(packet),
            'algebraic_graphs':algebraic,'carrier':'(P1)^3 intrinsic graph; diagonal in (P1)^6 after Mobius coordinates',
            'selected_chain_top_simplices':len(eta),'selected_chain_sha256':digest(eta),
            'selected_chain_topological_degree':6-2*fixed,'fixed_face_count':fixed,'total_chain_degree':6-fixed,
            'topological_boundary_zero':True,'face_receipts':faces,'triple_order_checks':checks,
            'triple_corner_multiplicity':1,'complex_dimension':3,'real_dimension':6,
            'shuffle_comparison_scope':'27 external graph/point generators and their signed face differential',
            'generator_face_comparison_checks':generator_checks,
            'deleted_support':'union z_i=1, octahedral equator vertex0 in each factor',
            'Thom_periods_on_coordinate_spheres':periods,
            'nested_exact_cochain_pullback_comparison_exists':False,
            'obstruction':'a_i=d e is exact on Delta6; a chain-map pullback is exact, but each geometric T_i has period1',
            'native_nested_action_defect':action_defect(),
            'arbitrary_simplicial_cap_commutation':False,'arbitrary_PL_to_Chow':False,
            'automatic_promotions':0}
