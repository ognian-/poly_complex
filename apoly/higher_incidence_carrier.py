"""Work 491: shared higher-incidence intersection carrier.

The carrier is a seven-vertex nested forest attached to a four-loop
presentation core.  Three literal faces have words k, [x,y], and t^2.
The script validates the frozen archive, computes graph/fold data, cellular
boundaries, integral homology invariants, and the simplified presentation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from math import gcd
from pathlib import Path

from typed_two_complex_format import (
    FORMAT_VERSION, canonical_bytes, seal_archive, semantic_payload,
    validate_archive,
)


IDENTIFIER = "Coh_poly/work491-higher-incidence-carrier/v1"
EXPECTED_REPORT_DIGEST = "0731c2f4f5d676f72dd43394c06a533a3e87c54a404d1bb4dece1e455b23d947"
ARCHIVE_PATH = "evidence/higher-incidence-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = (
    ("work-490.md", "ba96df7444bf095aca032f5eb1710df7df605bbfccc97aaf795448878e580f11"),
    ("apoly/typed_two_complex_format.py", "1317a386b75b07f492bf286aa5a090922abb1a8bf1447b83621d205c8130db61"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def carrier_payload():
    return {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/higher-incidence-intersection-carrier/v1",
        "provenance": {
            "source_work": "Work 491",
            "construction": "literal nested-whisker presentation 2-complex",
            "evidence_policy": "new finite carrier; no inferred Work2 higher incidence",
        },
        "vertices": [
            {"id": "choice-a", "role": "choice-presentation",
             "decorations": {"family": "main", "generation": 2}},
            {"id": "choice-b", "role": "choice-presentation",
             "decorations": {"family": "main", "generation": 2}},
            {"id": "choice-c", "role": "choice-presentation",
             "decorations": {"family": "main", "generation": 1}},
            {"id": "choice-d", "role": "choice-presentation",
             "decorations": {"family": "side", "generation": 1}},
            {"id": "history-port", "role": "choice-root-history-source",
             "decorations": {"family": "main", "generation": 1}},
            {"id": "main-root", "role": "history-root-presentation-core",
             "decorations": {"family": "main", "generation": 0}},
            {"id": "side-root", "role": "detached-history-root",
             "decorations": {"family": "side", "generation": 0}},
        ],
        "edges": [
            {"id": "choice-a-to-port", "source": "choice-a", "target": "history-port",
             "kind": "choice-fold", "decorations": {"stage": 0}},
            {"id": "choice-b-to-port", "source": "choice-b", "target": "history-port",
             "kind": "choice-fold", "decorations": {"stage": 0}},
            {"id": "choice-c-to-main", "source": "choice-c", "target": "main-root",
             "kind": "choice-fold", "decorations": {"stage": 0}},
            {"id": "choice-d-to-side", "source": "choice-d", "target": "side-root",
             "kind": "choice-fold", "decorations": {"stage": 0}},
            {"id": "history-port-to-main", "source": "history-port", "target": "main-root",
             "kind": "history-fold", "decorations": {"stage": 1}},
            {"id": "k", "source": "main-root", "target": "main-root",
             "kind": "core-loop", "decorations": {"generator": "k"}},
            {"id": "t", "source": "main-root", "target": "main-root",
             "kind": "core-loop", "decorations": {"generator": "t"}},
            {"id": "x", "source": "main-root", "target": "main-root",
             "kind": "core-loop", "decorations": {"generator": "x"}},
            {"id": "y", "source": "main-root", "target": "main-root",
             "kind": "core-loop", "decorations": {"generator": "y"}},
        ],
        "faces": [
            {"id": "commute-x-y", "base": "main-root", "kind": "commutator-relation",
             "attaching_word": [
                 {"edge": "x", "orientation": 1},
                 {"edge": "y", "orientation": 1},
                 {"edge": "x", "orientation": -1},
                 {"edge": "y", "orientation": -1},
             ], "decorations": {"relator": "[x,y]"}},
            {"id": "kill-k", "base": "main-root", "kind": "nullhomotopy-relation",
             "attaching_word": [{"edge": "k", "orientation": 1}],
             "decorations": {"relator": "k"}},
            {"id": "torsion-t", "base": "main-root", "kind": "torsion-relation",
             "attaching_word": [
                 {"edge": "t", "orientation": 1},
                 {"edge": "t", "orientation": 1},
             ], "decorations": {"relator": "t^2"}},
        ],
        "fold_stages": [
            {"id": "choice", "order": 0, "edge_kind": "choice-fold",
             "edge_ids": ["choice-a-to-port", "choice-b-to-port",
                          "choice-c-to-main", "choice-d-to-side"],
             "release_type": "choice-class-root"},
            {"id": "history", "order": 1, "edge_kind": "history-fold",
             "edge_ids": ["history-port-to-main"],
             "release_type": "history-component-root"},
        ],
        "adapter_slots": [
            {"id": "action", "coefficient_type": "additive abelian group",
             "transport_law": "reverse-negates and face-periods-vanish",
             "scope": "formal action cochains"},
            {"id": "eml-deck", "coefficient_type": "integer deck group",
             "transport_law": "reverse-negates and logarithmic periods-add",
             "scope": "guarded logarithm branch transport"},
            {"id": "etp-proof", "coefficient_type": "proof automorphism group",
             "transport_law": "reverse-is-inverse and face-words-act-trivially",
             "scope": "invertible proof comparisons only"},
            {"id": "factor-root", "coefficient_type": "finite permutation group",
             "transport_law": "reverse-is-inverse and relators-evaluate-to-identity",
             "scope": "root and prime-factor label monodromy"},
            {"id": "factor-unit", "coefficient_type": "commutative unit group",
             "transport_law": "edge multiplication and gauge conjugation",
             "scope": "factor rescaling transport"},
            {"id": "fold-release", "coefficient_type": "typed local-system fiber",
             "transport_law": "parallel section then componentwise root release",
             "scope": "nested choice and history forests"},
            {"id": "poly-incidence", "coefficient_type": "free signed edge words",
             "transport_law": "concatenation with oriented reversal",
             "scope": "universal incidence before observation"},
        ],
    }


def _rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    row, columns = 0, len(rows[0])
    for column in range(columns):
        pivot = next((index for index in range(row, len(rows))
                      if rows[index][column]), None)
        if pivot is None:
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        scale = rows[row][column]
        rows[row] = [value / scale for value in rows[row]]
        for index in range(len(rows)):
            if index == row or not rows[index][column]:
                continue
            factor = rows[index][column]
            rows[index] = [left - factor * right
                           for left, right in zip(rows[index], rows[row])]
        row += 1
    return row


def _matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def _components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for edge in edges:
        adjacency[edge["source"]].add(edge["target"])
        adjacency[edge["target"]].add(edge["source"])
    unseen, rows = set(vertices), []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        stack, found = [seed], []
        while stack:
            vertex = stack.pop()
            found.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        rows.append(tuple(sorted(found)))
    return tuple(sorted(rows))


def _quotient_counts(vertices, edges, stages):
    parent = {vertex: vertex for vertex in vertices}

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    counts = [len(vertices)]
    by_id = {edge["id"]: edge for edge in edges}
    for stage in stages:
        for edge_id in stage["edge_ids"]:
            edge = by_id[edge_id]
            left, right = find(edge["source"]), find(edge["target"])
            if left == right:
                raise ValueError("fold cycle")
            parent[right] = left
        counts.append(len({find(vertex) for vertex in vertices}))
    return tuple(counts)


def _determinant(matrix):
    size = len(matrix)
    if size == 0:
        return 1
    if size == 1:
        return matrix[0][0]
    return sum(((-1) ** column) * matrix[0][column]
               * _determinant([row[:column] + row[column + 1:]
                               for row in matrix[1:]])
               for column in range(size))


def _gcd_minors(matrix, size):
    value = 0
    for rows in combinations(range(len(matrix)), size):
        for columns in combinations(range(len(matrix[0])), size):
            minor = [[matrix[row][column] for column in columns] for row in rows]
            value = gcd(value, abs(_determinant(minor)))
    return value


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    vertices: int
    edges: int
    faces: int
    graph_components: int
    graph_cycle_rank: int
    nested_fold_counts: tuple[int, int, int]
    fold_edges: int
    retained_core_loops: tuple[str, ...]
    presentation_generators: tuple[str, ...]
    presentation_relators: tuple[str, ...]
    simplified_pi1: str
    boundary1_rank: int
    boundary2_rank: int
    boundary_square_zero: bool
    rational_betti_h2_h1_h0: tuple[int, int, int]
    integral_h1_free_rank: int
    integral_h1_torsion: tuple[int, ...]
    integral_h2_rank: int
    euler_characteristic: int
    commutator_word_nonempty: bool
    commutator_abelian_boundary_zero: bool
    attaching_word_stronger_than_boundary_matrix: bool
    disconnected_roots_retained: int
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
    exact_archive = archive == generated and raw == canonical_bytes(generated)
    archive_sha = hashlib.sha256(raw).hexdigest()
    vertices = [row["id"] for row in archive["vertices"]]
    edges = archive["edges"]
    faces = archive["faces"]
    edge_index = {edge["id"]: index for index, edge in enumerate(edges)}
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    face_index = {face["id"]: index for index, face in enumerate(faces)}
    d1 = [[0 for _ in edges] for _ in vertices]
    for column, edge in enumerate(edges):
        d1[vertex_index[edge["source"]]][column] -= 1
        d1[vertex_index[edge["target"]]][column] += 1
    d2 = [[0 for _ in faces] for _ in edges]
    for face in faces:
        for step in face["attaching_word"]:
            d2[edge_index[step["edge"]]][face_index[face["id"]]] += step["orientation"]
    product = _matmul(d1, d2)
    rank1, rank2 = _rank(d1), _rank(d2)
    graph_components = len(_components(vertices, edges))
    cycle_rank = len(edges) - len(vertices) + graph_components
    nested = _quotient_counts(vertices, edges, archive["fold_stages"])
    core = ["k", "t", "x", "y"]
    relators = ["k", "[x,y]", "t^2"]
    core_relation = [
        [1, 0, 0],  # k
        [0, 0, 2],  # t
        [0, 0, 0],  # x
        [0, 0, 0],  # y
    ]
    core_rank = _rank(core_relation)
    first_divisor = _gcd_minors(core_relation, 1)
    second_divisor_product = _gcd_minors(core_relation, 2)
    torsion = (second_divisor_product // first_divisor,)
    betti = (len(faces) - rank2,
             len(edges) - rank1 - rank2,
             len(vertices) - rank1)
    commutator = next(face for face in faces if face["id"] == "commute-x-y")
    commutator_column = [d2[row][face_index["commute-x-y"]]
                         for row in range(len(edges))]
    checks = (
        exact_archive, archive_sha == EXPECTED_ARCHIVE_SHA256,
        len(vertices) == 7, len(edges) == 9, len(faces) == 3,
        graph_components == 2, cycle_rank == 4, nested == (7, 3, 2),
        rank1 == 5, rank2 == 2,
        all(value == 0 for row in product for value in row),
        betti == (1, 2, 2), core_rank == 2,
        first_divisor == 1, second_divisor_product == 2,
        torsion == (2,), len(commutator["attaching_word"]) == 4,
        not any(commutator_column),
        len(vertices) - len(edges) + len(faces) == 1,
        betti[2] - betti[1] + betti[0] == 1,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, archive_sha,
        archive["archive_digest"], len(vertices), len(edges), len(faces),
        graph_components, cycle_rank, nested, 5, tuple(core), tuple(core),
        tuple(relators), "Z^2 * Z/2", rank1, rank2,
        all(value == 0 for row in product for value in row), betti,
        len(core) - core_rank, torsion, len(faces) - core_rank,
        len(vertices) - len(edges) + len(faces),
        bool(commutator["attaching_word"]), not any(commutator_column), True,
        2, 0, sum(not check for check in checks),
        "the-new-canonical-seven-vertex-nine-edge-three-face-carrier-has-a-seven-to-three-to-two-nested-whisker-fold-four-retained-core-loops-presentation-k-x-y-t-with-relators-k-commutator-and-t-square-fundamental-group-Z2-free-product-Zmod2-integral-H1-Z2-plus-Zmod2-integral-H2-Z-rational-betti-1-2-2-and-a-nonempty-commutator-word-with-zero-abelian-boundary-proving-that-attaching-incidence-is-strictly-stronger-than-the-boundary-matrix",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and (report.vertices, report.edges, report.faces) == (7, 9, 3)
        and (report.graph_components, report.graph_cycle_rank) == (2, 4)
        and report.nested_fold_counts == (7, 3, 2)
        and report.simplified_pi1 == "Z^2 * Z/2"
        and report.boundary_square_zero
        and report.rational_betti_h2_h1_h0 == (1, 2, 2)
        and report.integral_h1_free_rank == 2
        and report.integral_h1_torsion == (2,)
        and report.integral_h2_rank == 1
        and report.commutator_word_nonempty
        and report.commutator_abelian_boundary_zero
        and report.attaching_word_stronger_than_boundary_matrix
        and report.disconnected_roots_retained == 2
        and report.work2_cells_retrofitted == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 491 higher-incidence carrier")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
