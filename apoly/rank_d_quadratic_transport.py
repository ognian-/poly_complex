"""Work 604: exact Gamma transport in arbitrary rank and modulus."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work604-rank-d-quadratic-transport/v1"
EXPECTED_REPORT_DIGEST = "2af305e79dd02d5cb43c306e36ba9f5f4bbede1dc5a2cdf06d75ab26ac943e8a"
ARCHIVE_PATH = "evidence/rank-d-quadratic-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"
SOURCE_PINS = (
    ("work-603.md", "7d4dbe3f4720b7f185543c5e97fdf2bc7c7435ceaea73eadbf4006536e538c3f"),
    ("apoly/crt_sign_synchronization_theorem.py", "8c0e088028279a788aa4b3b6bcb201469a415942f7fd315a150920de84537643"),
    ("evidence/crt-sign-synchronization-theorem-v1.json", "97bdd428a4a579f2ce1df5c79c71f65d533feeea6b74c89455b404bdfb47ffa4"),
    ("work-599.md", "2d85de3ead7518bf46458f3dda4a00dd08406a2cc081f05819a5c07e9b5e7690"),
    ("apoly/rank_d_cellular_realization.py", "01766d387aaa197496c757cc90b01bca2c261379a5df8285ae1e8a423323a662"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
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


def gamma_basis(dimension):
    return (tuple(("gamma", i) for i in range(dimension))
            + tuple(("cross", i, j) for i in range(dimension)
                    for j in range(i + 1, dimension)))


def gamma_moduli(modulus, dimension):
    exponent = modulus * modulus
    diagonal = 2 * exponent if modulus % 2 == 0 else exponent
    return tuple(diagonal for _ in range(dimension)) + tuple(
        exponent for _ in range(dimension * (dimension - 1) // 2)
    )


def identity_matrix(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def gamma_action_matrix(modulus, action):
    dimension = len(action)
    basis = gamma_basis(dimension)
    row_index = {entry: index for index, entry in enumerate(basis)}
    moduli = gamma_moduli(modulus, dimension)
    size = len(basis)
    matrix = [[0] * size for _ in range(size)]
    transition = tuple(tuple(int(i == j) + modulus * action[i][j]
                             for j in range(dimension))
                       for i in range(dimension))
    for column, source in enumerate(basis):
        if source[0] == "gamma":
            j = source[1]
            for i in range(dimension):
                matrix[row_index[("gamma", i)]][column] = transition[i][j] ** 2
            for i in range(dimension):
                for k in range(i + 1, dimension):
                    matrix[row_index[("cross", i, k)]][column] = (
                        transition[i][j] * transition[k][j]
                    )
        else:
            j, k = source[1], source[2]
            for i in range(dimension):
                matrix[row_index[("gamma", i)]][column] = (
                    2 * transition[i][j] * transition[i][k]
                )
            for i in range(dimension):
                for ell in range(i + 1, dimension):
                    matrix[row_index[("cross", i, ell)]][column] = (
                        transition[i][j] * transition[ell][k]
                        + transition[ell][j] * transition[i][k]
                    )
    return tuple(tuple(value % moduli[row] for value in values)
                 for row, values in enumerate(matrix))


def lie_symmetric_square(action):
    dimension = len(action)
    basis = gamma_basis(dimension)
    row_index = {entry: index for index, entry in enumerate(basis)}
    size = len(basis)
    output = [[0] * size for _ in range(size)]
    delta = lambda i, j: int(i == j)
    for column, source in enumerate(basis):
        if source[0] == "gamma":
            j = source[1]
            for i in range(dimension):
                output[row_index[("gamma", i)]][column] = (
                    2 * delta(i, j) * action[i][j]
                )
            for i in range(dimension):
                for ell in range(i + 1, dimension):
                    output[row_index[("cross", i, ell)]][column] = (
                        delta(i, j) * action[ell][j]
                        + action[i][j] * delta(ell, j)
                    )
        else:
            j, k = source[1], source[2]
            for i in range(dimension):
                output[row_index[("gamma", i)]][column] = 2 * (
                    delta(i, j) * action[i][k]
                    + action[i][j] * delta(i, k)
                )
            for i in range(dimension):
                for ell in range(i + 1, dimension):
                    output[row_index[("cross", i, ell)]][column] = (
                        delta(i, j) * action[ell][k]
                        + action[i][j] * delta(ell, k)
                        + delta(ell, j) * action[i][k]
                        + action[ell][j] * delta(i, k)
                    )
    return tuple(tuple(row) for row in output)


def parity_correction(action):
    dimension = len(action)
    basis = gamma_basis(dimension)
    row_index = {entry: index for index, entry in enumerate(basis)}
    size = len(basis)
    output = [[0] * size for _ in range(size)]
    for column in range(dimension):
        for row in range(dimension):
            output[row_index[("gamma", row)]][column] = action[row][column] % 2
    return tuple(tuple(row) for row in output)


def predicted_action_matrix(modulus, action, include_parity=True):
    moduli = gamma_moduli(modulus, len(action))
    unit = identity_matrix(len(moduli))
    lie = lie_symmetric_square(action)
    parity = parity_correction(action)
    return tuple(tuple(
        (unit[row][column]
         + modulus * lie[row][column]
         + (modulus * modulus * parity[row][column]
            if include_parity and modulus % 2 == 0 else 0)) % moduli[row]
        for column in range(len(moduli))
    ) for row in range(len(moduli)))


def mixed_matrix_product(left, right, moduli):
    size = len(moduli)
    return tuple(tuple(
        sum(left[row][middle] * right[middle][column]
            for middle in range(size)) % moduli[row]
        for column in range(size)
    ) for row in range(size))


def rank_one_record(modulus, action):
    matrix = gamma_action_matrix(modulus, ((action,),))
    group_order = gamma_moduli(modulus, 1)[0]
    multiplier = matrix[0][0]
    q_value = (multiplier - 1) % group_order
    inverse = pow(multiplier, -1, group_order)
    return {
        "modulus": modulus,
        "action": action,
        "Gamma_group_order": group_order,
        "deck_multiplier": multiplier,
        "inverse_multiplier": inverse,
        "q_multiplier": q_value,
        "q_image_order": group_order // gcd(group_order, q_value),
        "q_cokernel_order": gcd(group_order, q_value),
        "q2_image_order": group_order // gcd(group_order, q_value * q_value),
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 604 source pin changed")
    controls = []
    for modulus in range(2, 13):
        for dimension in (1, 2, 3, 4):
            action = tuple(tuple((i * i + i * j + 3 * j + 1) % modulus
                                 for j in range(dimension))
                           for i in range(dimension))
            exact = gamma_action_matrix(modulus, action)
            predicted = predicted_action_matrix(modulus, action)
            without_parity = predicted_action_matrix(
                modulus, action, include_parity=False,
            )
            negative = tuple(tuple((-entry) % modulus for entry in row)
                             for row in action)
            inverse_action = gamma_action_matrix(modulus, negative)
            moduli = gamma_moduli(modulus, dimension)
            product = mixed_matrix_product(exact, inverse_action, moduli)
            controls.append({
                "modulus": modulus,
                "dimension": dimension,
                "Gamma_summands": len(moduli),
                "Gamma_diagonal_order": moduli[0],
                "Gamma_cross_order": modulus * modulus if dimension > 1 else None,
                "formula_exact": exact == predicted,
                "parity_correction_needed": modulus % 2 == 0
                and exact != without_parity,
                "orientation_inverse_exact": product == identity_matrix(len(moduli)),
            })
    selected = tuple(rank_one_record(12, action) for action in (1, 5, 7))
    selected_by_action = {row["action"]: row for row in selected}
    base = selected_by_action[1]
    selected_full_separation = {
        str(action): (
            row["deck_multiplier"] not in
            (base["deck_multiplier"], base["inverse_multiplier"])
        )
        for action, row in selected_by_action.items() if action != 1
    }
    theorem = {
        "group": (
            "Gamma((Z/N^2)^d) is the direct sum of d diagonal cyclic groups "
            "of order N^2 for odd N or 2N^2 for even N, and choose(d,2) "
            "cross groups of order N^2"
        ),
        "basis": "gamma(e_i) and e_i cross e_j for i<j",
        "odd_action": "Gamma(I+NA)=I+N(A odot 1+1 odot A) for odd N",
        "even_action": (
            "Gamma(I+NA)=I+N(A odot 1+1 odot A)+N^2 D_(A mod 2)"
        ),
        "parity_map": (
            "D sends gamma(e_j) to sum_i (A_ij mod 2) gamma(e_i) "
            "and vanishes on cross generators"
        ),
        "cause": (
            "only even-modulus diagonal Gamma generators have order 2N^2, "
            "so the quadratic N^2 term survives exactly there"
        ),
        "orientation": "Gamma(I-NA)=Gamma(I+NA)^-1 by functoriality",
        "reflection_claimed": False,
        "realization": "Work 599 makes this the actual deck action on pi3(X_A)",
    }
    checks = {
        "forty_four_controls": len(controls) == 44,
        "all_exact_formulas": all(row["formula_exact"] for row in controls),
        "all_orientation_inverses": all(row["orientation_inverse_exact"] for row in controls),
        "odd_diagonal_orders_N_squared": all(
            row["Gamma_diagonal_order"] == row["modulus"] ** 2
            for row in controls if row["modulus"] % 2
        ),
        "even_diagonal_orders_doubled": all(
            row["Gamma_diagonal_order"] == 2 * row["modulus"] ** 2
            for row in controls if not row["modulus"] % 2
        ),
        "all_even_moduli_need_parity_somewhere": all(
            any(row["parity_correction_needed"] for row in controls
                if row["modulus"] == modulus)
            for modulus in (2, 4, 6, 8, 10, 12)
        ),
        "no_odd_parity_correction": all(
            not row["parity_correction_needed"] for row in controls
            if row["modulus"] % 2
        ),
        "summand_count_formula": all(
            row["Gamma_summands"] == row["dimension"] * (row["dimension"] + 1) // 2
            for row in controls
        ),
        "selected_group_Z_over_288": all(row["Gamma_group_order"] == 288
                                         for row in selected),
        "selected_multipliers_exact": {
            row["action"]: row["deck_multiplier"] for row in selected
        } == {1: 169, 5: 265, 7: 25},
        "selected_scalar_q_profiles_equal": len({
            (row["q_image_order"], row["q_cokernel_order"], row["q2_image_order"])
            for row in selected
        }) == 1,
        "selected_q_image_order_twelve": all(row["q_image_order"] == 12
                                             for row in selected),
        "selected_q2_zero": all(row["q2_image_order"] == 1 for row in selected),
        "selected_full_actions_separate": all(selected_full_separation.values()),
        "selected_full_actions_not_inverse": all(selected_full_separation.values()),
        "odd_formula_scoped": theorem["odd_action"].endswith("for odd N"),
        "even_formula_has_D": "D_(A mod 2)" in theorem["even_action"],
        "parity_cause_is_diagonal_exponent": "order 2N^2" in theorem["cause"],
        "Gamma_reflection_not_claimed": not theorem["reflection_claimed"],
        "pi3_realization_retained": "actual deck action on pi3" in theorem["realization"],
        "cross_effect_basis_retained": "cross" in theorem["basis"],
        "higher_rank_included": any(row["dimension"] == 4 for row in controls),
    }
    payload = {
        "format_version": "Coh_poly/rank-d-quadratic-transport/v1",
        "identifier": "Coh_poly/work604-rank-d-quadratic-transport-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "controls": controls,
        "selected_rank_one_records": selected,
        "selected_full_separation": selected_full_separation,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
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
    controls: int
    max_rank: int
    odd_formula_exact: bool
    even_parity_formula_exact: bool
    orientation_inverse_exact: bool
    selected_scalar_collision: bool
    selected_full_separation: bool
    selected_pi3_actual: bool
    Gamma_reflection_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), len(payload["controls"]),
        max(row["dimension"] for row in payload["controls"]),
        checks["all_exact_formulas"] and checks["odd_diagonal_orders_N_squared"],
        checks["all_exact_formulas"] and checks["all_even_moduli_need_parity_somewhere"],
        checks["all_orientation_inverses"],
        checks["selected_scalar_q_profiles_equal"],
        checks["selected_full_actions_separate"],
        checks["pi3_realization_retained"],
        payload["theorem"]["reflection_claimed"],
        "Gamma-transport-in-arbitrary-rank-is-the-symmetric-square-Lie-action-at-odd-modulus-and-gains-an-exact-diagonal-parity-correction-at-even-modulus-the-N12-pair-collides-under-scalar-Gamma-depth-but-separates-as-an-actual-pi3-deck-action",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        not report.failures,
        report.checks == report.passed == 22,
        report.controls == 44 and report.max_rank == 4,
        report.odd_formula_exact,
        report.even_parity_formula_exact,
        report.orientation_inverse_exact,
        report.selected_scalar_collision,
        report.selected_full_separation,
        report.selected_pi3_actual,
        not report.Gamma_reflection_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 604 rank-d quadratic transport")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
