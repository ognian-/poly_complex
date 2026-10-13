"""New source-normalized CM11 stabilizer reconstruction using necessary old pi inputs."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import CyclotomicField, ZZ, matrix, vector, PolynomialRing, prod

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

source = 'campaign-code/theory379/geometry/cm11-frobenius-fatness-v1.json'
prior = json.loads((ROOT / source).read_text())['rows']
K = CyclotomicField(11); z = K.gen()
R = PolynomialRing(K, 'T'); T = R.gen()
even = matrix(ZZ, 5, 5)
for j in range(4):
    even[j,j] = 1
    even[4,j] = -1
even[4,4] = 2
assert even.det() == 2
rows = []
for input_row in prior:
    p = input_row['p']
    pi = sum(K(c) * z ** i for i,c in enumerate(input_row['chosen_root_power_basis']))
    conjugates = [K.hom([z**a], K)(pi) for a in range(1,11)]
    computed_polynomial = prod(T - a for a in conjugates)
    assert list(computed_polynomial) == input_row['coefficients_ascending']
    assert all(conjugates[i] * conjugates[9-i] == p for i in range(5))
    primes = K.primes_above(p)
    M = matrix(ZZ, [[a.valuation(q) for a in conjugates] for q in primes])
    B = M.augment(vector(ZZ, [-1] * 10))
    G = matrix(ZZ, [[int(j in (i,9-i)) for j in range(10)] + [1] for i in range(5)])
    assert B.rank() == 6 and B * G.transpose() == 0
    assert G.matrix_from_columns(range(5)).det() == 1
    old_path = 'campaign-code/theory380/geometry/cm11-' + ('positive' if p == 23 else 'changed') + '-output-v2.json'
    old = json.loads((ROOT / old_path).read_text())
    assert M == matrix(ZZ, old['valuation_matrix'])
    # Over F_(p^2), Q=p and normalized phi=pi^2/p. These are source L' coordinates.
    phi = [a**2 / p for a in conjugates[:5]]
    V = matrix(ZZ, [[a.valuation(q) for a in phi] for q in primes])
    assert V == 2 * M.matrix_from_columns(range(5)) - matrix(ZZ, 10, 5, [1] * 50)
    assert V.rank() == 5 and V.right_kernel().rank() == 0
    VE = V * even
    assert VE.rank() == 5 and VE.right_kernel().rank() == 0
    # Source reduced ev uses chi(phi)^2; doubling cannot create an integral kernel.
    assert (2 * VE).right_kernel().rank() == 0
    nonzero_minor = None
    from itertools import combinations
    for indices in combinations(range(10),5):
        determinant = V.matrix_from_rows(indices).det()
        if determinant:
            nonzero_minor = dict(rows=list(indices), determinant=int(determinant)); break
    rows.append(dict(prime=p, good_reduction=True, cohomology_prime=3,
        embedding_order=list(range(1,11)), actual_frobenius_polynomial_verified=True,
        conjugate_pair_products_verified=True, valuation_matrix=[list(map(int,r)) for r in M.rows()],
        augmented_valuation_rank=6, full_integral_relation_basis=[list(map(int,r)) for r in G.rows()],
        relation_basis_identity_minor=1, normalized_field_size=p*p,
        normalized_phi='pi^2/p on the actual constant extension F_(p^2)',
        normalized_valuation_matrix=[list(map(int,r)) for r in V.rows()],
        normalized_rank=5, normalized_kernel_rank=0, nonzero_normalized_minor=nonzero_minor,
        even_ambient_character_basis_columns=[list(map(int,r)) for r in even.rows()],
        even_ambient_index=2, even_valuation_matrix=[list(map(int,r)) for r in VE.rows()],
        even_kernel_rank=0, reduced_even_kernel_rank=0,
        old_valuation_output=pin(old_path)))

result = dict(schema='Theory397CM11ReducedStabilizerReconstruction-v1', status='PASS',
    automatic_promotions=0, root_adjudicated=False, source_frobenius=pin(source),
    implementation=pin(str(Path(__file__).relative_to(ROOT))), rows=rows,
    numerical_claim='The exact original pi inputs reproduce both saved valuation matrices. The source-normalized and even-lattice character maps are injective.',
    mathematical_implication_requires_written_argument='Valuations kill roots of unity, so injectivity excludes all torsion character values and proves P0=Lprime. In the even ambient lattice the required saturated kernel is zero; no finite residual stabilizer remains.',
    nonclaims=['No new CM15 rational H1 map, characteristic3 crystalline marking, or prescribed KS/cubic target.',
        'Full rational-cycle and source-good-prime conclusions use the separate written proof and accepted all-power divisor result; they are not computed by this matrix receipt.'])
target = OUT / 'cm11-reduced-stabilizer-reconstruction-v1.json'
raw = json.dumps(result,sort_keys=True,indent=2) + '\n'
if target.exists():
    assert target.read_text() == raw
else:
    target.write_text(raw)
print(json.dumps(dict(status='PASS', primes=[23,67], normalized_ranks=[5,5], reduced_even_kernel_ranks=[0,0], output=pin(str(target.relative_to(ROOT)))),indent=2))
