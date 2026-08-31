"""Work 540: the three-relator carrier with a rank-two identity module."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work540-rank-two-identity-carrier/v1"
EXPECTED_REPORT_DIGEST = "fdcda0cc3485aef11ddf41cec7d0bc3cc259360abdcbe72a23991a9323b26877"
ARCHIVE_PATH = "evidence/rank-two-identity-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1f830fda1249c2c32a409993534863f42d9126fdb3170f5ff7ba9462dc45c312"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "195d0e3f83e3a6e42eaabeb72c36e325d9a1b768ef770d69407f7afeb303e76d"
SOURCE_PINS = (
    ("work-539.md", "77f0aad32708925cccb732d968911d88c89ae9181d3b84d03c15181a2936208a"),
    ("apoly/typed_resolution_complex_format.py", "b184e37afaa9993c6e91e4dabfdeb305b25e92be2f59d7b36fc97f71bf7edbf9"),
)


def _root():
    return Path(__file__).resolve().parents[1]


FMT = runpy.run_path(str(Path(__file__).with_name("typed_resolution_complex_format.py")))


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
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


def build_archive():
    archive = FMT["sample_payload"]("open")
    archive["identifier"] = "Coh_poly/rank-two-identity-open-carrier/v4"
    for row, role in zip(archive["vertices"], ("leaf-object", "middle-object", "root-object")):
        row["role"] = role
    roles = {
        "f": "forest-stage", "g": "forest-stage", "h": "alternate-route",
        "x": "triplicated-relator-loop",
    }
    for edge in archive["edges"]:
        edge["role"] = roles[edge["id"]]
    for face, role in zip(archive["faces"],
                          ("leaf-relator", "middle-relator", "root-relator")):
        face["role"] = role
    return FMT["seal"](archive)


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
        for step in face["attaching_word"]:
            d2[edges[step["edge"]]][faces[face["id"]]] += step["orientation"]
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
    cell_counts_v0_v1_v2_v3_v4: tuple[int, int, int, int, int]
    edge_order: tuple[str, ...]
    face_order: tuple[str, ...]
    d1: tuple[tuple[int, ...], ...]
    d2: tuple[tuple[int, ...], ...]
    ranks_d1_d2: tuple[int, int]
    chain_product_zero: bool
    rational_h2_h1_h0: tuple[int, int, int]
    candidate_boundaries: tuple[tuple, ...]
    candidate_linearizations: tuple[tuple[int, ...], ...]
    identity_linearization_rank: int
    attached_three_cells: int
    attached_four_cells: int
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
    counts = FMT["validate"](archive)
    d1, d2 = cellular_matrices(archive)
    ranks = (_rank(d1), _rank(d2))
    chain_zero = not any(value for row in _multiply(d1, d2) for value in row)
    faces = {row["id"]: row for row in archive["faces"]}
    face_order = tuple(faces)
    boundaries = tuple(FMT["_candidate_boundary"](row, faces)
                       for row in archive["identity_candidates"])
    linearizations = tuple(tuple(FMT["_linearization"](row, face_order))
                           for row in archive["identity_candidates"])
    identity_rank = _rank(linearizations)
    betti = (len(faces) - ranks[1], len(archive["edges"]) - ranks[0] - ranks[1],
             len(archive["vertices"]) - ranks[0])
    raw = archive_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    checks = (
        counts == {"identity_rank": 2, "three_cells": 0, "null_fillers": 0,
                   "syzygies": 0, "four_cells": 0, "fold_routes": 3},
        ranks == (2, 1), chain_zero, betti == (2, 1, 1),
        boundaries == ((), ()),
        linearizations == ((1, -1, 0), (0, 1, -1)), identity_rank == 2,
        not archive["three_cells"] and not archive["four_cells"],
        all(not row["groupoid_inverted"] for row in archive["controls"]),
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        archive["archive_digest"],
        (len(archive["vertices"]), len(archive["edges"]), len(archive["faces"]),
         len(archive["three_cells"]), len(archive["four_cells"])),
        tuple(row["id"] for row in archive["edges"]),
        tuple(row["id"] for row in archive["faces"]), tuple(map(tuple, d1)),
        tuple(map(tuple, d2)), ranks, chain_zero, betti, boundaries,
        linearizations, identity_rank, len(archive["three_cells"]),
        len(archive["four_cells"]),
        sum(step["edge"] == "h" for face in archive["faces"]
            for step in face["attaching_word"]),
        "<x,z | A:x, B:x, C:x>", "Z generated by z",
        len(archive["controls"]),
        sum(row["groupoid_inverted"] for row in archive["controls"]),
        sum(not check for check in checks),
        "the-open-three-object-carrier-has-three-conjugate-copies-of-the-x-relator-two-independent-based-boundary-cancelling-candidates-with-face-vectors-one-minus-one-zero-and-zero-one-minus-one-and-an-independent-residual-deck-cycle-z-ordinary-cellular-h2-h1-h0-have-ranks-two-one-one-no-three-or-four-cell-is-inferred-and-the-directed-nonunit-control-remains-outside-the-groupoid-sector",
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
        and report.cell_counts_v0_v1_v2_v3_v4 == (3, 4, 3, 0, 0)
        and report.ranks_d1_d2 == (2, 1) and report.chain_product_zero
        and report.rational_h2_h1_h0 == (2, 1, 1)
        and report.candidate_boundaries == ((), ())
        and report.candidate_linearizations == ((1, -1, 0), (0, 1, -1))
        and report.identity_linearization_rank == 2
        and report.attached_three_cells == report.attached_four_cells == 0
        and report.residual_edge_occurrences_in_relators == 0
        and report.nonunit_controls == 1 and report.nonunit_controls_inverted == 0
        and report.digest == _digest(replace(report, digest=""))
        and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 540 rank-two identity carrier")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
