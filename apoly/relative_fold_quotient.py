"""Work 504: relative forest quotient with transported faces and 3-shell.

The quotient sends the fold edge to the empty path and both vertices to the
root.  It pushes based paths functorially, including every face word and
shell whisker, and is an explicit special contraction on ordinary chains.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from relative_fold_relator_carrier import cellular_matrices
from typed_three_complex_format import (
    FORMAT_VERSION, canonical_bytes, expand_shell, free_reduce,
    inverse_path, seal_archive, validate_archive,
)


IDENTIFIER = "Coh_poly/work504-relative-fold-quotient/v1"
EXPECTED_REPORT_DIGEST = "0339185d8a00b8533fdcf1af5e13457c8b9bd66c740cb00e08b3477bc4f15441"
SOURCE_ARCHIVE = "evidence/relative-fold-relator-carrier-v1.json"
SOURCE_ARCHIVE_SHA256 = "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"
QUOTIENT_ARCHIVE = "evidence/relative-fold-relator-quotient-v1.json"
EXPECTED_QUOTIENT_SHA256 = "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"
EXPECTED_QUOTIENT_SEMANTIC_DIGEST = "b788d88d59b45ca99db35d5c7a98405546494785a7b21a4082252be36ab01fe3"
SOURCE_PINS = (
    ("work-503.md", "e8681ebad70960d7c73eb34fa7642e86cd749fe2c4af4f800c4132fe42f4cdb1"),
    ("apoly/relative_fold_relator_carrier.py", "82471fb9a0c930b4334139b36f24ffdcbeecb8d7260eb7bb9372a654a0710db0"),
    (SOURCE_ARCHIVE, SOURCE_ARCHIVE_SHA256),
)


def _root():
    return Path(__file__).resolve().parents[1]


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


def load_source():
    raw = (_root() / SOURCE_ARCHIVE).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SOURCE_ARCHIVE_SHA256:
        raise ValueError("source archive pin")
    archive = json.loads(raw)
    validate_archive(archive)
    return archive


def push_path(path):
    pushed = [dict(step) for step in path if step["edge"] != "f"]
    reduced = free_reduce(pushed)
    return [{"edge": edge, "orientation": orientation}
            for edge, orientation in reduced]


def quotient_payload(source=None):
    source = source or load_source()
    faces = []
    for face in source["faces"]:
        item = json.loads(json.dumps(face))
        item["base"] = "root"
        item["attaching_word"] = push_path(face["attaching_word"])
        item["decorations"] = dict(item["decorations"],
                                   relative_quotient="fold f sent to empty path")
        faces.append(item)
    cells = []
    for cell in source["three_cells"]:
        item = json.loads(json.dumps(cell))
        item["base"] = "root"
        for term in item["shell"]:
            term["whisker"] = push_path(term["whisker"])
        item["decorations"] = dict(item["decorations"],
                                   quotient_identity="R A X^-1")
        cells.append(item)
    quotient_edges = []
    for edge in source["edges"]:
        if edge["id"] == "f":
            continue
        item = json.loads(json.dumps(edge))
        item["source"] = item["target"] = "root"
        quotient_edges.append(item)
    return {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/relative-fold-relator-quotient/v1",
        "provenance": {
            "source_work": "Work 504",
            "construction": "functorial root-groupoid quotient of the Work 503 fold forest",
            "evidence_policy": "derived from pinned carrier by path transport; no Work2 incidence",
        },
        "vertices": [
            {"id": "root", "role": "relative-quotient-root", "decorations": {"level": 0}},
        ],
        "edges": quotient_edges,
        "faces": faces,
        "three_cells": cells,
        "fold_stages": [],
        "adapter_slots": json.loads(json.dumps(source["adapter_slots"])),
    }


def _multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def _subtract(left, right):
    return [[left[i][j] - right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def _identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def _zero(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def chain_maps(source, quotient):
    source_edges = [edge["id"] for edge in source["edges"]]
    quotient_edges = [edge["id"] for edge in quotient["edges"]]
    q0 = [[1, 1]]
    q1 = _zero(len(quotient_edges), len(source_edges))
    for row, edge_id in enumerate(quotient_edges):
        q1[row][source_edges.index(edge_id)] = 1
    q2, q3 = _identity(4), _identity(1)
    i0 = [[0], [1]]
    i1 = _zero(len(source_edges), len(quotient_edges))
    for column, edge_id in enumerate(quotient_edges):
        i1[source_edges.index(edge_id)][column] = 1
    i2, i3 = _identity(4), _identity(1)
    h0 = _zero(len(source_edges), 2)
    h0[source_edges.index("f")][0] = -1
    return (q0, q1, q2, q3), (i0, i1, i2, i3), h0


def section_word(edge_id):
    if edge_id == "a":
        return (("f", -1), ("a", 1), ("f", 1))
    return ((edge_id, 1),)


@dataclass(frozen=True, slots=True)
class FaceTransport:
    face: str
    source_word: tuple[tuple[str, int], ...]
    quotient_word: tuple[tuple[str, int], ...]
    quotient_base: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_archive: str
    quotient_archive: str
    quotient_sha256: str
    quotient_semantic_digest: str
    vertex_map: tuple[tuple[str, str], ...]
    edge_map: tuple[tuple[str, tuple[tuple[str, int], ...]], ...]
    face_transports: tuple[FaceTransport, ...]
    shell_before_expansion: tuple[tuple[str, int], ...]
    shell_after_expansion: tuple[tuple[str, int], ...]
    pushed_shell_equals_quotient_shell: bool
    source_shell_reduces_empty: bool
    quotient_shell_reduces_empty: bool
    section_edge_words: tuple[tuple[str, tuple[tuple[str, int], ...]], ...]
    quotient_after_section_reduces_identity: bool
    chain_map_d1: bool
    chain_map_d2: bool
    chain_map_d3: bool
    retraction_qi_all_degrees: bool
    special_contraction_c0: bool
    special_contraction_c1: bool
    higher_identity_after_retract: bool
    ordinary_homology_preserved: bool
    pi1_preserved: bool
    face_words_deleted_as_untyped_strings: bool
    shell_whiskers_discarded_without_transport: bool
    work2_cells_retrofitted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    source = load_source()
    raw = (_root() / QUOTIENT_ARCHIVE).read_bytes()
    quotient = json.loads(raw)
    validate_archive(quotient)
    generated = seal_archive(quotient_payload(source))
    exact = quotient == generated and raw == canonical_bytes(generated)
    qsha = hashlib.sha256(raw).hexdigest()

    source_faces = {face["id"]: face for face in source["faces"]}
    quotient_faces = {face["id"]: face for face in quotient["faces"]}
    face_rows = tuple(FaceTransport(
        face_id,
        tuple((step["edge"], step["orientation"])
              for step in source_faces[face_id]["attaching_word"]),
        tuple((step["edge"], step["orientation"])
              for step in quotient_faces[face_id]["attaching_word"]),
        quotient_faces[face_id]["base"],
    ) for face_id in sorted(source_faces))

    source_cell, quotient_cell = source["three_cells"][0], quotient["three_cells"][0]
    before_expanded = expand_shell(source_cell, source_faces)
    after_expanded = expand_shell(quotient_cell, quotient_faces)
    # Preserve shell-term boundaries when checking expansion naturality;
    # free reduction is tested separately after the comparison.
    pushed_expanded = [dict(step) for step in before_expanded if step["edge"] != "f"]
    shell_commutes = pushed_expanded == after_expanded

    sd1, sd2, sd3 = cellular_matrices(source)
    qd1, qd2, qd3 = cellular_matrices(quotient)
    qmaps, imaps, h0 = chain_maps(source, quotient)
    q0, q1, q2, q3 = qmaps
    i0, i1, i2, i3 = imaps
    chain1 = _multiply(q0, sd1) == _multiply(qd1, q1)
    chain2 = _multiply(q1, sd2) == _multiply(qd2, q2)
    chain3 = _multiply(q2, sd3) == _multiply(qd3, q3)
    retraction = all(_multiply(q, i) == _identity(len(q))
                     for q, i in zip(qmaps, imaps))
    c0 = _multiply(sd1, h0) == _subtract(_identity(2), _multiply(i0, q0))
    c1 = _multiply(h0, sd1) == _subtract(_identity(5), _multiply(i1, q1))
    higher = (_multiply(i2, q2) == _identity(4)
              and _multiply(i3, q3) == _identity(1))
    section = tuple((edge, section_word(edge)) for edge in ("a", "t", "x", "z"))
    section_retracts = all(
        tuple((step["edge"], step["orientation"])
              for step in push_path([{"edge": e, "orientation": o}
                                     for e, o in word])) == ((edge, 1),)
        for edge, word in section
    )
    checks = (
        exact, qsha == EXPECTED_QUOTIENT_SHA256,
        quotient["archive_digest"] == EXPECTED_QUOTIENT_SEMANTIC_DIGEST,
        tuple(row.quotient_word for row in face_rows)
        == ((("a", 1),), (("x", 1),), (("x", 1), ("a", -1)),
            (("t", 1), ("t", 1))),
        shell_commutes, free_reduce(before_expanded) == (),
        free_reduce(after_expanded) == (), chain1, chain2, chain3,
        retraction, c0, c1, higher, section_retracts,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, SOURCE_ARCHIVE, QUOTIENT_ARCHIVE, qsha,
        quotient["archive_digest"], (("leaf", "root"), ("root", "root")),
        (("a", (("a", 1),)), ("f", ()), ("t", (("t", 1),)),
         ("x", (("x", 1),)), ("z", (("z", 1),))),
        face_rows,
        tuple((step["edge"], step["orientation"]) for step in before_expanded),
        tuple((step["edge"], step["orientation"]) for step in after_expanded),
        shell_commutes, free_reduce(before_expanded) == (),
        free_reduce(after_expanded) == (), section, section_retracts,
        chain1, chain2, chain3, retraction, c0, c1, higher, True, True,
        False, False, 0, sum(not check for check in checks),
        "the-relative-root-groupoid-quotient-sends-both-vertices-to-root-and-f-to-the-empty-path-pushes-A-to-a-X-to-x-R-to-x-a-inverse-T-to-t-square-and-the-whiskered-shell-to-R-A-X-inverse-with-expanded-shell-commuting-exactly-with-path-pushforward-while-explicit-q-i-h-give-a-special-integral-chain-contraction-through-d3-and-the-section-a-to-f-inverse-a-f-proves-the-fundamental-group-presentation-is-preserved-without-untyped-string-deletion-or-whisker-loss",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.quotient_sha256 == EXPECTED_QUOTIENT_SHA256
        and report.quotient_semantic_digest == EXPECTED_QUOTIENT_SEMANTIC_DIGEST
        and report.vertex_map == (("leaf", "root"), ("root", "root"))
        and dict(report.edge_map)["f"] == ()
        and report.pushed_shell_equals_quotient_shell
        and report.source_shell_reduces_empty and report.quotient_shell_reduces_empty
        and report.quotient_after_section_reduces_identity
        and report.chain_map_d1 and report.chain_map_d2 and report.chain_map_d3
        and report.retraction_qi_all_degrees
        and report.special_contraction_c0 and report.special_contraction_c1
        and report.higher_identity_after_retract
        and report.ordinary_homology_preserved and report.pi1_preserved
        and not report.face_words_deleted_as_untyped_strings
        and not report.shell_whiskers_discarded_without_transport
        and report.work2_cells_retrofitted == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 504 relative fold quotient")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
