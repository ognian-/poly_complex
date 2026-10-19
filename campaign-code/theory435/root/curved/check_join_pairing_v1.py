"""Exact algebra companion; geometric premises live in the written derivation."""
from sage.all import QQ, PolynomialRing, matrix, identity_matrix
from pathlib import Path
import hashlib
import json


def symplectic(g):
    return matrix(QQ, 2*g, 2*g,
                  lambda i, j: 1 if j == i+g else -1 if i == j+g else 0)


def algebra(d, g, h):
    if type(d) is not int or d < 2 or type(g) is not int or type(h) is not int or min(g,h) < 1:
        raise ValueError("positive genera and common integral degree >=2 required")
    R = PolynomialRing(QQ, ['a','b','H','lam','mu'])
    a,b,H,lam,mu = R.gens()
    # Actual normal-map row and its kernel generator in local trivializations.
    assert lam**d * mu**d + mu**d * (-lam**d) == 0
    assert R.ideal(lam**d, mu**d).saturation(R.ideal(lam,mu))[0].is_one()
    I = R.ideal(a*a, b*b, (H-a)*(H-b))
    # Projective bundle: pi_*H=1, pi_*1=0, pi_*H²=a+b.
    assert I.reduce(H*H-(a+b)*H+a*b) == 0
    normal = d*(a+b-H)
    assert normal.monomial_coefficient(H) == -d
    J1,J2 = symplectic(g),symplectic(h)
    Q = -J1.tensor_product(J2)  # sign from exchanging middle H1 factors.
    assert Q == Q.transpose() and Q*Q == identity_matrix(QQ,Q.nrows())
    T = -d*Q
    assert T.rank() == 4*g*h
    return dict(degree=d,genera=[g,h],mixed_rank=Q.nrows(),
                normal_fibre_degree=-d,pairing_multiplier=-d,
                mixed_pairing_nondegenerate=True,normal_map_surjective=True)


def graph(d, first_degree, second_degree, isogeny_degree, divisor_square=0):
    for n in (d,first_degree,second_degree,isogeny_degree):
        if type(n) is not int or n <= 0:
            raise ValueError("positive exact integer degrees required")
    if divisor_square != 0:
        raise ValueError("this graph-fibre receiver requires divisor self-square zero")
    m,n = first_degree*isogeny_degree,second_degree
    degree = d*(m+n)
    mixed_square = -2*m*n
    return dict(curve_degree=d,curve_map_degrees=[first_degree,second_degree],
                isogeny_degree=isogeny_degree,projection_degrees=[n,m],
                cone_coefficients=[m,n],image_degree=degree,
                degree_after_cone_subtraction=degree-d*m-d*n,
                source_mixed_square=mixed_square,
                joined_primitive_square=-d*mixed_square,
                geometric_premises_verified_by_this_arithmetic=False)


def main():
    checks=[algebra(3,1,1),algebra(4,3,3),algebra(8,2,3)]
    actual=graph(8,16,16,6)
    assert actual['image_degree']==896
    assert actual['joined_primitive_square']==24576
    changed=[graph(3,1,1,1),graph(8,16,16,1),graph(8,16,16,2)]
    hostile=[]
    for label,args in [('boolean degree',(True,16,16,6)),
                       ('zero map',(8,0,16,6)),
                       ('negative degree',(8,16,-16,6)),
                       ('nonzero self-square',(8,16,16,6,1))]:
        try:
            graph(*args)
        except ValueError:
            hostile.append(label)
        else:
            raise AssertionError("accepted hostile "+label)
    # The observed arithmetic sign must reverse the source negative square.
    assert actual['source_mixed_square'] < 0 < actual['joined_primitive_square']
    base=Path('campaign-code/theory435/root/curved')
    def pin(p):
        raw=Path(p).read_bytes()
        return dict(path=p,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    out=dict(schema='Theory435JoinCylinderExactAlgebra-v1',status='PASS',
             actual_octic=actual,changed_valid=changed,normal_and_pairing_checks=checks,
             hostile_rejections=hostile,
             actual_geometry_inputs=[pin('campaign-code/theory418/root/octic/exact-moving-cycle-derivation-v1.md'),
                                     pin('campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json'),
                                     pin('campaign-code/theory418/root/octic/native-source-graph-output-v1.json')],
             authority='Exact finite algebra and arithmetic; geometric theorem requires written proof and independent review',
             nonclaims=['No original24 column identification','No standalone arithmetic proof of geometric smoothness or map degrees','No native construction or general Chow identity'],
             automatic_promotions=0)
    (base/'join-pairing-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':'PASS','actual_octic':actual,'hostile_rejections':hostile},indent=2))


if __name__ == '__main__':
    main()
