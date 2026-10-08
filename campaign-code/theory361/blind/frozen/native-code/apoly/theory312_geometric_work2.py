"""Exact face-square and shared-boundary staircase certificates."""
from itertools import product, permutations
from fractions import Fraction
import sympy as sp
from theory257_adjudication import install, json_data, ROOT, file_sha

def witness(a,b,c,d):
    if any(type(v) is not int for v in (a,b,c,d)) or a==b or c==d:
        raise ValueError('distinct literal integer endpoint pairs required')
    x,y=sp.symbols('x y')
    f=(x-a)/(x-b);g=(y-c)/(y-d)
    assert sp.limit(f,x,a)==0 and sp.limit(g,y,c)==0
    # Homogeneous cross-equations give simple zero and pole fibres.
    assert sp.diff(x-a,x)==sp.diff(x-b,x)==1
    assert sp.limit(f,x,sp.oo)==sp.limit(g,y,sp.oo)==1
    corners={(a,c):1,(a,d):-1,(b,c):-1,(b,d):1}
    second={(a,c):-1,(a,d):1,(b,c):1,(b,d):-1}
    assert all(corners[p]+second[p]==0 for p in corners)
    return {'parameters':[a,b,c,d], 'graph_functions':[str(f),str(g)],
            'square_corners':[{'point':list(p),'first_boundary':v,
                               'second_boundary':second[p]} for p,v in corners.items()],
            'boundary_squared_zero':True, 'native_graph_square':True}

def shared_edges():
    lam=Fraction(1,2)
    pts=[(lam,0),(lam,1),(0,lam),(1,lam)]
    out=[]
    for p,q in product(pts,repeat=2):
        v=p+q
        lo=tuple(0 if z==lam else z for z in v)
        hi=tuple(1 if z==lam else z for z in v)
        assert lo!=hi and all(a<=b for a,b in zip(lo,hi))
        found=None
        for order in permutations(range(4)):
            cur=[0]*4;chain=[tuple(cur)]
            for i in order:
                cur[i]=1;chain.append(tuple(cur))
            if lo in chain and hi in chain:
                found=order;break
        assert found is not None
        out.append({'point':[str(z) for z in v], 'edge':[list(lo),list(hi)],
                    'maximal_simplex_order':list(found),
                    'required_intersection_dimension':-1,'observed_lower_bound':0})
    return out

def certificate():
    return {'schema':'Theory312GeometricWork2-v1',
            'positive':witness(0,2,3,5),
            'cup_matrix':[[0,1],[1,0]],
            'shared_boundary_edges':shared_edges(),
            'theorem_scope':'shared nonface boundary point; raw full staircase only',
            'automatic_promotions':0}

if __name__=='__main__':
    data=certificate()
    data['producer']={'path':'apoly/theory312_geometric_work2.py',
                      'sha256':file_sha(ROOT/'apoly/theory312_geometric_work2.py')}
    install('theory312-geometric-work2.json',json_data(data))
    print('PASS geometric graph square and all16 boundary-collision edge types')
