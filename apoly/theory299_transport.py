"""Finite exact metric gluing, addressed inversion and gauge-family controls."""
import sympy as S
from theory257_adjudication import install, json_data

def serial(x):
    if isinstance(x,S.MatrixBase): return [[str(v) for v in row] for row in x.tolist()]
    if isinstance(x,dict): return {k:serial(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)): return [serial(v) for v in x]
    if isinstance(x,S.Basic): return str(x)
    return x

def triangle(p,h):
    """Vertices apex=(p,h), left=(0,0), right=(1,0); energy=int|grad f|²."""
    p,h=S.sympify(p),S.sympify(h)
    if any(v.is_real is not True or v.is_finite is not True or v.has(S.Float) for v in (p,h)):
        raise ValueError('finite exact real geometric parameters required')
    if h.is_positive is not True: raise ValueError('positive real triangle height required')
    normal=S.Matrix([1,p-1,-p]); tangent=S.Matrix([0,-1,1])
    return S.simplify(normal*normal.T/(2*h)+h*tangent*tangent.T/2)

def glue(p,h,q,k):
    # Order apex0,apex3,left1,right2; second triangle reflected below interface.
    A=triangle(p,h); B=triangle(q,k); L=S.zeros(4)
    for block,indices in [(A,[0,2,3]),(B,[1,2,3])]:
        for i,u in enumerate(indices):
            for j,v in enumerate(indices): L[u,v]+=block[i,j]
    return S.simplify(L)

def schur(L,hidden):
    kept=[i for i in range(L.rows) if i not in hidden]
    A=L.extract(hidden,hidden); B=L.extract(hidden,kept); D=L.extract(kept,kept)
    if A.det()==0: raise ValueError('invertible hidden block required')
    return S.simplify(D-B.T*A.inv()*B)

def recover_triangle(L):
    """Recover marked parameters from actual full local stiffness, not eigenvalues."""
    if L.shape!=(3,3) or L!=L.T or L[0,0]<=0: raise ValueError('marked positive apex block required')
    h=S.cancel(1/(2*L[0,0])); p=S.cancel(-L[0,2]/L[0,0])
    if triangle(p,h)!=L: raise ValueError('not the declared unit-base triangle stiffness')
    return p,h

def pauli_family(t):
    """Rational parameterization of cos(theta)X,sin(theta)Z."""
    t=S.sympify(t); X=S.Matrix([[0,1],[1,0]]); Z=S.diag(1,-1)
    return [(1-t*t)/(1+t*t)*X,2*t/(1+t*t)*Z]

def commutant_dimension(blocks):
    n=blocks[0].rows
    # vec row-major linear commutators, exact over Q.
    cols=[]
    for i in range(n*n):
        e=S.zeros(n);e[i//n,i%n]=1
        cols.append(S.Matrix([v for c in blocks for v in e*c-c*e]))
    return n*n-S.Matrix.hstack(*cols).rank()

def report():
    p,q=S.symbols('p q',real=True);h,k=S.symbols('h k',positive=True)
    L=glue(p,h,q,k); E=schur(L,[0,1]); expected=(h+k)/2*S.Matrix([[1,-1],[-1,1]])
    assert S.simplify(E-expected)==S.zeros(2)
    staged=schur(schur(L,[0]),[0]);assert S.simplify(staged-E)==S.zeros(2)
    A=triangle(S.Rational(1,3),S.Rational(1,2));B=triangle(S.Rational(2,3),S.Rational(1,2))
    assert schur(A,[0])==schur(B,[0]) and A!=B
    z=S.symbols('z');response=lambda M:S.simplify(z*S.eye(2)-M[1:,1:]-M[1:,:1]*(z-M[0,0])**-1*M[:1,1:])
    assert response(A)!=response(B)
    dims=[commutant_dimension(pauli_family(t)) for t in [0,S.Rational(1,2),1]]
    assert dims==[2,1,2]
    for t in [0,S.Rational(1,2),1]:
        cs=pauli_family(t);assert sum((c.T*c for c in cs),S.zeros(2))==S.eye(2)
    return {'schema':'Theory299Transport-v1','triangle_energy':triangle(p,h),
      'glued_energy':L,'static_interface':E,'staged_equals_joint':True,
      'different_geometry_same_static_response':{'p':[S.Rational(1,3),S.Rational(2,3)],'h':S.Rational(1,2),
        'full_A':A,'full_B':B,'frequency_A':response(A),'frequency_B':response(B)},
      'commutant_dimensions':dims,'parameters':[0,S.Rational(1,2),1],
      'automatic_promotions':0}

if __name__=='__main__':
    install('theory299-transport.json',json_data(serial(report())))
    print('PASS exact metric gluing, response separation, gauge-stratum jump')
