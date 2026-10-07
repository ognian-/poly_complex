"""Exact SU(2) x SU(2) invariant Hodge and local generalized-Ricci client.

This is the actual 64-dimensional Chevalley--Eilenberg exterior complex.
It does not compute the full manifold spectrum or prove long-time convergence.
Coefficients and metric inputs are rational; flow germs are analytic real ODEs.
Run with the repository's Sage Python launcher, which supplies SymPy.
"""
from functools import lru_cache
from fractions import Fraction
from copy import deepcopy
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import re

import sympy as s

BASELINE = "bab8ff5cca61a4e6adb5b93c0da5b8c359c43a07"
SCHEMA = INPUT_SORT = "Theory346CompactLieMetricFluxInput-v1"
OUTPUT_SORT = "NativeCompactLieMetricFluxEvolution"
SOURCE = Path(__file__).resolve().parents[2] / "poly-assist/sources/arxiv/2610.03795/source/AIM_Manuscript.tex"
Q = 2*s.eye(6)


def rational(value):
    if isinstance(value, bool) or isinstance(value, (float, s.Float)):
        raise ValueError("exact rational coefficient required")
    if type(value) is str:
        if len(value) > 80 or re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", value) is None:
            raise ValueError("bounded literal rational string required")
        parsed = Fraction(value)
        if max(abs(parsed.numerator).bit_length(), parsed.denominator.bit_length()) > 256:
            raise ValueError("bounded rational numerator and denominator required")
        return s.Rational(parsed.numerator, parsed.denominator)
    if type(value) is int:
        if abs(value).bit_length() > 256:
            raise ValueError("bounded rational integer required")
        return s.Rational(value)
    if not isinstance(value, s.Rational):
        raise ValueError("exact rational coefficient required")
    if max(abs(int(value.p)).bit_length(), int(value.q).bit_length()) > 256:
        raise ValueError("bounded rational numerator and denominator required")
    return value


def parity(indices):
    if len(set(indices)) != len(indices):
        return 0
    return (-1)**sum(indices[i] > indices[j]
                     for i in range(len(indices)) for j in range(i+1, len(indices)))


@lru_cache(None)
def basis(degree):
    return tuple(combinations(range(6), degree))


def bracket(i, j, k):
    """[a_i,a_j]=epsilon_ijk a_k, likewise b; cross brackets zero."""
    if i//3 != j//3 or i//3 != k//3:
        return 0
    return parity((i % 3, j % 3, k % 3)) if {i % 3, j % 3, k % 3} == {0, 1, 2} else 0


@lru_cache(None)
def differential(degree):
    if degree == 6:
        return s.zeros(0, 1).as_immutable()
    target = {row: i for i, row in enumerate(basis(degree+1))}
    out = s.zeros(len(target), len(basis(degree)))
    for col, row in enumerate(basis(degree)):
        for position, generator in enumerate(row):
            for i, j in combinations(range(6), 2):
                coefficient = -bracket(i, j, generator)
                indices = row[:position] + (i, j) + row[position+1:]
                sign = parity(indices)
                if coefficient and sign:
                    out[target[tuple(sorted(indices))], col] += (-1)**position*sign*coefficient
    return out.as_immutable()


def coefficient_matrix(value, rows, columns):
    if isinstance(value, s.MatrixBase):
        if value.shape != (rows, columns):
            raise ValueError("exact declared matrix dimensions required")
        return s.Matrix(rows, columns, [rational(entry) for entry in value])
    if type(value) not in (list, tuple) or len(value) != rows or any(
            type(row) not in (list, tuple) or len(row) != columns for row in value):
        raise ValueError("exact declared matrix dimensions required")
    return s.Matrix([[rational(entry) for entry in row] for row in value])


def check_metric(metric):
    metric = coefficient_matrix(metric, 6, 6)
    if metric.shape != (6, 6) or metric != metric.T:
        raise ValueError("symmetric six-dimensional metric required")
    if any(metric[:k, :k].det() <= 0 for k in range(1, 7)):
        raise ValueError("positive definite metric required")
    return metric.as_immutable()


def family_metric(x, y, z):
    x, y, z = map(rational, (x, y, z))
    if x <= 0 or y <= 0 or x*y-z*z <= 0:
        raise ValueError("P positive definite: x>0,y>0,xy-z^2>0 required")
    return s.kronecker_product(2*s.Matrix([[x, z], [z, y]]), s.eye(3)).as_immutable()


def compound(matrix, degree):
    rows = basis(degree)
    return s.Matrix([[matrix.extract(i, j).det() for j in rows] for i in rows])


def compound_derivative(matrix, derivative, degree):
    rows = basis(degree)
    result = s.zeros(len(rows))
    for i, source in enumerate(rows):
        for j, target in enumerate(rows):
            minor = matrix.extract(source, target)
            dotted = derivative.extract(source, target)
            for position in range(degree):
                changed = s.Matrix(minor)
                changed[position, :] = dotted[position, :]
                result[i, j] += changed.det()
    return result


def exterior_gram(metric, degree):
    return compound(check_metric(metric).inv(), degree)


def forms():
    rho_a, rho_b = s.zeros(20, 1), s.zeros(20, 1)
    rho_a[basis(3).index((0, 1, 2))] = 2
    rho_b[basis(3).index((3, 4, 5))] = 2
    beta = s.zeros(15, 1)
    for i in range(3):
        beta[basis(2).index((i, i+3))] = -2
    return rho_a, rho_b, beta, differential(2)*beta


def exact_basis():
    """d2 is injective on the nine mixed two-forms; they span its full range."""
    mixed = [basis(2).index((i, j)) for i in range(3) for j in range(3, 6)]
    return differential(2)[:, mixed]


def hodge(metric):
    metric = check_metric(metric)
    grams = [compound(metric.inv(), p) for p in range(7)]
    gram_inverses = [compound(metric, p) for p in range(7)]
    delta = [s.zeros(0, 1)] + [gram_inverses[p-1]*differential(p-1).T*grams[p]
                              for p in range(1, 7)]
    lap = []
    for p in range(7):
        lap.append((differential(p-1)*delta[p] if p else s.zeros(1))
                   + (delta[p+1]*differential(p) if p < 6 else s.zeros(1)))
    return grams, delta, lap


def exact_operator(metric):
    grams, delta, _ = hodge(metric)
    b = exact_basis()
    w = b.T*grams[3]*b
    left = w.inv()*b.T*grams[3]
    a = left*differential(2)*delta[3]*b
    projection = b*left
    restricted_inverse = b*a.inv()*left
    return {"basis": b, "gram": w, "operator": a,
            "parameter_metric": s.simplify(w*a.inv()),
            "projection": projection, "range_inverse": restricted_inverse}


def harmonic_representatives(metric):
    _, delta, _ = hodge(metric)
    rho_a, rho_b, _, _ = forms()
    inv = exact_operator(metric)["range_inverse"]
    return s.Matrix.hstack(*[rho-inv*differential(2)*delta[3]*rho
                             for rho in (rho_a, rho_b)])


def check_flux(h):
    h = coefficient_matrix(h, 20, 1)
    if h.shape != (20, 1) or differential(3)*h != s.zeros(15, 1):
        raise ValueError("actual closed invariant three-form required")
    rho_a, rho_b, _, _ = forms()
    difference = h-rho_a-rho_b
    b = exact_basis()
    if b.row_join(difference).rank() != b.rank():
        raise ValueError("prescribed positive Cartan class rho+E required")
    return h


def torsion_square(metric, h):
    gi = check_metric(metric).inv()
    h = s.Matrix(h)
    entries = {}
    for row, coefficient in zip(basis(3), h):
        if coefficient:
            for indices in __import__("itertools").permutations(row):
                entries[indices] = coefficient*parity(indices)
    slices = [[(j, k, value) for (i, j, k), value in entries.items() if i == u]
              for u in range(6)]
    return s.Matrix([[sum(a*b*gi[j, l]*gi[k, m]
                         for j, k, a in slices[u] for l, m, b in slices[v])
                      for v in range(6)] for u in range(6)])


def koszul_ricci(metric):
    """Independent fixed-frame connection/curvature contraction, no product formula."""
    g = check_metric(metric)
    gi = g.inv()
    gamma = [[[s.Rational(1, 2)*sum(gi[k, l]*sum(
        bracket(i, j, a)*g[a, l] - bracket(j, l, a)*g[a, i]
        + bracket(l, i, a)*g[a, j] for a in range(6)) for l in range(6))
               for k in range(6)] for j in range(6)] for i in range(6)]
    return s.Matrix([[sum(gamma[u][v][l]*gamma[i][l][i]
                          - gamma[i][v][l]*gamma[u][l][i]
                          - bracket(i, u, l)*gamma[l][v][i]
                          for i in range(6) for l in range(6))
                      for v in range(6)] for u in range(6)])


def source_product_field(x, y, z, r):
    """Reconstructed source contractions, with q=-B=2I in our rational frame."""
    x, y, z, r = map(rational, (x, y, z, r))
    family_metric(x, y, z)
    p = s.Matrix([[x, z], [z, y]])
    pi = p.inv()
    h = {(a, b, c): 1 if a == b == c else r if a+b+c == 1 else -r
         for a, b, c in product(range(2), repeat=3)}
    hp = {(a, b, c): 0 if a == b == c else 1 if a+b+c == 1 else -1
          for a, b, c in product(range(2), repeat=3)}
    ric = s.Matrix([[s.Rational(a == b, 2)-p[a, b]*pi[a, b]/2
                     + sum(p[a, c]*p[b, e]*pi[c, e]**2
                           for c, e in product(range(2), repeat=2))/4
                     for b in range(2)] for a in range(2)])
    torsion = s.Matrix([[sum(h[a, c, e]*h[b, u, v]*pi[c, u]*pi[e, v]
                             for c, e, u, v in product(range(2), repeat=4))
                         for b in range(2)] for a in range(2)])
    contraction = sum(h[a, b, c]*hp[u, v, w]*pi[a, u]*pi[b, v]*pi[c, w]
                      for a, b, c, u, v, w in product(range(2), repeat=6))
    pdot = -2*ric+torsion/2
    rdot = -(x*y-z*z)*contraction/6
    return ric, torsion, pdot, rdot


def native_local_field(x, y, z, r):
    g = family_metric(x, y, z)
    rho_a, rho_b, beta, dbeta = forms()
    h = check_flux(rho_a+rho_b+rational(r)*dbeta)
    grams, delta, _ = hodge(g)
    ric = koszul_ricci(g)
    hh = torsion_square(g, h)
    gdot = -2*ric+hh/2
    hdot = -differential(2)*delta[3]*h
    pdot = s.Matrix([[gdot[0, 0], gdot[0, 3]], [gdot[3, 0], gdot[3, 3]]])/2
    sigma = (beta.T*grams[2]*delta[3]*h)[0]/(beta.T*grams[2]*beta)[0]
    rdot = -sigma
    if gdot != s.kronecker_product(2*pdot, s.eye(3)) or hdot != rdot*dbeta:
        raise AssertionError("product symmetry failed")
    return g, h, ric, hh, pdot, rdot


def spectral_data(metric):
    grams, delta, lap = hodge(metric)
    x = s.Symbol("lambda")
    return {"dimension_by_degree": [len(basis(p)) for p in range(7)],
            "differential_ranks": [differential(p).rank() for p in range(6)],
            "harmonic_dimensions": [len(a.nullspace()) for a in lap],
            "laplacian_characteristic_polynomials":
                [str(s.factor(a.charpoly(x).as_expr())) for a in lap],
            "exact_range_eigenvalues":
                {str(eigen): multiplicity for eigen, multiplicity
                 in exact_operator(metric)["operator"].eigenvals().items()},
            "heat_trace_kind": "ordinary trace on finite64-dimensional invariant exterior algebra",
            "manifold_spectrum_computed": False}


def family_spectrum(x, y, z):
    x, y, z = map(rational, (x, y, z))
    family_metric(x, y, z)
    d = x*y-z*z
    a = (x*x*y+x*y*y+2*z**3)/(2*d*d)
    b = z*(2*x*y+x*z+y*z)/(2*d*d)
    determinant = (x*y+z*z)/(4*d*d)
    minus = s.simplify((a-s.sqrt(a*a-4*determinant))/2)
    plus = s.simplify((a+s.sqrt(a*a-4*determinant))/2)
    eigen = [(minus, 12), (plus, 12), (a+2*b, 4), (a+b, 12), (a-b, 20)]
    tau = s.Symbol("tau", positive=True)
    trace = 4+sum(multiplicity*s.exp(-tau*value) for value, multiplicity in eigen)
    return {"positive_eigenvalues_with_full_graded_multiplicities":
                [{"eigenvalue": str(value), "multiplicity": multiplicity} for value, multiplicity in eigen],
            "full_invariant_gap": str(min(value for value, _ in eigen)),
            "degree3_gap": str(min(a+2*b, a+b, a-b)),
            "ordinary_heat_trace": str(trace), "heat_parameter_guard": "tau>0",
            "zero_multiplicity": 4,
            "trace_at_tau0": 64, "trace_at_infinity": 4}


def symbolic_family_certificate():
    """Polynomial cancellation proof of the displayed family spectral formulas."""
    x, y, z = s.symbols("x y z")
    d = x*y-z*z
    p = s.Matrix([[x, z], [z, y]])
    g = s.kronecker_product(2*p, s.eye(3))
    gi = s.kronecker_product(s.Matrix([[y, -z], [-z, x]])/(2*d), s.eye(3))
    b = exact_basis()
    left = (b.T*b).inv()*b.T
    actual = left*differential(2)*compound(g, 2)*differential(2).T*compound(gi, 3)*b
    a = (x*x*y+x*y*y+2*z**3)/(2*d*d)
    c = z*(2*x*y+x*z+y*z)/(2*d*d)
    expected = s.zeros(9)
    for index in range(9):
        matrix = s.zeros(3)
        matrix[index//3, index % 3] = 1
        image = a*matrix+c*(s.trace(matrix)*s.eye(3)-matrix.T)
        expected[:, index] = s.Matrix(list(image))
    block = s.Rational(1, 2)*p*p.inv().multiply_elementwise(p.inv())
    checks = {"all81_exact_range_entries": all(s.factor(entry) == 0 for entry in actual-expected),
              "degree1_trace": s.factor(s.trace(block)-a) == 0,
              "degree1_determinant": s.factor(block.det()-(x*y+z*z)/(4*d*d)) == 0}
    if not all(checks.values()):
        raise AssertionError(checks)
    return {"method": "exact rational-function cancellation; not numerical sampling",
            "algebraic_guard": "D=xy-z^2 != 0", "positive_metric_guard": "x>0,y>0,D>0",
            "checks": checks, "source_scoped_global_claim": False}


def matrix_rows(matrix):
    return [[str(entry) for entry in row] for row in matrix.tolist()]


def point_certificate(x, y, z, r):
    g, h, ric, hh, pdot, rdot = native_local_field(x, y, z, r)
    grams, delta, lap = hodge(g)
    exact = exact_operator(g)
    b, w, a = exact["basis"], exact["gram"], exact["operator"]
    hs = harmonic_representatives(g)
    source_ric, source_hh, source_pdot, source_rdot = source_product_field(x, y, z, r)
    gdot = s.kronecker_product(2*pdot, s.eye(3))
    hdot = rdot*forms()[3]
    gi = g.inv()
    gidot = -gi*gdot*gi
    g2dot = compound_derivative(gi, gidot, 2)
    g3dot = compound_derivative(gi, gidot, 3)
    delta3dot = -grams[2].inv()*g2dot*delta[3]+grams[2].inv()*differential(2).T*g3dot
    f = ric-hh/4
    tensor_norm = s.trace(g.inv()*f*g.inv()*f)
    exterior_delta_norm = (h.T*delta[3].T*grams[2]*delta[3]*h)[0]
    scalar = s.trace(g.inv()*ric)-(h.T*grams[3]*h)[0]/2
    first_variation = -s.trace(g.inv()*f*g.inv()*gdot)-(h.T*grams[3]*hdot)[0]
    identity_checks = {
        "d_squared_zero": all(differential(p+1)*differential(p) ==
                              s.zeros(len(basis(p+2)), len(basis(p))) for p in range(5)),
        "all_adjoint_identities": all(grams[p-1]*delta[p] == differential(p-1).T*grams[p]
                                      for p in range(1, 7)),
        "all_laplacians_self_adjoint": all(grams[p]*lap[p] == lap[p].T*grams[p]
                                           for p in range(7)),
        "full_exact_space_rank9": b.rank() == differential(2).rank() == 9,
        "exact_operator_self_adjoint": w*a == a.T*w,
        "exact_inverse_two_sided": a*a.inv() == a.inv()*a == s.eye(9),
        "range_inverse_is_projector_inverse": differential(2)*delta[3]*exact["range_inverse"] == exact["projection"]
            and exact["range_inverse"]*differential(2)*delta[3] == exact["projection"],
        "parameter_metric_symmetric_positive": exact["parameter_metric"].is_positive_definite is True,
        "harmonic_representatives_closed_coclosed": differential(3)*hs == s.zeros(15, 2) and delta[3]*hs == s.zeros(15, 2),
        "source_ricci_matches_koszul": ric == s.kronecker_product(2*source_ric, s.eye(3)),
        "source_full_tensor_torsion_matches": hh == s.kronecker_product(2*source_hh, s.eye(3)),
        "source_reduced_flow_matches": pdot == source_pdot and rdot == source_rdot,
        "source_scalar_ascending_sign": first_variation == 2*tensor_norm+exterior_delta_norm,
        "torsion_full_exterior_factor6": s.trace(g.inv()*hh) == 6*(h.T*grams[3]*h)[0],
    }
    if not all(identity_checks.values()):
        raise AssertionError(identity_checks)
    return {"metric_parameters": list(map(str, (x, y, z))), "flux_parameter": str(r),
            "metric": matrix_rows(g), "metric_determinant": str(g.det()),
            "flow_jet_P": matrix_rows(pdot), "flow_jet_r": str(rdot),
            "generalized_scalar": str(scalar), "scalar_derivative": str(first_variation),
            "checks": identity_checks, "spectral": spectral_data(g),
            "exact_operator": matrix_rows(a), "exact_parameter_metric": matrix_rows(exact["parameter_metric"]),
            "family_ordinary_spectrum": family_spectrum(x, y, z),
            "metric_adjoint_time_jet_nonzero": delta3dot != s.zeros(15, 20),
            "metric_adjoint_time_jet_on_cartan_form": matrix_rows(delta3dot*(forms()[0]+forms()[1])),
            "harmonic_cartan_representatives": matrix_rows(hs),
            "range_inverse_ambient_rank": exact["range_inverse"].rank(),
            "inverse_scope": "E only; ambient operator still has harmonic and coexact kernel"}


def fixture():
    return {"schema": SCHEMA, "mode": "compact-lie-flow", "metric_parameters": ["2", "1", "1/2"],
            "flux_parameter": "1/3", "coefficient_domain": "rational",
            "realization": "SU(2)xSU(2);left-invariant;fixed-CE-complex",
            "flux_class": "positive-Cartan-rho-plus-full-exact-sector-E",
            "trace": "ordinary-finite-invariant-sector", "automatic_promotions": 0}


def receive_packet(packet):
    sample = fixture()
    if type(packet) is not dict or set(packet) != set(sample):
        raise ValueError("bounded compact-Lie packet fields required")
    for key in ("schema", "mode", "coefficient_domain", "realization", "flux_class", "trace"):
        if type(packet[key]) is not str or packet[key] != sample[key]:
            raise ValueError("compact-Lie realization, coefficient, class and finite-trace guards required")
    if type(packet["automatic_promotions"]) is not int or packet["automatic_promotions"] != 0:
        raise ValueError("automatic promotions forbidden")
    parameters = packet["metric_parameters"]
    if type(parameters) is not list or len(parameters) != 3:
        raise ValueError("exact x,y,z metric parameters required")
    values = [rational(value) for value in parameters]
    r = rational(packet["flux_parameter"])
    result = point_certificate(*values, r)
    result.update(output_sort=OUTPUT_SORT, baseline=BASELINE, local_flow="unique analytic solution germ of reconstructed native ODE",
                  global_convergence="source-scoped; no independent global theorem in this receiver",
                  manifold_spectrum_computed=False, automatic_promotions=0)
    return {"accepted": True, "analysis": {"input": deepcopy(packet), "result": result},
            "automatic_promotions": 0}


def validate():
    points = [(1, 1, 0, 0), (2, 1, s.Rational(1, 2), s.Rational(1, 3)),
              (3, 1, -1, 1)]
    certificates = [point_certificate(*point) for point in points]
    rho_a, rho_b, _, _ = forms()
    unclosed = rho_a+rho_b
    unclosed[basis(3).index((0, 1, 3))] = 1
    hostile_calls = {
        "singular_metric": lambda: family_metric(1, 1, 1),
        "indefinite_metric": lambda: family_metric(1, 1, 2),
        "negative_metric": lambda: family_metric(-1, -1, 0),
        "floating_metric": lambda: family_metric(1.0, 1, 0),
        "expression_coefficient": lambda: rational("1+1"),
        "code_coefficient": lambda: rational("__import__('os')"),
        "oversized_sympy_integer": lambda: rational(s.Integer(2)**1000),
        "oversized_sympy_denominator": lambda: rational(s.Rational(1,2**1000)),
        "nonclosed_flux": lambda: check_flux(unclosed),
        "wrong_cartan_class_zero_flux": lambda: check_flux(s.zeros(20, 1)),
        "wrong_one_factor_cartan_class": lambda: check_flux(rho_a),
    }
    hostile = {}
    for name, call in hostile_calls.items():
        try:
            call()
        except ValueError as error:
            hostile[name] = {"rejected": True, "reason": str(error)}
        else:
            raise AssertionError("hostile accepted: "+name)
    return {"schema": "Theory346CompactLieValidation-v1", "baseline": BASELINE,
            "source": {"id": "2610.03795", "mirror_path": str(SOURCE),
                       "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                       "source_archive_sha256": "379e0b5400a3835ef46a859eb7cafb8a1f0c1ccd7b73585038578b5780498add",
                       "anchors": ["eq:grf", "eq:norm-conventions", "eq:invariant-adjoint",
                                   "eq:exact-form-operator", "eq:parameter-metric", "eq:product-flow"]},
            "points": certificates, "hostile_controls": hostile,
            "symbolic_family_spectrum": symbolic_family_certificate(),
            "authority": "exact rational computational certificates plus separately written local proofs",
            "global_convergence_authority": "source-scoped only",
            "formal_verification": False, "automatic_promotions": 0,
            "runtime": {"sympy": s.__version__, "exact_arithmetic": True}}


if __name__ == "__main__":
    print(json.dumps(validate(), indent=2, sort_keys=True))
