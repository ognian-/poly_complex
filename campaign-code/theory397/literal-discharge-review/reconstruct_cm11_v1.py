"""Independent integer/Fraction reconstruction; imports no campaign arithmetic code."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).parent
PRIOR = Path('campaign-code/theory379/geometry/cm11-frobenius-fatness-v1.json')

def pin(path):
    b = Path(path).read_bytes()
    return dict(path=str(path), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def red(a):
    a = list(a) + [0] * max(0, 10-len(a))
    for k in range(len(a)-1, 9, -1):
        c = a[k]
        for j in range(10):
            a[k-10+j] -= c
    return tuple(a[:10])

ZERO = (0,)*10
ONE = (1,)+(0,)*9
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def mul(a,b):
    c = [0]*19
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j] += x*y
    return red(c)
def power(a,n):
    b = ONE
    while n:
        if n%2: b = mul(b,a)
        a = mul(a,a); n //= 2
    return b
def conj(a,s):
    c = [0]*11
    for i,v in enumerate(a): c[(i*s)%11] += v
    return red(c)
def rank(a):
    a = [[Fraction(x) for x in r] for r in a]
    i = 0
    for j in range(len(a[0])):
        k = next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None: continue
        a[i],a[k] = a[k],a[i]
        d = a[i][j]; a[i] = [v/d for v in a[i]]
        for k in range(len(a)):
            if k != i:
                d = a[k][j]; a[k] = [v-d*w for v,w in zip(a[k],a[i])]
        i += 1
        if i == len(a): break
    return i
def determinant(a):
    a = [[Fraction(x) for x in r] for r in a]
    d = Fraction(1)
    for j in range(len(a)):
        k = next((k for k in range(j,len(a)) if a[k][j]),None)
        if k is None: return 0
        if k != j: a[j],a[k] = a[k],a[j]; d = -d
        q = a[j][j]; d *= q
        for k in range(j+1,len(a)):
            f = a[k][j]/q
            a[k] = [v-f*w for v,w in zip(a[k],a[j])]
    assert d.denominator == 1
    return int(d)
def evalmod(a,x,p): return sum(v*pow(x,i,p) for i,v in enumerate(a))%p
def product_polynomial(roots):
    a = [ONE]
    for r in roots:
        b = [ZERO]*(len(a)+1)
        for i,c in enumerate(a):
            b[i] = add(b[i],neg(mul(c,r))); b[i+1] = add(b[i+1],c)
        a = b
    assert all(not any(c[1:]) for c in a)
    return [c[0] for c in a]
def legendre(x,p):
    y = pow(x%p,(p-1)//2,p)
    return -1 if y == p-1 else y

out = []
for row in json.loads(PRIOR.read_text())['rows']:
    p = row['p']; pi = tuple(map(int,row['chosen_root_power_basis']))
    pi += (0,)*(10-len(pi))
    roots = [conj(pi,a) for a in range(1,11)]
    assert len(set(roots)) == 10
    assert mul(pi,conj(pi,10)) == (p,)+(0,)*9
    assert product_polynomial(roots) == row['coefficients_ascending']
    assert all(power(roots[a-1],22) != power(pi,22) for a in range(2,11))
    primitive = next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)}) == p-1)
    logs = {pow(primitive,j,p):j for j in range(p-1)}
    jacobi = []
    for k in range(1,11):
        c = [0]*11
        for t in range(1,p): c[k*logs[t]%11] += legendre(1-t,p)
        jacobi.append(red(c))
    assert sorted(jacobi) == sorted(roots)
    count = p+1+sum(legendre(pow(x,11,p)-1,p) for x in range(p))
    assert count == p+1+row['coefficients_ascending'][9]
    residue_roots = [x for x in range(1,p) if x != 1 and pow(x,11,p) == 1]
    assert len(residue_roots) == 10
    # Integrality and pi*bar(pi)=p make divisibility mod each split prime an
    # exact 0/1 valuation; no p-adic approximation or number-field API used.
    M = [[int(evalmod(r,x,p) == 0) for r in roots] for x in residue_roots]
    assert all(M[k][i]+M[k][9-i] == 1 for k in range(10) for i in range(5))
    historical = json.loads(Path('campaign-code/theory380/geometry/'+('cm11-positive-output-v2.json' if p == 23 else 'cm11-changed-output-v2.json')).read_text())
    assert sorted(M) == sorted(historical['valuation_matrix'])
    B = [r+[-1] for r in M]
    G = [[int(j in (i,9-i)) for j in range(10)]+[1] for i in range(5)]
    assert rank(M) == rank(B) == 6
    assert all(sum(a*b for a,b in zip(v,g)) == 0 for v in B for g in G)
    assert determinant([g[:5] for g in G]) == 1
    V = [[2*r[i]-1 for i in range(5)] for r in M]
    assert rank(V) == 5
    witness = next((ids,determinant([V[i] for i in ids])) for ids in combinations(range(10),5) if determinant([V[i] for i in ids]))
    # Columns form the full even lattice: e_i-e_5 (i<5), then 2e_5.
    E = [[int(i==j)-int(i==4) if j<4 else 2*int(i==4) for j in range(5)] for i in range(5)]
    assert determinant(E) == 2
    VE = [[sum(V[k][i]*E[i][j] for i in range(5)) for j in range(5)] for k in range(10)]
    assert rank(VE) == 5
    out.append(dict(prime=p,chosen_pi=list(pi),residue_roots=residue_roots,valuation_matrix=M,
        normalized_valuation_matrix=V,normalized_minor_rows=list(witness[0]),normalized_minor_determinant=witness[1],
        even_lattice_column_basis=E,even_lattice_index_in_Z5=2,even_lattice_normalized_map=VE,
        normalized_map_rank=5,reduced_even_character_kernel_rank=0,
        full_integral_Weil_relation_kernel=G,integral_kernel_coordinate_minor=1,
        jacobi_sums_match=True,all_nine_nonidentity_conjugate_ratios_non_torsion=True,
        first_field_curve_point_count=count,good_reduction_from_squarefree_polynomial=True,
        historical_valuation_rows_match_up_to_prime_order=True))

receipt=dict(schema='Theory397IndependentCM11LiteralDischargeReconstruction-v1',
    authority='independent exact computation plus separately written geometric argument',
    imported_campaign_code=False,arithmetic='Python integers and fractions only',
    automatic_promotions=0,rows=out,prior=pin(PRIOR),checker=pin(__file__),
    hostile_boundaries=['Even ambient lattice has index two in Z5; it is not replaced by a rational vector space.',
        'The zero restriction kernel is saturated. Nonunit minors of a valuation image do not create a residual stabilizer.',
        'No integral Chow-cycle saturation, finite-level Tate lifting, original marking or CM15/Kuga-Satake correspondence is proved.'])
(HERE/'independent-reconstruction-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS: two actual Frobenius models, all integral relations, even lattices and zero reduced kernels')
