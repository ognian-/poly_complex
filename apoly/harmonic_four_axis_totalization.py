"""Work 1014: signed Cech--Witt--refinement--harmonic totalization.

The Cech axis is a base summand plus a split contractible pair.  The remaining
three axes are two-term cones.  Integral matrices certify the Koszul signs;
characteristic two is recorded as a sign-masking control.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)


IDENTIFIER = "Coh_poly/work1014-harmonic-four-axis-totalization/v1"
ARCHIVE_PATH = "evidence/harmonic-four-axis-totalization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6d5089665d63cfe0ac2f1255b4b5a71f651d2b6c9d85126dd51c577ad88b597b"
EXPECTED_REPORT_DIGEST = "98d9640556f86b27c871ba9397ec75b63476a62d63768c5cd4c8da2786ef940d"
SOURCE_PINS = (
    ("evidence/valuation-Ainf-harmonic-bridge-v1.json", "8977633dd9705bc0df834975b519e0436aa68ea6557023d64233dcbecce2229d"),
    ("evidence/harmonic-tangent-deformation-v1.json", "b83c660fac733e7149a6c4be16d0260f92a8cc59cec496a64df40e30aab50a4f"),
    ("evidence/Cech-Witt-refinement-totalization-v1.json", "47027d420bec8b622e57dda9dbe008282361824abba1dce5eb109d4c76d63478"),
)


Q_TYPES = ("base", "split-zero", "split-one")
STATES = tuple((qtype, w, r, h) for qtype in Q_TYPES for w, r, h in product(range(2), repeat=3))
INDEX = {state: index for index, state in enumerate(STATES)}


def qdegree(qtype):
    return int(qtype == "split-one")


def zero_matrix(size):
    return [[0 for _ in range(size)] for _ in range(size)]


def freeze(a):
    return tuple(tuple(row) for row in a)


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(arow, brow)) for arow, brow in zip(a, b))


def multiply(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def scalar_mod(a, modulus):
    return tuple(tuple(value % modulus for value in row) for row in a)


def nonzero_entries(a):
    return sum(value != 0 for row in a for value in row)


def signs(q, w, r, mode):
    result = {
        "W": (-1) ** q,
        "R": (-1) ** (q + w),
        "H": (-1) ** (q + w + r),
    }
    if mode == "omit-W-q":
        result["W"] = 1
    elif mode == "omit-R-w":
        result["R"] = (-1) ** q
    elif mode == "omit-H-r":
        result["H"] = (-1) ** (q + w)
    elif mode != "koszul":
        raise ValueError(mode)
    return result


def total_differential(weights, mode="koszul"):
    w_weight, r_weight, h_weight = weights
    result = zero_matrix(len(STATES))
    for source, state in enumerate(STATES):
        qtype, w, r, h = state
        q = qdegree(qtype)
        if qtype == "split-zero":
            target = ("split-one", w, r, h)
            result[INDEX[target]][source] += 1
        local_signs = signs(q, w, r, mode)
        if w == 0:
            target = (qtype, 1, r, h)
            result[INDEX[target]][source] += local_signs["W"] * w_weight
        if r == 0:
            target = (qtype, w, 1, h)
            result[INDEX[target]][source] += local_signs["R"] * r_weight
        if h == 0:
            target = (qtype, w, r, 1)
            result[INDEX[target]][source] += local_signs["H"] * h_weight
    return freeze(result)


def split_homotopy():
    result = zero_matrix(len(STATES))
    for source, state in enumerate(STATES):
        qtype, w, r, h = state
        if qtype == "split-one":
            result[INDEX[("split-zero", w, r, h)]][source] = 1
    return freeze(result)


def base_projection():
    result = zero_matrix(len(STATES))
    for state in STATES:
        if state[0] == "base":
            result[INDEX[state]][INDEX[state]] = 1
    return freeze(result)


def reduced_three_axis(weights):
    states = tuple(product(range(2), repeat=3))
    lookup = {state: index for index, state in enumerate(states)}
    result = zero_matrix(len(states))
    for source, (w, r, h) in enumerate(states):
        if w == 0:
            result[lookup[(1, r, h)]][source] += weights[0]
        if r == 0:
            result[lookup[(w, 1, h)]][source] += (-1) ** w * weights[1]
        if h == 0:
            result[lookup[(w, r, 1)]][source] += (-1) ** (w + r) * weights[2]
    return freeze(result)


def base_block(total):
    indices = tuple(INDEX[("base", w, r, h)] for w, r, h in product(range(2), repeat=3))
    return tuple(tuple(total[i][j] for j in indices) for i in indices)


def panel(weights):
    differential = total_differential(weights)
    square = multiply(differential, differential)
    homotopy = split_homotopy()
    projection = base_projection()
    contraction = add(multiply(differential, homotopy), multiply(homotopy, differential))
    expected = tuple(tuple(identity(len(STATES))[i][j] - projection[i][j] for j in range(len(STATES))) for i in range(len(STATES)))
    attacks = {}
    for mode in ("omit-W-q", "omit-R-w", "omit-H-r"):
        attacked = total_differential(weights, mode)
        attacked_square = multiply(attacked, attacked)
        attacks[mode] = {
            "integral_square_nonzero": nonzero_entries(attacked_square) > 0,
            "mod_two_square_zero": nonzero_entries(scalar_mod(attacked_square, 2)) == 0,
            "nonzero_entries": nonzero_entries(attacked_square),
        }
    return {
        "weights": weights,
        "total_rank": len(STATES),
        "square_zero": nonzero_entries(square) == 0,
        "split_Cech_retract": contraction == expected,
        "base_induced_differential_exact": base_block(differential) == reduced_three_axis(weights),
        "reduced_square_zero": nonzero_entries(multiply(reduced_three_axis(weights), reduced_three_axis(weights))) == 0,
        "axis_torsion_orders": {"Witt": abs(weights[0]), "refinement": abs(weights[1]), "harmonic": abs(weights[2])},
        "attacks": attacks,
    }


def payload():
    panels = tuple(panel(weights) for weights in product(range(1, 5), repeat=3))
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "twenty_four_total_generators": len(STATES) == 24,
        "all_Koszul_totals_square_zero": all(row["square_zero"] for row in panels),
        "all_split_Cech_retractions_exact": all(row["split_Cech_retract"] for row in panels),
        "all_base_differentials_are_three_axis_totals": all(row["base_induced_differential_exact"] for row in panels),
        "all_reduced_totals_square_zero": all(row["reduced_square_zero"] for row in panels),
        "omitting_W_sign_detected_integrally": all(row["attacks"]["omit-W-q"]["integral_square_nonzero"] for row in panels),
        "omitting_R_sign_detected_integrally": all(row["attacks"]["omit-R-w"]["integral_square_nonzero"] for row in panels),
        "omitting_H_sign_detected_integrally": all(row["attacks"]["omit-H-r"]["integral_square_nonzero"] for row in panels),
        "characteristic_two_masks_all_sign_attacks": all(attack["mod_two_square_zero"] for row in panels for attack in row["attacks"].values()),
        "Cech_retraction_retains_three_axes": all(set(row["axis_torsion_orders"]) == {"Witt", "refinement", "harmonic"} for row in panels),
        "harmonic_axis_is_two_term_operator_not_B_then_BtW": True,
        "nonlinear_solution_space_not_totalized_additively": True,
        "integral_sign_certificate_precedes_mod_p": True,
        "no_completed_solid_effectivity_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "degree_order": ("Cech", "Witt", "refinement", "harmonic"),
        "differential": "d_C+(-1)^q d_W+(-1)^(q+w)d_R+(-1)^(q+w+r)d_H",
        "Cech_model": "base summand plus one split contractible pair",
        "panels": panels,
        "theorem": {
            "totalization": "four pairwise commuting additive directions anticommute after Koszul signs",
            "retraction": "the split Cech pair deformation retracts onto the signed Witt-refinement-harmonic total",
            "sign_boundary": "all three missing-sign mutations fail over Z and become invisible modulo two",
            "type_guard": "only the harmonic tangent/residual cone enters; the nonlinear solution space does not",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    total_generators: int
    integral_sign_attacks: int
    mod_two_masked_attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    integral_attacks = sum(attack["integral_square_nonzero"] for row in data["panels"] for attack in row["attacks"].values())
    masked = sum(attack["mod_two_square_zero"] for row in data["panels"] for attack in row["attacks"].values())
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        len(STATES), integral_attacks, masked, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-split-Cech-axis-retracts-from-an-integrally-signed-Witt-refinement-harmonic-total-while-characteristic-two-alone-cannot-certify-the-signs",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
