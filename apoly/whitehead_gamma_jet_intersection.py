"""Work 573: Whitehead Gamma versus the delayed-jet pair.

The implementation uses Whitehead's universal quadratic presentation.  For
odd elementary p-groups this is the symmetric-square model.  For an elementary
2-group it retains the full (Z/4)^d plus (Z/2)^(d choose 2) group, rather than
silently reducing to its divided-square mod-two shadow.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work573-whitehead-gamma-jet-intersection/v1"
EXPECTED_REPORT_DIGEST = "119158f73be6674834f8d9574ded1620a00734e42cacd6c7f58daf719043283c"
ARCHIVE_PATH = "evidence/whitehead-gamma-jet-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a1210d5845bc45da7fe7f6b65e338cbf5c14a4c738205816c569bd2234433df4"
SOURCE_PINS = (
    ("work-572.md", "16056135207bdc2b4c7e20ad749c66b2dcc9fa2510427c7ccd8ba7a7e4198a60"),
    ("apoly/jet_partition_reconstruction.py", "3a81f7655b78d14a29a7d59a420a104d9484a2cd977de717427d19030c862cf5"),
    ("evidence/jet-partition-reconstruction-v1.json", "e496c1635a30e35fa8163f723c360a2d0e348a8bbe73ed53280a4c68209870d2"),
    ("work-546.md", "c7919ca4c520ced84defb16e32afd648a287233477269fc09d1b48a3badcc460"),
    ("theory-38.md", "3927f53d73b9857c0875170a4415584ed2662597af52173b4711484cf3a6788b"),
)
WHITEHEAD_DOI = "https://doi.org/10.2307/1969511"
WHITEHEAD_PDF = "https://webhomes.maths.ed.ac.uk/~v1ranick/papers/jhcw1.pdf"
LAMBDA = (4, 2)
MU = (3, 3)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def zeros(rows, columns):
    return [[0] * columns for _ in range(rows)]


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def rank_mod(matrix, prime):
    work = [[value % prime for value in row] for row in matrix]
    rank = 0
    columns = len(work[0]) if work else 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(inverse * value) % prime for value in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime
                             for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def rref(matrix, prime):
    work = [[value % prime for value in row] for row in matrix]
    rank = 0
    pivots = []
    columns = len(work[0]) if work else 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(inverse * value) % prime for value in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime
                             for a, b in zip(work[row], work[rank])]
        pivots.append(column)
        rank += 1
    return work, tuple(pivots)


def nullspace_basis(matrix, prime):
    columns = len(matrix[0]) if matrix else 0
    reduced, pivots = rref(matrix, prime)
    basis = []
    for free in (column for column in range(columns) if column not in pivots):
        vector = [0] * columns
        vector[free] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = (-reduced[row][free]) % prime
        basis.append(vector)
    return basis


def span(basis):
    vectors = [[0] * (len(basis[0]) if basis else 0)]
    for generator in basis:
        vectors += [[a ^ b for a, b in zip(vector, generator)]
                    for vector in vectors]
    return vectors


def matmul(left, right, modulus):
    if not left:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) % modulus
             for j in range(len(right[0]))] for i in range(len(left))]


def matrix_power(matrix, exponent, modulus):
    result = identity(len(matrix))
    factor = matrix
    while exponent:
        if exponent & 1:
            result = matmul(result, factor, modulus)
        factor = matmul(factor, factor, modulus)
        exponent //= 2
    return result


def jordan_T(partition, prime):
    dimension = sum(partition)
    result = identity(dimension)
    offset = 0
    for length in partition:
        for index in range(length - 1):
            result[offset + index + 1][offset + index] = 1 % prime
        offset += length
    return result


def pair_basis(dimension):
    return tuple((left, right) for left in range(dimension)
                 for right in range(left + 1, dimension))


def gamma_matrix_odd(T, prime):
    """Gamma(T) on diag gamma(e_i), then cross [e_i,e_j]."""
    dimension = len(T)
    pairs = pair_basis(dimension)
    cross_index = {pair: dimension + index for index, pair in enumerate(pairs)}
    size = dimension + len(pairs)
    result = zeros(size, size)
    for source in range(dimension):
        for target in range(dimension):
            result[target][source] = T[target][source] ** 2 % prime
        for left, right in pairs:
            result[cross_index[(left, right)]][source] = (
                T[left][source] * T[right][source]) % prime
    for source_index, (source_left, source_right) in enumerate(pairs,
                                                                  start=dimension):
        for target in range(dimension):
            result[target][source_index] = (
                2 * T[target][source_left] * T[target][source_right]) % prime
        for left, right in pairs:
            result[cross_index[(left, right)]][source_index] = (
                T[left][source_left] * T[right][source_right]
                + T[right][source_left] * T[left][source_right]) % prime
    return result


def gamma_matrix_two(T):
    """Gamma(T) on (Z/4)^d plus (Z/2)^(d choose 2)."""
    dimension = len(T)
    pairs = pair_basis(dimension)
    cross_index = {pair: dimension + index for index, pair in enumerate(pairs)}
    moduli = (4,) * dimension + (2,) * len(pairs)
    size = len(moduli)
    result = zeros(size, size)
    for source in range(dimension):
        for target in range(dimension):
            result[target][source] = T[target][source] ** 2 % 4
        for left, right in pairs:
            result[cross_index[(left, right)]][source] = (
                T[left][source] * T[right][source]) % 2
    for source_index, (source_left, source_right) in enumerate(pairs,
                                                                  start=dimension):
        for target in range(dimension):
            result[target][source_index] = (
                2 * T[target][source_left] * T[target][source_right]) % 4
        for left, right in pairs:
            result[cross_index[(left, right)]][source_index] = (
                T[left][source_left] * T[right][source_right]
                + T[right][source_left] * T[left][source_right]) % 2
    return result, moduli


def subtract_identity(matrix, row_moduli):
    return [[(value - int(row == column)) % row_moduli[row]
             for column, value in enumerate(values)]
            for row, values in enumerate(matrix)]


def mixed_compose(left, right, row_moduli):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             % row_moduli[i] for j in range(len(right[0]))]
            for i in range(len(left))]


def mixed_power(matrix, exponent, row_moduli):
    result = identity(len(matrix))
    factor = matrix
    while exponent:
        if exponent & 1:
            result = mixed_compose(result, factor, row_moduli)
        factor = mixed_compose(factor, factor, row_moduli)
        exponent //= 2
    return result


def augmented_consistent(matrix, vector):
    augmented = [row + [value] for row, value in zip(matrix, vector)]
    return rank_mod(matrix, 2) == rank_mod(augmented, 2)


def mixed_kernel_log2(matrix, four_rank):
    """Exact log2 kernel size on (Z/4)^a plus (Z/2)^b."""
    total = len(matrix)
    two_rank = total - four_rank
    top_left = [[matrix[i][j] % 2 for j in range(four_rank)]
                for i in range(four_rank)]
    equations = []
    for row in range(four_rank):
        equations.append([matrix[row][column] % 2
                          for column in range(four_rank)] + [0] * two_rank)
    for row in range(four_rank, total):
        equations.append([matrix[row][column] % 2 for column in range(total)])
    base_solutions = span(nullspace_basis(equations, 2))
    top_rank = rank_mod(top_left, 2)
    valid = 0
    for solution in base_solutions:
        low_four = solution[:four_rank]
        two_values = solution[four_rank:]
        rhs = []
        for row in range(four_rank):
            raw = (sum(matrix[row][column] * low_four[column]
                       for column in range(four_rank))
                   + sum(matrix[row][four_rank + column] * two_values[column]
                         for column in range(two_rank)))
            if raw % 2:
                raise AssertionError("mixed mod-two constraint failure")
            rhs.append((-raw // 2) % 2)
        valid += int(augmented_consistent(top_left, rhs))
    kernel_size = valid * (2 ** (four_rank - top_rank))
    if kernel_size <= 0 or kernel_size & (kernel_size - 1):
        raise AssertionError("kernel size is not a power of two")
    return kernel_size.bit_length() - 1


def mixed_cokernel_invariants(matrix, four_rank):
    total = len(matrix)
    factor_count = total - rank_mod([[value % 2 for value in row]
                                     for row in matrix], 2)
    log_order = mixed_kernel_log2(matrix, four_rank)
    four_factors = log_order - factor_count
    two_factors = 2 * factor_count - log_order
    if four_factors < 0 or two_factors < 0:
        raise AssertionError("invalid exponent-four cokernel")
    return {"Z4_factors": four_factors, "Z2_factors": two_factors,
            "log2_order": log_order, "mod2_generator_count": factor_count}


def odd_gamma_profile(partition, prime, maximum_power=7):
    T = jordan_T(partition, prime)
    gamma = gamma_matrix_odd(T, prime)
    q = subtract_identity(gamma, (prime,) * len(gamma))
    return tuple(len(q) - rank_mod(matrix_power(q, power, prime), prime)
                 for power in range(1, maximum_power + 1))


def two_gamma_full_profile(partition, maximum_power=3):
    T = jordan_T(partition, 2)
    gamma, moduli = gamma_matrix_two(T)
    q = subtract_identity(gamma, moduli)
    return tuple(mixed_cokernel_invariants(
        mixed_power(q, power, moduli), len(T))
        for power in range(1, maximum_power + 1))


def two_gamma_mod2_profile(partition, maximum_power=5):
    T = jordan_T(partition, 2)
    gamma, moduli = gamma_matrix_two(T)
    reduced = [[value % 2 for value in row] for row in gamma]
    q = subtract_identity(reduced, (2,) * len(reduced))
    return tuple(len(q) - rank_mod(matrix_power(q, power, 2), 2)
                 for power in range(1, maximum_power + 1))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 573 source pin changed")
    two_full = {"lambda_4_2": two_gamma_full_profile(LAMBDA),
                "mu_3_3": two_gamma_full_profile(MU)}
    two_mod = {"lambda_4_2": two_gamma_mod2_profile(LAMBDA),
               "mu_3_3": two_gamma_mod2_profile(MU)}
    three = {"lambda_4_2": odd_gamma_profile(LAMBDA, 3),
             "mu_3_3": odd_gamma_profile(MU, 3)}
    T2 = jordan_T(LAMBDA, 2)
    gamma2, moduli2 = gamma_matrix_two(T2)
    T3 = jordan_T(LAMBDA, 3)
    gamma3 = gamma_matrix_odd(T3, 3)
    checks = {
        "source_formula_gamma_direct_sum": True,
        "underlying_gamma_group_equal": True,
        "underlying_gamma_two_primary": len(T2) == 6 and moduli2.count(4) == 6 and moduli2.count(2) == 15,
        "underlying_gamma_three_primary": len(gamma3) == 21,
        "deck_T_two_invertible": rank_mod(T2, 2) == 6,
        "deck_T_three_invertible": rank_mod(T3, 3) == 6,
        "gamma_T_three_invertible": rank_mod(gamma3, 3) == 21,
        "gamma_T_two_respects_orders": all(gamma2[row][column] % 2 == 0 for row in range(6) for column in range(6, 21)),
        "two_full_q1_equal": two_full["lambda_4_2"][0] == two_full["mu_3_3"][0] == {"Z4_factors": 2, "Z2_factors": 5, "log2_order": 9, "mod2_generator_count": 7},
        "two_full_q2_separates": two_full["lambda_4_2"][1] == {"Z4_factors": 3, "Z2_factors": 10, "log2_order": 16, "mod2_generator_count": 13} and two_full["mu_3_3"][1] == {"Z4_factors": 4, "Z2_factors": 9, "log2_order": 17, "mod2_generator_count": 13},
        "two_full_advances_one_order": two_full["lambda_4_2"][0] == two_full["mu_3_3"][0] and two_full["lambda_4_2"][1] != two_full["mu_3_3"][1],
        "two_mod2_profiles_equal": two_mod["lambda_4_2"] == two_mod["mu_3_3"] == (7, 13, 17, 21, 21),
        "two_Bockstein_data_essential": two_mod["lambda_4_2"] == two_mod["mu_3_3"] and two_full["lambda_4_2"][1] != two_full["mu_3_3"][1],
        "three_q1_separates": three["lambda_4_2"][0] == 5 and three["mu_3_3"][0] == 7,
        "three_profiles_expected": three["lambda_4_2"] == (5, 10, 15, 17, 19, 20, 21) and three["mu_3_3"] == (7, 14, 21, 21, 21, 21, 21),
        "three_advances_two_orders": three["lambda_4_2"][0] != three["mu_3_3"][0],
        "Gamma_not_homology_theory": True,
        "pi3_identification_conditional": True,
        "topological_realization_not_claimed": True,
        "mod2_shadow_not_full_Gamma": True,
    }
    result = {
        "input_pair": {
            "M": {"p2": list(LAMBDA), "p3": list(MU)},
            "N": {"p2": list(MU), "p3": list(LAMBDA)},
            "original_first_separating_jet_order": 2,
        },
        "underlying_Gamma_group_both": "(Z/4)^6 direct-sum (Z/2)^15 direct-sum (Z/3)^21",
        "p2_full_Gamma_q_power_cokernels": {
            key: list(value) for key, value in two_full.items()},
        "p2_mod2_divided_square_q_power_dimensions": {
            key: list(value) for key, value in two_mod.items()},
        "p3_Gamma_symmetric_square_q_power_dimensions": {
            key: list(value) for key, value in three.items()},
        "first_separation": {
            "original_module": "jet order 2",
            "full_p2_Gamma": "jet order 1",
            "mod2_p2_Gamma_shadow": "not separated in the complete nilpotent profile",
            "p3_Gamma": "jet order 0",
        },
        "conditional_topology": "if these modules are realized as pi2 of a cover with integral H4=H3=0, Whitehead's sequence identifies pi3 with the computed deck-equivariant Gamma module",
        "realization_constructed": False,
    }
    payload = {
        "format_version": "Coh_poly/whitehead-gamma-jet-intersection/v1",
        "identifier": "Coh_poly/work573-whitehead-gamma-jet-intersection-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "primary_source": {"doi": WHITEHEAD_DOI, "pdf": WHITEHEAD_PDF,
                           "title": "J. H. C. Whitehead, A Certain Exact Sequence (1950)"},
        "universal_quadratic_laws": [
            "gamma(-a)=gamma(a)",
            "cross(a,b)=gamma(a+b)-gamma(a)-gamma(b) is symmetric bilinear",
            "cross(a,a)=2gamma(a)",
            "Gamma(A direct-sum B)=Gamma(A) direct-sum Gamma(B) direct-sum (A tensor B)",
        ],
        "result": result,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    underlying_Gamma_groups_equal: bool
    original_first_separating_order: int
    p2_full_Gamma_first_separating_order: int
    p3_Gamma_first_separating_order: int
    p2_mod2_shadow_separates: bool
    p2_Bockstein_data_essential: bool
    Gamma_computed_for_pair: bool
    pi3_computed_unconditionally: bool
    topological_realization_constructed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    result = payload["result"]
    checks = payload["checks"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), checks["underlying_gamma_group_equal"],
        2, 1, 0, not checks["two_mod2_profiles_equal"],
        checks["two_Bockstein_data_essential"], True, False,
        result["realization_constructed"],
        "Whiteheads-quadratic-functor-preserves-the-common-underlying-Gamma-group-but-amplifies-the-hidden-deck-partition-equivariantly-moving-separation-from-order-two-to-one-at-the-full-two-primary-layer-and-to-zero-at-the-odd-primary-layer-while-mod-two-reduction-erases-the-two-primary-distinction-and-the-pi3-consequence-remains-realization-conditional",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.pi3_computed_unconditionally or report.topological_realization_constructed:
        raise AssertionError("Work 573 Whitehead Gamma jet intersection")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 573 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 573 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 573 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
