"""Root reconstruction from the displayed equations, independent of author code."""
from pathlib import Path
from itertools import combinations, product
from fractions import Fraction
import json, hashlib
from sage.all import QQ, PolynomialRing, matrix, sqrt

R = Path(__file__).resolve().parents[3]
phi = {1, 2, 4, 5, 7, 8, 9, 13, 16}
residues = [pow(2, i, 19) for i in range(18)]
sign = [1 if a in phi else -1 for a in residues]
cosets = [tuple((j + 6*k) % 18 for k in range(3)) for j in range(6)]
types = [sum(residues[i] in phi for i in c) for c in cosets]
assert types == [2, 1, 2, 1, 2, 1]
for j in range(18):
    for k in range(18):
        assert sum(sign[(k+j+6*a) % 18] for a in range(3)) == (-1)**(k+j)

def balanced(support, elliptic=None):
    return all(sum(sign[(i+k) % 18] for i in support)
               + (0 if elliptic is None else elliptic * (-1)**k) == 0
               for k in range(18))

balanced_pairs = [(i,j) for i,j in combinations(range(6),2)
                  if balanced(cosets[i] + cosets[j])]
ordinary = [(i,j) for i,j in balanced_pairs if (j-i) % 6 == 3]
cross4 = [(e, s) for e in [-1, 1] for s in combinations(range(18), 3)
          if balanced(s, e)]
cross2 = [(e, i) for e in [-1, 1] for i in range(18)
          if balanced((i,), e)]
h2b = sum(balanced(s) for s in combinations(range(18),2))
h4b = sum(balanced(s) for s in combinations(range(18),4))
assert (len(balanced_pairs), len(ordinary), len(cross4), len(cross2), h2b, h4b) == (9,3,6,0,9,36)
a, b = QQ(-152), QQ(722)
disc = -16*(4*a**3 + 27*b**2)
j_inv = 1728 * 4*a**3/(4*a**3 + 27*b**2)
assert disc == -2**6*19**3 and j_inv == -884736

# Eight vertices of a q=2 descendant cone including its necessary parent.
q = 2; depth = 3; r = QQ(4)/5
vertices = [(-1,)] + [tuple(w) for k in range(depth) for w in product(range(q), repeat=k)]
def parent(w):
    return (-1,) if not w else w[:-1]
y = {w: ((-1)**len(w)*sqrt(QQ(q))**(-len(w)) if w != (-1,) else 0) for w in vertices}
x = {w: y[w]-r*sum(y.get(w+(c,),0) for c in range(q)) for w in vertices}
x[(-1,)] = -r*y[()]
def distance(u,v):
    if u == v: return 0
    if u == (-1,): return len(v)+1
    if v == (-1,): return len(u)+1
    common = 0
    for a,b in zip(u,v):
        if a != b: break
        common += 1
    return len(u)+len(v)-2*common
gram = sum(x[u]*x[v]*r**distance(u,v) for u in vertices for v in vertices)
norm = sum(v**2 for v in x.values())
assert gram.simplify_full() == (1-r**2)*depth
assert (norm-(depth+2*r*sqrt(q)*(depth-1)+r**2*(q*(depth-1)+1))).simplify_full() == 0

# A normalized polynomial tensor bump and its intrinsic radial form energy.
P = PolynomialRing(QQ, 'u'); u = P.gen()
p = (QQ(15)/8)*(1-u**2)**2
mean = lambda f: (f.integral()(1)-f.integral()(-1))/2
assert mean(p) == 1
m2 = mean(p*p); d2 = mean(p.derivative()**2)
ud = mean(u*p*p.derivative()); u2d2 = mean(u**2*p.derivative()**2)
# M=2/a^2*(I+uu^T), a=1/6; three selected faces, amplitude27,
# probability1/324 per face. Off-diagonal terms occur six times.
energy = (QQ(3)*27**2/324)*72*(3*d2*m2**2 + 3*u2d2*m2**2 + 6*ud**2*m2)
assert energy == QQ(6561000)/343
S = PolynomialRing(QQ, 'z'); z = S.gen()
# Solve z/sinh(z) coefficients through degree8 by polynomial inversion.
sinh_over_z = sum(z**(2*k)/QQ(__import__('math').factorial(2*k+1)) for k in range(5))
coeffs = [QQ(1)]
for k in range(1,5):
    coeffs.append(-sum(coeffs[k-i]/QQ(__import__('math').factorial(2*i+1)) for i in range(1,k+1)))
local = [coeffs[k]*QQ(__import__('math').factorial(2*k))/QQ(__import__('math').factorial(k)) for k in range(5)]
assert local == [QQ(1),-QQ(1)/3,QQ(7)/30,-QQ(31)/126,QQ(127)/360]
out = dict(schema='Theory375RootIndependentCoreReconstruction-v1', status='PASS',
    cm19_coset_types=types, balanced_det_pairs=balanced_pairs, ordinary_pairs=ordinary,
    all18_conjugate_cross_H4=[(e,list(s)) for e,s in cross4], cross_H2=cross2,
    h2_B=h2b, h4_B=h4b, h4_CxB=h4b+h2b+len(cross4), divisor_h4_CxB=45,
    elliptic_discriminant=str(disc), elliptic_j=str(j_inv),
    finite_tree_vertices=len(vertices), finite_tree_gram=str(gram.simplify_full()),
    polynomial_bump_intrinsic_energy=str(energy), heat_local_coefficients=list(map(str,local)),
    authority='Independent exact reconstruction of finite algebraic inputs; written general proofs required separately.',
    original_parents_closed=0, native_ports=0, automatic_promotions=0)
out['code_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
target = R/'campaign-code/theory375/root/independent-core-reconstruction-v1.json'
raw = (json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
if target.exists(): assert target.read_bytes() == raw
else: target.write_bytes(raw)
print(json.dumps(dict(status='PASS',path=str(target.relative_to(R)),energy=str(energy),cross_H4=len(cross4))))
