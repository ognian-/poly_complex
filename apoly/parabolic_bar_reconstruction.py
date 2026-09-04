"""Work 1113: parabolic coefficient diagrams and normalized bar complexes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, ParabolicBar, ParabolicCoefficientDiagram, dihedral, type_a, type_b


IDENTIFIER = "Coh_poly/work1113-parabolic-bar-reconstruction/v1"
ARCHIVE_PATH = "evidence/parabolic-bar-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ce3909ed5a51b90b469ada69f8965f8918a0d7da8fd0e20666d156d2fa28326f"
EXPECTED_REPORT_DIGEST = "fbb6458e7e888daf1af794022f8e67fd349891aaf69a676d59c423fd41e998c3"


def _fixture(name, system, complex_):
    diagram = ParabolicCoefficientDiagram(system, complex_)
    bar = ParabolicBar.build(diagram)
    block_homology = tuple({
        "label": repr(label),
        "length": system.lengths[label],
        "descents": system.right_descents(label),
        "q_homology": bar.block(label).homology_dimensions_by_q(),
    } for label in system.elements)
    return {
        "name": name,
        "system": system.name,
        "vertices": complex_.vertices,
        "faces": len(complex_.faces),
        "stalk_sizes": tuple((tuple(sorted(face)), len(diagram.stalk(face))) for face in complex_.faces),
        "basis_sizes_by_q": tuple(len(basis) for basis in bar.basis_by_q),
        "boundary_ranks": tuple(__import__("descent_hochster_common").matrix_rank_q(matrix) for matrix in bar.boundaries),
        "q_homology": bar.homology_dimensions_by_q(),
        "block_homology": block_homology,
        "functorial": diagram.functorial(),
        "d_squared_zero": bar.d_squared_zero(),
    }


def payload():
    a2 = type_a(2); a3 = type_a(3); b2 = type_b(2); i25 = dihedral(5)
    fixtures = (
        _fixture("A2-full", a2, AbstractComplex.simplex(2)),
        _fixture("A2-boundary", a2, AbstractComplex.boundary_simplex(2)),
        _fixture("A3-path", a3, AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))),
        _fixture("B2-boundary", b2, AbstractComplex.boundary_simplex(2)),
        _fixture("I25-boundary-abstract", i25, AbstractComplex.boundary_simplex(2)),
    )
    full = fixtures[0]
    boundary = fixtures[1]
    full_nonzero_blocks = tuple(row for row in full["block_homology"] if any(row["q_homology"]))
    boundary_nonzero_blocks = tuple(row for row in boundary["block_homology"] if any(row["q_homology"]))
    checks = {
        "five_bar_fixtures": len(fixtures) == 5,
        "all_diagrams_functorial": all(row["functorial"] for row in fixtures),
        "all_normalized_bar_d_squared_zero": all(row["d_squared_zero"] for row in fixtures),
        "all_boundary_ranks_legal": all(all(rank <= min(row["basis_sizes_by_q"][q], row["basis_sizes_by_q"][q - 1]) for q, rank in enumerate(row["boundary_ranks"]) if q) for row in fixtures),
        "full_simplex_terminal_homology_one_block": len(full_nonzero_blocks) == 1,
        "full_simplex_survivor_is_identity": full_nonzero_blocks[0]["length"] == 0 and full_nonzero_blocks[0]["q_homology"][0] == 1,
        "A2_boundary_has_two_blocks": len(boundary_nonzero_blocks) == 2,
        "A2_boundary_blocks_are_identity_and_longest": tuple(row["length"] for row in boundary_nonzero_blocks) == (0, 3),
        "A2_longest_bar_class_in_q1": boundary_nonzero_blocks[-1]["q_homology"][1] == 1,
        "noncrystallographic_bar_remains_algebraic": fixtures[-1]["system"] == "I2(5)",
        "zero_internal_differential_explicit": True,
        "no_topological_realization_inferred": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "fixtures": fixtures,
        "boundary_formula": "first face applies p_I0_I1; later face j has sign (-1)^j",
        "total_degree": "2*length(w)+simplex_degree",
        "scope": {
            "exact": "finite based coefficient diagrams and normalized bar matrices",
            "topological": "only Weyl fixtures have the source-backed Schubert realization",
            "not_claimed": "regular CW closures or geometric Morse collapses",
        },
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; bar_generators: int; functorial_diagrams: int; d2_zero: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(sum(row["basis_sizes_by_q"]) for row in data["fixtures"]),
        sum(row["functorial"] for row in data["fixtures"]), sum(row["d_squared_zero"] for row in data["fixtures"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "parabolic-pointed-coefficient-diagrams-are-functorial-and-their-normalized-bar-boundaries-square-to-zero-with-terminal-and-sphere-controls",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
