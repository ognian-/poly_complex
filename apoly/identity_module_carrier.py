"""Work 527: nested redundant-presentation carrier with a residual cycle."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from typed_identity_complex_format import (
    FORMAT_VERSION, candidate_linearization, expand_candidate, free_reduce,
    occurrence, seal, step, validate,
)


IDENTIFIER = "Coh_poly/work527-identity-module-carrier/v1"
EXPECTED_REPORT_DIGEST = "ce7ec37b0ba405a415498bf64151bca1f0447a6691dcfed1f9d5352f82b819e3"
ARCHIVE_PATH = "evidence/identity-module-carrier-v3.json"
EXPECTED_ARCHIVE_SHA256 = "cd12be5550f5eaa54530888004b0ca45c52e5ebaddfa6679ecbf8284441e83ab"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "9758e58998739829d99a6b7f1cf53268bb45f807a439953f283785f311d165fc"
SOURCE_PINS = (
    ("work-526.md", "f43876273f69a17faaa5eb2ac759ab0f0adea84f4bf73bfcfb64cbb517634e15"),
    ("apoly/typed_identity_complex_format.py", "6ebbc4a82bb9129560803f5e1ed99d0e5e7f4396fef9c3d0dc70a446997ae2f1"),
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
        "identifier": "Coh_poly/identity-module-open-carrier/v3",
        "vertices": [
            {"id": "u", "role": "leaf-object"},
            {"id": "m", "role": "middle-object"},
            {"id": "r", "role": "root-object"},
        ],
        "edges": [
            {"id": "f", "source": "u", "target": "m", "invertible": True,
             "kind": "forest-stage-0"},
            {"id": "g", "source": "m", "target": "r", "invertible": True,
             "kind": "forest-stage-1"},
            {"id": "h", "source": "u", "target": "r", "invertible": True,
             "kind": "alternate-route-residual-cycle"},
            {"id": "x", "source": "r", "target": "r", "invertible": True,
             "kind": "duplicated-relator-loop"},
        ],
        "faces": [
            {"id": "A", "base": "u", "kind": "duplicate-relator-leaf",
             "attaching_word": [step("f"), step("g"), step("x"),
                                step("g", -1), step("f", -1)]},
            {"id": "B", "base": "m", "kind": "duplicate-relator-middle",
             "attaching_word": [step("g"), step("x"), step("g", -1)]},
        ],
        "identity_candidates": [
            {"id": "Sigma", "base": "u", "attachment_state": "unfilled",
             "semantic_lane": "free-crossed-module-kernel",
             "identity_word": [occurrence("A"),
                               occurrence("B", -1, (("f", 1),))]},
        ],
        "structural_laws": [
            {"id": "Peiffer-Sigma-Sigma", "kind": "Peiffer-law",
             "attachment_state": "structural", "left_candidate": "Sigma",
             "right_candidate": "Sigma", "ordinary_linearization": "zero-by-law"},
        ],
        "three_cells": [],
        "fold_stages": [
            {"id": "collapse-f", "order": 0, "edge_ids": ["f"]},
            {"id": "collapse-g", "order": 1, "edge_ids": ["g"]},
        ],
        "controls": [
            {"id": "n", "kind": "directed-nonunit", "source": "m", "target": "r",
             "groupoid_inverted": False,
             "scope": "adjacent control excluded from CW/groupoid chains"},
        ],
    }


def build_archive():
    return seal(carrier_payload())


def archive_bytes():
    return (json.dumps(build_archive(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_archive():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(archive_bytes())


def _rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((row for row in range(rank, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        divisor = rows[rank][column]
        rows[rank] = [value / divisor for value in rows[rank]]
        for row in range(len(rows)):
            if row != rank and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [left - scale * right
                             for left, right in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def cellular_matrices(archive=None):
    archive = archive or build_archive()
    vertices = {row["id"]: index for index, row in enumerate(archive["vertices"])}
    edges = {row["id"]: index for index, row in enumerate(archive["edges"])}
    faces = {row["id"]: index for index, row in enumerate(archive["faces"])}
    d1 = [[0 for _ in edges] for _ in vertices]
    for column, edge in enumerate(archive["edges"]):
        d1[vertices[edge["source"]]][column] -= 1
        d1[vertices[edge["target"]]][column] += 1
    d2 = [[0 for _ in faces] for _ in edges]
    for face in archive["faces"]:
        for row in face["attaching_word"]:
            d2[edges[row["edge"]]][faces[face["id"]]] += row["orientation"]
    return d1, d2


def _multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    cell_counts_v0_v1_v2_v3: tuple[int, int, int, int]
    edge_order: tuple[str, ...]
    face_order: tuple[str, ...]
    d1: tuple[tuple[int, ...], ...]
    d2: tuple[tuple[int, ...], ...]
    ranks_d1_d2: tuple[int, int]
    chain_product_zero: bool
    rational_h2_h1_h0: tuple[int, int, int]
    candidate_reduced_boundary: tuple[tuple[str, int], ...]
    candidate_linearization: tuple[int, ...]
    candidate_attached_cells: int
    residual_edge_occurrences_in_relators: int
    root_presentation: str
    root_pi1: str
    nonunit_controls: int
    nonunit_controls_inverted: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    archive = build_archive()
    counts = validate(archive)
    d1, d2 = cellular_matrices(archive)
    ranks = (_rank(d1), _rank(d2))
    faces = {row["id"]: row for row in archive["faces"]}
    candidate = archive["identity_candidates"][0]
    boundary = free_reduce(expand_candidate(candidate, faces))
    linear = candidate_linearization(candidate, tuple(faces))
    betti = (len(faces) - ranks[1], len(archive["edges"]) - ranks[0] - ranks[1],
             len(archive["vertices"]) - ranks[0])
    raw = archive_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    chain_zero = not any(value for row in _multiply(d1, d2) for value in row)
    checks = (
        counts == {"candidates": 1, "structural_laws": 1, "fillers": 0, "folds": 2},
        ranks == (2, 1), chain_zero, betti == (1, 1, 1), not boundary,
        linear == (1, -1),
        sum(step_["edge"] == "h" for face in archive["faces"]
            for step_ in face["attaching_word"]) == 0,
        not archive["three_cells"],
        all(not row["groupoid_inverted"] for row in archive["controls"]),
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        archive["archive_digest"],
        (len(archive["vertices"]), len(archive["edges"]), len(archive["faces"]),
         len(archive["three_cells"])),
        tuple(row["id"] for row in archive["edges"]),
        tuple(row["id"] for row in archive["faces"]), tuple(map(tuple, d1)),
        tuple(map(tuple, d2)), ranks, chain_zero, betti, boundary, linear,
        len(archive["three_cells"]),
        sum(step_["edge"] == "h" for face in archive["faces"]
            for step_ in face["attaching_word"]),
        "<x,z | A:x, B:x>", "Z generated by z", len(archive["controls"]),
        sum(row["groupoid_inverted"] for row in archive["controls"]),
        sum(not check for check in checks),
        "the-open-three-object-carrier-has-an-ordered-two-edge-forest-an-alternate-edge-becoming-the-residual-root-loop-z-and-two-conjugate-copies-of-the-x-relator-at-different-bases-the-unfilled-Sigma-word-has-empty-based-boundary-nonzero-face-linearization-and-generates-the-one-dimensional-ordinary-relation-kernel-while-H1-is-the-independent-residual-cycle-and-the-directed-nonunit-remains-outside-the-groupoid-chain-sector",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST))
    committed = (not check_committed or
                 hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                 == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.cell_counts_v0_v1_v2_v3 == (3, 4, 2, 0)
        and report.ranks_d1_d2 == (2, 1) and report.chain_product_zero
        and report.rational_h2_h1_h0 == (1, 1, 1)
        and not report.candidate_reduced_boundary
        and report.candidate_linearization == (1, -1)
        and report.candidate_attached_cells == 0
        and report.residual_edge_occurrences_in_relators == 0
        and report.nonunit_controls == 1 and report.nonunit_controls_inverted == 0
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 527 identity-module carrier")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
