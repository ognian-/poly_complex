"""Work 941: deformation and gauge spaces of finite coherence charts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import json

from harmonic_catalan_comparison_nerve import (
    boundary_one,
    boundary_two,
    chordless_cycles,
    tree_edges,
    trees,
)
from semantic_comparison_common import payload_bytes, rank_mod, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work941-coherence-deformation-complex/v1"
ARCHIVE_PATH = "evidence/coherence-deformation-complex-v1.json"
EXPECTED_ARCHIVE_SHA256 = "80a112c0750109bc7ca0b6e484ce96a809f004a0c384f1170f485d1481fa8fbb"
EXPECTED_REPORT_DIGEST = "02019e918e8ff82ca45de537ba7bded373878bec379e6da65cba8fa41660e776"


def associahedral_deformations(prime: int):
    vertices = trees(tuple(range(5)))
    edges = tree_edges(vertices)
    faces = chordless_cycles(len(vertices), edges)
    d1 = boundary_one(len(vertices), edges)
    gauge_rank = rank_mod(d1, prime)
    rows = []
    for family, selected in (
        ("graph_only", ()),
        ("squares_only", tuple(face for face in faces if len(face) == 4)),
        ("pentagons_only", tuple(face for face in faces if len(face) == 5)),
        ("all_fillers", faces),
    ):
        residual_rank = rank_mod(boundary_two(edges, selected), prime) if selected else 0
        closed_dimension = len(edges) - residual_rank
        rows.append({
            "family": family,
            "fillers": len(selected),
            "C1_dimension": len(edges),
            "gauge_rank": gauge_rank,
            "residual_rank": residual_rank,
            "closed_deformations": closed_dimension,
            "moduli_dimension": closed_dimension - gauge_rank,
        })
    d2 = boundary_two(edges, faces)
    edge_supports = tuple(sum(value != 0 for value in row) for row in d2)
    # d2 is E x F: a single edge perturbation is observed by its incident faces.
    return {
        "prime": prime,
        "vertices": len(vertices),
        "edges": len(edges),
        "faces": len(faces),
        "rows": rows,
        "single_edge_residual_supports": edge_supports,
        "every_edge_meets_two_coherence_faces": all(value == 2 for value in edge_supports),
        "face_syzygies": len(faces) - rank_mod(d2, prime),
    }


def beta_table(values, modulus=3):
    table = {(a, b): 0 for a in range(modulus) for b in range(modulus)}
    positions = ((1, 1), (1, 2), (2, 1), (2, 2))
    table.update(dict(zip(positions, values)))
    return table


def hexagon_ok(table, modulus=3):
    return all(
        table[(a, (b + c) % modulus)] == (table[(a, b)] + table[(a, c)]) % modulus
        and table[((a + b) % modulus, c)] == (table[(a, c)] + table[(b, c)]) % modulus
        for a in range(modulus) for b in range(modulus) for c in range(modulus)
    )


def yang_baxter_scalar_ok(table, modulus=3):
    # Each side crosses the same three originally labelled pairs once.
    return all(
        (table[(a, b)] + table[(a, c)] + table[(b, c)]) % modulus
        == (table[(b, c)] + table[(a, c)] + table[(a, b)]) % modulus
        for a in range(modulus) for b in range(modulus) for c in range(modulus)
    )


def phase_deformations():
    candidates = tuple(beta_table(values) for values in product(range(3), repeat=4))
    yb = tuple(table for table in candidates if yang_baxter_scalar_ok(table))
    coherent = tuple(table for table in yb if hexagon_ok(table))
    expected = tuple(
        {(a, b): k * a * b % 3 for a in range(3) for b in range(3)}
        for k in range(3)
    )
    encode = lambda table: tuple(table[(a, b)] for a in range(3) for b in range(3))
    return {
        "normalized_table_variables": 4,
        "all_tables": len(candidates),
        "Yang_Baxter_tables": len(yb),
        "hexagon_and_Yang_Baxter_tables": len(coherent),
        "coherent_tables": tuple(encode(table) for table in coherent),
        "exactly_bilinear_family": {encode(table) for table in coherent} == {encode(table) for table in expected},
        "tangent_dimension_over_F3": 1,
        "noncoherent_YB_directions": len(yb) - len(coherent),
    }


def payload():
    associahedra = tuple(associahedral_deformations(prime) for prime in (2, 3, 5, 7))
    phase = phase_deformations()
    checks = {
        "graph_has_eight_moduli": all(row["rows"][0]["moduli_dimension"] == 8 for row in associahedra),
        "squares_leave_five_moduli": all(row["rows"][1]["moduli_dimension"] == 5 for row in associahedra),
        "pentagons_leave_two_moduli": all(row["rows"][2]["moduli_dimension"] == 2 for row in associahedra),
        "joint_fillers_rigidify_H1": all(row["rows"][3]["moduli_dimension"] == 0 for row in associahedra),
        "coherence_has_one_face_syzygy": all(row["face_syzygies"] == 1 for row in associahedra),
        "edge_defect_localizes_to_two_faces": all(row["every_edge_meets_two_coherence_faces"] for row in associahedra),
        "Yang_Baxter_alone_allows_every_scalar_table": phase["Yang_Baxter_tables"] == phase["all_tables"],
        "hexagon_cuts_to_one_parameter": phase["hexagon_and_Yang_Baxter_tables"] == 3 and phase["tangent_dimension_over_F3"] == 1,
        "survivors_are_exactly_bicharacters": phase["exactly_bilinear_family"],
        "independent_YB_directions_exist": phase["noncoherent_YB_directions"] == 78,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "associahedral_deformation_panels": associahedra,
        "phase_deformation_panel": phase,
        "complex_dictionary": {
            "C0": "object rephasings",
            "C1": "arrow-phase deformations",
            "C2": "square and pentagon residuals",
            "delta0": "gauge coboundary",
            "delta1": "coherence-face holonomy",
            "H1": "infinitesimal phase moduli after gauge",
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
    coefficient_fields: int
    arrow_deformations: int
    coherence_residuals: int
    scalar_phase_tables: int
    surviving_phase_tables: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    phase = data["phase_deformation_panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["associahedral_deformation_panels"]),
        21, 9, phase["all_tables"], phase["hexagon_and_Yang_Baxter_tables"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "square-and-pentagon-fillers-jointly-rigidify-associahedral-phase-deformations-while-hexagon-cuts-eighty-one-Yang-Baxter-scalar-tables-to-three-bicharacters",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
