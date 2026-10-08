"""Exact incidence and monodromy pilots for the named semistable surface.

Geometric existence and the source-scoped regulator comparison are proved in
theory265-hodge.md, not inferred from these finite matrices.
"""
from fractions import Fraction as Q
from theory263_leaf_information import rank
from theory264_fisher import rational
from theory264_plane_cover import FAMILY
from theory262_semistable import _v


def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def mv(a,v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]


def zero(n,m=None): return [[Q(0)]*(n if m is None else m) for _ in range(n)]


def local_charts():
    u,a,y,x,b,v=map(_v,('X','Y','w','z','s','V'))
    residuals={'first_conifold':(u*a)*y-u*(a*y),
               'first_base':(u*a)*y-u*a*y,
               'second_conifold':x*(b*v)-(x*b)*v,
               'second_base':x*(b*v)-x*b*v}
    assert all(not p.terms for p in residuals.values())
    return {'residuals':{k:p.residual() for k,p in residuals.items()},
            'charts':['x=u*a, v=a*y, R=u*a*y','u=x*b, y=b*v, R=x*b*v'],
            'overlap':'a*b=1', 'exceptional_fibre':'P1',
            'new_divisorial_components':0,'central_multiplicities':[1,1,1]}


def product_dual_complex(order=None):
    """Lexicographic component-blowup triangulation of the addressed K24 product."""
    vertices=list(range(36))
    if order is None: order=vertices
    if type(order) is not list or len(order)!=36 or any(type(x) is not int for x in order) or set(order)!=set(vertices):
        raise ValueError('explicit permutation of the 36 component labels required')
    pos={v:i for i,v in enumerate(order)}
    graph=[(a,b) for a in (0,1) for b in (2,3,4,5)]
    edges={tuple(sorted((a*6+j,b*6+j))) for a,b in graph for j in range(6)}
    edges|={tuple(sorted((i*6+a,i*6+b))) for a,b in graph for i in range(6)}
    triangles=[]; diagonals=[]
    for a,b in graph:
        for c,d in graph:
            square=[a*6+c,b*6+c,b*6+d,a*6+d]
            first=min(range(4),key=lambda i:pos[square[i]])
            s=square[first:]+square[:first]
            diagonal=tuple(sorted((s[0],s[2])))
            edges.add(diagonal);diagonals.append(diagonal)
            triangles.extend([tuple(sorted((s[0],s[1],s[2]))),tuple(sorted((s[0],s[2],s[3])))])
    edges=sorted(edges);triangles=sorted(triangles);ei={e:i for i,e in enumerate(edges)}
    d1=zero(36,len(edges));d2=zero(len(edges),len(triangles))
    for j,(a,b) in enumerate(edges):d1[a][j]=-1;d1[b][j]=1
    for j,(a,b,c) in enumerate(triangles):
        for edge,sign in (((b,c),1),((a,c),-1),((a,b),1)):d2[ei[edge]][j]=sign
    assert not any(any(row) for row in mm(d1,d2))
    r1,r2=rank(d1),rank(d2)
    return {'component_order':order,'f_vector':[36,len(edges),len(triangles)],
            'boundary_ranks':[r1,r2], 'betti':[36-r1,len(edges)-r1-r2,len(triangles)-r2],
            'node_pairs':64,'diagonals':[list(x) for x in diagonals],
            'authority':'exact dual-complex incidence, not generic-fibre cohomology',
            'automatic_promotions':0}


def detector(matrix, projection, vector):
    """Certify [v]!=0 in coker N by an actual rational left annihilator.

    A zero detection is inconclusive, never a claim that v belongs to Im N.
    """
    if type(matrix) is not list or not 1<=len(matrix)<=64:
        raise ValueError('finite square matrix of dimension1..64 required')
    n=len(matrix)
    if any(type(row) is not list or len(row)!=n for row in matrix):raise ValueError('square matrix required')
    if type(vector) is not list or len(vector)!=n:raise ValueError('vector dimension differs')
    if type(projection) is not list or not 1<=len(projection)<=64 or any(type(r) is not list or len(r)!=n for r in projection):
        raise ValueError('actual rectangular detector required')
    matrix=[[rational(x) for x in row] for row in matrix]
    projection=[[rational(x) for x in row] for row in projection];vector=list(map(rational,vector))
    killed=mm(projection,matrix)
    if any(any(row) for row in killed):raise ValueError('detector does not annihilate the monodromy image')
    observed=mv(projection,vector)
    return {'detected':[str(x) for x in observed],'nonzero_coinvariant':any(observed),
            'zero_means':'this detector is inconclusive, not zero coinvariant',
            'authority':'supplied rational cokernel detector only; nilpotency, geometric monodromy and regulator origin not inferred',
            'automatic_promotions':0}


def produce_detector(matrix,vector):
    """All rational left-nullspace rows; no Hodge/monodromy realization inferred."""
    if type(matrix) is not list or not 1<=len(matrix)<=64:
        raise ValueError('finite square matrix dimension1..64 required')
    n=len(matrix)
    if any(type(r) is not list or len(r)!=n for r in matrix) or type(vector) is not list or len(vector)!=n:
        raise ValueError('matrix/vector dimensions differ')
    original=[[rational(x) for x in r] for r in matrix];v=list(map(rational,vector))
    a=[list(row) for row in zip(*original)];pivots=[];row=0
    for col in range(n):
        pivot=next((i for i in range(row,n) if a[i][col]),None)
        if pivot is None:continue
        a[row],a[pivot]=a[pivot],a[row];q=a[row][col];a[row]=[x/q for x in a[row]]
        for i in range(n):
            if i!=row:
                q=a[i][col];a[i]=[x-q*y for x,y in zip(a[i],a[row])]
        pivots.append(col);row+=1
    basis=[]
    for col in range(n):
        if col in pivots:continue
        w=[Q(0)]*n;w[col]=1
        for i,pivot in enumerate(pivots):w[pivot]=-a[i][col]
        basis.append(w)
    projection=basis or [[Q(0)]*n]
    answer=detector(original,projection,v)
    outside=rank([r+[x] for r,x in zip(original,v)])>rank(original)
    assert answer['nonzero_coinvariant']==outside
    return {'matrix':[[str(x) for x in r] for r in original],
            'projection':[[str(x) for x in r] for r in projection], 'vector':list(map(str,v))}


def odd_graph_pilot(ramification=2,unit_exponent=1):
    if type(ramification) is not int or not 1<=ramification<=64 or type(unit_exponent) is not int:
        raise ValueError('positive integral ramification and integral unit exponent required')
    n1=zero(6);n1[4][5]=ramification
    # Rational normal form: four odd invariant directions and one even Jordan block.
    n=zero(38)
    for i in range(6):
        for j in range(6):
            for k in range(6):
                n[k*6+j][i*6+j]+=n1[k][i]
                n[i*6+k][i*6+j]+=n1[k][j]
    p=zero(16,38)
    for i in range(4):
        for j in range(4):p[i*4+j][i*6+j]=1
    gamma=[Q(0)]*38
    for a,b in ((0,1),(2,3)):
        gamma[a*6+b]=unit_exponent;gamma[b*6+a]=-unit_exponent
    result=detector(n,p,gamma)
    assert not any(mv(n,gamma))
    preimage=[Q(0)]*38;preimage[5*6]=1
    hostile=mv(n,preimage)
    assert any(hostile) and not any(mv(n,hostile))
    negative=detector(n,p,hostile)
    return {'H1_dimension':6,'odd_H1_dimension':4,'H1_monodromy_rank':rank(n1),
            'H2_product_dimension':38,'H2_monodromy_rank':rank(n),
            'odd_tensor_dimension':16,'odd_tensor_monodromy_rank':0,
            'gamma':list(map(str,gamma)), 'detector':result,
            'closed_nonzero_in_image_hostile':{'preimage':list(map(str,preimage)),
                'vector':list(map(str,hostile)), 'detected':negative['nonzero_coinvariant']},
            'ramification':ramification,'unit_exponent':unit_exponent,
            'coefficient_scope':'rational monodromy normal form, not an integral symplectic basis',
            'automatic_promotions':0}


def surface_packet(*, family=FAMILY, central_t=2, unit_exponent=1):
    if family!=FAMILY or type(central_t) is not int or central_t not in (-2,2) or type(unit_exponent) is not int:
        raise ValueError('only the named two collisions and integer R-unit are constructed')
    return {'family':family,'central_t':central_t,'unit_exponent':unit_exponent,
            'strict_semistable_receiver':'ordered component blowup of original C x Cprime',
            'dual_complex':product_dual_complex(), 'charts':local_charts(),
            'monodromy':odd_graph_pilot(unit_exponent=unit_exponent),
            'boundary_push_coefficient':64*unit_exponent,
            'regulator_conclusion':'source-scoped comparison plus proved odd-projector/trace detector',
            'decomposable':True,'octic_join_constructed':False,'automatic_promotions':0}
