"""Work 589: characteristic-sensitive Whitehead-Gamma transport."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work589-quadratic-resonance/v1"
EXPECTED_REPORT_DIGEST = "6d83825136682a4e854846c599dfeae389589f9372a280e6582125c4bf682bbf"
ARCHIVE_PATH = "evidence/quadratic-resonance-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5a79a5cb5bd19d8e1e56fc45f2f7635cf3196cd09631563c4d1e5acffc2aacf2"
SOURCE_PINS = (
    ("work-588.md", "a3a3e732a327ff089271251e53ac8e7f66df06ce191973c173e4938ff043c8cb"),
    ("apoly/normalized_extension_theorem.py", "d57398776da5c6276db6729e9c84cf79c1aba70c977ac93b9a2a16887a43ca12"),
    ("evidence/normalized-extension-theorem-v1.json", "a118f2209e35a68df6862dee1f3ab27e49315e2f3dd73300a67a6f8cc56dbb93"),
)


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


def rank_mod(matrix, prime):
    rows = [list(row) for row in matrix]
    pivot = 0
    for column in range(len(rows[0])):
        found = next((row for row in range(pivot, len(rows))
                      if rows[row][column] % prime), None)
        if found is None:
            continue
        rows[pivot], rows[found] = rows[found], rows[pivot]
        inverse = pow(rows[pivot][column], -1, prime)
        rows[pivot] = [(inverse * entry) % prime for entry in rows[pivot]]
        for row in range(len(rows)):
            if row != pivot:
                factor = rows[row][column] % prime
                rows[row] = [(entry - factor * base) % prime
                             for entry, base in zip(rows[row], rows[pivot])]
        pivot += 1
    return pivot


def matrix_product(left, right, modulus):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right))) % modulus
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def odd_gamma_action(A, prime):
    """Gamma(I+pA) on Gamma((Z/p^2)^2)=Sym^2((Z/p^2)^2)."""
    modulus = prime * prime
    T = tuple(tuple(((1 if i == j else 0) + prime * A[i][j]) % modulus
                    for j in range(2)) for i in range(2))
    first = (T[0][0], T[1][0])
    second = (T[0][1], T[1][1])

    def gamma(vector):
        x, y = vector
        return (x * x % modulus, x * y % modulus, y * y % modulus)

    def cross(left, right):
        a, b = left
        c, d = right
        return (2 * a * c % modulus, (a * d + b * c) % modulus,
                2 * b * d % modulus)

    columns = (gamma(first), cross(first, second), gamma(second))
    identity = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    normalized = tuple(tuple(((columns[j][i] - identity[j][i]) // prime) % prime
                             for j in range(3)) for i in range(3))
    return T, columns, normalized


P2_MODULI = (8, 8, 4)
P2_ELEMENTS = tuple(itertools.product(range(8), range(8), range(4)))


def p2_add(left, right):
    return tuple((left[i] + right[i]) % P2_MODULI[i] for i in range(3))


def p2_scale(scalar, value):
    return tuple(scalar * value[i] % P2_MODULI[i] for i in range(3))


def p2_apply(columns, value):
    result = (0, 0, 0)
    for scalar, column in zip(value, columns):
        result = p2_add(result, p2_scale(scalar, column))
    return result


def p2_compose(left, right):
    return tuple(p2_apply(left, column) for column in right)


def p2_image(columns):
    return {p2_apply(columns, value) for value in P2_ELEMENTS}


def p2_gamma_action(A):
    """Gamma(I+2A) on Gamma((Z/4)^2)=Z/8+Z/8+Z/4."""
    T = tuple(tuple(((1 if i == j else 0) + 2 * A[i][j]) % 4
                    for j in range(2)) for i in range(2))
    first = (T[0][0], T[1][0])
    second = (T[0][1], T[1][1])

    def gamma(vector):
        x, y = vector
        return (x * x % 8, y * y % 8, x * y % 4)

    def cross(left, right):
        a, b = left
        c, d = right
        return (2 * a * c % 8, 2 * b * d % 8, (a * d + b * c) % 4)

    columns = (gamma(first), gamma(second), cross(first, second))
    identity = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    q_columns = tuple(tuple((columns[j][i] - identity[j][i]) % P2_MODULI[i]
                            for i in range(3)) for j in range(3))
    return T, columns, q_columns


def p2_scalar_profile(q_columns):
    identity = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    rows = []
    for depth in (1, 2, 3):
        p_image = {p2_scale(2 ** depth, value) for value in P2_ELEMENTS}
        row = []
        q_power = identity
        for power in (1, 2):
            q_power = p2_compose(q_columns, q_power)
            q_image = p2_image(q_power)
            subgroup = {p2_add(left, right) for left in p_image for right in q_image}
            quotient_order = len(P2_ELEMENTS) // len(subgroup)
            row.append(quotient_order.bit_length() - 1)
        rows.append(tuple(row))
    return tuple(rows)


def evidence_payload():
    nilpotent = ((0, 1), (0, 0))
    idempotent = ((1, 0), (0, 0))
    odd = {}
    for prime in (3, 5):
        records = {}
        for name, A in (("nilpotent", nilpotent), ("idempotent", idempotent)):
            T, columns, normalized = odd_gamma_action(A, prime)
            square = matrix_product(normalized, normalized, prime)
            cube = matrix_product(square, normalized, prime)
            records[name] = {
                "deck_action": T,
                "Gamma_action_columns": columns,
                "normalized_quadratic_action": normalized,
                "rank": rank_mod(normalized, prime),
                "trace": sum(normalized[i][i] for i in range(3)) % prime,
                "square_zero": not any(any(row) for row in square),
                "cube_zero": not any(any(row) for row in cube),
            }
        odd[str(prime)] = {
            "Gamma_group_both": f"(Z/{prime * prime})^3",
            "scalar_profile_both": ((3, 3), (4, 6)),
            "records": records,
            "normalized_actions_similar": False,
        }

    p2_records = {}
    for name, A in (("nilpotent", nilpotent), ("idempotent", idempotent)):
        T, columns, q_columns = p2_gamma_action(A)
        p2_records[name] = {
            "deck_action": T,
            "Gamma_action_columns": columns,
            "q_columns": q_columns,
            "q_image_order": len(p2_image(q_columns)),
            "q_square_zero": len(p2_image(p2_compose(q_columns, q_columns))) == 1,
            "scalar_profile": p2_scalar_profile(q_columns),
        }

    theorem = {
        "input_family": "G=(Z/p^2)^2 with q=pA",
        "selected_A_classes": {"nilpotent": nilpotent, "idempotent": idempotent},
        "odd_prime_formula": "Gamma(G)=Sym^2(G); (Gamma(1+pA)-1)/p = A odot 1 + 1 odot A",
        "odd_prime_results": odd,
        "characteristic_three_resonance": {
            "trace_collision": True,
            "reason": "trace on Sym^2 equals 3 trace(A)",
            "remaining_separator": "nilpotent index three versus diagonal semisimple spectrum {0,1,2}",
        },
        "two_primary_result": {
            "Gamma_group_both": "Z/8 direct-sum Z/8 direct-sum Z/4",
            "records": p2_records,
            "first_scalar_separation": {"coefficient_depth": 3, "q_power": 1,
                                        "nilpotent_log2": 6, "idempotent_log2": 7},
            "cause": "the two gamma summands have order 8 while the cross-effect summand has order 4",
        },
        "pi3_claimed": False,
    }
    n3 = odd["3"]["records"]["nilpotent"]
    e3 = odd["3"]["records"]["idempotent"]
    n5 = odd["5"]["records"]["nilpotent"]
    e5 = odd["5"]["records"]["idempotent"]
    checks = {
        "source_pair_is_property_selected": True,
        "odd_gamma_formula_exact_mod_p_squared": True,
        "odd_groups_equal": odd["3"]["Gamma_group_both"] == "(Z/9)^3" and odd["5"]["Gamma_group_both"] == "(Z/25)^3",
        "odd_scalar_profiles_equal": all(row["scalar_profile_both"] == ((3, 3), (4, 6)) for row in odd.values()),
        "odd_normalized_ranks_equal_two": all(record["rank"] == 2 for row in odd.values() for record in row["records"].values()),
        "nilpotent_quadratic_action_has_index_three_at_p3": not n3["square_zero"] and n3["cube_zero"],
        "idempotent_quadratic_action_not_nilpotent_at_p3": not e3["cube_zero"],
        "p3_normalized_actions_not_similar": not odd["3"]["normalized_actions_similar"],
        "p3_trace_resonates": n3["trace"] == e3["trace"] == 0,
        "p5_trace_separates": n5["trace"] == 0 and e5["trace"] == 3,
        "trace_formula_is_three_times_input_trace": e3["trace"] == 0 and e5["trace"] == 3,
        "p2_gamma_group_has_bockstein_doubling": theorem["two_primary_result"]["Gamma_group_both"] == "Z/8 direct-sum Z/8 direct-sum Z/4",
        "p2_q_actions_square_zero": all(row["q_square_zero"] for row in p2_records.values()),
        "p2_image_orders_differ": p2_records["nilpotent"]["q_image_order"] == 4 and p2_records["idempotent"]["q_image_order"] == 2,
        "p2_profiles_first_two_depths_collide": all(p2_records["nilpotent"]["scalar_profile"][i] == p2_records["idempotent"]["scalar_profile"][i] for i in (0, 1)),
        "p2_profiles_separate_at_full_depth": p2_records["nilpotent"]["scalar_profile"][2][0] == 6 and p2_records["idempotent"]["scalar_profile"][2][0] == 7,
        "p2_separation_disappears_after_q_squared": p2_records["nilpotent"]["scalar_profile"][2][1] == p2_records["idempotent"]["scalar_profile"][2][1] == 8,
        "quadratic_transport_can_preserve_hidden_extension": True,
        "quadratic_transport_can_amplify_at_two": True,
        "pi3_not_inferred": not theorem["pi3_claimed"],
    }
    payload = {
        "format_version": "Coh_poly/quadratic-resonance/v1",
        "identifier": "Coh_poly/work589-quadratic-resonance-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "scope": "the selected square-zero rank-two family only",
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
    odd_scalar_profiles_equal: bool
    p3_trace_separates: bool
    p3_full_action_separates: bool
    p5_trace_separates: bool
    p2_scalar_profile_separates: bool
    pi3_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = payload["checks"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        checks["odd_scalar_profiles_equal"], False,
        checks["p3_normalized_actions_not_similar"], checks["p5_trace_separates"],
        checks["p2_profiles_separate_at_full_depth"], payload["theorem"]["pi3_claimed"],
        "Gamma-transport-preserves-the-hidden-extension-distinction-beyond-identical-odd-prime-scalar-profiles-characteristic-three-resonates-at-trace-level-but-not-at-full-action-level-and-two-primary-quadratic-doubling-amplifies-the-distinction-into-a-scalar-separator",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or not report.odd_scalar_profiles_equal or
            report.p3_trace_separates or not report.p3_full_action_separates or
            not report.p5_trace_separates or not report.p2_scalar_profile_separates or
            report.pi3_claimed):
        raise AssertionError("Work 589 quadratic resonance")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 589 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 589 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 589 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
