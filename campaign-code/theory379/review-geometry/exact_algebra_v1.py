"""Sage launcher, but independent integral cyclotomic arithmetic for CM11."""
import json
import math
import pathlib
from sage.all import GF, PolynomialRing, QQ, ZZ, matrix, vector, binomial

HERE = pathlib.Path(__file__).resolve().parent
GEOM = HERE.parent / "geometry"

# Z[zeta_11] represented by ten coefficients. All operations below are direct
# convolution/reduction, with no Sage number-field object or supplied code.
def canonical(values):
    c = [0]*11
    for i, x in enumerate(values): c[i % 11] += int(x)
    return tuple(c[i]-c[10] for i in range(10))

zero = (0,)*10
one = (1,) + (0,)*9
def add(x, y): return tuple(a+b for a, b in zip(x, y))
def neg(x): return tuple(-a for a in x)
def mul(x, y):
    c = [0]*19
    for i, a in enumerate(x):
        for j, b in enumerate(y): c[i+j] += a*b
    return canonical(c)
def power(x, n):
    ans = one
    while n:
        if n & 1: ans = mul(ans, x)
        x = mul(x, x); n //= 2
    return ans
def sigma(x, a):
    c = [0]*11
    for i, v in enumerate(x): c[(i*a) % 11] += v
    return canonical(c)
def zpower(e):
    c=[0]*11; c[e % 11]=1
    return canonical(c)

R = PolynomialRing(QQ, "T"); T = R.gen()
rows=[]
for row in json.loads((GEOM / "cm11-frobenius-fatness-v1.json").read_text())["rows"]:
    p = row["p"]
    generator = next(g for g in range(2, p) if len({pow(g, k, p) for k in range(p-1)}) == p-1)
    logs = {pow(generator,k,p):k for k in range(p-1)}
    sums=[]
    for k in range(1,11):
        j=zero
        for t in range(1,p):
            legendre=pow((1-t)%p,(p-1)//2,p)
            if legendre == p-1: legendre=-1
            j=add(j,tuple(legendre*c for c in zpower(k*logs[t])))
        sums.append(j)
    poly=[one]
    for j in sums:
        new=[zero]*(len(poly)+1)
        for i,c in enumerate(poly):
            new[i]=add(new[i],neg(mul(c,j)))
            new[i+1]=add(new[i+1],c)
        poly=new
    assert all(c[1:] == (0,)*9 for c in poly)
    coeffs=[c[0] for c in poly]
    assert coeffs==row["coefficients_ascending"]
    f=R(coeffs)
    assert f.is_irreducible()
    pi=tuple(int(x) for x in row["chosen_root_power_basis"])
    assert pi in sums
    assert mul(pi,sigma(pi,10)) == (p,)+(0,)*9
    eval_f=zero
    for c in reversed(coeffs): eval_f=add(mul(eval_f,pi),(c,)+(0,)*9)
    assert eval_f==zero
    # Avoid quotient arithmetic: sigma(pi)/pi is in mu22 exactly when
    # sigma(pi)^22 = pi^22, because pi is nonzero.
    root_unity=[a for a in range(1,11) if power(sigma(pi,a),22)==power(pi,22)]
    assert root_unity==[1]
    point_counts=[]
    for degree in [1,2]:
        F=GF(p**degree,"u")
        count=1
        for x in F:
            y=x**11-1
            count += 1 if not y else (2 if y.is_square() else 0)
        predicted=p**degree+1-(-coeffs[-2] if degree==1 else coeffs[-2]**2-2*coeffs[-3])
        assert count==predicted
        point_counts.append(dict(extension_degree=degree, count=int(count)))
    M=(p-1)//2
    hw=[int(((-1)**(M-(p-1)*i//11)*binomial(M,(p-1)*i//11)) % p) for i in range(1,6)]
    assert all(hw)
    rows.append(dict(p=p, independently_reconstructed_coefficients=coeffs,
                     irreducible=True, root_power22_equalities=root_unity,
                     Weil_product_p=True, direct_point_counts=point_counts,
                     Hasse_Witt_diagonal=hw, ordinary=True))

# Independently expand the incidence pushforward, also check intersection
# degrees against the Grassmannian tautological numbers.
A=PolynomialRing(QQ,names=("h","xi"));h,xi=A.gens()
incidence=(2*h+xi)*(h+2*xi)*3*xi
push=[]
for name,cl in [("g^3",(h+xi)**3),("g*c",(h+xi)*h*xi)]:
    expanded=incidence*cl
    coefficients=[int(expanded.monomial_coefficient(h**2*xi**4)),
                  int(expanded.monomial_coefficient(h*xi**5)),
                  int(expanded.monomial_coefficient(xi**6))]
    value=coefficients[0]-coefficients[1]
    push.append(dict(input=name, coefficients=coefficients,
                     cylinder_h2_coefficient=value, intersection_degree=3*value))
assert [r["intersection_degree"] for r in push]==[108,45]
assert math.gcd(*(r["cylinder_h2_coefficient"] for r in push))==3

# A hostile GG-versus-invariant check at (k,m)=(3,5).
B=PolynomialRing(QQ,names=("z1","z2","z3"));z1,z2,z3=B.gens()
basis=[z1**a*z2**b*z3**c for a in range(6) for b in range(3) for c in range(2)
       if a+2*b+3*c==5]
derivatives=[[z1*f.derivative(z2)+2*z2*f.derivative(z3), z1*f.derivative(z3)] for f in basis]
mons=[sorted(set(m for dd in derivatives for m in dd[j].monomials()),key=str) for j in range(2)]
coeffmat=matrix(QQ,[[d[j].monomial_coefficient(mon) for d in derivatives] for j in range(2) for mon in mons[j]])
assert coeffmat.right_nullity()==1
jet=dict(order=3, weight=5, GG_dimension=len(basis), invariant_dimension=1,
         surviving_generator="z1^5", characteristic_zero=True)
assert len(basis)==5

J=matrix(ZZ,5,5,lambda i,j:int(j==i+1))
L=12*J-6*J**2+4*J**3-3*J**4
out=dict(cm11=rows,cubic=push,jet_notation_hostile=jet,
    changed_rank5_integral_boundary=dict(T_minus_I=[int(x) for x in J.smith_form()[0].diagonal()],
        twelve_log=[int(x) for x in L.smith_form()[0].diagonal()]),
    authority="Fresh exact computations; geometric classification theorems remain written imports",
    automatic_promotions=0)
(HERE/"exact-algebra-v1.json").write_text(json.dumps(out,indent=2)+"\n")
print("PASS CM11 independent cyclotomic sums, 4 direct point counts, every-power criterion, cubic signs, GG/invariant separation")
