"""Independent ghost-polynomial, cyclotomic, and noncommutative reconstruction."""
from sage.all import ZZ, QQ, GF, PolynomialRing, matrix, identity_matrix, CyclotomicField
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def load(name):
    return json.loads((HERE/name).read_text())['output']


def witt_review(out):
    U = PolynomialRing(ZZ, names=('a','b','c','d'))
    a,b,c,d = U.gens()
    # Derive universal formulas from equality of the first two ghosts.
    universal = [a+c, U((a**3+c**3-(a+c)**3)/3)+b+d,
                 a*c, U(((a**3+3*b)*(c**3+3*d)-(a*c)**3)/3)]
    RF = PolynomialRing(GF(3), 'T')
    T = RF.gen()
    reduced = [f.change_ring(GF(3)) for f in universal]
    def add(x,y): return tuple(f(*(x+y)) for f in reduced[:2])
    def mul(x,y): return tuple(f(*(x+y)) for f in reduced[2:])
    zero = (RF(0),RF(0))
    one = (RF(1),RF(0))
    def pw(x,n):
        ans = one
        for _ in range(n): ans = mul(ans,x)
        return ans
    def integer(n):
        ans = zero
        for _ in range(abs(n)): ans = add(ans,one)
        return ans if n>=0 else tuple(-s for s in ans)
    def decode(pair): return tuple(RF(dict(v)) for v in pair)
    depth,r,c = out['depth'],out['r'],out['cyclotomic_power']
    xis=[]
    for h in range(depth):
        e=(1+T**(3**(depth-h)),RF(0))
        xis.append(add(add(one,e),mul(e,e)))
    for j in range(2):
        value=one
        for h,xi in enumerate(xis): value=mul(value,pw(xi,r-(h+j)%2))
        assert value == decode(out['rows'][j]['coefficients'])
    Z=PolynomialRing(ZZ,'X');X=Z.gen()
    q,rem=(1+X**c+X**(2*c)).quo_rem(1+X+X**2)
    assert rem == 0
    e=(1+T**(3**depth),RF(0)); value=zero
    for coeff in reversed(q.list()): value=add(mul(value,e),integer(int(coeff)))
    assert value==decode(out['transported_divisor_unit'])
    source=pw(value,r)
    target=pw(tuple(v**3 for v in value),r)
    assert source==decode(out['source_ideal_unit_power'])
    assert target==decode(out['divided_target_twist'])
    assert source!=target
    return dict(depth=depth,r=r,power=c,ghost_polynomial_reconstruction=True,
                all_row_coordinates_reconstructed=True,source_target_twists_distinct=True)


def main():
    w=[witt_review(load('witt-'+case+'-output-v1.json')) for case in ['fresh','fresh2']]
    cm=[load('cm-'+case+'-output-v1.json') for case in ['fresh','fresh2']]
    ps=[]
    K=CyclotomicField(11);z=K.gen()
    for o in cm:
        k=o['zeta_power'];f=1+z**k
        assert f.norm()==1 and (f*f.conjugate()).trace()==18
        assert 5*o['curve_coefficients'][0]+9*o['curve_coefficients'][1]==1
        P=matrix(ZZ,o['projector_matrix']);theta=matrix(ZZ,45,1,o['theta_column'])
        ell=matrix(ZZ,1,45,o['curve_functional'])
        assert P==theta*ell and (ell*theta)[0,0]==1 and P*P==P and P.rank()==1
        ps.append(P)
    P,Q=ps;D=P-Q;I=identity_matrix(ZZ,45)
    assert P!=Q and P*Q==Q and Q*P==P and D*D==0
    assert (I+D)*(I-D)==I and (I-D)*(I+D)==I
    assert (I+D)*P*(I-D)==Q
    S=PolynomialRing(QQ,'t');t=S.gen();q=t**5-15*t**3+45*t+24
    seq=[S(2),t]
    for n in range(2,6):seq.append(t*seq[-1]-3*seq[-2])
    assert seq[5]+24==q
    assert q.is_irreducible() and q.discriminant().valuation(3)==4
    B=matrix(ZZ,5,5,lambda i,j:([S(1)]+seq[1:5])[j][i])
    assert B.det()==1
    L=S.quotient(q,'u');u=L.gen()
    traces=[]
    for p in [S(1)]+seq[1:5]:
        M=matrix(QQ,5,5,lambda i,j:(p(u)*u**j).lift()[i])
        traces.append(int(M.trace()))
    assert traces==[5,0,0,0,0]
    mixed=[]
    for sign in [1,-1]:
        for j in range(1,6):
            exponent=pow(3,j,11) if sign==1 else pow(pow(3,j,11),-1,11)
            fixed=[k for k in range(1,11) if exponent*k%11==k]
            assert len(fixed)==(10 if j==5 else 0)
            mixed.append(dict(convention=sign,power=j,fixed_embedding_count=len(fixed)))
    result=dict(schema='Theory386PrismaticIndependentArithmetic-v1',status='PASS',automatic_promotions=0,
        witt_cases=w,cm_changed_projectors=2,integral_transport_dimension=45,
        symmetric_polynomial=str(q),discriminant=str(q.discriminant()),special_basis_determinant=int(B.det()),
        special_divisor_curve_traces=traces,mixed_trace_permutation_controls=mixed,
        authority='Exact independent finite reconstruction; geometric and infinite solid premises are separately reviewed written mathematics.')
    target=HERE/'independent-arithmetic-v1.json';assert not target.exists()
    target.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','witt_cases':len(w),'cm_projectors':2,'mixed_controls':len(mixed)}))


if __name__=='__main__': main()
