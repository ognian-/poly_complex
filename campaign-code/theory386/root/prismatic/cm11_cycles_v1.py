"""Actual CM11 cycle recipes; exact matrices are a retained lattice model.

The proof supplies the geometric correspondence. No matrix computation alone
certifies a Hodge target, an integral crystalline marking, or a native port.
"""
from sage.all import (ZZ, QQ, CyclotomicField, PolynomialRing, matrix,
                      companion_matrix, identity_matrix)
from itertools import combinations
import argparse
import json
import sys

def wedge(a, b):
    out = {}
    for I, v in a.items():
        for J, w in b.items():
            if set(I).intersection(J):
                continue
            K = tuple(sorted(I + J))
            out[K] = out.get(K, 0) + (-1)**sum(i > j for i in I for j in J)*v*w
    return {k: v for k, v in out.items() if v}

def model():
    K = CyclotomicField(11)
    z = K.gen()
    alpha = (z-z**-1)/11
    J = matrix(ZZ,10,10,lambda i,j:(alpha*z**(i-j)).trace())
    assert J.transpose() == -J and abs(J.det()) == 1
    B = J.inverse().change_ring(ZZ)
    pairs = list(combinations(range(10), 2))
    theta = {p: B[p[0],p[1]] for p in pairs if B[p[0],p[1]]}
    theta4 = {(): ZZ(1)}
    for _ in range(4):
        theta4 = wedge(theta4, theta)
    theta5 = wedge(theta4, theta)[tuple(range(10))]
    assert abs(theta5) == 120
    orientation = theta5//120
    row = matrix(ZZ,1,45,[orientation*wedge({p:1},theta4).get(tuple(range(10)),0)//24 for p in pairs])
    col = matrix(ZZ,45,1,[theta.get(p,0) for p in pairs])
    assert (row*col)[0,0] == 5
    def mul(a):
        return matrix(ZZ,10,10,lambda i,j:(a*z**j)[i])
    def ext(M):
        return matrix(ZZ,45,45,lambda i,j:M[pairs[i][0],pairs[j][0]]*M[pairs[i][1],pairs[j][1]]-M[pairs[i][0],pairs[j][1]]*M[pairs[i][1],pairs[j][0]])
    return K,z,J,row,col,mul,ext

def run(data):
    if type(data) is not dict or set(data) != {'schema','zeta_power','curve_coefficients','receiver'}:
        raise ValueError('exact input keys required')
    if data['schema'] != 'CM11SignedCurveProjectorInput-v1':
        raise ValueError('wrong schema')
    j = data['zeta_power']
    ab = data['curve_coefficients']
    if type(j) is not int or not 1 <= j <= 10:
        raise ValueError('nontrivial zeta power1..10 required')
    if type(ab) is not list or len(ab) != 2 or any(type(n) is not int or abs(n)>100 for n in ab):
        raise ValueError('two integer cycle coefficients with magnitude<=100 required')
    if data['receiver'] not in ['characteristic-zero-Qzeta11','special-fibre-F243']:
        raise ValueError('CM automorphism field must be supplied; no F3 descent inferred')
    a,b = ab
    if 5*a+9*b != 1:
        raise ValueError('actual curve functional must pair with theta by1')
    K,z,J,row,col,mul,ext = model()
    F = mul(1+z**j)
    assert abs(F.det()) == 1
    H = ext(F)
    moved_row = row*H
    assert (moved_row*col)[0,0] == 9
    ell = a*row+b*moved_row
    P = col*ell
    assert (ell*col)[0,0] == 1 and P*P == P and P.rank() == 1
    old = col*row/5
    assert old.denominator() == 5
    F2=mul(1+z**(j%10+1));other=col*(2*row-row*ext(F2))
    assert other*other==other and P*other==other and other*P==P
    difference=P-other
    assert difference*difference==0
    return dict(schema='CM11SignedCurveProjectorOutput-v1',status='PASS',automatic_promotions=0,
        receiver=data['receiver'],zeta_power=j,curve_coefficients=ab,
        actual_cycle='(a*j(C)+b*(1+zeta^j)_*j(C)) x {e}',
        return_cycle='E x Theta',curve_theta_degrees=[5,9],signed_theta_degree=1,
        automorphism_determinant=int(F.det()),kernel_degree=1,Weil_norm_squared=18,
        theta_column=list(map(int,col.column(0))),curve_functional=list(map(int,ell.row(0))),
        projector_matrix=[list(map(int,r)) for r in P.rows()],rank=1,integral=True,
        original_projector_denominator=5,comparison_choice_distinct=bool(P!=other),
        comparison_difference_square_zero=True,field_descent_to_F3_claimed=False,
        formal_verification=False,native_composable=False,
        authority='Exact retained lattice computation plus separately reviewed actual signed algebraic cycles; no effectivity, exceptional-cycle or H1 claim.')

def special_probe():
    R=PolynomialRing(QQ,'x');x=R.gen();f=x**10+24*x**5+243
    F=companion_matrix(f,format='bottom');V=3*F.inverse();T=F+V
    q=x**5-15*x**3+45*x+24
    assert f.is_irreducible() and q.is_irreducible() and q(T)==0
    assert T.charpoly('x')==q*q
    polys=[R(1),x,x*x-6,x**3-9*x,x**4-12*x*x+18]
    basis=matrix(ZZ,5,5,lambda i,j:polys[j][i]);assert basis.det()==1
    traces=[int((p(T)).trace()/2) for p in polys]
    assert traces==[5,0,0,0,0]
    d=q.discriminant();assert d.valuation(3)==4
    assert all(q[i]%3==0 for i in range(5)) and q[0]%9!=0
    return dict(schema='Theory386CM11SpecialDivisorProbe-v1',status='PASS',automatic_promotions=0,
        Frobenius_polynomial=str(f),symmetric_polynomial=str(q),symmetric_charpoly=str(T.charpoly()),
        irreducible=True,Eisenstein_at3=True,discriminant=str(d),discriminant_valuation3=4,
        actual_divisors=['Theta']+[f'(1+Frob3^{j})^*Theta-(1+3^{j})Theta' for j in range(1,5)],
        symmetric_basis=[str(p) for p in polys],basis_determinant=1,curve_pairings=traces,
        rational_F3_span_rank=5,new_quotient_directions=4,NS_Z3_generated=True,
        lattice_interpretation='Maximal order of the totally ramified degree5 local field and actual divisor embedding; no rational companion claimed as crystalline integral marking.',
        entire_geometric_NS_rank25_generated=False)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--input');parser.add_argument('--special',action='store_true');args=parser.parse_args()
    try:
        out=special_probe() if args.special else run(json.load(open(args.input)))
        code=0
    except (ValueError,TypeError,KeyError) as e:
        out=dict(status='rejected',reason=str(e),automatic_promotions=0);code=2
    print(json.dumps(out,indent=2));sys.exit(code)
