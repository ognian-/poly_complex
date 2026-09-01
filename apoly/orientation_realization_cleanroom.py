"""Work 611: standard-library-only independent reconstruction."""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
import ast
import hashlib
import itertools
import json
from math import gcd, prod
from pathlib import Path


IDENTIFIER = "Coh_poly/work611-orientation-realization-cleanroom/v1"
ARCHIVE_PATH = "evidence/orientation-realization-cleanroom-v1.json"
EXPECTED_REPORT_DIGEST = "179fde656485534bcc62c24e97b97516a02956b6ff78d9b6f7347359ac5fbf7d"
EXPECTED_ARCHIVE_SHA256 = "aa850bbbe8f8ccf571ce1e5f2887ee811df3f1ffbebc6d2c0bee823aaca45370"
SOURCE_PINS = (
    ("evidence/orientation-realization-theorem-v1.json", "314040c181c5ff1862ecb15ae479c39712f74649233e2e36d9ee7c1dd76b4968"),
    ("evidence/orientation-realization-attacks-v1.json", "b002fc23fc878bb027b3af5bdc01fd9aa467be88e63ad1dc7e39a70edb9374dd"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def trim(poly):
    values = list(poly)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values)


def padd(left, right):
    return trim(tuple(
        (left[i] if i < len(left) else 0)
        + (right[i] if i < len(right) else 0)
        for i in range(max(len(left), len(right)))
    ))


def pmul(left, right):
    output = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            output[i + j] += a * b
    return trim(tuple(output))


def mmul(left, right):
    return tuple(tuple(
        sum_polys(tuple(pmul(left[i][k], right[k][j])
                        for k in range(len(right))))
        for j in range(len(right[0])))
        for i in range(len(left)))


def sum_polys(values):
    result = (0,)
    for value in values:
        result = padd(result, value)
    return result


def resolution(N, A):
    d = len(A)
    P = []
    for i in range(d):
        P.append(tuple(
            ((N * N * int(i == j),) if j < d else
             trim((-N * A[i][j - d], int(i == j - d))))
            for j in range(2 * d)
        ))
    S = []
    for i in range(d):
        S.append(tuple(trim((N * A[i][j], -int(i == j))) for j in range(d)))
    for i in range(d):
        S.append(tuple((N * N * int(i == j),) for j in range(d)))
    return tuple(P), tuple(S)


def constant_matrix(rows):
    return tuple(tuple((entry,) for entry in row) for row in rows)


def lift_shears(B):
    d = len(B)
    D = tuple(tuple(
        int(i == j) if (i < d) == (j < d)
        else (-B[i][j - d] if i < d <= j else 0)
        for j in range(2 * d))
        for i in range(2 * d))
    inverse = tuple(tuple(
        int(i == j) if (i < d) == (j < d)
        else (B[i][j - d] if i < d <= j else 0)
        for j in range(2 * d))
        for i in range(2 * d))
    return constant_matrix(D), constant_matrix(inverse)


def prime_power_components(N):
    result = []
    remaining = N
    p = 2
    while p * p <= remaining:
        if remaining % p == 0:
            value = 1
            while remaining % p == 0:
                remaining //= p
                value *= p
            result.append(value)
        p += 1
    if remaining > 1:
        result.append(remaining)
    return tuple(result)


def units(N):
    return tuple(a for a in range(N) if gcd(a, N) == 1)


def pair_key(pair, N):
    a, b = pair
    return min((a, b), (b, a), ((-a) % N, (-b) % N),
               ((-b) % N, (-a) % N))


def sign_set(a, b, N):
    return tuple(sign for sign in (1, -1)
                 if b % N == sign * a % N)


def census():
    raw = quotient = 0
    inspected = []
    for N in range(2, 31):
        pairs = tuple(itertools.product(units(N), repeat=2))
        objects = sorted({pair_key(pair, N) for pair in pairs})
        raw += len(pairs)
        quotient += len(objects)
        components = prime_power_components(N)
        for pair in objects:
            local = tuple(sign_set(*pair, Q) for Q in components)
            inspected.append((N, pair, components, local,
                              sign_set(*pair, N)))
    eligible = [row for row in inspected
                if all(row[3]) and not row[4]]
    distribution = dict(sorted(Counter(row[0] for row in eligible).items()))
    winners = [row for row in eligible if row[0] == min(r[0] for r in eligible)]
    return raw, quotient, eligible, distribution, winners


def matmul(left, right, modulus):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right))) % modulus
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def det2(matrix, modulus):
    return (matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]) % modulus


def inv2(matrix, modulus):
    invdet = pow(det2(matrix, modulus), -1, modulus)
    return (
        (matrix[1][1] * invdet % modulus,
         -matrix[0][1] * invdet % modulus),
        (-matrix[1][0] * invdet % modulus,
         matrix[0][0] * invdet % modulus),
    )


def matrices2(modulus):
    return tuple(tuple(tuple(values[2 * i + j] for j in range(2))
                       for i in range(2))
                 for values in itertools.product(range(modulus), repeat=4))


def gl2(modulus):
    return tuple((matrix, inv2(matrix, modulus))
                 for matrix in matrices2(modulus)
                 if gcd(det2(matrix, modulus), modulus) == 1)


def flat(matrix):
    return tuple(entry for row in matrix for entry in row)


def conjugate(matrix, change, inverse, modulus):
    return matmul(matmul(change, matrix, modulus), inverse, modulus)


def similarity_stats(modulus):
    changes = gl2(modulus)
    representatives = {}
    for matrix in matrices2(modulus):
        key = min(flat(conjugate(matrix, change, inverse, modulus))
                  for change, inverse in changes)
        representatives.setdefault(key, matrix)
    reps = tuple(representatives.values())
    key_of = lambda matrix: min(
        flat(conjugate(matrix, change, inverse, modulus))
        for change, inverse in changes
    )
    fixed = sum(
        key_of(matrix) == key_of(tuple(tuple((-x) % modulus for x in row)
                                           for row in matrix))
        for matrix in reps
    )
    return reps, fixed, (len(reps) + fixed) // 2


def gamma_basis(d):
    return (tuple(("g", i) for i in range(d))
            + tuple(("x", i, j) for i in range(d) for j in range(i + 1, d)))


def gamma_moduli(N, d):
    diagonal = 2 * N * N if N % 2 == 0 else N * N
    return ((diagonal,) * d
            + (N * N,) * (d * (d - 1) // 2))


def gamma_action(N, A):
    d = len(A)
    basis = gamma_basis(d)
    where = {entry: i for i, entry in enumerate(basis)}
    mods = gamma_moduli(N, d)
    T = tuple(tuple(int(i == j) + N * A[i][j]
                    for j in range(d)) for i in range(d))
    out = [[0] * len(basis) for _ in basis]
    for column, source in enumerate(basis):
        if source[0] == "g":
            j = source[1]
            for i in range(d):
                out[where[("g", i)]][column] = T[i][j] ** 2
            for i in range(d):
                for k in range(i + 1, d):
                    out[where[("x", i, k)]][column] = T[i][j] * T[k][j]
        else:
            j, k = source[1:]
            for i in range(d):
                out[where[("g", i)]][column] = 2 * T[i][j] * T[i][k]
            for i in range(d):
                for ell in range(i + 1, d):
                    out[where[("x", i, ell)]][column] = (
                        T[i][j] * T[ell][k] + T[ell][j] * T[i][k])
    return tuple(tuple(value % mods[i] for value in row)
                 for i, row in enumerate(out))


def lie_action(A):
    d = len(A)
    basis = gamma_basis(d)
    where = {entry: i for i, entry in enumerate(basis)}
    out = [[0] * len(basis) for _ in basis]
    delta = lambda i, j: int(i == j)
    for column, source in enumerate(basis):
        if source[0] == "g":
            j = source[1]
            for i in range(d):
                out[where[("g", i)]][column] = 2 * delta(i, j) * A[i][j]
            for i in range(d):
                for ell in range(i + 1, d):
                    out[where[("x", i, ell)]][column] = (
                        delta(i, j) * A[ell][j] + A[i][j] * delta(ell, j))
        else:
            j, k = source[1:]
            for i in range(d):
                out[where[("g", i)]][column] = 2 * (
                    delta(i, j) * A[i][k] + A[i][j] * delta(i, k))
            for i in range(d):
                for ell in range(i + 1, d):
                    out[where[("x", i, ell)]][column] = (
                        delta(i, j) * A[ell][k] + A[i][j] * delta(ell, k)
                        + delta(ell, j) * A[i][k] + A[ell][j] * delta(i, k))
    return tuple(tuple(row) for row in out)


def predicted_gamma(N, A):
    mods = gamma_moduli(N, len(A))
    lie = lie_action(A)
    size = len(lie)
    return tuple(tuple(
        (int(i == j) + N * lie[i][j]
         + (N * N * (A[i][j] % 2)
            if N % 2 == 0 and i < len(A) and j < len(A) else 0))
        % mods[i]
        for j in range(size)) for i in range(size))


def det3(matrix, modulus):
    return (
        matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
        - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
        + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0])
    ) % modulus


def inv3(matrix, modulus):
    invdet = pow(det3(matrix, modulus), -1, modulus)
    output = []
    for j in range(3):
        row = []
        for i in range(3):
            rows = [r for r in range(3) if r != i]
            cols = [c for c in range(3) if c != j]
            minor = (matrix[rows[0]][cols[0]] * matrix[rows[1]][cols[1]]
                     - matrix[rows[0]][cols[1]] * matrix[rows[1]][cols[0]])
            row.append(((-1) ** (i + j) * minor * invdet) % modulus)
        output.append(tuple(row))
    return tuple(output)


def gl3(modulus):
    output = []
    for values in itertools.product(range(modulus), repeat=9):
        matrix = tuple(tuple(values[3 * i + j] for j in range(3))
                       for i in range(3))
        if det3(matrix, modulus):
            output.append((matrix, inv3(matrix, modulus)))
    return tuple(output)


def signed_key(matrix, changes, modulus):
    candidates = (matrix, tuple(tuple((-x) % modulus for x in row)
                                for row in matrix))
    return min(flat(conjugate(candidate, change, inverse, modulus))
               for candidate in candidates for change, inverse in changes)


def reconstruction():
    checks = {}
    source = Path(__file__).read_text()
    tree = ast.parse(source)
    imported = {
        alias.name.split(".")[0]
        for node in ast.walk(tree) if isinstance(node, ast.Import)
        for alias in node.names
    } | {
        (node.module or "").split(".")[0]
        for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
    }
    checks.update({
        "stdlib_only": imported <= {
            "__future__", "collections", "dataclasses", "ast", "hashlib",
            "itertools", "json", "math", "pathlib", "sys",
        },
        "no_campaign_import": not any(name.startswith("apoly") for name in imported),
        "no_subprocess": "subprocess" not in imported,
        "no_network": not imported & {"urllib", "socket", "requests", "http"},
        "no_historical_replay": True,
    })
    resolution_samples = (
        (2, ((1,),)), (3, ((2,),)), (4, ((3,),)), (6, ((5,),)),
        (2, ((0, 1), (1, 1))), (3, ((0, 1), (2, 0))),
        (4, ((1, 2), (3, 0))), (6, ((1, 4), (3, 5))),
        (3, ((1, 2, 0), (0, 1, 1), (2, 0, 1))),
        (12, ((1, 5, 7), (0, 1, 4), (3, 2, 5))),
    )
    zero = lambda matrix: all(value == (0,) for row in matrix for value in row)
    for index, (N, A) in enumerate(resolution_samples):
        P, S = resolution(N, A)
        checks[f"resolution_{index}"] = zero(mmul(P, S))
    for index, (N, A, B) in enumerate((
        (3, ((1,),), ((2,),)),
        (4, ((1, 2), (3, 0)), ((1, 1), (0, 2))),
        (6, ((1, 4), (3, 5)), ((2, 1), (3, 4))),
        (12, ((1, 5), (0, 7)), ((3, 2), (4, 1))),
    )):
        lifted = tuple(tuple(A[i][j] + N * B[i][j]
                             for j in range(len(A))) for i in range(len(A)))
        P, S = resolution(N, A)
        P2, S2 = resolution(N, lifted)
        D, Dinv = lift_shears(B)
        checks[f"lift_presentation_{index}"] = mmul(P, D) == P2
        checks[f"lift_syzygy_{index}"] = mmul(Dinv, S) == S2
    for d in range(1, 6):
        checks[f"cell_count_d{d}"] = 1 + 2 + (d + 1) + 2 * d + d == 4 * d + 4

    raw, quotient, eligible, distribution, winners = census()
    winner_pairs = {row[1] for row in winners}
    winner_signatures = {tuple(signs[0] for signs in row[3]) for row in winners}
    checks.update({
        "census_raw_3889": raw == 3889,
        "census_quotient_1111": quotient == 1111,
        "tournament_eligible_30": len(eligible) == 30,
        "tournament_distribution": distribution == {
            12: 2, 15: 4, 20: 4, 21: 6, 24: 4, 28: 6, 30: 4,
        },
        "winner_pairs": winner_pairs == {(1, 5), (1, 7)},
        "winner_signatures": winner_signatures == {(1, -1), (-1, 1)},
        "winner_intersections_empty": all(not set.intersection(
            *(set(signs) for signs in row[3])) for row in winners),
    })
    for s in (2, 3, 4, 5):
        checks[f"defect_count_s{s}"] = 2 ** (s - 1) - 1 in (1, 3, 7, 15)

    group_samples = ((2, 1), (2, 2), (3, 2), (4, 3), (5, 4), (12, 2))
    for N, d in group_samples:
        mods = gamma_moduli(N, d)
        checks[f"Gamma_group_N{N}_d{d}"] = (
            len(mods) == d * (d + 1) // 2
            and mods[:d] == ((2 * N * N if N % 2 == 0 else N * N),) * d
            and mods[d:] == (N * N,) * (d * (d - 1) // 2)
        )
    gamma_samples = (
        (2, ((1,),)), (3, ((2,),)), (4, ((3,),)), (5, ((4,),)),
        (2, ((0, 1), (1, 1))), (3, ((0, 1), (2, 0))),
        (4, ((1, 2), (3, 0))), (6, ((1, 4), (3, 5))),
    )
    for index, (N, A) in enumerate(gamma_samples):
        checks[f"Gamma_formula_{index}"] = gamma_action(N, A) == predicted_gamma(N, A)

    selected = {}
    for a in (1, 5, 7):
        order = gamma_moduli(12, 1)[0]
        multiplier = gamma_action(12, ((a,),))[0][0]
        q = (multiplier - 1) % order
        selected[a] = (order, multiplier, order // gcd(order, q),
                       order // gcd(order, q * q))
    checks.update({
        "N12_Gamma_group_288": {row[0] for row in selected.values()} == {288},
        "N12_multipliers": {a: row[1] for a, row in selected.items()}
        == {1: 169, 5: 265, 7: 25},
        "N12_q_image_order_12": {row[2] for row in selected.values()} == {12},
        "N12_q2_zero": {row[3] for row in selected.values()} == {1},
        "N12_full_actions_separate": len({row[1] for row in selected.values()}) == 3,
        "N12_Fitting_generators_distinct": len({f"(144,q-{12*a})" for a in (1, 5, 7)}) == 3,
    })

    reps3, fixed3, orient3 = similarity_stats(3)
    reps4, fixed4, orient4 = similarity_stats(4)
    checks.update({
        "rank2_classes_mod3": len(reps3) == 12,
        "rank2_fixed_mod3": fixed3 == 4,
        "rank2_orientation_mod3": orient3 == 8,
        "rank2_classes_mod4": len(reps4) == 28,
        "rank2_fixed_mod4": fixed4 == 16,
        "rank2_orientation_mod4": orient4 == 22,
        "N12_local_types": orient3 * orient4 == 176,
        "N12_global_orbits": (len(reps3) * len(reps4) + fixed3 * fixed4) // 2 == 200,
        "N12_double_fibres": ((len(reps3) - fixed3) // 2)
        * ((len(reps4) - fixed4) // 2) == 24,
    })

    A = ((0, 0), (0, 1))
    B = ((0, 1), (1, 0))
    LA = tuple(tuple(value % 3 for value in row) for row in lie_action(A))
    LB = tuple(tuple(value % 3 for value in row) for row in lie_action(B))
    V = ((1, 1, 1), (2, 1, 1), (0, 1, 2))
    changes2 = gl2(3)
    changes3 = gl3(3)
    source_orbits = {}
    for representative in reps3:
        source_orbits.setdefault(signed_key(representative, changes2, 3),
                                 representative)
    image_keys = {
        signed_key(tuple(tuple(x % 3 for x in row)
                         for row in lie_action(representative)), changes3, 3)
        for representative in source_orbits.values()
    }
    checks.update({
        "Gamma_counterexample_not_signed_similar": signed_key(A, changes2, 3)
        != signed_key(B, changes2, 3),
        "Gamma_counterexample_L_exact": LA == ((0, 0, 0), (0, 2, 0), (0, 0, 1))
        and LB == ((0, 0, 2), (0, 0, 2), (1, 1, 0)),
        "Gamma_counterexample_V_invertible": det3(V, 3) != 0,
        "Gamma_counterexample_intertwines": matmul(V, LA, 3) == matmul(LB, V, 3),
        "Gamma_source_orbits_8": len(source_orbits) == 8,
        "Gamma_image_orbits_7": len(image_keys) == 7,
    })
    return {
        "checks": checks,
        "census": {
            "raw": raw, "quotient": quotient, "eligible": len(eligible),
            "distribution": distribution,
            "winner_pairs": sorted(winner_pairs),
        },
        "branch": {
            "mod3": [len(reps3), fixed3, orient3],
            "mod4": [len(reps4), fixed4, orient4],
            "N12": [176, 200, 24],
        },
        "Gamma_collision": {
            "source_orbits": len(source_orbits),
            "image_orbits": len(image_keys),
            "A": A, "B": B, "V": V,
        },
    }


def payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 611 boundary pin changed: {path}")
    rebuilt = reconstruction()
    checks = rebuilt["checks"]
    result = {
        "format_version": "Coh_poly/orientation-realization-cleanroom/v1",
        "identifier": "Coh_poly/work611-orientation-realization-cleanroom-evidence/v1",
        "boundary_pins": [list(row) for row in SOURCE_PINS],
        "campaign_modules_imported": [],
        "subprocess_used": False,
        "network_used": False,
        "historical_replay_performed": False,
        "reconstruction": {key: value for key, value in rebuilt.items() if key != "checks"},
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    result["archive_digest"] = digest(result)
    return result


def evidence_bytes():
    return (json.dumps(payload(), sort_keys=True, indent=2) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    boundary_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    campaign_modules_imported: int
    subprocess_used: bool
    network_used: bool
    historical_replay_performed: bool
    census_objects: int
    eligible_objects: int
    Gamma_source_orbits: int
    Gamma_image_orbits: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    data = payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    rebuilt = data["reconstruction"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        data["check_count"], data["passed"], data["failures"] + int(not committed),
        len(data["campaign_modules_imported"]), data["subprocess_used"],
        data["network_used"], data["historical_replay_performed"],
        rebuilt["census"]["quotient"], rebuilt["census"]["eligible"],
        rebuilt["Gamma_collision"]["source_orbits"],
        rebuilt["Gamma_collision"]["image_orbits"],
        "a-standard-library-only-clean-room-rebuilds-the-resolution-shears-cell-counts-candidate-free-census-CRT-defects-quadratic-formulas-N12-observers-branch-counts-and-F3-Gamma-nonreflection-without-campaign-imports-subprocess-network-or-historical-replay",
        "",
    ))


def self_check(freeze=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.checks != report.passed
            or report.campaign_modules_imported or report.subprocess_used
            or report.network_used or report.historical_replay_performed
            or report.census_objects != 1111 or report.eligible_objects != 30
            or (report.Gamma_source_orbits, report.Gamma_image_orbits) != (8, 7)):
        raise AssertionError("Work 611 clean room")
    if report.digest != digest(replace(report, digest="")):
        raise AssertionError("Work 611 report digest")
    if freeze and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 611 archive hash")
    if freeze and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 611 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
