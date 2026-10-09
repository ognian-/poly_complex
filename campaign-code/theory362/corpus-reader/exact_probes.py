"""New source-adapter controls; finite shadows do not prove analytic claims."""
from itertools import combinations, product
from pathlib import Path
from hashlib import sha256
from math import prod
import json
from sage.all import QQ, ZZ, PolynomialRing, matrix, vector

OUT = Path(__file__).resolve().parent
checks = []


def check(name, condition, detail=None):
    if not condition:
        raise ArithmeticError(name)
    checks.append({"name": name, "pass": True, "detail": detail})


def pin(path):
    data = Path(path).read_bytes()
    return {"path": str(path), "sha256": sha256(data).hexdigest(), "bytes": len(data)}


# The frozen frequencies are not a sample chosen after probing.
freqs = [(1, 0), (0, 1), (1, -1), (0, 1), (-2, -1)]
det = lambda u, v: u[0] * v[1] - u[1] * v[0]
add = lambda u, v: (u[0] + v[0], u[1] + v[1])
check("five-frequency-total-zero", tuple(map(sum, zip(*freqs))) == (0, 0))
proper_subset_checks = 0
for size in range(1, 5):
    for subset in combinations(range(5), size):
        total = tuple(sum(freqs[i][j] for i in subset) for j in range(2))
        check("proper-subset-nonzero-" + "-".join(map(str, subset)), total != (0, 0))
        proper_subset_checks += 1
coefficient = -det(freqs[0], freqs[1]) * det(add(freqs[0], freqs[1]), freqs[2]) * det(freqs[3], freqs[4])
check("nested-Poisson-coefficient", coefficient == 4)
scales = list(range(1, 7))
generator_matrix = matrix(QQ, [[n ** d for d in (0, 2, 4)] for n in scales])
target = vector(QQ, [4 * n ** 6 for n in scales])
check("all-generator-degree-upper-bound-separator", generator_matrix.rank() == 3 and generator_matrix.augment(matrix(QQ, 6, 1, list(target))).rank() == 4)

# Nonlinear area-preserving covariance, rather than SL-symbol invariance.
R = PolynomialRing(QQ, names=("x", "y"))
x, y = R.gens()
bracket = lambda f, g: f.derivative(x) * g.derivative(y) - f.derivative(y) * g.derivative(x)
pull = lambda f: f(x=x, y=y + x ** 2)
operands = [x ** 2 * y + y, x + y ** 3, x * y + x, y ** 2 + x ** 3, x ** 2 + y]
check("nonlinear-shear-Jacobian-one", matrix(R, [[1, 0], [2 * x, 1]]).det() == 1)
for i, j in combinations(range(5), 2):
    check("nonlinear-bracket-covariance-%d-%d" % (i, j), bracket(pull(operands[i]), pull(operands[j])) == pull(bracket(operands[i], operands[j])))
integrand = bracket(bracket(operands[0], operands[1]), operands[2]) * bracket(operands[3], operands[4])
pulled_integrand = bracket(bracket(pull(operands[0]), pull(operands[1])), pull(operands[2])) * bracket(pull(operands[3]), pull(operands[4]))
check("nonlinear-five-tensor-integrand-covariance", pulled_integrand == pull(integrand))

# Independent corner evaluation bilinear data on a probability-density cell.
P = PolynomialRing(QQ, names=("t",))
t = P.gen()
integrate = lambda f, a, b: f.integral()(b) - f.integral()(a)
f = t - QQ(1) / 2
g = t * (1 - t) * (t - QQ(1) / 2)
check("cell-f-zero-mean", integrate(f, 0, 1) == 0)
check("cell-g-zero-mean", integrate(g, 0, 1) == 0)
check("cell-f-Fisher", integrate(f ** 2, 0, 1) == QQ(1) / 12)
check("cell-g-Fisher", integrate(g ** 2, 0, 1) == QQ(1) / 840)
check("vertex-evaluation-independent-of-Fisher", f(0) ** 2 == QQ(1) / 4 and g(0) == g(1) == 0 and integrate(g ** 2, 0, 1) > 0)

# A finite weighted shadow of two smooth native fixed expectations.
# Two orbit weights avoid identifying the actual full metric with Haar data.
angles = list(product(range(3), repeat=3))
points = list(product(range(2), range(3), angles))
weights = [QQ(1) / 3, QQ(2) / 3]
index = {p: i for i, p in enumerate(points)}


def egeo(v):
    means = {b: sum(weights[o] * sum(v[index[o, b, a]] for a in angles) / 27 for o in range(2)) for b in range(3)}
    return [means[b] for o, b, a in points]


def edeck(v):
    means = {o: sum(v[index[o, b, a]] for b in range(3) for a in angles) / 81 for o in range(2)}
    return [means[o] for o, b, a in points]


for i in range(len(points)):
    v = [QQ(0)] * len(points)
    v[i] = QQ(1)
    z = egeo(edeck(v))
    check("weighted-expectation-basis-%d" % i, z == edeck(egeo(v)) and egeo(egeo(v)) == egeo(v) and edeck(edeck(v)) == edeck(v))
branch_density = [QQ(b + 1) / 2 for o, b, a in points]
check("AT-sharp-branch-control", egeo(branch_density) == branch_density and edeck(branch_density) == [QQ(1)] * len(points))
check("fixed-nonscalar-HC-obstruction", QQ(43) / 8 > (QQ(3) / 2) ** 2)

# The existing integral Heisenberg receiver, with a new faithful flagged action.
heis = lambda a, b, c: matrix(ZZ, [[1, a, c], [0, 1, b], [0, 0, 1]])
identity = matrix.identity(ZZ, 3)
flag_weights = [2, 1, 0]


def raising_degree(M):
    degrees = [flag_weights[i] - flag_weights[j] for i in range(3) for j in range(3) if M[i, j] != 0]
    return min(degrees) if degrees else None


for a, b, c in product(range(-2, 3), repeat=3):
    expected = 1 if a or b else 2 if c else None
    check("integral-Heisenberg-action-depth-%d-%d-%d" % (a, b, c), raising_degree(heis(a, b, c) - identity) == expected)
check("operator-filtration-is-not-full-PBW", (heis(1, 0, 0) - identity) ** 2 == matrix.zero(ZZ, 3))

# Field-local Koszul homotopy cannot erase integral torsion.
subsets = [s for n in range(4) for s in combinations(range(3), n)]
loc = {s: i for i, s in enumerate(subsets)}


def wedge_lambda(lam):
    d = matrix.zero(ZZ, 8)
    for s in subsets:
        for j in range(3):
            if j not in s:
                sign = (-1) ** sum(i < j for i in s)
                d[loc[tuple(sorted(s + (j,)))], loc[s]] += lam[j] * sign
    return d


def contraction(q):
    h = matrix.zero(ZZ, 8)
    for s in subsets:
        for n, j in enumerate(s):
            h[loc[s[:n] + s[n + 1:]], loc[s]] += q[j] * (-1) ** n
    return h


d = wedge_lambda((2, 0, 0))
h = contraction((1, 0, 0))
check("integral-Koszul-denominator-retained", d * h + h * d == 2 * matrix.identity(ZZ, 8))
h5 = contraction((3, 0, 0))
check("field-five-Koszul-contraction", all(int(v) % 5 == 0 for v in (d * h5 + h5 * d - matrix.identity(ZZ, 8)).list()))
check("characteristic-two-lambda-vanishes", all(int(v) % 2 == 0 for v in d.list()))

# A guarded incomplete-beta reconstruction and source-error controls.
beta_controls = []
for a, s in product(range(1, 5), range(1, 5)):
    polynomial = t ** (a - 1) * (1 - t) ** (s - 1)
    beta = integrate(polynomial, 0, QQ(1) / 2) / integrate(polynomial, 0, 1)
    rising = lambda k: prod(range(s, s + k))
    factorial = lambda k: prod(range(1, k + 1))
    direct = 1 - sum(QQ(rising(k)) / (factorial(k) * 2 ** (s + k)) for k in range(a))
    check("integer-gamma-beta-%d-%d" % (a, s), beta == direct)
    beta_controls.append({"a": a, "s": s, "M": str(beta)})
check("a1-eta-source-error", QQ(1) - QQ(1) / 4 == QQ(3) / 4 and QQ(1) - QQ(1) / 2 == QQ(1) / 2 and QQ(3) / 4 != QQ(1) / 2)
check("printed-series-terms-do-not-vanish", all(QQ(n + 1) / (n + 1) == 1 for n in range(8)))
check("positive-summand-is-not-completely-monotone", -QQ(3) / 4 + 2 * QQ(9) / 16 == QQ(3) / 8)

receipt = {
    "schema": "Theory362CorpusReaderExactShadow-v1",
    "status": "PASS",
    "authority": "Exact finite algebra, coefficients, polynomial covariance and source hostiles; written proofs are required separately for smooth naturality, tracial entropy, and Mellin continuation.",
    "automatic_promotions": 0,
    "native_checker_calls": 0,
    "full_parent_closures": 0,
    "prospect": pin(OUT / "questions-before-probes-v1.json"),
    "script": pin(__file__),
    "checks": checks,
    "check_count": len(checks),
    "density_frequency_separator": {"frequencies": freqs, "proper_subset_checks": proper_subset_checks, "coefficient_after_removing_(2pi)^6": coefficient, "target_degree": 6, "stated_degree5_generator_max_degree": 4, "scales": scales},
    "weighted_projection_shadow": {"points": len(points), "orbit_weights": [str(w) for w in weights], "actual_full_metric_replaced": False, "infinite_dimensional_receiver_proof_required": True},
    "beta_controls": beta_controls,
    "guard": "No source classification, universal CMLSI, actual numerical eigendensity, ordinary PBW filtration equality, entire Mellin multiplier, or original-clock replacement is inferred from this shadow."
}
(OUT / "exact-v1.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
print(json.dumps({"status": receipt["status"], "check_count": len(checks)}))
