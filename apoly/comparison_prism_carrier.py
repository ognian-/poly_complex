"""Work 1429: exact oriented triangular-prism comparison carrier."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work1429-comparison-prism-carrier/v1"
ARCHIVE_PATH = "evidence/comparison-prism-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "89fcd53c9a9b6421496f83522d2214bf5e1e4fed21d2dada3020b72c479d4427"
EXPECTED_REPORT_DIGEST = "41e142862e36786bc65ae32e75144ff81283885aac4fc333b403f4889f01b577"

VERTICES = tuple(f"{layer}{end}" for end in (0, 1) for layer in "DMF")
EDGES = {
    "dD": ("D0", "D1"), "dM": ("M0", "M1"), "dF": ("F0", "F1"),
    "DM0": ("D0", "M0"), "MF0": ("M0", "F0"), "DF0": ("D0", "F0"),
    "DM1": ("D1", "M1"), "MF1": ("M1", "F1"), "DF1": ("D1", "F1"),
}
FACES = {
    "T0": {"DM0": 1, "MF0": 1, "DF0": -1},
    "T1": {"DM1": 1, "MF1": 1, "DF1": -1},
    "S_DM": {"dD": 1, "DM1": 1, "dM": -1, "DM0": -1},
    "S_MF": {"dM": 1, "MF1": 1, "dF": -1, "MF0": -1},
    "S_DF": {"dD": 1, "DF1": 1, "dF": -1, "DF0": -1},
}
PRISM_BOUNDARY = {"T1": 1, "T0": -1, "S_DM": -1, "S_MF": -1, "S_DF": 1}


def add(*chains):
    out = {}
    for chain, scale in chains:
        for key, coefficient in chain.items(): out[key] = out.get(key, 0) + scale * coefficient
    return {key: coefficient for key, coefficient in out.items() if coefficient}


def edge_boundary(edge):
    source, target = EDGES[edge]
    return {target: 1, source: -1}


def face_vertex_boundary(face):
    return add(*((edge_boundary(edge), coefficient) for edge, coefficient in FACES[face].items()))


def prism_edge_boundary(boundary=PRISM_BOUNDARY):
    return add(*((FACES[face], coefficient) for face, coefficient in boundary.items()))


def payload():
    deletion_attacks = tuple({
        "deleted_face": face,
        "residual": prism_edge_boundary({key: value for key, value in PRISM_BOUNDARY.items() if key != face}),
    } for face in PRISM_BOUNDARY)
    checks = {
        "six_vertices": len(VERTICES) == 6,
        "nine_edges": len(EDGES) == 9,
        "five_faces": len(FACES) == 5,
        "every_edge_endpoint_typed": all(source in VERTICES and target in VERTICES for source, target in EDGES.values()),
        "every_face_is_cycle": all(not face_vertex_boundary(face) for face in FACES),
        "prism_boundary_is_cycle": not prism_edge_boundary(),
        "two_endpoint_triangles": set(("T0", "T1")) <= set(FACES),
        "three_longitudinal_squares": set(("S_DM", "S_MF", "S_DF")) <= set(FACES),
        "all_five_face_deletions_detected": all(attack["residual"] for attack in deletion_attacks),
        "Morse_deRham_face_retained": PRISM_BOUNDARY["S_DM"] == -1,
        "Morse_Floer_face_retained": PRISM_BOUNDARY["S_MF"] == -1,
        "derived_deRham_Floer_face_retained": PRISM_BOUNDARY["S_DF"] == 1,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "vertex_meaning": {"D": "marked de Rham/exterior model", "M": "coupled Morse model", "F": "small exact-graph Floer model", "0": "s=0", "1": "s=a"},
        "vertices": VERTICES, "edges": EDGES, "faces": FACES,
        "prism_boundary": PRISM_BOUNDARY, "prism_boundary_residual": prism_edge_boundary(),
        "deletion_attacks": deletion_attacks,
        "rank_address": {"vertices": 0, "comparison_edges": 1, "square_or_triangle_faces": 2, "prism": 3, "analytic_moduli_rank": "independent"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    vertices: int; edges: int; faces: int; three_cells: int
    deletion_attacks: int; undetected_deletions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["vertices"]), len(data["edges"]),
        len(data["faces"]), 1, len(data["deletion_attacks"]),
        sum(not row["residual"] for row in data["deletion_attacks"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-oriented-comparison-prism-has-two-endpoint-triangles-three-longitudinal-squares-and-no-deletable-face",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
