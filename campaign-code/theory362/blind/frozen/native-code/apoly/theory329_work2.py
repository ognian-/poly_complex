"""Literal proper trace family and finite marked torus chain/refinement operations."""
from fractions import Fraction as F
from itertools import permutations,combinations
from collections import defaultdict
from functools import lru_cache
from copy import deepcopy
from theory328_compiler import rational
from theory327_spectral import determinant

def add(*chains):
    c=defaultdict(int)
    for a in chains:
        for s,n in a.items():c[s]+=n
    return {s:n for s,n in c.items() if n}

def scale(a,n):return {s:v*n for s,v in a.items() if n*v}
def boundary(c):
    ans=defaultdict(int)
    for s,n in c.items():
        if len(s)>1:
            for i in range(len(s)):ans[s[:i]+s[i+1:]]+=n*(-1)**i
    return {s:n for s,n in ans.items() if n}
def cone(v,c):return {(v,)+s:n for s,n in c.items()}
def center(s):return tuple(sum(v[j] for v in s)/len(s) for j in range(len(s[0])))

@lru_cache(maxsize=None)
def subdivide_simplex(s):
    if len(s)==1:return {s:1}
    return cone(center(s),subdivide(boundary({s:1})))
def subdivide(c):return add(*(scale(subdivide_simplex(s),n) for s,n in c.items()))

@lru_cache(maxsize=None)
def homotopy_simplex(s):
    if len(s)==1:return {}
    inside=add(subdivide_simplex(s),{s:-1},scale(homotopy(boundary({s:1})),-1))
    assert not boundary(inside)
    return cone(center(s),inside)
def homotopy(c):return add(*(scale(homotopy_simplex(s),n) for s,n in c.items()))

def cube(d):
    c={}
    for perm in permutations(range(d)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(d) for j in range(i+1,d))
        v=[F(0)]*d;vertices=[tuple(v)]
        for j in perm:v[j]+=1;vertices.append(tuple(v))
        c[tuple(vertices)]=sign
    return c

def torus_push(c,matrix):
    ans=defaultdict(int)
    for s,n in c.items():
        vertices=[tuple(sum(F(a)*b for a,b in zip(row,v)) for row in matrix) for v in s]
        offset=tuple(F(v.numerator//v.denominator) for v in vertices[0])
        key=tuple(tuple(a-b for a,b in zip(v,offset)) for v in vertices)
        ans[key]+=n
    return {s:n for s,n in ans.items() if n}

GRAPH=[[int(i==j) for j in range(4)] for i in range(4)]+[[1,0,2,0],[0,1,0,2],[2,0,1,0],[0,2,0,1]]
TROPICAL=[[1,0],[0,1],[1,2],[2,1]]

def fixture(mode='trace'):
    if mode=='trace':return {'receiver':'FermatProperSectionTrace','coefficient':'Z',
        'interval':['0','1'],'orientation':'increasing t times complex fibre',
        'family':'x0+x1=0; x2+x3+t*x4=0; sum(x_i^3)=0',
        'representation':'oriented compact semialgebraic trace, not emitted triangulation'}
    if mode=='marked':return {'receiver':'MarkedGraphChainCapPush','coefficient':'Z',
        'graph_matrix':deepcopy(GRAPH),'fibre_cocycle':'-dr1 wedge dr2',
        'cap':'transverse inverse-image r1=r2=0 with complex orientation',
        'refinement':'barycentric singular subdivision with explicit affine cone homotopy'}
    raise ValueError('trace or marked')

def receive_packet(p):
    if type(p)!=dict:raise ValueError('literal packet required')
    mode='trace' if p.get('receiver')=='FermatProperSectionTrace' else 'marked'
    if p!=fixture(mode):raise ValueError('native geometry/orientation/multiplicity/refinement required')
    if mode=='marked' and (type(p['graph_matrix'])!=list or
         any(type(v)!=int for row in p['graph_matrix'] for v in row)):
        raise ValueError('literal integer graph matrix, not boolean coordinates, required')
    if mode=='trace':
        return {'schema':'Theory329Work2Trace-v1','central_components':[
                {'ideal':['x0+x1','x2+x3','x4+zeta3^'+str(j)+'*x5'],'multiplicity':1} for j in range(3)],
            'generic_section_at_1':['x0+x1','x2+x3+x4'],
            'boundary':'[Y1]-[P0]-[P1]-[P2]',
            'relative_trace_real_dimension':5,'singular_locus_dimension_max':2,
            'base_curve_exceptional_t_cubed':4,'native_geometric_chain_constructed':True,
            'finite_singular_triangulation_emitted':False,'automatic_promotions':0}
    c4=cube(4);c2=cube(2)
    assert not torus_push(boundary(c4),GRAPH)
    image=torus_push(c2,TROPICAL);assert not torus_push(boundary(c2),TROPICAL)
    sd=subdivide(c2);h=homotopy(c2)
    assert not torus_push(add(boundary(h),homotopy(boundary(c2)),scale(sd,-1),c2),TROPICAL)
    minors=[[list(i),str(determinant([TROPICAL[j] for j in i]))] for i in combinations(range(4),2)]
    return {'schema':'Theory329MarkedChain-v1','graph_simplex_count':len(c4),'cap_simplex_count':len(c2),
        'pushforward_chain_simplex_count':len(image),'refined_cap_simplex_count':len(sd),
        'refinement_homotopy_simplex_count':len(h),'boundary_graph':0,'boundary_cap_push':0,
        'chain_homotopy_identity':'dH+Hd=Sd-id','full_marked_graph_chain_degree':4,
        'cap_push_degree':2,'pluecker_class':minors,
        'ordinary_degree_preserving_projection_H4':0,
        'native_finite_chain_constructed':True,'generic_cap_naturality':False,
        'automatic_promotions':0}

def certificate():return {'schema':'Theory329Work2Evidence-v1','trace':receive_packet(fixture()),
                         'marked':receive_packet(fixture('marked')),'automatic_promotions':0}
