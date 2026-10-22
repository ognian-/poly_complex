"""Exact calculations for actual octic cycle coordinates and arithmetic descent.

The geometric identification and ambient-integrality theorem are in the
adjacent proof. This module neither mutates nor promotes atlas records.
"""
from functools import lru_cache
from itertools import product
from sage.all import QQ, ZZ, CyclotomicField, PolynomialRing, matrix, vector, prod

RECEIVER='signed-Fermat-octic-fourfold:x0^8+x1^8-x2^8+x3^8+x4^8-x5^8'
BASIS='b_uvw:lexicographic-000-through-111'
OMEGA='source-standard:sum((-1)^j*xj*dx0^...^omit(dxj)^...^dx5)'
ACTION='arithmetic-conjugation-of-cycle-equations'
LABELS=list(product(range(2),repeat=3))
PHASES=[(0,u,0,0,v,w)for u,v,w in LABELS]
DUALS=[(1-u,0,0,1-v,1-w)for u,v,w in LABELS]
GROUP=(1,3,5,7)


@lru_cache(maxsize=1)
def data():
    K=CyclotomicField(8,'zeta8');z=K.gen();s=z-z**3
    chars=[];signs=[];coefficients=[]
    for second in [False,True]:
        for left,right in product(range(2),repeat=2):
            alpha=[1,1,6,1,1,6]if not second else[3,3,2,3,3,2]
            alpha[left]+=4;alpha[3+right]+=4
            sign=(-1)**(left+right)
            chars.append(tuple(alpha));signs.append(sign)
            coefficients.append((-2048*s if not second else 4096*s)*sign)
    vs=[vector(K,[co*z**sum(a*b for a,b in zip(alpha,w))for alpha,co in zip(chars,coefficients)])for w in PHASES]
    flatten=lambda v:vector(QQ,[t[j]for t in v for j in range(4)])
    M=matrix(QQ,[flatten(v)for v in vs]);assert M.rank()==8
    actions={}
    for a in GROUP:
        sigma=K.hom([z**a],K)
        actions[a]=matrix(ZZ,[M.solve_left(flatten([sigma(t)for t in v]))for v in vs])
        assert actions[a]*actions[a].transpose()==matrix.identity(ZZ,8)
    for a in GROUP:
        for b in GROUP:assert actions[a]*actions[b]==actions[a*b%8]
    # Literal arithmetic conjugation of the defining equations, before saturation.
    R=PolynomialRing(K,6,'x');x=R.gens();x0,x1,x2,x3,x4,x5=x
    A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4
    q=[A*x5**2-B*x2**2,s*A*A*U-x2**4*V,2*A**4-x3**8-x4**8]
    F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
    phase=R.hom([x0,x1,z*x2,x3,x4,z*x5],R)
    assert phase(F)==F and phase(q[0])==z*z*q[0] and phase(q[2])==q[2]
    for a in GROUP:
        sigma=K.hom([z**a],K)
        conjugate=R({ex:sigma(co)for ex,co in q[1].dict().items()})
        assert conjugate==(q[1]if a in(1,7)else-phase(q[1]))
    return K,z,chars,signs,actions


def basis_pairings(a):
    K,z,chars,signs,_=data()
    return vector(QQ,[sum(sign*z**sum(alpha[j]*(w[j]+a[j-1])for j in range(1,6))
                         for alpha,sign in zip(chars,signs))/8 for w in PHASES])


def transfer(H):
    _,_,_,_,actions=data();I=matrix.identity(ZZ,8)
    N=sum((actions[a]for a in H),matrix(ZZ,8,8))
    fixed=matrix.block([[actions[a]-I for a in H]]).left_kernel().basis_matrix()
    coordinates=matrix(ZZ,[fixed.row_module().coordinate_vector(r)for r in N.rows()])
    smith=[int(q)for q in coordinates.elementary_divisors()if q]
    return N,fixed,smith


def audit():
    _,_,chars,signs,actions=data()
    minor=matrix(QQ,[basis_pairings(a)for a in DUALS]).transpose()
    assert minor==matrix.identity(QQ,8)
    # MMRV's coefficient action on character labels is a different action.
    remaining=set(chars);orbits=[]
    while remaining:
        alpha=min(remaining);orbit=sorted({tuple(a*k%8 for k in alpha)for a in GROUP})
        assert set(orbit)<=remaining;remaining-=set(orbit);orbits.append(orbit)
    assert len(orbits)==2 and all(sum(a)==24 for orbit in orbits for a in orbit)
    subgroups=[]
    for H,field in [([1],'Q(zeta8)'),([1,3],'Q(sqrt(-2))'),([1,5],'Q(i)'),([1,7],'Q(sqrt2)'),([1,3,5,7],'Q')]:
        N,fixed,smith=transfer(H)
        subgroups.append({'subgroup':H,'fixed_field':field,'fixed_basis':rows(fixed),
                          'fixed_Gram':rows(1024*fixed*fixed.transpose()),
                          'trace_matrix':rows(N),'trace_image_smith_in_fixed':smith,
                          'trace_index_in_fixed':int(prod(smith))})
    return {'basis_labels':LABELS,'dual_Pham_indices':DUALS,'pairing_minor':rows(minor),
            'minor_determinant':int(minor.det()),'arithmetic_actions':{str(a):rows(T)for a,T in actions.items()},
            'arithmetic_character_multiplicities':[2,2,2,2],
            'coefficient_Galois_character_orbits':orbits,'coefficient_action_is_arithmetic_action':False,
            'subgroup_fixed_and_transfer_lattices':subgroups,'literal_scheme_conjugation_checked':True}


def rows(M):
    return [[int(q)for q in row]for row in M.rows()]
