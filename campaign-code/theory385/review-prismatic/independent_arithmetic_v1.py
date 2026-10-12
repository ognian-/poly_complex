"""Fresh reconstruction: traces/Newton, trace-dual matrices, and real-CM transport."""
from itertools import combinations
import json
from pathlib import Path
import sympy as s

OUT = Path(__file__).resolve().parent
x = s.Symbol('x')
p = s.Poly(x**10 + 24*x**5 + 243, x)
# Reconstruct exterior-square characteristic polynomial from root power sums,
# not an exterior companion matrix. Newton sums use the H1 polynomial alone.
coeff = p.all_coeffs()
power = [s.Integer(10)]
for n in range(1, 91):
    rhs = sum(coeff[j]*power[n-j] for j in range(1, min(n,10)+1)
              if j < n)
    rhs += n*coeff[n] if n <= 10 else 0
    power.append(-rhs)
exterior_power = [None]+[(power[n]**2-power[2*n])/2 for n in range(1,46)]
ec = [s.Integer(1)]
for n in range(1,46):
    ec.append(-sum(ec[n-i]*exterior_power[i] for i in range(1,n+1))/n)
exterior = s.Poly(sum(ec[j]*x**(45-j) for j in range(46)), x)
expected = s.Poly((x**5-243)**5*(x**10-90*x**5+59049)**2,x)
assert exterior == expected
# Semisimplicity is a geometric input, independently checked for the H1
# polynomial; all fixed dimensions also follow from eigenvalue multiplicities.
assert s.gcd(p,p.diff()).degree()==0
ranks = {}
for n in [1,2,4,5,7,10,15]:
    ranks[str(n)] = int(s.gcd(exterior,s.Poly(x**n-3**n,x)).degree()*5)
    # gcd discards repeated factors: each mixed eigenvalue has multiplicity 5.
    assert ranks[str(n)] == (25 if n%5==0 else 5)

# Real cyclotomic basis recovered by polynomial reduction and linear solving.
cyclo = s.Poly(sum(x**i for i in range(11)),x)
def rem(q):
    return s.rem(s.Poly(q,x),cyclo).as_expr()
def vec(q):
    q=s.Poly(rem(q),x)
    return s.Matrix([q.nth(i) for i in range(10)])
basis=[s.Integer(1)]+[rem(x**i+x**(11-i)) for i in range(1,5)]
B=s.Matrix.hstack(*(vec(b) for b in basis))
M=s.Matrix.hstack(*(B.gauss_jordan_solve(vec(b.subs(x,x**3)))[0] for b in basis))
assert M**5==s.eye(5) and M.charpoly(x).as_expr()==x**5-1
assert (M-s.eye(5)).nullspace()==[s.Matrix([1,0,0,0,0])]

# Direct curve functional: five symplectic coordinate pairs each integrate 1.
pairs=list(combinations(range(10),2))
theta=s.Matrix([int(i%2==0 and j==i+1) for i,j in pairs])
curve=theta.T
N=theta*curve
assert N*N==5*N and N.rank()==1
P=N/5
assert P*P==P and s.ilcm(*[v.q for v in P])==5

# The cohomological character is reconstructed as the matrix contragredient,
# using the integral trace-pairing matrix, then transported by conjugation.
C=s.diag(1,-1)
trace=s.diag(2,-2)
normalizer=[]
r=1
for depth in [1,2,3,4,5,6,7,8,9]:
    modulus=3**depth
    if depth>1:
        r=next(r+k*(modulus//3) for k in range(3)
               if (r+k*(modulus//3))**2%modulus==(modulus-2)%modulus)
    T=s.Matrix([[r,1],[1,-r]])
    assert (T*T+s.eye(2)).applyfunc(lambda z:z%modulus)==s.zeros(2)
    assert T.det()%modulus==1
    checks=0
    for a,b in [(1,0),(0,1),(1,1),(2,1),(5,3),(7,4)]:
        if (a*a+b*b)%3==0:
            continue
        U=s.Matrix([[a,-b],[b,a]])
        for eps in [0,1]:
            A=U*C**eps
            # In trace coordinates dual action is trace^-1 A^-t trace.
            D=C*trace.inv()*A.inv().T*trace*C
            denom=pow((a*a+b*b)%modulus,-1,modulus)
            H=s.Matrix([[a,-b],[b,a]])*denom*C**eps
            def residue(v):
                v=s.Rational(v)
                return int(v.p)*pow(int(v.q),-1,modulus)%modulus
            assert (D-H).applyfunc(residue)==s.zeros(2)
            checks+=1
    normalizer.append(dict(depth=depth,root_minus_two=r,contragredient_checks=checks))

out=dict(schema='Theory385IndependentPrismaticArithmetic-v1',status='PASS',
         exterior_method='Newton sums from H1 trace, not exterior companion replay',
         exterior_characteristic=str(s.factor(exterior.as_expr())),fixed_ranks=ranks,
         real_CM_sigma3_matrix=[list(map(int,row)) for row in M.tolist()],
         liftable_fixed_rank=1,quotient_fixed_ranks={k:v-(5 if int(k)%5==0 else 1) for k,v in ranks.items()},
         projector_rank=1,projector_sharp_denominator=5,normalizer=normalizer,
         automatic_promotions=0,formal_verification=False,
         authority='Independent finite exact arithmetic supporting written receiver-local proofs.')
(OUT/'independent-arithmetic-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',trace_terms=90,normalizer_depths=len(normalizer),CM_fixed_rank=1)))
