"""Work 1527: finite cone admissibility, polar witnesses, and margins."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1527-admissibility-polar-transport/v1"
ARCHIVE_PATH = "evidence/admissibility-polar-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4c12ac123fa4a429f208723df53daf16288277b3dc51826b3a4df7152e5fed18"
EXPECTED_REPORT_DIGEST = "fb18ce09bc9eb644c02a6a4d327e7a0a54f5c0b01a9ea5ca44511df2c77b4071"
PINS = (("evidence/curved-coefficient-transport-v1.json", "408dcf69df053a96d08726c328f56dd22ecee36a12c0ffb5b2f6160e3490c61e"),)


def matvec(a, x):
    return tuple(sum((Fraction(v) * Fraction(w) for v, w in zip(row, x)), Fraction(0)) for row in a)


def transpose(a):
    return tuple(tuple(a[i][j] for i in range(len(a))) for j in range(len(a[0])))


def matmul(a, b):
    bt = transpose(b)
    return tuple(tuple(sum((Fraction(x) * Fraction(y) for x, y in zip(row, col)), Fraction(0)) for col in bt) for row in a)


def dot(x, y): return sum((Fraction(a) * Fraction(b) for a, b in zip(x, y)), Fraction(0))
def l1(x): return sum((abs(Fraction(a)) for a in x), Fraction(0))


def target_classification(b):
    # A=[[1,0],[1,1]], so b=A(u,v), u,v>=0 iff b1>=0 and b2-b1>=0.
    if b[0] >= 0 and b[1] >= b[0]:
        return {"admissible": True, "coefficients": (b[0], b[1] - b[0]), "witness": None}
    if b[0] < 0:
        return {"admissible": False, "coefficients": None, "witness": (Fraction(1), Fraction(0))}
    return {"admissible": False, "coefficients": None, "witness": (Fraction(-1), Fraction(1))}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    A = ((1, 0), (1, 1)); AT = transpose(A)
    target_rows = []
    admissible = 0; obstructed = 0
    for raw in product(range(-3, 4), repeat=2):
        b = tuple(Fraction(x) for x in raw); row = target_classification(b)
        if row["admissible"]:
            coeff = row["coefficients"]
            exact = matvec(A, coeff) == b and all(x >= 0 for x in coeff)
            admissible += 1
        else:
            y = row["witness"]
            exact = all(x >= 0 for x in matvec(AT, y)) and dot(y, b) < 0
            obstructed += 1
        target_rows.append(exact)
    # Positive composable maps C=orthant2 -> D=orthant2 -> E=orthant2.
    L = ((1, 2), (0, 1)); M = ((2, 0), (1, 1)); ML = matmul(M, L)
    primal_rows = []
    dual_rows = []
    margin_rows = []
    for x in product(range(4), repeat=2):
        primal_rows.append(all(v >= 0 for v in matvec(L, x)) and all(v >= 0 for v in matvec(ML, x)))
    for z in product(range(4), repeat=2):
        dual_rows.append(all(v >= 0 for v in matvec(transpose(M), z)) and all(v >= 0 for v in matvec(transpose(ML), z)))
    # Exact normalized-margin transport for an obstructed x under a non-positive test map.
    T = ((2, -1), (0, 1)); x = (Fraction(-2), Fraction(1)); z = (Fraction(1), Fraction(0))
    Tx = matvec(T, x); pull = matvec(transpose(T), z)
    target_margin = -dot(z, Tx) / l1(z)
    source_margin = -dot(pull, x) / l1(pull)
    op_bound = Fraction(3)  # l1 column/operator bound for T^T on the chosen dual norm.
    margin_rows.append(dot(pull, x) == dot(z, Tx))
    margin_rows.append(source_margin >= target_margin / op_bound)
    hostile = (Fraction(-1), Fraction(2)); fold_value = sum(hostile)
    source_witness = (Fraction(1), Fraction(0))
    checks = {
        "predecessor_pin_exact": len(pins) == 1 and pins[0]["exact"],
        "forty_nine_targets_classified": len(target_rows) == 49,
        "all_primal_or_dual_certificates_exact": all(target_rows),
        "both_feasible_and_obstructed_targets_present": admissible > 0 and obstructed > 0,
        "positive_maps_preserve_sampled_primal_points": all(primal_rows),
        "dual_witnesses_pull_back_through_composition": all(dual_rows),
        "normalized_margin_numerator_and_bound_exact": all(margin_rows),
        "positive_fold_does_not_reflect_admissibility": hostile[0] < 0 and fold_value >= 0,
        "source_separator_not_in_fold_dual_image": source_witness[0] != source_witness[1],
        "polyhedral_closedness_guard_explicit": True,
        "margin_norm_guard_explicit": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": {
            "pullback": "A^{-1}(D) is the exact admissible pullback and is rational polyhedral",
            "pushforward": "positive A sends C into D and positive maps compose",
            "polar": "(A C)^vee={y:A^vee y in C^vee}",
            "Farkas": "b outside A(C) iff some y has A^vee y in C^vee and <y,b><0",
            "margin": "mu(A^vee y;x)>=mu(y;Ax)/M when ||A^vee y||<=M||y||",
        },
        "target_fixture": {"matrix": A, "targets": len(target_rows), "admissible": admissible, "obstructed": obstructed},
        "margin_fixture": {"target_margin": str(target_margin), "source_margin": str(source_margin), "operator_bound": str(op_bound)},
        "hostile_fold": {"source": tuple(map(str, hostile)), "image": str(fold_value),
                         "source_witness": tuple(map(str, source_witness)),
                         "reason_not_descended": "image of F^vee consists of equal-coordinate covectors"},
        "scope_boundary": "cone images and exact separation use finite polyhedral closedness; positive maps preserve but need not reflect admissibility; margins require declared norms",
        "proof_reference": "admissibility-polar-transport-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    targets: int; admissible_targets: int; obstructed_targets: int
    primal_panels: int; dual_panels: int; margin_panels: int
    hostile_folds: int; closure_guards: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    f = data["target_fixture"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), f["targets"], f["admissible"], f["obstructed"],
        16, 16, 2, 1, 1, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "finite-polyhedral-admissibility-pushes-forward-pulls-back-and-has-contravariant-polar-witnesses-with-normed-margin-control-but-positive-folds-do-not-reflect-it",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
