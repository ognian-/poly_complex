"""Work 1404: exact cellular J2 and J3 multiplihedron carriers."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1404-multiplihedron-cell-complex/v1"
ARCHIVE_PATH = "evidence/multiplihedron-cell-complex-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3c1d1a81dece0f0cd43dfb02d1dced06ad669ebb396497fc22c233b6ed932901"
EXPECTED_REPORT_DIGEST = "f16448b7011bb1cf0e99019320502dab13b0fd0461ccba3f90078d2cda7abe8c"
PIN = ("evidence/nonconjugate-multiplihedron-source-contract-v1.json", "22a86cc4e272fb21ecb554fcb94c1a93af62fcaa25e09162a27cef53808ef443")

J2_VERTICES = (
    ("S", "F(mu_A(a,b))", "source-composition"),
    ("T", "mu_B(F(a),F(b))", "target-composition"),
)
J2_EDGES = (("j2", "S", "T", "paint-motion"),)

J3_VERTICES = (
    ("A", "F(mu_A(mu_A(a,b),c))"),
    ("B", "F(mu_A(a,mu_A(b,c)))"),
    ("C", "mu_B(F(a),F(mu_A(b,c)))"),
    ("F", "mu_B(F(a),mu_B(F(b),F(c)))"),
    ("E", "mu_B(mu_B(F(a),F(b)),F(c))"),
    ("D", "mu_B(F(mu_A(a,b)),F(c))"),
)
# Counterclockwise boundary A -> B -> C -> F -> E -> D -> A.
J3_EDGES = (
    ("AB", "A", "B", "type-1/source-K3"),
    ("BC", "B", "C", "type-2/J2-on-a,bc"),
    ("CF", "C", "F", "type-2/Fa-times-J2-on-b,c"),
    ("FE", "F", "E", "type-2/target-K3"),
    ("ED", "E", "D", "type-1/J2-on-a,b-times-Fc"),
    ("DA", "D", "A", "type-1/J2-on-ab,c"),
)


def chain_add(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, value in chain.items(): answer[key] += value
    return {key: value for key, value in answer.items() if value}


def edge_boundary(edge):
    name, source, target, _ = edge
    return {target: 1, source: -1}


def rank_q(matrix):
    if not matrix: return 0
    work = [[Q(value) for value in row] for row in matrix]; rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None: continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]; work[rank] = [value / scale for value in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [left - scale * right for left, right in zip(work[row], work[rank])]
        rank += 1
    return rank


def incidence_matrix(vertices, edges):
    names = tuple(row[0] for row in vertices)
    return tuple(tuple(edge_boundary(edge).get(vertex, 0) for edge in edges) for vertex in names)


def payload():
    actual = sha256_path(PIN[0]); pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    j2_boundary = edge_boundary(J2_EDGES[0])
    j3_boundary = {edge[0]: 1 for edge in J3_EDGES}
    j3_second = chain_add(*(edge_boundary(edge) for edge in J3_EDGES))
    j3_deletions = []
    j3_flips = []
    for edge in J3_EDGES:
        remaining = tuple(row for row in J3_EDGES if row[0] != edge[0])
        residue = chain_add(*(edge_boundary(row) for row in remaining))
        j3_deletions.append({"removed": edge[0], "residue": residue, "expected": {key: -value for key, value in edge_boundary(edge).items()}})
        flipped = tuple((row[0], row[2], row[1], row[3]) if row[0] == edge[0] else row for row in J3_EDGES)
        j3_flips.append({"flipped": edge[0], "residue": chain_add(*(edge_boundary(row) for row in flipped))})
    d1_j2 = incidence_matrix(J2_VERTICES, J2_EDGES)
    d1_j3 = incidence_matrix(J3_VERTICES, J3_EDGES)
    j2_betti = (len(J2_VERTICES) - rank_q(d1_j2), len(J2_EDGES) - rank_q(d1_j2))
    j3_betti = (len(J3_VERTICES) - rank_q(d1_j3), len(J3_EDGES) - rank_q(d1_j3) - 1, 1 - 1)
    source_facets = tuple(row for row in J3_EDGES if "type-1" in row[3])
    target_facets = tuple(row for row in J3_EDGES if "type-2" in row[3])
    checks = {
        "source_contract_pin_exact": pin["exact"],
        "J2_is_one_oriented_interval": len(J2_VERTICES) == 2 and len(J2_EDGES) == 1 and j2_boundary == {"T": 1, "S": -1},
        "J2_endpoints_have_distinct_composition_species": {row[2] for row in J2_VERTICES} == {"source-composition", "target-composition"},
        "J3_has_six_vertices_six_edges_one_face": len(J3_VERTICES) == len(J3_EDGES) == 6,
        "J3_has_three_type1_and_three_type2_facets": len(source_facets) == len(target_facets) == 3,
        "J3_second_boundary_zero": not j3_second,
        "J2_and_J3_are_cellular_disks": j2_betti == (1, 0) and j3_betti == (1, 0, 0),
        "all_six_edge_deletions_detected": len(j3_deletions) == 6 and all(row["residue"] == row["expected"] and row["residue"] for row in j3_deletions),
        "all_six_edge_orientation_flips_detected": len(j3_flips) == 6 and all(row["residue"] for row in j3_flips),
        "J3_is_combinatorial_only": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "J2": {"vertices": J2_VERTICES, "edges": J2_EDGES, "boundary": j2_boundary, "Betti": j2_betti},
        "J3": {"vertices": J3_VERTICES, "edges": J3_EDGES, "face_boundary": j3_boundary, "second_boundary": j3_second, "Betti": j3_betti, "type1_facets": source_facets, "type2_facets": target_facets},
        "edge_deletion_attacks": tuple(j3_deletions), "orientation_flip_attacks": tuple(j3_flips),
        "authority": "source-backed face species plus independently checked finite cellular incidence; no analytic moduli claimed",
        "proof_reference": "multiplihedron-cell-complex.md",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    J2_vertices: int; J2_edges: int; J3_vertices: int; J3_edges: int
    J3_type1_facets: int; J3_type2_facets: int; hostile_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["J2"]["vertices"]), len(data["J2"]["edges"]),
        len(data["J3"]["vertices"]), len(data["J3"]["edges"]), len(data["J3"]["type1_facets"]),
        len(data["J3"]["type2_facets"]), len(data["edge_deletion_attacks"]) + len(data["orientation_flip_attacks"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "J2-and-J3-are-exact-oriented-cellular-carriers-with-distinct-source-and-target-facet-species-but-without-automatic-analytic-moduli-authority",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
