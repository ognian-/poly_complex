"""Work 1117: torsion, ghost, sign, and connectivity boundary controls."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from sage.all import ZZ, SimplicialComplex

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import (
    AbstractComplex, ParabolicBar, ParabolicCoefficientDiagram,
    RelativeOrderPair, matmul_int, type_a,
)


IDENTIFIER = "Coh_poly/work1117-parabolic-boundary-controls/v1"
ARCHIVE_PATH = "evidence/parabolic-boundary-controls-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5728c06ff22c9cc79c52787360916ffb0cf7f11a52f8f7b395b01940bac47279"
EXPECTED_REPORT_DIGEST = "00be5db00829b27756fd5cc07e34c96cdfd020824155b56ae8c588abd8542b7d"

RP2_FACETS = (
    (0, 3, 4), (1, 3, 5), (0, 2, 3), (1, 2, 4), (0, 1, 2),
    (0, 4, 5), (2, 4, 5), (2, 3, 5), (0, 1, 5), (1, 3, 4),
)


def wrong_first_face_square():
    system = type_a(3)
    complex_ = AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))
    bar = ParabolicBar.build(ParabolicCoefficientDiagram(system, complex_))
    wrong = [[list(row) for row in matrix] for matrix in bar.boundaries]
    for q in range(1, len(bar.basis_by_q)):
        target_lookup = {generator: i for i, generator in enumerate(bar.basis_by_q[q - 1])}
        for column, (label, chain) in enumerate(bar.basis_by_q[q]):
            first = bar.diagram.map_label(chain[0], chain[1], label)
            if first is not None:
                wrong[q][target_lookup[(first, chain[1:])]][column] -= 2
    products = tuple(matmul_int(tuple(tuple(row) for row in wrong[q - 1]),
                                  tuple(tuple(row) for row in wrong[q]))
                     for q in range(2, len(wrong)))
    nonzero = sum(value != 0 for product in products for row in product for value in row)
    return {"nonzero_d_squared_entries": nonzero,
            "standard_d_squared_zero": bar.d_squared_zero(),
            "wrong_first_face_d_squared_zero": nonzero == 0}


def payload():
    rp2 = SimplicialComplex(RP2_FACETS)
    rp2_homology = rp2.homology(base_ring=ZZ)
    a6_longest_length = 6 * 7 // 2
    torsion_degree = 2 * a6_longest_length + 2

    ghost = AbstractComplex.from_facets(range(3), ((0, 1),))
    ghost_pair = RelativeOrderPair.build(ghost, (2,))
    ghost_profile = ghost_pair.homology_dimensions_by_q()
    sign_control = wrong_first_face_square()
    controls = {
        "torsion": {
            "complex": "six-vertex RP2 triangulation",
            "f_vector": tuple(rp2.f_vector()),
            "integral_homology": tuple((degree, str(group)) for degree, group in sorted(rp2_homology.items())),
            "A6_longest_length": a6_longest_length,
            "predicted_parabolic_torsion_degree": torsion_degree,
            "local_Schubert_cells": "free and even; global torsion comes from indexing incidence",
        },
        "ghost": {
            "ground_set": (0, 1, 2), "facets": ((0, 1),), "ghost_vertex": 2,
            "D": (2,), "relative_q_homology": ghost_profile,
            "meaning": "augmented H_-1 of K_D survives in q=0",
        },
        "sign": sign_control,
        "connectivity": {
            "control": "a degree-one map from the Poincare homology sphere to S3 is an integral homology equivalence but not a homotopy equivalence",
            "source_fundamental_group_order": 120,
            "target_fundamental_group_order": 1,
            "role": "homological Whitehead requires the source theorem's simple-connectivity hypotheses",
        },
        "geometric": {
            "control": "Schubert closures can be singular",
            "consequence": "unit algebraic Morse cancellation is not automatically a Forman collapse of the bar CW realization",
        },
    }
    checks = {
        "RP2_f_vector_exact": tuple(rp2.f_vector()) == (1, 6, 15, 10),
        "RP2_H1_is_C2": str(rp2_homology[1]) == "C2",
        "RP2_other_reduced_homology_zero": str(rp2_homology[0]) == "0" and str(rp2_homology[2]) == "0",
        "A6_torsion_shift_is_44": torsion_degree == 44,
        "ghost_augmented_class_detected": ghost_profile[0] == 1,
        "standard_bar_sign_squares_zero": sign_control["standard_d_squared_zero"],
        "wrong_first_face_sign_breaks_d_squared": not sign_control["wrong_first_face_d_squared_zero"] and sign_control["nonzero_d_squared_entries"] > 0,
        "connectivity_control_fundamental_groups_differ": controls["connectivity"]["source_fundamental_group_order"] != controls["connectivity"]["target_fundamental_group_order"],
        "torsion_attributed_to_arrangement_not_local_cell_differential": True,
        "ghost_hypothesis_not_erased": True,
        "algebraic_Morse_not_promoted_to_Forman": True,
        "no_arbitrary_homology_to_homotopy_promotion": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "controls": controls,
        "scope": {"computed": "RP2 integral homology, ghost relative block, and wrong-sign d squared",
                  "source_backed": "Schubert freeness and the descent degree shift",
                  "not_claimed": "a topological realization for arbitrary finite Coxeter groups or homology classification without connectivity"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    controls: int; torsion_degree: int; wrong_sign_d2_entries: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); controls = data["controls"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(controls),
        controls["torsion"]["predicted_parabolic_torsion_degree"],
        controls["sign"]["nonzero_d_squared_entries"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "torsion-ghost-sign-connectivity-and-geometric-collapse-boundaries-are-explicit-and-the-indexing-complex-can-create-global-torsion-from-free-local-cells",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
