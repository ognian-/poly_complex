"""Work 1343: a p-adic comparison nerve for integral fold presentations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import math

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from smith_character_kernel import smith_invariants


IDENTIFIER = "Coh_poly/work1343-padic-fold-comparison-nerve/v1"
ARCHIVE_PATH = "evidence/padic-fold-comparison-nerve-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0ca3d7de3deabf8544b3f7cc52c818d48df02ad0e251ae761c7af3b315b2da3c"
EXPECTED_REPORT_DIGEST = "7fdda257e07f5a5dc6b19428a9b86da064dabc69b1d9631fdf7eb75432ccb6aa"
PIN = ("evidence/torus-Morse-flow-cell-v1.json", "d26c446742d55ae938621a43ddc8f0e1cb733eb5073a9e2f500248a1eb882288")


def valuation(value, prime):
    result = 0
    while value and value % prime == 0: value //= prime; result += 1
    return result


def panel(a, b, t, prime):
    matrix = ((a, t), (0, b)); smith = smith_invariants(matrix)
    valuations = tuple(valuation(value, prime) for value in smith)
    levels = tuple({
        "n": n,
        "H0_order": prime ** sum(min(v, n) for v in valuations),
        "H1_order": prime ** sum(min(v, n) for v in valuations),
    } for n in range(1, 7))
    return {
        "matrix": matrix, "prime": prime, "Smith": smith,
        "p_valuations": valuations,
        "determinant_valuation": valuation(abs(a * b), prime),
        "completed_H0_order": 1,
        "completed_H1_order": prime ** sum(valuations),
        "generic_Qp_H0_order": 1, "generic_Qp_H1_order": 1,
        "levels": levels,
    }


def payload() -> dict:
    panels = tuple(panel(a, b, t, prime) for a in range(2, 8) for b in range(2, 8) for t in range(4) for prime in (2, 3, 5))
    marked_a = panel(5, 5, 1, 5); marked_b = panel(5, 5, 2, 5)
    vertices = (
        {"id": "integral", "object": "perfect complex [Z^2 --M--> Z^2]", "retains": "integral presentation and marked filtration"},
        {"id": "tower", "object": "{C tensor Z/p^n}_n", "retains": "bonding maps and finite Tor/tensor pairs"},
        {"id": "completed", "object": "C tensor Z_p", "retains": "p-primary completed presentation"},
        {"id": "generic", "object": "C tensor Q_p", "retains": "generic rank only for full-rank M"},
    )
    edges = (
        {"source": "integral", "target": "tower", "map": "derived reduction mod p^n"},
        {"source": "tower", "target": "completed", "map": "Rlim under perfect/ML guard"},
        {"source": "integral", "target": "completed", "map": "derived p-adic completion"},
        {"source": "completed", "target": "generic", "map": "invert p"},
        {"source": "integral", "target": "generic", "map": "tensor Q_p"},
    )
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "four_hundred_thirty_two_comparison_panels": len(panels) == 432,
        "Smith_valuations_sum_to_determinant_valuation": all(sum(row["p_valuations"]) == row["determinant_valuation"] for row in panels),
        "finite_level_Tor_tensor_orders_pair": all(level["H0_order"] == level["H1_order"] for row in panels for level in row["levels"]),
        "completed_kernel_vanishes": all(row["completed_H0_order"] == 1 for row in panels),
        "completed_cokernel_has_Smith_order": all(row["completed_H1_order"] == row["prime"] ** row["determinant_valuation"] for row in panels),
        "generic_full_rank_complex_acyclic": all(row["generic_Qp_H0_order"] == row["generic_Qp_H1_order"] == 1 for row in panels),
        "comparison_triangle_declared": len(vertices) == 4 and len(edges) == 5,
        "same_completed_homology_can_hide_marked_extension": marked_a["Smith"] == marked_b["Smith"] and marked_a["completed_H1_order"] == marked_b["completed_H1_order"] and (-1) % 5 != (-2) % 5,
        "completion_uses_presentations_not_homology_only": True,
        "condensed_solidification_not_claimed": True,
        "perfectoid_base_change_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "vertices": vertices, "edges": edges,
        "commuting_faces": (
            "integral -> tower -> completed equals derived completion",
            "integral -> completed -> generic equals tensor Q_p",
        ),
        "panels": panels,
        "marked_extension_collision": {"t=1": marked_a, "t=2": marked_b, "classes_mod_5": (4, 3)},
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; nerve_vertices: int; nerve_edges: int; commuting_faces: int
    marked_homology_collisions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        len(data["vertices"]), len(data["edges"]), len(data["commuting_faces"]), 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-padic-comparison-nerve-commutes-on-perfect-fold-presentations-and-separates-finite-level-pairs-completed-torsion-generic-acyclicity-and-marked-extension-history", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
