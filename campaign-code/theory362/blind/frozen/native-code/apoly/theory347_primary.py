"""Exact Theory347 receiver constructions; no atlas mutation or promotion.

The dual receiver is the ATTACHED Theory345 cubical three-skeleton.  The
exterior example uses left modules over a declared field, separately from Z.
Projector matrices retain the existing normalization choices and diagrams.
"""
from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import theory345_overlap as cubical
import theory345_normalization as normalization

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "03b41f7af7ad094b7f20c257a9759e152f1850d6"
SCHEMA = "Theory347PrimaryReceiverInput-v1"
INPUT_SORT = "Theory347PrimaryReceiverInput"
OUTPUT_SORT = "Theory347PrimaryReceiverConstruction"
MODES = ("integral-correction", "exterior-syzygy", "chosen-projectors")
SOURCE_PINS = {
    "2610.02987": {
        "path": "../poly-assist/sources/arxiv/2610.02987/source/chainext.tex",
        "sha256": "19320b5a9e407e208de3645e6a211013f408842d79842106e50854df749850d4",
        "archive_sha256": "44f2d3a5b22eafb71e0151115b9b65409e0167b903988145ff11304b2dd6fac7",
        "mirror_retrieval_UTC": "2026-10-02",
        "anchors": [[956, 970], [978, 1029]],
        "card": "literature/october-2026-high-value/mechanisms/batch-0078-wave-priority-a-v1.jsonl:1",
    },
    "2609.37610": {
        "path": "../poly-assist/sources/arxiv/2609.37610/source/main.tex",
        "sha256": "95aefc7311c07629f09b3612f3fd87bfe9e05bcf164ac01fb1db35f9d8450947",
        "archive_sha256": "9c869a2209b65fac326d205da862d32d2bd187f303b330b792d30c9dd4395673",
        "mirror_retrieval_UTC": "2026-10-02",
        "anchors": [[121, 147], [339, 350], [449, 491]],
        "card": "literature/october-2026-high-value/mechanisms/batch-0036-wave-priority-a-v1.jsonl:1",
    },
    "2610.01948": {
        "path": "../poly-assist/sources/arxiv/2610.01948/source/2026-10-01_Invertible_sums_arXiv.tex",
        "sha256": "e63437b367cca0b3342f71321775d87809c3129fe5da51c46fc5faa2e3ee0555",
        "archive_sha256": "b043dd8050094d4691dd68d9f36e52cde2e3e56128780fd638070ce33c537edc",
        "mirror_retrieval_UTC": "2026-10-02",
        "anchors": [[218, 284]],
        "card": "literature/october-2026-high-value/mechanisms/batch-0072-searchable-n-v1.jsonl:1",
    },
}


def source_provenance():
    result = {}
    for name, pin in SOURCE_PINS.items():
        actual = sha256((ROOT / pin["path"]).read_bytes()).hexdigest()
        if actual != pin["sha256"]:
            raise ValueError("changed pinned source: " + name)
        archive = sha256((ROOT / pin["path"]).parent.parent.joinpath("source.tar").read_bytes()).hexdigest()
        if archive != pin["archive_sha256"]:
            raise ValueError("changed pinned source archive: " + name)
        result[name] = dict(pin, verified_sha256=actual,
                            verified_archive_sha256=archive,
                            authority="independently-read-selected-source-span")
    for name in ("apoly/theory345_overlap.py", "apoly/theory345_normalization.py"):
        result[name] = dict(sha256=sha256((ROOT / name).read_bytes()).hexdigest(),
                            role="native receiver dependency")
    return result


def sparse(values):
    return {key: value for key, value in values.items() if value}


def cadd(*terms):
    result = {}
    for cochain, coefficient in terms:
        for key, value in cochain.items():
            result[key] = result.get(key, 0) + coefficient * value
    return sparse(result)


def cochain_guard(degree, cochain, integral=False):
    if type(degree) is not int or not 0 <= degree <= 3:
        raise ValueError("attached cochain degree0..3")
    if type(cochain) is not dict:
        raise ValueError("sparse addressed cochain")
    for address, value in cochain.items():
        if type(address) is not int or not 0 <= address < cubical.CELL_COUNTS[degree]:
            raise ValueError("marked attached address")
        if type(value) not in ((int,) if integral else (int, Fraction)) or not value:
            raise ValueError("nonzero exact integral/rational coefficient; no floats or booleans")
        q = Fraction(value)
        if max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 256:
            raise ValueError("coefficient bound256bits")
    return cochain


@lru_cache(None)
def boundary_columns(degree):
    if type(degree) is not int or not 1 <= degree <= 3:
        raise ValueError("only attached differential degrees1..3")
    return tuple(cubical.boundary(degree, {i: 1})
                 for i in range(cubical.CELL_COUNTS[degree]))


@lru_cache(None)
def contraction_columns(degree):
    if type(degree) is not int or not 0 <= degree <= 2:
        raise ValueError("attached contraction degrees0..2")
    return tuple(cubical.contraction(degree, {i: 1})
                 for i in range(cubical.CELL_COUNTS[degree]))


def evaluate(cochain, chain):
    return sum(cochain.get(a, 0) * c for a, c in chain.items())


def delta(degree, cochain):
    cochain_guard(degree, cochain)
    if degree == 3:
        raise ValueError("degree3 has no attached outgoing differential; no implicit C4")
    return sparse({i: evaluate(cochain, chain)
                   for i, chain in enumerate(boundary_columns(degree + 1))})


def dual_contraction(degree, cochain):
    cochain_guard(degree, cochain)
    if degree not in (1, 2, 3):
        raise ValueError("dual contraction input degree1..3")
    return sparse({i: evaluate(cochain, chain)
                   for i, chain in enumerate(contraction_columns(degree - 1))})


def periods(degree, cochain):
    cochain_guard(degree, cochain)
    return {axes: evaluate(cochain, cubical.inclusion(degree, {axes: 1}))
            for axes in cubical.AXIS_SETS[degree]}


def centered(value):
    """Deterministic [-1/2,1/2) representative of Q/Z."""
    value = Fraction(value)
    return value - ((value + Fraction(1, 2)).numerator //
                    (value + Fraction(1, 2)).denominator)


def flat_cochain(degree, coefficients):
    if degree not in (1, 2):
        raise ValueError("flat lift currently proved only in degrees1,2")
    return sparse({i: Fraction(coefficients.get(cubical.decode_cell(degree, i)[1], 0), 3 ** degree)
                   for i in range(cubical.CELL_COUNTS[degree])})


def seam_representative(degree, coefficients):
    return cadd(*[(cubical.seam_cochain(axes), value)
                  for axes, value in coefficients.items() if value])


def inf_norm(cochain):
    return max(map(abs, cochain.values()), default=Fraction(0))


def integral_correction(degree, f, integral_witness):
    """Correct supplied rational f using an ACTUAL integral delta-f witness.

    No integral image test is guessed from integral-valuedness.  The named
    receiver has proved primitive splittings in degrees1,2, and the caller's
    witness is checked against the actual marked dual differential.
    """
    if type(degree) is not int or degree not in (1, 2):
        raise ValueError("proved correction degrees1,2 only; no implicit four-cells")
    cochain_guard(degree, f)
    cochain_guard(degree, integral_witness, integral=True)
    df = delta(degree, f)
    if df != delta(degree, integral_witness):
        raise ValueError("supplied actual integral coboundary witness does not fill delta f")
    z = cadd((f, 1), (integral_witness, -1))
    beta = periods(degree, z)
    reduced = {axes: centered(value) for axes, value in beta.items()}
    winding = {axes: int(beta[axes] - reduced[axes]) for axes in beta}
    g = flat_cochain(degree, reduced)
    w = cadd((z, 1), (g, -1), (seam_representative(degree, winding), -1))
    if delta(degree, g) or delta(degree, w) or any(periods(degree, w).values()):
        raise ArithmeticError("flat lift or zero-period cocycle construction failed")
    h = {a: -value for a, value in dual_contraction(degree, w).items()}
    if delta(degree - 1, h) != {a: -v for a, v in w.items()}:
        raise ArithmeticError("receiver-local integral contraction failed")
    h_tilde = sparse({a: centered(value) for a, value in h.items()})
    corrected = cadd((f, 1), (g, -1), (delta(degree - 1, h_tilde), 1))
    if any(Fraction(value).denominator != 1 for value in corrected.values()):
        raise ArithmeticError("correction escaped the marked integral lattice")
    corrected = {a: int(value) for a, value in corrected.items()}
    if delta(degree, corrected) != df:
        raise ArithmeticError("corrected coboundary changed")
    operator_norm = max(sum(map(abs, column.values())) for column in boundary_columns(degree))
    lifting_volume = Fraction(1, 2 * 3 ** degree)
    bound = lifting_volume + Fraction(operator_norm, 2)
    error = inf_norm(cadd((corrected, 1), (f, -1)))
    if inf_norm(g) > lifting_volume or inf_norm(h_tilde) > Fraction(1, 2) or error > bound:
        raise ArithmeticError("quantitative fixed-basis estimate failed")
    return dict(degree=degree, f=f, supplied_integral_witness=integral_witness,
                coboundary=df, cocycle=z, periods=beta, reduced_periods=reduced,
                integer_period_winding=winding, flat_lift=g, zero_period_cocycle=w,
                quotient_primitive=h, half_unit_primitive=h_tilde,
                corrected_integral_cochain=corrected, lifting_volume=lifting_volume,
                boundary_l1_operator_norm=operator_norm, error=error, bound=bound,
                coefficient="Q in R; corrected lattice Z", attached_cell_counts=list(cubical.CELL_COUNTS),
                four_cells_adjoined=0, automatic_promotions=0)


def validate_integral_witness(matrix, f, witness):
    """Small hostile receiver checker; an actual integral witness is mandatory."""
    if (not matrix or any(len(row) != len(f) for row in matrix) or len(witness) != len(f)
            or any(type(x) is not int for row in matrix for x in row)
            or any(type(x) is not int for x in witness)
            or any(type(x) not in (int, Fraction) for x in f)):
        raise ValueError("marked integer matrix, exact rational f, integral witness")
    target = [sum(c * v for c, v in zip(row, f)) for row in matrix]
    actual = [sum(c * v for c, v in zip(row, witness)) for row in matrix]
    if target != actual:
        raise ValueError("integral-valued delta f does not certify integral coboundary")
    return target


def correction_fixture(degree):
    witness = {i: (i * 7 + 3) % 11 - 5
               for i in range(cubical.CELL_COUNTS[degree]) if (i * 7 + 3) % 11 != 5}
    lower = {i: Fraction((i * 5 + 1) % 17 - 8, 13)
             for i in range(cubical.CELL_COUNTS[degree - 1]) if (i * 5 + 1) % 17 != 8}
    coefficients = {axes: Fraction(19 + j * 7, 6)
                    for j, axes in enumerate(cubical.AXIS_SETS[degree])}
    f = cadd((witness, 1), (flat_cochain(degree, coefficients), 1),
             (delta(degree - 1, lower), 1))
    return f, witness


def scalar(value, characteristic=0):
    return int(value) % characteristic if characteristic else Fraction(value)


def field_guard(characteristic):
    if (type(characteristic) is not int or characteristic not in (0, 2, 3, 5, 7)):
        raise ValueError("declared field Q or prime field F2,F3,F5,F7; integral generic theorem absent")


def polynomial_multiply(left, right, characteristic=0, exterior=False):
    """PBW x^a y^b: (a,b)(c,d)=(-1)^(b*c)(a+c,b+d)."""
    field_guard(characteristic)
    result = {}
    for (a, b), u in left.items():
        for (c, d), v in right.items():
            exponents = (a + c, b + d)
            if exterior and any(e >= 2 for e in exponents):
                continue
            value = (-1) ** (b * c) * u * v
            result[exponents] = scalar(result.get(exponents, 0) + value, characteristic)
    return sparse(result)


def polynomial_add(*terms, characteristic=0):
    result = {}
    for polynomial, coefficient in terms:
        for monomial, value in polynomial.items():
            result[monomial] = scalar(result.get(monomial, 0) + coefficient * value, characteristic)
    return sparse(result)


def left_quotient(target_monomial, target_coefficient, divisor_monomial, divisor_coefficient,
                  characteristic=0):
    field_guard(characteristic)
    exponents = tuple(a - b for a, b in zip(target_monomial, divisor_monomial))
    if len(exponents) != 2 or any(e < 0 for e in exponents) or not divisor_coefficient:
        raise ValueError("divisible canonical PBW term with nonzero coefficient")
    denominator = scalar(divisor_coefficient * (-1) ** (exponents[1] * divisor_monomial[0]), characteristic)
    numerator = scalar(target_coefficient, characteristic)
    value = (numerator * pow(denominator, -1, characteristic) % characteristic
             if characteristic else numerator / denominator)
    return sparse({exponents: value})


ONE_POLY, X_POLY, Y_POLY = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
EXTERIOR_BASIS = ((0, 0), (1, 0), (0, 1), (1, 1))


def exterior_differentials():
    x, y, z = X_POLY, Y_POLY, {}
    return ([[x, y]], [[x, y, z], [z, x, y]],
            [[x, y, z, z], [z, x, y, z], [z, z, x, y]])


def apply_left(differential, vector, characteristic=0, exterior=True):
    """A coefficient acts LEFT of each basis image; preserve multiplication order."""
    if any(len(row) != len(vector) for row in differential):
        raise ValueError("left module presentation shape")
    return [polynomial_add(*[(polynomial_multiply(coefficient, entry, characteristic, exterior), 1)
                            for coefficient, entry in zip(vector, row)], characteristic=characteristic)
            for row in differential]


def linear_matrix(differential, characteristic=0):
    columns = []
    for j in range(len(differential[0])):
        for basis in EXTERIOR_BASIS:
            vector = [{} for _ in differential[0]]
            vector[j] = {basis: 1}
            output = apply_left(differential, vector, characteristic)
            columns.append([component.get(basis, 0) for component in output for basis in EXTERIOR_BASIS])
    return [list(row) for row in zip(*columns)]


def exact_rank(matrix, characteristic=0):
    field_guard(characteristic)
    rows = [[scalar(c, characteristic) for c in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = (pow(rows[rank][column], -1, characteristic) if characteristic
                   else 1 / rows[rank][column])
        rows[rank] = [scalar(v * inverse, characteristic) for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank:
                factor = rows[i][column]
                rows[i] = [scalar(a - factor * b, characteristic)
                           for a, b in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def exterior_certificate(characteristic=0):
    field_guard(characteristic)
    d1, d2, d3 = exterior_differentials()
    matrices = [linear_matrix(d, characteristic) for d in (d1, d2, d3)]
    ranks = [exact_rank(m, characteristic) for m in matrices]
    if ranks != [3, 5, 7]:
        raise ArithmeticError("finite exterior image/kernel exactness failed")
    compositions = 0
    for earlier, later in ((d1, d2), (d2, d3)):
        for j in range(len(later[0])):
            vector = [row[j] for row in later]
            if any(apply_left(earlier, vector, characteristic)):
                raise ArithmeticError("exterior differential composition nonzero")
            compositions += 1
    square_x = polynomial_multiply(X_POLY, X_POLY, characteristic)
    square_y = polynomial_multiply(Y_POLY, Y_POLY, characteristic)
    lifted_presentation = [[X_POLY, Y_POLY, square_x, square_y]]
    minus_one = polynomial_add((ONE_POLY, -1), characteristic=characteristic)
    lifted_syzygies = [[X_POLY, {}, minus_one, {}],
                      [Y_POLY, X_POLY, {}, {}],
                      [{}, Y_POLY, {}, minus_one]]
    for vector in lifted_syzygies:
        if any(apply_left(lifted_presentation, vector, characteristic, exterior=False)):
            raise ArithmeticError("augmented PBW syzygy escaped exact cancellation")
    quotient = left_quotient((1, 1), 1, (1, 0), 1, characteristic)
    if polynomial_multiply(quotient, X_POLY, characteristic) != {(1, 1): scalar(1, characteristic)}:
        raise ArithmeticError("left quotient sign lost")
    bad = apply_left(d1, [Y_POLY, polynomial_add((X_POLY, -1), characteristic=characteristic)], characteristic)[0]
    expected_bad = polynomial_add(({(1, 1): 1}, -2), characteristic=characteristic)
    if bad != expected_bad or (characteristic != 2 and not bad):
        raise ArithmeticError("reversed-sign hostile control failed")
    if polynomial_multiply(X_POLY, X_POLY, characteristic, exterior=True):
        raise ArithmeticError("square relation absent")
    return dict(coefficient="Q" if characteristic == 0 else f"F{characteristic}",
                field_guard=True, left_module=True, ordered_variables=["x", "y"],
                PBW_rule="(x^a y^b)(x^c y^d)=(-1)^(bc)x^(a+c)y^(b+d)",
                exterior_square_relations=["x^2=0", "y^2=0"],
                differentials=[d1, d2, d3], linear_matrices=matrices,
                image_ranks=ranks, kernel_dimensions=[5, 7, 9],
                exact_at_free_ranks=[2, 3], column_compositions_zero=compositions,
                augmented_PBW_presentation=lifted_presentation, lifted_syzygies=lifted_syzygies,
                signed_left_quotient_of_xy_by_x=quotient, reversed_sign_residual=bad,
                sign_hostile_detectable=characteristic != 2,
                generic_Schreyer_theorem_proved=False, integral_generic_theorem=False,
                full_infinite_resolution_claimed=False, BGG_adapter_supplied=False,
                automatic_promotions=0)


def matrix_multiply(left, right, add, multiply, zero):
    if len(left[0]) != len(right):
        raise ValueError("matrix endpoints")
    result = []
    for row in left:
        output = []
        for column in zip(*right):
            value = zero
            for a, b in zip(row, column):
                value = add(value, multiply(a, b))
            output.append(value)
        result.append(output)
    return result


def matrix_add(left, right, add):
    return [[add(a, b) for a, b in zip(row, other)] for row, other in zip(left, right)]


def projector_data(j, q, add, multiply, negate, zero, one):
    n = len(j)
    identity = [[one if i == k else zero for k in range(n)] for i in range(n)]
    product_jq = matrix_multiply(j, q, add, multiply, zero)
    A = matrix_add(identity, [[negate(v) for v in row] for row in product_jq], add)
    return dict(A=A, E=j, F=q, G=A, X=j, Y=q)


def check_GXY(data, add, multiply, zero, one):
    A, E, F, G, X, Y = (data[key] for key in ("A", "E", "F", "G", "X", "Y"))
    n, k = len(A), len(F)
    mm = lambda a, b: matrix_multiply(a, b, add, multiply, zero)
    identity = lambda size: [[one if i == j else zero for j in range(size)] for i in range(size)]
    null = lambda rows, columns: [[zero for _ in range(columns)] for _ in range(rows)]
    expected = {
        "AX=0": (mm(A, X), null(n, k)), "FX=I": (mm(F, X), identity(k)),
        "FG=0": (mm(F, G), null(k, n)), "GE=0": (mm(G, E), null(n, k)),
        "YA=0": (mm(Y, A), null(k, n)), "YE=I": (mm(Y, E), identity(k)),
        "AG+EY=I": (matrix_add(mm(A, G), mm(E, Y), add), identity(n)),
        "GA+XF=I": (matrix_add(mm(G, A), mm(X, F), add), identity(n)),
    }
    for name, (actual, wanted) in expected.items():
        if actual != wanted:
            raise ValueError("failed complementary-projector guard: " + name)
    projection_checks = 0
    for P, Q in ((mm(A, G), mm(E, Y)), (mm(G, A), mm(X, F))):
        if mm(P, P) != P or mm(Q, Q) != Q or mm(P, Q) != null(n, n) or mm(Q, P) != null(n, n):
            raise ArithmeticError("complementary projection identity failed")
        projection_checks += 4
    return dict(identities={name: actual for name, (actual, _) in expected.items()},
                projection_checks=projection_checks, chosen_matrices=data)


def dual_projector_certificate():
    r = normalization
    add, mul, zero, one = r.radd, r.rmul, r.ZERO, r.ONE
    choices = []
    for a in r.RING_ELEMENTS:
        native = r.reedy_receiver(a)
        module = native["representable_at_2"]
        j, q = [[value] for value in module["section"]], [module["quotient_projection"]]
        data = projector_data(j, q, add, mul, lambda x: x, zero, one)
        checks = check_GXY(data, add, mul, zero, one)
        if data["A"] != module["ideal_projection"]:
            raise ArithmeticError("native singular ideal projection changed")
        # Covariant representable: literal postcomposition by every actual arrow.
        bases = {1: ["s"], 2: list(r.END_BASIS)}
        naturality = 0
        for arrow in r.CATEGORY:
            source, target = arrow["source"], arrow["target"]
            action = [[one if r.compose(arrow["id"], basis) == image else zero
                       for basis in bases[source]] for image in bases[target]]
            source_A = [[one]] if source == 1 else data["A"]
            target_A = [[one]] if target == 1 else data["A"]
            mm = lambda left, right: matrix_multiply(left, right, add, mul, zero)
            if mm(target_A, action) != mm(action, source_A):
                raise ArithmeticError("actual category projector naturality failed")
            if target == 1 and source == 2 and mm(action, j) != [[zero]]:
                raise ArithmeticError("native section fails singular naturality")
            if source == 1 and target == 2 and mm(q, action) != [[zero]]:
                raise ArithmeticError("native quotient fails injection naturality")
            naturality += 1
        off = native["normalized_off_diagonal"]
        off_j = [[value] for value in off["native_image_basis"]]
        off_q = [off["native_coordinate_map"]]
        off_data = projector_data(off_j, off_q, add, mul, lambda x: x, zero, one)
        off_checks = check_GXY(off_data, add, mul, zero, one)
        choices.append(dict(a=a, b=native["selected"]["b"], representable=checks,
                            category_naturality_arrows=naturality, off_diagonal=off_checks))
    parallel = []
    for k in r.RING_ELEMENTS:
        j, q = [[one], [k]], [[one, zero]]
        checks = check_GXY(projector_data(j, q, add, mul, lambda x: x, zero, one), add, mul, zero, one)
        compatible = []
        residuals = []
        for h in (zero, [0, 1]):
            T = [[one, zero], [h, zero]]
            actual = matrix_multiply(T, j, add, mul, zero)
            residuals.append([add(actual[i][0], j[i][0]) for i in range(2)])
            compatible.append(actual == j)
        parallel.append(dict(k=k, projectors=checks, compatibility=compatible, residuals=residuals))
    common = [row["k"] for row in parallel if all(row["compatibility"])]
    if common:
        raise ArithmeticError("parallel-choice obstruction was silently erased")
    return dict(coefficient="F2[epsilon]/(epsilon^2)", normalization_choices=choices,
                choices=4, category_naturality_checks=28,
                parallel_choices=parallel, simultaneous_parallel_fibre=common,
                native_parallel_control=r.parallel_section_control(),
                canonical_selector_inferred=False, off_diagonal_Hom_orthogonality=False,
                unital_ring_theorem="receiver-local proof in theory347-primary.md; no field/division guard",
                automatic_promotions=0)


def noncommutative_projector_certificate():
    # A concrete unital noncommutative ring M2(F2), with right-module matrices.
    add = lambda a, b: tuple((x + y) % 2 for x, y in zip(a, b))
    multiply = lambda a, b: ((a[0]*b[0]+a[1]*b[2]) % 2,
                             (a[0]*b[1]+a[1]*b[3]) % 2,
                             (a[2]*b[0]+a[3]*b[2]) % 2,
                             (a[2]*b[1]+a[3]*b[3]) % 2)
    zero, one = (0, 0, 0, 0), (1, 0, 0, 1)
    a, c = (0, 1, 0, 0), (0, 0, 1, 0)
    if multiply(a, c) == multiply(c, a):
        raise ArithmeticError("noncommutative hostile ring lost")
    b = add(one, a)
    data = projector_data([[one], [a], [b]], [[one, zero, zero]], add, multiply, lambda x: x, zero, one)
    checks = check_GXY(data, add, multiply, zero, one)
    vectors = 0
    elements = tuple(product((0, 1), repeat=4))
    for coefficients in product(elements, repeat=3):
        vector = [[value] for value in coefficients]
        result = matrix_add(matrix_multiply(data["A"], vector, add, multiply, zero),
                            matrix_multiply(matrix_multiply(data["E"], data["Y"], add, multiply, zero),
                                            vector, add, multiply, zero), add)
        if result != vector:
            raise ArithmeticError("right-module noncommutative reconstruction failed")
        vectors += 1
    return dict(ring="M2(F2)", matrix_entry_order="row-major internal2x2", a=a, b=b,
                noncommuting_witness=[multiply(a, c), multiply(c, a)],
                checked_module_vectors=vectors, projectors=checks)


def encode(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        if any(type(key) is not str for key in value):
            return [[list(key) if isinstance(key, tuple) else key, encode(item)]
                    for key, item in sorted(value.items())]
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def fixture(mode=MODES[0]):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("named primary mode")
    packet = dict(schema=SCHEMA, mode=mode, automatic_promotions=0)
    if mode == "integral-correction":
        f, witness = correction_fixture(2)
        packet.update(degree=2, coefficient="Q->Z", f=encode(f), integral_witness=encode(witness))
    elif mode == "exterior-syzygy":
        packet.update(coefficient="Q", characteristic=0, ordered_variables=["x", "y"],
                      module_convention="left", square_relations=["x^2", "y^2"])
    else:
        packet.update(coefficient="F2[epsilon]/(epsilon^2)",
                      receiver="Theory345 representable/standard and parallel diagrams",
                      chosen_normalizations="all4 retained")
    return packet


def decode_addressed_cochain(rows, degree, integral=False):
    if type(rows) is not list or len(rows) > cubical.CELL_COUNTS[degree]:
        raise ValueError("bounded addressed cochain rows")
    result = {}
    previous = -1
    for row in rows:
        if type(row) is not list or len(row) != 2:
            raise ValueError("address,coefficient row")
        address, value = row
        if type(address) is not int or address <= previous:
            raise ValueError("unique increasing marked addresses")
        if integral:
            if type(value) is not int:
                raise ValueError("literal integral witness coefficient")
        else:
            if type(value) is int:
                value = Fraction(value)
            elif type(value) is str and len(value) <= 160:
                try:
                    q = Fraction(value)
                except (ValueError, ZeroDivisionError):
                    raise ValueError("exact rational coefficient") from None
                if str(q) != value:
                    raise ValueError("canonical exact rational coefficient")
                value = q
            else:
                raise ValueError("integer or canonical rational string")
        result[address] = value
        previous = address
    return cochain_guard(degree, result, integral)


def receive_packet(packet):
    normalization.envelope(packet)
    if type(packet) is not dict or type(packet.get("automatic_promotions")) is not int or packet["automatic_promotions"] != 0:
        raise ValueError("literal primary envelope; automatic_promotions=0")
    mode = packet.get("mode")
    expected = fixture(mode)
    if mode == "integral-correction":
        if set(packet) != set(expected) or packet["schema"] != SCHEMA or packet["coefficient"] != "Q->Z":
            raise ValueError("actual marked dual correction fields and coefficient")
        degree = packet["degree"]
        if type(degree) is not int or degree not in (1, 2):
            raise ValueError("correction degree1,2 only")
        f = decode_addressed_cochain(packet["f"], degree)
        witness = decode_addressed_cochain(packet["integral_witness"], degree, integral=True)
        result = encode(integral_correction(degree, f, witness))
    else:
        if not normalization.exact_literal(packet, expected):
            raise ValueError("named receiver coefficient, variance, order or square guard changed")
        result = encode(exterior_certificate() if mode == "exterior-syzygy" else dual_projector_certificate())
    result.update(output_sort=OUTPUT_SORT, mode=mode,
                  authority="receiver-local proved construction with exact executable checks",
                  standing_hard_gate_discharged=False, automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=packet, result=result), automatic_promotions=0)


def certificate():
    contraction_checks = 0
    for degree in range(3):
        for address in range(cubical.CELL_COUNTS[degree]):
            cell = {address: 1}
            lhs = cubical.boundary(degree + 1, cubical.contraction(degree, cell))
            if degree:
                lhs = cadd((lhs, 1), (cubical.contraction(degree - 1, cubical.boundary(degree, cell)), 1))
            rhs = cadd((cell, 1), (cubical.inclusion(degree, cubical.projection(degree, cell)), -1))
            if lhs != rhs:
                raise ArithmeticError("receiver dependency changed: integral split identity")
            contraction_checks += 1
    corrections = [integral_correction(k, *correction_fixture(k)) for k in (1, 2)]
    if any(not row["coboundary"] for row in corrections):
        raise ArithmeticError("correction positive receiver must have actual nonzero coboundary")
    rejected = 0
    for witness in ([0], [1], [-1]):
        try:
            validate_integral_witness([[2]], [Fraction(1, 2)], witness)
        except ValueError:
            rejected += 1
    if rejected != 3:
        raise ArithmeticError("integral-valued-but-not-integral-coboundary hostile accepted")
    return encode(dict(schema="Theory347PrimaryReceiverEvidence-v1", baseline=BASELINE,
                       provenance=source_provenance(), integral_dual=dict(
                           attached_counts=list(cubical.CELL_COUNTS), contraction_columns_checked=contraction_checks,
                           exact_lifting_volumes={"degree1": Fraction(1, 6), "degree2": Fraction(1, 18)},
                           corrections=corrections, hostile=dict(matrix=[[2]], f=[Fraction(1, 2)],
                           target=[1], integral_image="2Z", integral_coboundary=False,
                           tested_invalid_witnesses_rejected=rejected), four_cells_adjoined=0),
                       exterior=[exterior_certificate(p) for p in (0, 2, 3, 5)],
                       projectors=dual_projector_certificate(),
                       noncommutative_projectors=noncommutative_projector_certificate(),
                       authority="receiver-local proved derivations plus exact bounded executable checks",
                       formal_verification=False, automatic_promotions=0))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    payload = json.dumps(certificate(), indent=2, sort_keys=True) + "\n"
    if arguments.output:
        arguments.output.write_text(payload)
        print(json.dumps(dict(path=str(arguments.output), sha256=sha256(payload.encode()).hexdigest(),
                              bytes=len(payload.encode()), automatic_promotions=0), sort_keys=True))
    else:
        print(payload, end="")
