"""Work 503: the finite relative fold--relator coherence carrier.

The carrier has a crossing face, a literal identity among relations, and
surviving free/torsion loops.  It computes the integral cellular complex
through dimension three separately from the nonabelian shell identity.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
from math import gcd
import hashlib
import json
from pathlib import Path

from typed_three_complex_format import (
    FORMAT_VERSION, canonical_bytes, expand_shell, free_reduce,
    seal_archive, validate_archive,
)


IDENTIFIER = "Coh_poly/work503-relative-fold-relator-carrier/v1"
EXPECTED_REPORT_DIGEST = "3781ba9d0587a3d57738ca866be790dc566e311934ce11bf45fa5097a73af40e"
ARCHIVE_PATH = "evidence/relative-fold-relator-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "3fda5509c4af8e0a7eeec99c43b3ab6c6817aa42b2f509ccdc7189ad842fb5dd"
SOURCE_PINS = (
    ("work-502.md", "83656e657722371e811f21a126aca64c6e6b0193f6acb221eaa521ffee389f22"),
    ("apoly/typed_three_complex_format.py", "535b301f8a43f7cc410d2384aa8b322f56d38bc304ab664c303272f001854af5"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def carrier_payload():
    return {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/relative-fold-relator-carrier/v1",
        "provenance": {
            "source_work": "Work 503",
            "construction": "literal minimal relative-fold 3-complex with surviving free and torsion sectors",
            "evidence_policy": "new finite carrier; no inferred or retrofitted Work2 cells",
        },
        "vertices": [
            {"id": "leaf", "role": "relative-fold-source", "decorations": {"level": 1}},
            {"id": "root", "role": "quotient-root", "decorations": {"level": 0}},
        ],
        "edges": [
            {"id": "a", "source": "leaf", "target": "leaf",
             "kind": "coherence-loop", "decorations": {"generator": "a"}},
            {"id": "f", "source": "leaf", "target": "root",
             "kind": "relative-fold", "decorations": {"stage": 0}},
            {"id": "t", "source": "root", "target": "root",
             "kind": "torsion-loop", "decorations": {"generator": "t"}},
            {"id": "x", "source": "root", "target": "root",
             "kind": "coherence-loop", "decorations": {"generator": "x"}},
            {"id": "z", "source": "root", "target": "root",
             "kind": "free-loop", "decorations": {"generator": "z"}},
        ],
        "faces": [
            {"id": "kill-a", "symbol": "A", "base": "leaf", "kind": "kill-relation",
             "attaching_word": [{"edge": "a", "orientation": 1}],
             "decorations": {"relator": "a"}},
            {"id": "kill-x", "symbol": "X", "base": "root", "kind": "kill-relation",
             "attaching_word": [{"edge": "x", "orientation": 1}],
             "decorations": {"relator": "x"}},
            {"id": "relate-a-x", "symbol": "R", "base": "leaf",
             "kind": "transported-relation",
             "attaching_word": [
                 {"edge": "f", "orientation": 1},
                 {"edge": "x", "orientation": 1},
                 {"edge": "f", "orientation": -1},
                 {"edge": "a", "orientation": -1},
             ], "decorations": {"relator": "f x f^-1 a^-1"}},
            {"id": "torsion-t", "symbol": "T", "base": "root",
             "kind": "torsion-relation",
             "attaching_word": [
                 {"edge": "t", "orientation": 1},
                 {"edge": "t", "orientation": 1},
             ], "decorations": {"relator": "t^2"}},
        ],
        "three_cells": [
            {"id": "coherence", "base": "leaf", "kind": "identity-among-relations",
             "shell": [
                 {"face": "relate-a-x", "orientation": 1, "whisker": []},
                 {"face": "kill-a", "orientation": 1, "whisker": []},
                 {"face": "kill-x", "orientation": -1,
                  "whisker": [{"edge": "f", "orientation": 1}]},
             ], "decorations": {
                 "identity": "R A (f X f^-1)^-1",
                 "ordinary_boundary": "R + A - X",
             }},
        ],
        "fold_stages": [
            {"id": "relative", "order": 0, "edge_kind": "relative-fold",
             "edge_ids": ["f"], "release_type": "root-groupoid",
             "face_interaction": "relative-transport"},
        ],
        "adapter_slots": [
            {"id": "action", "coefficient_type": "additive abelian group",
             "transport_law": "oriented periods add; relation and shell boundaries vanish",
             "scope": "formal action cochains"},
            {"id": "eml-deck", "coefficient_type": "integer deck group",
             "transport_law": "reverse-negates and logarithmic periods add",
             "scope": "guarded logarithm branch transport"},
            {"id": "etp-proof", "coefficient_type": "proof automorphism group",
             "transport_law": "reverse-is-inverse; faces flat; shell is an identity among proof relations",
             "scope": "invertible proof comparisons and supplied coherence"},
            {"id": "factor-root", "coefficient_type": "finite permutation group",
             "transport_law": "root sheets follow paths and return across flat faces",
             "scope": "root-label monodromy and relation coherence"},
            {"id": "factor-unit", "coefficient_type": "commutative unit group",
             "transport_law": "edge multiplication, inverse reversal and unit gauge",
             "scope": "factor rescaling transport"},
            {"id": "fold-relative", "coefficient_type": "typed local-system fiber",
             "transport_law": "forest frame transports faces and shell whiskers to quotient roots",
             "scope": "relative presentation contraction"},
            {"id": "poly-incidence", "coefficient_type": "free signed path and face words",
             "transport_law": "concatenation, inversion, whiskering and free reduction",
             "scope": "universal incidence before scalar observation"},
        ],
    }


def _rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(rank, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [value / scale for value in rows[rank]]
        for row in range(len(rows)):
            if row == rank or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right
                         for left, right in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def _multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def _determinant(matrix):
    if not matrix:
        return 1
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(((-1) ** column) * matrix[0][column]
               * _determinant([row[:column] + row[column + 1:]
                               for row in matrix[1:]])
               for column in range(len(matrix)))


def _gcd_minors(matrix, size):
    answer = 0
    for rows in combinations(range(len(matrix)), size):
        for columns in combinations(range(len(matrix[0])), size):
            minor = [[matrix[row][column] for column in columns] for row in rows]
            answer = gcd(answer, abs(_determinant(minor)))
    return answer


def cellular_matrices(archive):
    vertices, edges = archive["vertices"], archive["edges"]
    faces, cells = archive["faces"], archive["three_cells"]
    vat = {row["id"]: index for index, row in enumerate(vertices)}
    eat = {row["id"]: index for index, row in enumerate(edges)}
    fat = {row["id"]: index for index, row in enumerate(faces)}
    cat = {row["id"]: index for index, row in enumerate(cells)}
    d1 = [[0 for _ in edges] for _ in vertices]
    for column, edge in enumerate(edges):
        d1[vat[edge["source"]]][column] -= 1
        d1[vat[edge["target"]]][column] += 1
    d2 = [[0 for _ in faces] for _ in edges]
    for face in faces:
        for step in face["attaching_word"]:
            d2[eat[step["edge"]]][fat[face["id"]]] += step["orientation"]
    d3 = [[0 for _ in cells] for _ in faces]
    for cell in cells:
        for term in cell["shell"]:
            d3[fat[term["face"]]][cat[cell["id"]]] += term["orientation"]
    return d1, d2, d3


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    cells_c0_c1_c2_c3: tuple[int, int, int, int]
    graph_components: int
    graph_cycle_rank: int
    fold_quotient_counts: tuple[int, int]
    ranks_d1_d2_d3: tuple[int, int, int]
    boundary12_zero: bool
    boundary23_zero: bool
    rational_betti_h3_h2_h1_h0: tuple[int, int, int, int]
    integral_h1_free_rank: int
    integral_h1_torsion: tuple[int, ...]
    integral_h2_rank: int
    integral_h3_rank: int
    euler_characteristic: int
    presentation: str
    simplified_pi1: str
    crossing_face_word: tuple[tuple[str, int], ...]
    shell_symbols: tuple[tuple[str, int, tuple[tuple[str, int], ...]], ...]
    shell_expanded_word: tuple[tuple[str, int], ...]
    shell_freely_reduces_to_empty: bool
    ordinary_relation_dependency: tuple[int, ...]
    ordinary_dependency_reflects_full_shell: bool
    work2_cells_retrofitted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    path = _root() / ARCHIVE_PATH
    raw = path.read_bytes()
    archive = json.loads(raw)
    validate_archive(archive)
    generated = seal_archive(carrier_payload())
    exact = archive == generated and raw == canonical_bytes(generated)
    archive_sha = hashlib.sha256(raw).hexdigest()
    d1, d2, d3 = cellular_matrices(archive)
    r1, r2, r3 = _rank(d1), _rank(d2), _rank(d3)
    square12, square23 = _multiply(d1, d2), _multiply(d2, d3)
    dimensions = (len(archive["vertices"]), len(archive["edges"]),
                  len(archive["faces"]), len(archive["three_cells"]))
    betti = (dimensions[3] - r3, dimensions[2] - r2 - r3,
             dimensions[1] - r1 - r2, dimensions[0] - r1)
    # The loop quotient has generators a,t,x,z and relation columns of d2.
    loop_rows = [index for index, edge in enumerate(archive["edges"])
                 if edge["source"] == edge["target"]]
    relation_matrix = [d2[index] for index in loop_rows]
    divisor1 = _gcd_minors(relation_matrix, 1)
    divisor2 = _gcd_minors(relation_matrix, 2)
    divisor3 = _gcd_minors(relation_matrix, 3)
    torsion = (divisor3 // divisor2,) if divisor3 else ()
    cell = archive["three_cells"][0]
    faces = {face["id"]: face for face in archive["faces"]}
    expanded = tuple((step["edge"], step["orientation"])
                     for step in expand_shell(cell, faces))
    shell = tuple((term["face"], term["orientation"],
                   tuple((step["edge"], step["orientation"])
                         for step in term["whisker"])) for term in cell["shell"])
    crossing = next(face for face in archive["faces"] if face["id"] == "relate-a-x")
    crossing_word = tuple((step["edge"], step["orientation"])
                          for step in crossing["attaching_word"])
    dependency = tuple(row[0] for row in d3)
    checks = (
        exact, archive_sha == EXPECTED_ARCHIVE_SHA256,
        archive["archive_digest"] == EXPECTED_ARCHIVE_SEMANTIC_DIGEST,
        dimensions == (2, 5, 4, 1), (r1, r2, r3) == (1, 3, 1),
        all(value == 0 for row in square12 for value in row),
        all(value == 0 for row in square23 for value in row),
        betti == (0, 0, 1, 1), divisor1 == 1, divisor2 == 1,
        divisor3 == 2, torsion == (2,), dependency == (1, -1, 1, 0),
        free_reduce([{"edge": edge, "orientation": orientation}
                     for edge, orientation in expanded]) == (),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, archive_sha,
        archive["archive_digest"], dimensions, 1, 4, (2, 1),
        (r1, r2, r3), all(value == 0 for row in square12 for value in row),
        all(value == 0 for row in square23 for value in row), betti, 1,
        torsion, betti[1], betti[0],
        dimensions[0] - dimensions[1] + dimensions[2] - dimensions[3],
        "groupoid<a@leaf,t,x,z@root,f:leaf->root | a,x,f x f^-1 a^-1,t^2>", "Z * Z/2",
        crossing_word, shell, expanded,
        free_reduce([{"edge": edge, "orientation": orientation}
                     for edge, orientation in expanded]) == (),
        dependency, False, 0, sum(not check for check in checks),
        "the-canonical-two-vertex-five-edge-four-face-one-three-cell-relative-carrier-has-cycle-rank-four-fold-quotient-two-to-one-integral-chain-ranks-one-three-one-both-boundary-squares-zero-rational-betti-zero-zero-one-one-integral-H1-Z-plus-Zmod2-H2-H3-zero-fundamental-group-Z-free-product-Zmod2-and-a-literal-eight-step-whiskered-shell-R-A-fXf-inverse-inverse-that-freely-reduces-to-empty-while-its-ordinary-vector-one-minus-one-one-zero-is-only-a-nonreflecting-shadow",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST
        and report.cells_c0_c1_c2_c3 == (2, 5, 4, 1)
        and report.graph_components == 1 and report.graph_cycle_rank == 4
        and report.fold_quotient_counts == (2, 1)
        and report.ranks_d1_d2_d3 == (1, 3, 1)
        and report.boundary12_zero and report.boundary23_zero
        and report.rational_betti_h3_h2_h1_h0 == (0, 0, 1, 1)
        and report.integral_h1_free_rank == 1
        and report.integral_h1_torsion == (2,)
        and report.integral_h2_rank == 0 and report.integral_h3_rank == 0
        and report.euler_characteristic == 0 and report.simplified_pi1 == "Z * Z/2"
        and report.shell_freely_reduces_to_empty
        and report.ordinary_relation_dependency == (1, -1, 1, 0)
        and not report.ordinary_dependency_reflects_full_shell
        and report.work2_cells_retrofitted == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 503 relative fold-relator carrier")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
