"""PhaseFD: bounded exact diagnostic controls, not source theorem verification."""
from fractions import Fraction as F
from itertools import product, permutations
import json

G = list(product(range(8), range(2)))
one = (0, 0)
def mul(a, b):
    return ((a[0] + (5 if a[1] else 1) * b[0]) % 8,
            (a[1] + b[1]) % 2)
def inverse(a):
    return next(b for b in G if mul(a,b)==one and mul(b,a)==one)
def power(a,n):
    v=one
    for _ in range(n):
        v=mul(v,a)
    return v
r,s=(1,0),(0,1)
def alpha(a):
    return mul(power(mul(r,s),a[0]),power(s,a[1]))
def lam(a,b):
    return b if a[0]%2==0 else alpha(b)
def bullet(a,b):
    return mul(a,lam(a,b))
def star(a,b):
    return mul(mul(inverse(a),bullet(a,b)),inverse(b))
assert all(alpha(alpha(a))==a for a in G)
assert all(alpha(mul(a,b))==mul(alpha(a),alpha(b)) for a,b in product(G,repeat=2))
assert all(mul(mul(a,b),c)==mul(a,mul(b,c)) for a,b,c in product(G,repeat=3))
assert all(bullet(bullet(a,b),c)==bullet(a,bullet(b,c)) for a,b,c in product(G,repeat=3))
assert all(bullet(a,mul(b,c))==mul(mul(bullet(a,b),inverse(a)),bullet(a,c))
           for a,b,c in product(G,repeat=3))
assert all(star(star(a,b),c)==star(a,star(b,c)) for a,b,c in product(G,repeat=3))
delta={mul(alpha(c),inverse(c)) for c in G}
assert delta=={one,s,(4,0),(4,1)}
assert all(mul(d,d)==one and alpha(d)==d for d in delta)
left=star(mul(r,r),r)
right=mul(mul(mul(inverse(r),star(r,r)),r),star(r,r))
assert left==one and right==(4,0)
central_delta=all(mul(d,a)==mul(a,d) for d,a in product(delta,G))
assert not central_delta

S3=list(permutations(range(3))); e=(0,1,2)
def compose(a,b): return tuple(a[b[i]] for i in range(3))
def invperm(a): return next(b for b in S3 if compose(a,b)==e and compose(b,a)==e)
def star_op(a,b):
    return compose(compose(compose(invperm(a),b),a),invperm(b))
witness=next((a,b,c) for a,b,c in product(S3,repeat=3)
             if star_op(star_op(a,b),c)!=star_op(a,star_op(b,c)))
# A trivial brace has star identically identity, but its additive group may be S3.
assert any(compose(a,b)!=compose(b,a) for a,b in product(S3,repeat=2))
def choose2(n):return n*(n-1)//2
pairs=list(product(range(-4,5),repeat=2))
assert all(choose2(a+b)-choose2(a)-choose2(b)==a*b for a,b in pairs)

# Constant rank-one Hermitian matrix4, tensor order2 and determinant factor4.
h_dual=F(1,2); tensor_norm=F(8); pairing=F(1)
printed=h_dual**2*tensor_norm*F(1,4)
corrected=h_dual**2*tensor_norm*F(1,2)
assert printed==F(1,2)<pairing and corrected==pairing

# Generic exponent control, not a realization of the source's Bergman sequence.
m=3;a=F(m,m-1); weight=F(4,3); section_order=1
raw_square_exponent=2*a*(section_order-weight)
degree_corrected_exponent=raw_square_exponent-F(2*section_order,m-1)
assert raw_square_exponent==-1 and degree_corrected_exponent==-2
def locally_integrable_on_C(exponent): return exponent>-2
assert locally_integrable_on_C(raw_square_exponent)
assert not locally_integrable_on_C(degree_corrected_exponent)
report={
 "schema":"SeptemberFiniteDiagnosticReceipt-v1","phase":"PhaseFD",
 "modular16":{"group_size":16,"triple_checks_per_law":4096,
  "group_associative":True,"bullet_associative":True,"left_brace_identity":True,
  "star_associative":True,"delta":sorted(delta),"delta_exponent_two":True,
  "delta_central":False,"second_distributivity_witness":{"a":r,"b":r,"c":r,"left":left,"right":right}},
 "almost_trivial_S3":{"order":6,"nonassociative_star_witness":witness,
  "scope":"Source almost-trivial convention; one condition alone does not transport the other laws."},
 "trivial_S3":{"star_zero":True,"additive_group_nonabelian":True,
  "scope":"Star-annihilated derived subgroup need not be central; no additive nilpotency conclusion."},
 "integer_binomial_primitive":{"pairs_checked":len(pairs),"range":[-4,4]},
 "determinant_factor":{"actual_pairing":str(pairing),"printed_bound":str(printed),
  "correct_bound":str(corrected),"scope":"Rejects the printed upper-proof step, not the full analytic theorem."},
 "generic_powered_metric":{"m":m,"a":str(a),"section_order":1,
  "raw_squared_exponent":str(raw_square_exponent),
  "degree_corrected_squared_exponent":str(degree_corrected_exponent),
  "criterion":"In one complex variable, integral of |z|^t is locally finite iff t>-2.",
  "raw_integrable":True,"corrected_integrable":False,
  "scope":"Generic norm/exponent control only; no assertion of realization by the source Bergman sequence."},
 "automatic_promotions":0,"native_checker_calls":0,
 "claim":"Exact finite identities and separators, not verification of imported algebraic or analytic theorems."
}
print(json.dumps(report,indent=2))
