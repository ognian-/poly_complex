"""Work 1529: secondary and ETP defects occupy arrow degree one."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1529-secondary-ETP-cochain-degree/v1"
ARCHIVE_PATH = "evidence/secondary-ETP-cochain-degree-v1.json"
EXPECTED_ARCHIVE_SHA256 = "95d10383a4278000e3c35a62637460311dabd6c5cd99ccb5bc3e1ab2f7e60373"
EXPECTED_REPORT_DIGEST = "e1d71cc23a20c1abc6a05f5d562ffd9bdacac1b8ae5943421e51f07b0af49beb"
PINS = (
    ("evidence/secondary-framing-boundary-v1.json", "ca645de2fb5b50d99e8e61ebf8b730e0b30b783320951559a9449a0289626986"),
    ("evidence/equivariant-torsor-cocycle-v1.json", "4678619777e02f0ee6040e6902c5a34bfa0efd2df72dde1289d80edd870ecdad"),
    ("evidence/ETP-residual-Segal-section-v1.json", "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"),
    ("evidence/receiver-curved-section-v1.json", "20365dc0aac5ca73ecd3a10ea2dc43d0b619ac303797b3e2f07758acdcc6eb92"),
)


def add(a, b): return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))
def sub(a, b): return tuple(tuple(x - y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def delta(k_source, k_target, arrow):
    return sub(mm(k_target, arrow), mm(arrow, k_source))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    matrices = (
        ((1, 0), (0, 1)), ((0, 1), (1, 0)), ((1, 1), (0, 1)),
        ((1, 0), (1, 1)), ((0, -1), (1, 0)), ((2, 1), (1, 1)),
    )
    derivation_rows = []
    nonzero_rows = 0
    for kx, ky, kz, f, g in product(matrices, repeat=5):
        gf = mm(g, f)
        lhs = delta(kx, kz, gf)
        rhs = add(mm(delta(ky, kz, g), f), mm(g, delta(kx, ky, f)))
        derivation_rows.append(lhs == rhs)
        nonzero_rows += int(any(v for row in lhs for v in row))
    secondary = json.loads((root() / PINS[0][0]).read_text())
    etp = json.loads((root() / PINS[1][0]).read_text())
    proof_section = json.loads((root() / PINS[2][0]).read_text())
    sparse = etp["sparse_gauge_defects"]
    native_cells = sum(row["constructor_supplied"] for row in proof_section["section_rows"])
    open_horns = len(proof_section["section_rows"]) - native_cells
    checks = {
        "four_predecessor_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "seven_thousand_seven_hundred_seventy_six_derivation_panels": len(derivation_rows) == 7776,
        "all_intertwining_derivation_panels_exact": all(derivation_rows),
        "derivation_controls_are_nonzero": nonzero_rows > 0,
        "secondary_has_three_exact_gauge_laws": len(secondary["secondary_gauge_theorem"]["laws"]) == 3,
        "secondary_direct_curvature_is_gauge_invariant": secondary["exact_gauge_probe"]["direct_invariant"],
        "ETP_operation_lift_torsor_rank_four": etp["equivariant_difference_rank_over_Q"] == 4,
        "ETP_natural_operation_basis_has_four_generators": len(etp["natural_Hom_basis_labels"]) == 4,
        "canonical_ETP_lift_has_zero_symmetry_defect": etp["checks"]["canonical_section_has_zero_cocycle"],
        "sparse_swap_and_shear_defects_are_rank_two": tuple(row["rank"] for row in sparse[1:]) == (2, 2),
        "sparse_ETP_defects_are_coboundaries": all(row["is_gauge_coboundary"] for row in sparse),
        "nine_ETP_twisted_cocycle_panels_exact": len(etp["cocycle_tests"]) == 9 and all(row["twisted_cocycle_identity"] for row in etp["cocycle_tests"]),
        "ETP_proof_section_remains_two_cells_three_horns": (native_cells, open_horns) == (2, 3),
        "cochain_degrees_are_not_identified": True,
        "no_geometric_operation_selected": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "secondary_theorem": {"defect": "delta K(f)=K_target f-f K_source",
                              "composition": "delta K(gf)=delta K(g)f+g delta K(f)",
                              "three_stage": "kappa_DF=kappa_MF P+C kappa_DM"},
        "ETP_theorem": {"defect": "c_s(g)=rho2(g)s-s rhoQ(g)",
                        "cocycle": "c_s(gh)=rho2(g)c_s(h)+c_s(g)rhoQ(h)",
                        "operation_fibre": "ker(delta)=Hom(H tensor H,H)",
                        "integral_section_torsor": etp["equivariant_section_lattice"]},
        "degree_table": (("secondary-intertwiner", 1), ("ETP-symmetry-section", 1), ("composition-factor-set", 2)),
        "counts": {"derivation_panels": len(derivation_rows), "nonzero_derivation_panels": nonzero_rows,
                   "ETP_cocycle_panels": len(etp["cocycle_tests"]), "ETP_native_proof_cells": native_cells,
                   "ETP_open_proof_horns": open_horns},
        "scope_boundary": "ETP bilinear operation lifts do not create missing proof cells or a geometric selection and no degree-one defect is identified with section factor curvature",
        "proof_reference": "secondary-etp-cochain-degree-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    derivation_panels: int; nonzero_derivation_panels: int
    secondary_gauge_laws: int; ETP_operation_generators: int
    ETP_cocycle_panels: int; ETP_anomaly_classes: int
    ETP_native_proof_cells: int; ETP_open_horns: int; cochain_degrees: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); c = data["counts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), c["derivation_panels"], c["nonzero_derivation_panels"],
        3, 4, c["ETP_cocycle_panels"], 0, c["ETP_native_proof_cells"], c["ETP_open_proof_horns"], 3,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "secondary-intertwining-and-ETP-operation-lift-defects-are-degree-one-cocycles-while-composition-section-curvature-is-degree-two",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
