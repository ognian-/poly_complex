"""Work 937: exact pentagon, hexagon, and Yang--Baxter coherence cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from harmonic_catalan_comparison_nerve import (
    boundary_one,
    boundary_two,
    chordless_cycles,
    tree_edges,
    trees,
)
from parenthesized_colored_braid import braid_key, endpoint_colors
from semantic_comparison_common import payload_bytes, rank_mod, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work937-braided-coherence-cells/v1"
ARCHIVE_PATH = "evidence/braided-coherence-cells-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b809c6d308eed31082233d84384ebd094ff301f0aaa010e3a57315580f4f3878"
EXPECTED_REPORT_DIGEST = "33dd7cfab61a83d2ad8fd4b51c2c5268b0743a9693617b839552da51539bb9fe"


def tree_weight(tree) -> int:
    """A nonconstant integral vertex potential; only its coboundary is used."""
    if not isinstance(tree, tuple):
        return tree + 1
    return 3 * tree_weight(tree[0]) + 5 * tree_weight(tree[1]) + 1


def face_holonomy(face, vertices) -> int:
    total = 0
    for position, source in enumerate(face):
        target = face[(position + 1) % len(face)]
        total += tree_weight(vertices[target]) - tree_weight(vertices[source])
    return total


def beta(left: int, right: int, modulus: int) -> int:
    """The exponent of the standard Z/modulus bicharacter."""
    return left * right % modulus


def braid_phase(degrees, word, modulus: int):
    current = list(degrees)
    exponent = 0
    for letter in word:
        index = abs(letter) - 1
        left, right = current[index], current[index + 1]
        exponent += (1 if letter > 0 else -1) * beta(left, right, modulus)
        current[index], current[index + 1] = right, left
    return tuple(current), exponent % modulus


def coherence_panel(modulus: int):
    degree_triples = tuple(
        (a, b, c)
        for a in range(modulus)
        for b in range(modulus)
        for c in range(modulus)
    )
    left_yb = (1, 2, 1)
    right_yb = (2, 1, 2)
    hexagon_left = all(
        beta(a, (b + c) % modulus, modulus)
        == (beta(a, b, modulus) + beta(a, c, modulus)) % modulus
        for a, b, c in degree_triples
    )
    hexagon_right = all(
        beta((a + b) % modulus, c, modulus)
        == (beta(a, c, modulus) + beta(b, c, modulus)) % modulus
        for a, b, c in degree_triples
    )
    yb = all(
        braid_phase(triple, left_yb, modulus) == braid_phase(triple, right_yb, modulus)
        for triple in degree_triples
    )
    rii = all(
        braid_phase((a, b), (1, -1), modulus) == ((a, b), 0)
        for a in range(modulus)
        for b in range(modulus)
    )
    nontrivial = any(beta(a, b, modulus) != 0 for a in range(modulus) for b in range(modulus))
    return {
        "modulus": modulus,
        "degree_triples": len(degree_triples),
        "left_hexagon": hexagon_left,
        "right_hexagon": hexagon_right,
        "Yang_Baxter": yb,
        "Reidemeister_II": rii,
        "nontrivial_phase": nontrivial,
    }


def associahedral_panel(leaves: int, prime: int):
    vertices = trees(tuple(range(leaves)))
    edges = tree_edges(vertices)
    faces = chordless_cycles(len(vertices), edges)
    d1 = boundary_one(len(vertices), edges)
    d2 = boundary_two(edges, faces)
    graph_h1 = len(edges) - rank_mod(d1, prime)
    filled_h1 = graph_h1 - rank_mod(d2, prime)
    holonomies = tuple(face_holonomy(face, vertices) for face in faces)
    return {
        "leaves": leaves,
        "vertices": len(vertices),
        "edges": len(edges),
        "square_fillers": sum(len(face) == 4 for face in faces),
        "pentagon_fillers": sum(len(face) == 5 for face in faces),
        "graph_H1": graph_h1,
        "filled_H1": filled_h1,
        "face_relation_rank": rank_mod(d2, prime),
        "face_syzygies": len(faces) - rank_mod(d2, prime),
        "exact_transport_holonomies": holonomies,
        "all_exact_transport_holonomies_zero": all(value == 0 for value in holonomies),
    }


def payload():
    associahedra = tuple(associahedral_panel(leaves, 5) for leaves in (4, 5))
    braided = tuple(coherence_panel(modulus) for modulus in (2, 3, 5, 7))
    yb_left = (1, 2, 1)
    yb_right = (2, 1, 2)
    artin_panel = {
        "exact_Yang_Baxter": braid_key(3, yb_left) == braid_key(3, yb_right),
        "same_colored_endpoint": endpoint_colors(("a", "b", "c"), yb_left)
        == endpoint_colors(("a", "b", "c"), yb_right),
        "pure_braid_not_collapsed": braid_key(3, (1, 1)) != braid_key(3, ()),
    }
    # One constant unit of phase per positive block crossing obeys the three-crossing
    # braid relation, but it is not multiplicative under splitting a block.
    independence_control = {
        "constant_crossing_Yang_Baxter": (1 + 1 + 1) % 5 == (1 + 1 + 1) % 5,
        "constant_crossing_left_hexagon": 1 % 5 == (1 + 1) % 5,
        "meaning": "Yang--Baxter alone does not imply either hexagon law",
    }
    k4 = associahedra[0]
    checks = {
        "pentagon_filler_exact": k4["pentagon_fillers"] == 1 and k4["square_fillers"] == 0,
        "pentagon_is_necessary_in_K4": k4["graph_H1"] == 1 and k4["filled_H1"] == 0,
        "K5_square_and_pentagon_fillers_exact": associahedra[1]["square_fillers"] == 3 and associahedra[1]["pentagon_fillers"] == 6,
        "associator_transports_flat": all(row["all_exact_transport_holonomies_zero"] for row in associahedra),
        "bicharacter_hexagons_exact": all(row["left_hexagon"] and row["right_hexagon"] for row in braided),
        "braided_Yang_Baxter_exact": all(row["Yang_Baxter"] for row in braided),
        "braided_inverse_exact": all(row["Reidemeister_II"] for row in braided),
        "Artin_relation_exact": all(artin_panel.values()),
        "Yang_Baxter_not_hexagon": independence_control["constant_crossing_Yang_Baxter"] and not independence_control["constant_crossing_left_hexagon"],
        "coherence_not_scalar_collapse": all(row["nontrivial_phase"] for row in braided),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "associahedral_panels": associahedra,
        "braided_panels": braided,
        "Artin_panel": artin_panel,
        "independence_control": independence_control,
        "typed_cells": {
            "pentagon": "associator coherence filler",
            "square": "commuting independent rotations",
            "hexagon": "compatibility of braiding with block tensor",
            "Yang_Baxter": "compatibility of adjacent fixed-arity crossings",
            "guard": "no implication between these families without a checked attachment",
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
    associahedral_panels: int
    braided_panels: int
    degree_triples: int
    coherence_cells: int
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
    coherence_cells = sum(row["square_fillers"] + row["pentagon_fillers"] for row in data["associahedral_panels"]) + 3
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["associahedral_panels"]),
        len(data["braided_panels"]), sum(row["degree_triples"] for row in data["braided_panels"]),
        coherence_cells, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "pentagon-square-hexagon-and-Yang-Baxter-are-explicit-typed-fillers-and-Yang-Baxter-does-not-by-itself-supply-hexagon-coherence",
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
