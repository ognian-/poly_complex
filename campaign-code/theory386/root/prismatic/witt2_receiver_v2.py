"""Exact two-coordinate Witt constructor for actual cyclotomic source formulas.

T denotes epsilon^(1/3^(depth+1))-1 in the actual perfect valuation ring.
Finite polynomials verify source identities, not an infinite solid comparison.
"""
from sage.all import GF, ZZ, QQ, PolynomialRing
from hashlib import sha256
import argparse
import json
import sys

def add(x,y):
    a,b=x;c,d=y
    return (a+c,b+d-a*a*c-a*c*c)

def neg(x):
    return (-x[0],-x[1])

def mul(x,y):
    a,b=x;c,d=y
    return (a*c,a**3*d+c**3*b)

def power(x,n):
    one=(x[0].parent()(1),x[0].parent()(0))
    out=one
    while n:
        if n%2:out=mul(out,x)
        x=mul(x,x);n//=2
    return out

def integer_multiple(x,n):
    if n<0:return integer_multiple(neg(x),-n)
    out=(x[0].parent()(0),x[0].parent()(0))
    while n:
        if n%2:out=add(out,x)
        x=add(x,x);n//=2
    return out

def encode(x):
    return [[[int(e),int(c)] for e,c in sorted(z.dict().items())] for z in x]

def valuation(f,depth):
    return None if not f else str(QQ(f.valuation())/(2*3**depth))

def run(data):
    if type(data) is not dict or set(data)!={'schema','depth','r','cyclotomic_power','coordinates'}:
        raise ValueError('exact input keys required')
    if data['schema']!='CMWitt2SourceInput-v1' or data['coordinates']!='standard-Witt':
        raise ValueError('standard Witt coordinates required; source omega_n charts have different reduction maps')
    depth,r,c=(data[k] for k in ['depth','r','cyclotomic_power'])
    if type(depth) is not int or not 1<=depth<=6:raise ValueError('depth1..6 required')
    if type(r) is not int or not 1<=r<=3:raise ValueError('r1..3 required')
    if type(c) is not int or c not in [1,2,4,5,7,8]:raise ValueError('specified prime-to3 cyclotomic power required')
    R=PolynomialRing(GF(3),'T');T=R.gen();one=(R(1),R(0));zero=(R(0),R(0))
    assert integer_multiple(one,3)==(R(0),R(1)) and integer_multiple(one,9)==zero
    # Universally reduced p-typical formulas, including the nonzero carry.
    assert add(one,one)!=(R(2),R(0))
    samples=[one,(T,R(0)),(1+T,T*T),(T*T,1+T)]
    for x in samples:
        assert add(x,neg(x))==zero
        for y in samples:
            for z in samples:
                assert add(add(x,y),z)==add(x,add(y,z))
                assert mul(x,add(y,z))==add(mul(x,y),mul(x,z))
    xis=[]
    for h in range(depth):
        eta=1+T**(3**(depth-h));e=(eta,R(0))
        xi=add(add(one,e),mul(e,e));xis.append(xi)
        assert xi[0]==T**(2*3**(depth-h))
        assert xi[1] # Teichmuller of the residue alone is a different source.
    rows=[]
    for j in range(2):
        prod=one;beta=QQ(0);stages=[]
        for h,xi in enumerate(xis):
            exponent=r-((h+j)%2)
            prod=mul(prod,power(xi,exponent));beta+=QQ(exponent)/3**h
            assert QQ(valuation(prod[0],depth))==beta
            stages.append(dict(stage=h+1,exponent=exponent,first_valuation=str(beta),
                               second_valuation=valuation(prod[1],depth)))
        packed=encode(prod);raw=json.dumps(packed,separators=(',',':')).encode()
        rows.append(dict(row=j,stages=stages,coordinate_terms=[len(z) for z in packed],
                         exact_coordinate_sha256=sha256(raw).hexdigest(),coefficients=packed))
    # Actual polynomial quotient for the transported cyclotomic divisor.
    Z=PolynomialRing(ZZ,'X');X=Z.gen();qc,rem=(1+X**c+X**(2*c)).quo_rem(1+X+X*X)
    assert not rem
    eta=1+T**(3**depth);e=(eta,R(0));q=zero
    for i,a in enumerate(qc.list()):q=add(q,integer_multiple(power(e,i),int(a)))
    ec=power(e,c);xi_c=add(add(one,ec),mul(ec,ec))
    assert mul(xis[0],q)==xi_c and q[0](0)==1
    if c!=1:assert q!=one and power(q,r)!=one
    phi=lambda w:(w[0]**3,w[1]**3)
    assert mul(phi(xis[0]),phi(q))==phi(xi_c)
    # Actual flat residue ideal uses positive Teichmuller divisors, not (3).
    delta=T
    compact_model=[(T**2,T**7),(T**4+T**5,T**9)]
    quotients=[]
    for x in compact_model:
        y=(x[0]//delta,x[1]//delta**3)
        assert mul((delta,R(0)),y)==x
        quotients.append(encode(y))
    # Nilpotent-prime hostile: overZ/9, ker(3)=(3), not0.
    kernel3=[x for x in range(9) if 3*x%9==0]
    assert kernel3==[0,3,6]
    return dict(schema='CMWitt2SourceOutput-v2',status='PASS',automatic_promotions=0,
        depth=depth,r=r,cyclotomic_power=c,coordinate_ring='F3[T] inside the fixed cyclotomic perfect valuation ring',
        valuation_T=str(QQ(1)/(2*3**depth)),characteristic=9,
        standard_Witt_addition_carry='-a0^2*b0-a0*b0^2',rows=rows,
        xi0_coordinates=encode(xis[0]),transported_divisor_unit=encode(q),
        source_ideal_unit_power=encode(power(q,r)),
        divided_target_twist=encode(power(phi(q),r)),
        divided_target_divisor='tilde_xi=phi(xi)',transport_identity_checked=True,
        plain_coordinate_addition_rejected=True,Teichmuller_only_source_rejected=True,
        compact_positive_ideal_factorizations=quotients,nilpotent_prime_kernel=kernel3,
        full_Galois_element_constructed=False,infinite_Roos_result_checked=False,native_composable=False,
        authority='Exact finite source Witt identities and compact-family model; solid/Galois comparison is a separate written proof.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:out=run(json.load(open(a.input)));code=0
    except (ValueError,TypeError,KeyError) as e:out=dict(status='rejected',reason=str(e),automatic_promotions=0);code=2
    print(json.dumps(out,indent=2));sys.exit(code)
