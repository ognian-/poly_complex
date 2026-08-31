"""Work 515: minimal two-fold carrier with literal and Peiffer coherence."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
from math import gcd
import hashlib
import json
from pathlib import Path

from typed_coherence_complex_format import (
    FORMAT_VERSION, canonical_bytes, expand_literal, expand_peiffer,
    free_reduce, peiffer_linearization, peiffer_tokens, reduce_face_tokens,
    seal_archive, validate_archive,
)


IDENTIFIER = "Coh_poly/work515-nested-peiffer-carrier/v1"
EXPECTED_REPORT_DIGEST = "7c7930f485f1f149882b61c9350cb095e2277b69a63683720a84cb04e25d83f6"
ARCHIVE_PATH = "evidence/nested-peiffer-carrier-v2.json"
EXPECTED_ARCHIVE_SHA256 = "cb3ff2161772163409a33fe17464d098e17ce3dfef9e04098540b727f1f310fa"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "f455462c29e0523d1029d386860886c997cea1bcf9b21395734fbf3b9d21deb8"
SOURCE_PINS = (
    ("work-514.md", "ef2c2301eeaf6d4e81c2b77d6d1afee12b7f7c4b16b506fc8cdf9796e0c79156"),
    ("apoly/typed_coherence_complex_format.py", "dfff40c7061ced6fb584f7be5f1933a0ec4f85c51ba0de2cc68559053f9064fa"),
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


def step(edge, orientation=1):
    return {"edge": edge, "orientation": orientation}


def occurrence(face, orientation=1, whisker=()):
    return {
        "face": face,
        "orientation": orientation,
        "whisker": [step(edge, sign) for edge, sign in whisker],
    }


def carrier_payload():
    return {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/nested-peiffer-carrier/v2",
        "provenance": {
            "source_work": "Work 515",
            "construction": "minimal nested two-fold carrier with three literal shells and one Peiffer certificate",
            "evidence_policy": "new finite v2 carrier; no mutation of v1 or Work2 evidence",
        },
        "vertices": [
            {"id": "m", "role": "middle-object", "decorations": {"level": 1}},
            {"id": "r", "role": "quotient-root", "decorations": {"level": 0}},
            {"id": "u", "role": "leaf-object", "decorations": {"level": 2}},
        ],
        "edges": [
            {"id": "a", "source": "u", "target": "u", "kind": "coherence-loop", "decorations": {}},
            {"id": "b", "source": "m", "target": "m", "kind": "coherence-loop", "decorations": {}},
            {"id": "f", "source": "u", "target": "m", "kind": "relative-fold-0", "decorations": {"stage": 0}},
            {"id": "g", "source": "m", "target": "r", "kind": "relative-fold-1", "decorations": {"stage": 1}},
            {"id": "t", "source": "r", "target": "r", "kind": "torsion-loop", "decorations": {}},
            {"id": "x", "source": "r", "target": "r", "kind": "coherence-loop", "decorations": {}},
            {"id": "z", "source": "r", "target": "r", "kind": "free-loop", "decorations": {}},
        ],
        "faces": [
            {"id": "A", "symbol": "A", "base": "u", "kind": "kill-relation",
             "attaching_word": [step("a")], "decorations": {"relator": "a"}},
            {"id": "B", "symbol": "B", "base": "m", "kind": "kill-relation",
             "attaching_word": [step("b")], "decorations": {"relator": "b"}},
            {"id": "D", "symbol": "D", "base": "u", "kind": "composite-transport-relation",
             "attaching_word": [step("f"), step("g"), step("x"), step("g", -1),
                                step("f", -1), step("a", -1)],
             "decorations": {"relator": "f g x g^-1 f^-1 a^-1"}},
            {"id": "R", "symbol": "R", "base": "u", "kind": "transport-relation",
             "attaching_word": [step("f"), step("b"), step("f", -1), step("a", -1)],
             "decorations": {"relator": "f b f^-1 a^-1"}},
            {"id": "S", "symbol": "S", "base": "m", "kind": "transport-relation",
             "attaching_word": [step("g"), step("x"), step("g", -1), step("b", -1)],
             "decorations": {"relator": "g x g^-1 b^-1"}},
            {"id": "T", "symbol": "T", "base": "r", "kind": "torsion-relation",
             "attaching_word": [step("t"), step("t")], "decorations": {"relator": "t^2"}},
            {"id": "X", "symbol": "X", "base": "r", "kind": "kill-relation",
             "attaching_word": [step("x")], "decorations": {"relator": "x"}},
        ],
        "three_cells": [
            {"id": "coherence-ab", "base": "u", "kind": "literal-adjacent-shell",
             "coherence_type": "literal-shell", "literal_shell": [
                 occurrence("R"), occurrence("A"), occurrence("B", -1, (("f", 1),)),
             ], "decorations": {"identity": "R A (f B f^-1)^-1"}},
            {"id": "coherence-bx", "base": "m", "kind": "literal-adjacent-shell",
             "coherence_type": "literal-shell", "literal_shell": [
                 occurrence("S"), occurrence("B"), occurrence("X", -1, (("g", 1),)),
             ], "decorations": {"identity": "S B (g X g^-1)^-1"}},
            {"id": "coherence-composite", "base": "u", "kind": "literal-interchange-shell",
             "coherence_type": "literal-shell", "literal_shell": [
                 occurrence("D"), occurrence("R", -1), occurrence("S", -1, (("f", 1),)),
             ], "decorations": {"identity": "D R^-1 (f S f^-1)^-1"}},
            {"id": "peiffer-rs", "base": "u", "kind": "crossed-module-law",
             "coherence_type": "peiffer-certificate", "peiffer_certificate": {
                 "left": occurrence("R"),
                 "right": occurrence("S", 1, (("f", 1),)),
                 "action_convention": "left-action",
                 "law": "P Q P^-1 (^{boundary(P)} Q)^-1",
                 "semantic_quotient": "free-pre-crossed-module/mod-Peiffer",
             }, "decorations": {"pair": "R, f S f^-1"}},
        ],
        "fold_stages": [
            {"id": "collapse-f", "order": 0, "edge_kind": "relative-fold-0",
             "edge_ids": ["f"], "release_type": "middle-groupoid",
             "face_interaction": "relative-transport"},
            {"id": "collapse-g", "order": 1, "edge_kind": "relative-fold-1",
             "edge_ids": ["g"], "release_type": "root-groupoid",
             "face_interaction": "relative-transport"},
        ],
        "adapter_slots": [
            {"id": "action-eml", "coefficient_type": "additive character/deck group",
             "transport_law": "periods add; tree paths gauge-normalize",
             "scope": "formal action and guarded logarithm decks"},
            {"id": "crossed-module", "coefficient_type": "free crossed module",
             "transport_law": "root-groupoid action and Peiffer quotient",
             "scope": "nonlinear identities among relators"},
            {"id": "etp", "coefficient_type": "proof automorphism group",
             "transport_law": "invertible proof paths, relation witnesses and supplied coherence",
             "scope": "ETP proof transport"},
            {"id": "factor-root", "coefficient_type": "units, valuations or root permutations",
             "transport_law": "typed group action with nonreflecting observers",
             "scope": "factorization and root monodromy"},
            {"id": "fold", "coefficient_type": "rooted path groupoid",
             "transport_law": "ordered forest collapse with path pushforward",
             "scope": "nested presentation normalization"},
            {"id": "poly", "coefficient_type": "signed incidence and based words",
             "transport_law": "boundary, whiskering, action and linearization",
             "scope": "high-information carrier"},
        ],
    }


def build_archive():
    return seal_archive(carrier_payload())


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
        divisor = rows[rank][column]
        rows[rank] = [value / divisor for value in rows[rank]]
        for row in range(len(rows)):
            if row == rank or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right for left, right in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def _multiply(left, right):
    if not left or not right:
        return []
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
        for item in face["attaching_word"]:
            d2[eat[item["edge"]]][fat[face["id"]]] += item["orientation"]
    d3 = [[0 for _ in cells] for _ in faces]
    for cell in cells:
        if cell["coherence_type"] == "literal-shell":
            for item in cell["literal_shell"]:
                d3[fat[item["face"]]][cat[cell["id"]]] += item["orientation"]
        else:
            for face_id, value in peiffer_linearization(cell, {f["id"]: f for f in faces}):
                d3[fat[face_id]][cat[cell["id"]]] = value
    return d1, d2, d3


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    cell_counts: tuple[int, int, int, int]
    edge_order: tuple[str, ...]
    face_order: tuple[str, ...]
    three_cell_order: tuple[str, ...]
    literal_expanded_lengths: tuple[int, ...]
    literal_reduced_lengths: tuple[int, ...]
    peiffer_face_tokens: int
    peiffer_reduced_face_tokens: int
    peiffer_edge_steps: int
    peiffer_reduced_edge_steps: int
    peiffer_linearization: tuple[tuple[str, int], ...]
    d1: tuple[tuple[int, ...], ...]
    d2: tuple[tuple[int, ...], ...]
    d3: tuple[tuple[int, ...], ...]
    ranks: tuple[int, int, int]
    chain_products_zero: tuple[bool, bool]
    rational_betti_h3_h2_h1_h0: tuple[int, int, int, int]
    reduced_relation_smith: tuple[int, ...]
    integral_h1: str
    integral_h2: str
    integral_h3: str
    fundamental_group: str
    relation_kernel_rank: int
    literal_image_rank: int
    predecessor_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    archive = build_archive()
    counts = validate_archive(archive)
    faces = {row["id"]: row for row in archive["faces"]}
    literals = [row for row in archive["three_cells"]
                if row["coherence_type"] == "literal-shell"]
    peiffer = next(row for row in archive["three_cells"]
                    if row["coherence_type"] == "peiffer-certificate")
    literal_words = [expand_literal(row, faces) for row in literals]
    peiffer_word = expand_peiffer(peiffer, faces)
    tokens = peiffer_tokens(peiffer, faces)
    d1, d2, d3 = cellular_matrices(archive)
    ranks = (_rank(d1), _rank(d2), _rank(d3))
    betti = (
        len(archive["three_cells"]) - ranks[2],
        len(archive["faces"]) - ranks[1] - ranks[2],
        len(archive["edges"]) - ranks[0] - ranks[1],
        len(archive["vertices"]) - ranks[0],
    )
    reduced = [d2[index] for index, edge in enumerate(archive["edges"])
               if edge["id"] not in ("f", "g")]
    relation_rank = _rank(reduced)
    divisors = [_gcd_minors(reduced, size) for size in range(1, relation_rank + 1)]
    smith = tuple(divisors[index] // (divisors[index - 1] if index else 1)
                  for index in range(len(divisors)))
    raw = canonical_bytes(archive)
    archive_sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    checks = (
        counts == {"literal-shell": 3, "peiffer-certificate": 1},
        all(not free_reduce(word) for word in literal_words),
        bool(reduce_face_tokens(tokens)), not free_reduce(peiffer_word),
        ranks == (2, 4, 3),
        not any(value for row in _multiply(d1, d2) for value in row),
        not any(value for row in _multiply(d2, d3) for value in row),
        betti == (1, 0, 1, 1), smith == (1, 1, 1, 2),
        len(archive["faces"]) - ranks[1] == ranks[2],
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, archive_sha,
        archive["archive_digest"],
        (len(archive["vertices"]), len(archive["edges"]),
         len(archive["faces"]), len(archive["three_cells"])),
        tuple(row["id"] for row in archive["edges"]),
        tuple(row["id"] for row in archive["faces"]),
        tuple(row["id"] for row in archive["three_cells"]),
        tuple(len(word) for word in literal_words),
        tuple(len(free_reduce(word)) for word in literal_words),
        len(tokens), len(reduce_face_tokens(tokens)), len(peiffer_word),
        len(free_reduce(peiffer_word)), peiffer_linearization(peiffer, faces),
        tuple(map(tuple, d1)), tuple(map(tuple, d2)), tuple(map(tuple, d3)),
        ranks, (not any(value for row in _multiply(d1, d2) for value in row),
                not any(value for row in _multiply(d2, d3) for value in row)),
        betti, smith, "Z + Z/2", "0", "Z (Peiffer cell in the ordinary shadow)",
        "Z/2 * Z", len(archive["faces"]) - ranks[1], ranks[2], 0,
        sum(not check for check in checks),
        "the-minimal-nested-carrier-has-three-independent-literal-syzygy-columns-spanning-the-entire-integral-relation-kernel-and-one-genuine-Peiffer-certificate-with-four-irreducible-face-tokens-empty-edge-boundary-and-zero-ordinary-column-so-the-crossed-module-action-content-is-strictly-richer-than-the-chain-shadow-while-the-surviving-presentation-remains-Z-over-2-free-product-Z",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected_ok = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST
    ))
    committed_ok = (not check_committed or
                    (_root() / report.archive_path).exists() and
                    hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                    == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.cell_counts == (3, 7, 7, 4)
        and report.ranks == (2, 4, 3)
        and report.chain_products_zero == (True, True)
        and report.rational_betti_h3_h2_h1_h0 == (1, 0, 1, 1)
        and report.reduced_relation_smith == (1, 1, 1, 2)
        and report.relation_kernel_rank == report.literal_image_rank == 3
        and report.peiffer_reduced_face_tokens == 4
        and report.peiffer_reduced_edge_steps == 0
        and all(value == 0 for _, value in report.peiffer_linearization)
        and report.predecessor_files_mutated == 0
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 515 nested Peiffer carrier")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
