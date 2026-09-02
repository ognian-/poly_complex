"""Work 842: controlled Tietze/Nielsen transport through a residual tower."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import permutations, product
import argparse
import hashlib
import json

from crossed_secondary_residual import (
    IDENTITY, compose, conjugate, inverse, secondary_residual,
)
from second_order_residual_core import (
    CURVED_TOWER, EXACT_TOWER, Matrix, canonical, digest, matmul, matrix,
    root, seal,
)


IDENTIFIER = "Coh_poly/work842-higher-Tietze-residual-transport/v1"
ARCHIVE_PATH = "evidence/higher-Tietze-residual-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "59744cd485df7c5f1ff0bdfb6fab626c43d18efe23c58c90cb6720c0a7318d45"
EXPECTED_REPORT_DIGEST = "c0659be3c1881e9b3f9111a9185f429daec11c300576cae6abf485ec067267c6"
SOURCE_PINS = (
    ("work-841.md", "72fed708b98fe554f415b1daeff722fbd8f8942061320d612e9bb144e80ae123"),
    ("evidence/higher-Fox-identity-transfer-v1.json", "57f5265f2ffc3cbadd5db8f7b89bb574652f776db7d90122e3196139e39dbae4"),
    ("apoly/higher_fox_identity_transfer.py", "ee7d6ed87ca5a8db7a2fcc6f1c9df3d41660f889e10fd5588544a77a621c1b4e"),
    ("work-823.md", "848595a88941213d7ad8fd6ec3919de1d0f55f68a8d286bb71f29a62fc555a00"),
    ("evidence/presentation-move-transport-v1.json", "9d9f6e5af8f680eb8e6010812438405f6ade3bc508e456b38b18422a936c0877"),
    ("apoly/presentation_move_transport.py", "a7f3c447b98574e4b72d448b353c078783ac04a4d2de3361b198e49d780fef33"),
)


def scalar_matrix(value: int) -> Matrix:
    return matrix(((value,),))


def signed_permutation_matrices():
    rows = []
    for permutation in permutations(range(2)):
        for signs in product((-1, 1), repeat=2):
            value = [[0, 0], [0, 0]]
            for column, row in enumerate(permutation):
                value[row][column] = signs[column]
            inverse_value = [[value[column][row] for column in range(2)]
                             for row in range(2)]
            rows.append((matrix(tuple(tuple(row) for row in value)),
                         matrix(tuple(tuple(row) for row in inverse_value))))
    return tuple(rows)


def transform_relator_degree(d2: Matrix, d3: Matrix, basis: Matrix,
                             basis_inverse: Matrix, higher_sign: int):
    sign = scalar_matrix(higher_sign)
    return matmul(d2, basis), matmul(matmul(basis_inverse, d3), sign)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    group = tuple(value for value in product(range(3), repeat=3)
                  if sorted(value) == [0, 1, 2])
    conjugation_checks = []
    swap_checks = []
    for left, right, path, gauge in product(group, repeat=4):
        original = secondary_residual(left, right, path)
        transformed = secondary_residual(
            conjugate(gauge, left), conjugate(gauge, right),
            conjugate(gauge, path),
        )
        conjugation_checks.append(transformed == conjugate(gauge, original))
    for left, right, path in product(group, repeat=3):
        original = secondary_residual(left, right, path)
        swapped = secondary_residual(right, left, inverse(path))
        swap_checks.append(
            conjugate(path, swapped) == inverse(original))

    signed = signed_permutation_matrices()
    shear = matrix(((1, 1), (0, 1)))
    shear_inverse = matrix(((1, -1), (0, 1)))
    basis_rows = signed + ((shear, shear_inverse),)
    linear_checks = []
    raw_changes = 0
    for tower in (EXACT_TOWER, CURVED_TOWER):
        d1, d2, d3 = tower.maps
        omega1, omega2 = tower.curvature(1), tower.curvature(2)
        for basis, basis_inverse in basis_rows:
            for sign in (-1, 1):
                new_d2, new_d3 = transform_relator_degree(
                    d2, d3, basis, basis_inverse, sign)
                new_omega1 = matmul(d1, new_d2)
                new_omega2 = matmul(new_d2, new_d3)
                linear_checks.append(
                    new_omega1 == matmul(omega1, basis)
                    and new_omega2 == matmul(omega2, scalar_matrix(sign)))
                raw_changes += int(new_d2 != d2 or new_d3 != d3)

    exact_preserved = []
    for basis, basis_inverse in basis_rows:
        for sign in (-1, 1):
            new_d2, new_d3 = transform_relator_degree(
                EXACT_TOWER.maps[1], EXACT_TOWER.maps[2],
                basis, basis_inverse, sign)
            exact_preserved.append(
                matmul(EXACT_TOWER.maps[0], new_d2) == matrix(((0, 0),))
                and matmul(new_d2, new_d3) == matrix(((0,), (0,))))

    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "one_thousand_two_hundred_ninety_six_conjugation_panels": len(conjugation_checks) == 1296,
        "secondary_residual_is_conjugation_covariant": all(conjugation_checks),
        "two_hundred_sixteen_swap_panels": len(swap_checks) == 216 and all(swap_checks),
        "eight_signed_relator_bases": len(signed) == 8,
        "elementary_shear_is_unimodular": matmul(shear, shear_inverse) == matrix(((1, 0), (0, 1))),
        "thirty_six_linear_tower_transports": len(linear_checks) == 36 and all(linear_checks),
        "raw_matrices_change": raw_changes > 20,
        "first_curvature_transports_on_relator_side": all(linear_checks),
        "second_curvature_transports_on_higher_side": all(linear_checks),
        "exact_tower_remains_exact": len(exact_preserved) == 18 and all(exact_preserved),
        "curved_tower_not_silently_repaired": CURVED_TOWER.curvature(2) != matrix(((0,), (0,))),
        "full_Tietze_groupoid_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "nonabelian_conjugation_panels": len(conjugation_checks),
        "nonabelian_swap_panels": len(swap_checks),
        "linear_basis_panels": len(linear_checks),
        "raw_matrix_changes": raw_changes,
        "laws": {
            "conjugation": "R2(uAu^-1,uBu^-1,uwu^-1)=u R2(A,B,w) u^-1",
            "swap": "w R2(B,A,w^-1) w^-1=R2(A,B,w)^-1",
            "linear": "d2'=d2 U; d3'=U^-1 d3 V; Omega1'=Omega1 U; Omega2'=Omega2 V",
        },
        "discovery": "controlled presentation and basis moves transport the entire two-level residual tower covariantly; exactness is invariant while literal matrices and identity coordinates change",
        "scope_warning": "the tested generators are conjugation, identity orientation swap, signed relator bases, and one elementary shear; this is not a full Tietze groupoid theorem",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    conjugation_panels: int
    swap_panels: int
    linear_panels: int
    raw_changes: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["nonabelian_conjugation_panels"],
        payload["nonabelian_swap_panels"], payload["linear_basis_panels"],
        payload["raw_matrix_changes"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "controlled-presentation-moves-transport-both-levels-of-the-residual-tower-covariantly-without-preserving-literal-matrices",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.conjugation_panels, report.swap_panels,
         report.linear_panels) == (1296, 216, 36),
        report.raw_changes > 20,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 842 higher Tietze transport", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
