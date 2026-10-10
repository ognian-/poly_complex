"""Fresh skeptical reconstruction; no producer scripts are executed or edited."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor
from collections import Counter
import sys, json, gzip, hashlib

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
LANE = ROOT / 'campaign-code/theory372/integral-history'
sys.path.insert(0, str(ROOT / 'apoly'))
import theory348_integral as C
import theory349_integral as P
import theory359_work2 as W
from sage.all import Matrix, ZZ, QQ
import sympy as s

def read(name):
    return json.loads((LANE / name).read_text())

def sparse(rows):
    return {int(a): Q(v) for a, v in rows}

def pairing(c, f):
    return sum((Q(v) * f.get(a, Q(0)) for a, v in c.items()), Q(0))

def norm(f):
    return max(map(abs, f.values()), default=Q(0))

seal = read('advisory-seal-v1.json')
for pin in seal['artifacts']:
    blob = (ROOT / pin['path']).read_bytes()
    assert len(blob) == pin['bytes']
    assert hashlib.sha256(blob).hexdigest() == pin['sha256']
print('advisory seal verified', len(seal['artifacts']), flush=True)

# Independent certificate verification: exact only, no LP invocation.
cycles = [W.star(v) for v in range(81)] + [C.coordinate_inclusion(3, {I: 1}, C.RETAINED) for I in C.AXIS_SETS[3]]
weights = [sum(abs(v) for v in c.values()) for c in cycles]
work = read('all-sector-Work2-receipt-v6.json')
work_results = []
for row in work['rows']:
    f = sparse(row['input_f'])
    periods = [pairing(c, f) for c in cycles]
    assert list(map(str, periods)) == row['input_periods']
    assert all(P.centered(v) for v in periods[:81])
    upper = Q(row['initial_upper_bound'])
    boxes = [range(ceil(v - w * upper), floor(v + w * upper) + 1) for v, w in zip(periods, weights)]
    expected = {tuple(n) for n in product(*boxes) if sum(n[:81]) == 0}
    supplied = [tuple(b['integer_periods']) for b in row['branches']]
    assert len(supplied) == len(set(supplied)) and set(supplied) == expected
    radii = []
    for branch in row['branches']:
        n = branch['integer_periods']; r = sparse(branch['primal']); lam = list(map(Q, branch['dual']))
        rhs = [v - k for v, k in zip(periods, n)]
        assert [pairing(c, r) for c in cycles] == rhs
        dual = {a: sum((q * c.get(a, 0) for q, c in zip(lam, cycles)), Q(0)) for a in range(324)}
        bound = sum(map(abs, dual.values()), Q(0))
        value = sum((q * v for q, v in zip(lam, rhs)), Q(0))
        assert bound <= 1 and value == norm(r) == Q(branch['radius'])
        radii.append(value)
    assert min(radii) <= upper and min(radii) == Q(row['exact_global_modular_radius'])
    j = sparse(row['integral_correction']); h = sparse(row['full486_primitive']); r = sparse(row['residual'])
    assert all(v.denominator == 1 for v in j.values()) and all(0 <= a < 486 for a in h)
    assert [pairing(c, j) for c in cycles] == row['selected_integer_periods']
    dh = P.arithmetic_delta(2, h)
    assert all(f.get(a, 0) - j.get(a, 0) - dh.get(a, 0) == r.get(a, 0) for a in range(324))
    work_results.append({'seed': row['seed'], 'branches': len(expected), 'radius': str(min(radii)), 'all324_equations': True})
print('all 40 exact Work2 branch witnesses independently verified', flush=True)

# Necessary input to the new integer-period section proof, not an old trust replay.
B = Matrix(ZZ, [[c.get(a, 0) for a in range(324)] for c in cycles[:80] + cycles[81:]])
D, L, V = B.smith_form()
assert [D[i, i] for i in range(84)] == [1] * 84
section = V[:, :84] * L
assert B * section == Matrix.identity(ZZ, 84)
print('full84 integral section reconstructed', flush=True)

# Native degree-two correction and the exact harmonic/period matrices.
fill = read('native-degree2-integral-filling-receipt-v1.json')
two_cycles = [C.coordinate_inclusion(2, {I: 1}, C.RETAINED) for I in C.AXIS_SETS[2]]
harmonic = [{C.cell_address(v, I): Q(1, 9) for v in C.VERTICES} for I in C.AXIS_SETS[2]]
integral = [{C.cell_address(v, I): 1 for v in C.VERTICES if all(v[i] == 0 for i in I)} for I in C.AXIS_SETS[2]]
assert [[pairing(c, k) for k in harmonic] for c in two_cycles] == [[int(i == j) for j in range(6)] for i in range(6)]
assert [[pairing(c, k) for k in integral] for c in two_cycles] == [[int(i == j) for j in range(6)] for i in range(6)]
assert all(not P.arithmetic_delta(2, k) for k in harmonic + integral)
filling_rows = []
for row in fill['rows']:
    f = sparse(row['input_f']); fp = sparse(row['supplied_integral_filling']); corrected = sparse(row['actual_integral_corrected_filling'])
    assert all(v.denominator == 1 for v in fp.values()) and all(v.denominator == 1 for v in corrected.values())
    assert P.arithmetic_delta(2, f) == P.arithmetic_delta(2, fp) == P.arithmetic_delta(2, corrected)
    h = sparse(row['half_unit_representatives']); g = sparse(row['bounded_cohomology_lift']); dh = P.arithmetic_delta(1, h)
    assert norm(h) <= Q(1, 2) and norm(g) <= Q(1, 18)
    assert all(corrected.get(a, 0) == f.get(a, 0) - g.get(a, 0) + dh.get(a, 0) for a in range(486))
    error = max(abs(corrected.get(a, 0) - f.get(a, 0)) for a in range(486))
    assert error == Q(row['error']) <= Q(37, 18)
    filling_rows.append({'seed': row['seed'], 'error': str(error), 'all486_entries': True, 'all324_coboundary_equations': True})
print('native degree2 actual filling witnesses reconstructed', flush=True)

# Independently differentiate the inverse-coordinate map to recover the metric.
y, u = s.symbols('y u', real=True); d = 1 + 3*y*y
J = s.Matrix([[1/d, 0, 0], [6*y*u/d, d, 0], [0, 0, 1]])
A = s.simplify(J.inv() * J.inv().T)
assert s.simplify(J * A * J.T) == s.eye(3)
drift = [s.simplify(s.diff(A[0, j], y)/d + s.diff(A[1, j], u)) for j in range(3)]
assert drift == [6*y, 6*u*(9*y*y-1)/d**2, 0]
assert J.det() == 1 and s.simplify((J.T*J).det()) == 1
assert s.simplify(s.diff(1/d, y)/d).subs(y, 1) == -s.Rational(3, 32)

# Finite-field separator reconstructed using actual F9 arithmetic.
F9 = [(a, b) for a in range(3) for b in range(3)]
def fm(x, z):
    a, b = x; c, e = z
    return ((a*c-b*e)%3, (a*e+b*c)%3)
images = {z: tuple((a+b)%3 for a,b in zip(z, fm(fm(z,z),z))) for z in F9}
assert [z for z in F9 if images[z] == (0,0)] == [(0,0),(0,1),(0,2)]
assert Counter(images.values()) == Counter({(0,0):3,(1,0):3,(2,0):3})

# Original rows are a necessary pinned input to the NEW finite-corner construction.
recorder = json.loads((ROOT/'campaign-code/theory371/integral-history/persistent-full-domain-recorder-receipt-v1.json').read_text())
rows = recorder['complete_local_table']
assert len(rows) == 174
assert len({(r['source_control'], tuple(r['read'])) for r in rows}) == 174
assert len({(r['displacement'],r['target_control'],tuple(r['write'])) for r in rows}) == 174
counts = Counter(r['read'][0] for r in rows)
assert counts[0] == counts[1] == 87
flips = sum(r['read'][0] != r['write'][0] for r in rows)
assert flips == 20 and Q(len(rows), 24) == Q(29,4)

out = {'schema':'Theory372IntegralSkepticIndependentReconstruction-v1', 'status':'PASS', 'advisory_artifact_count':len(seal['artifacts']),
       'Work2':work_results, 'Work2_integral_section':{'Smith':[1]*84,'B_section_identity':True},
       'degree2_filling':filling_rows, 'metric':{'full_tensor_gamma_identity':True,'drift':list(map(str,drift)),'flat_hostile':'-3/32'},
       'F9_separator':{'kernel':[(0,0),(0,1),(0,2)],'fibre_sizes':[3,3,3]},
       'recorder':{'admitted_rows':174,'equal_bit_counts':[87,87],'corner_mass':'29/4','wrong_target_bit_rows':flips},
       'automatic_promotions':0,'authority_changes':0,'source_mutations':0,
       'limits':'Necessary native libraries are shared pinned inputs. No generic LP code, singular-geometry evaluator, full EML semantics, benchmark adapter, trajectory model or whole corpus theorem suite executed.'}
(OUT/'independent-reconstruction-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('PASS independent reconstruction')
