"""Exact source-normalized phase representation; no atlas mutations."""
from sage.all import QQ, ZZ, CyclotomicField, PolynomialRing, matrix, vector
from functools import lru_cache
from itertools import product

RECEIVER='signed-Fermat-octic-fourfold:x0^8+x1^8-x2^8+x3^8+x4^8-x5^8'
FIELD_MODEL='Q(zeta8,c): zeta8^4+1=0, c^2=zeta8+zeta8^3'
OMEGA='source-standard:sum((-1)^j*xj*dx0^...^omit(dxj)^...^dx5)'


@lru_cache(maxsize=1)
def setup():
    K=CyclotomicField(8,'zeta8');z=K.gen()
    P=PolynomialRing(K,'v');L=K.extension(P.gen()**2-z-z**3,'c');c=L.gen();z=L(z);s=z-z**3
    R=PolynomialRing(L,6,'x');x=R.gens();x0,x1,x2,x3,x4,x5=x
    A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;t=c*c/s
    F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
    fs=[x2*x2-c*A,x5*x5-c*B,U-t*V]
    gs=[-sum(x2**(2*(3-j))*(c*A)**j for j in range(4)),-sum(x5**(2*(3-j))*(c*B)**j for j in range(4)),U+t*V]
    assert sum(f*g for f,g in zip(fs,gs))==F
    H=[p for fg in zip(fs,gs)for p in fg]
    raw=matrix(R,[[p.derivative(q)for q in x]for p in H]).det()
    D=R({ex:co for ex,co in raw.dict().items()if max(ex)<7})
    Q=-2048*s*(x0**4-x1**4)*(x3**4-x4**4)*x2*x5*(x2**4*x5**4-2*A*A*B*B)
    # The determinant factors into two geometric sums. This is the literal
    # six-by-six interleaved Jacobian, not an inferred character amplitude.
    factor=2048*c*c*t*(x0**4-x1**4)*(x3**4-x4**4)*x2*x5*(x2**4+c*A*x2**2+c*c*A*A)*(x5**4+c*B*x5**2+c*c*B*B)
    assert D==factor
    return K,L,R,x,F,z,c,s,D,-4*Q


def flatten(coefficients):
    K,L,*_=setup()
    return vector(QQ,[K(L(co)[j])[k] for co in coefficients for j in range(2) for k in range(4)])


def unflatten(row):
    K,L,R,x,F,z,c,s,D,P=setup()
    return vector(L,[sum(row[8*i+4*j+k]*c**j*z**k for j in range(2)for k in range(4))for i in range(len(row)//8)])


def terms(seed):
    *_,D,P=setup();poly={'S':P,'Z_c':D}[seed]
    monomials=sorted(poly.dict())
    return [tuple(int(v+1)for v in ex)for ex in monomials],vector(poly.base_ring(),[poly.dict()[ex]for ex in monomials])


def phase_vector(seed,phase):
    chars,base=terms(seed);z=setup()[5]
    return vector(base.base_ring(),[co*z**(sum(a*w for a,w in zip(alpha,phase))%8)for alpha,co in zip(chars,base)])


def orbit(seed):
    chars,base=terms(seed);patterns={}
    for tail in product(range(8),repeat=5):
        w=(0,)+tail
        key=tuple(sum(a*b for a,b in zip(alpha,w))%8 for alpha in chars)
        if key not in patterns:patterns[key]=w
    return list(patterns.values()),[phase_vector(seed,w)for w in patterns.values()]


def gram(vectors,chars):
    idx={a:i for i,a in enumerate(chars)}
    dual=[idx.get(tuple(8-k for k in a))for a in chars]
    return matrix(QQ,len(vectors),len(vectors),lambda i,j:-sum(vectors[i][a]*vectors[j][b]for a,b in enumerate(dual)if b is not None)/8**7)


def coefficient_data(v):
    return [[str(K(L(co)[j])[k]) for j in range(2)for k in range(4)]for co in v for K,L in [setup()[:2]]]


def as_int_rows(M):
    return [[int(q)for q in row]for row in M.rows()]
