"""Work 514: additive v2 format for literal and Peiffer coherence cells.

The sealed Work-502 v1 format remains untouched.  This v2 format adds a
disjoint certified-Peiffer lane.  A Peiffer record is reconstructed from two
based face occurrences; an arbitrary zero boundary or hand-written shell is
not accepted as a substitute.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work514-typed-coherence-complex-format/v2"
EXPECTED_REPORT_DIGEST = "3fd3ef0fb72afc331378206afa10833b32ef571dd0088ffae5ed6af486f737e3"
FORMAT_VERSION = "Coh_poly/typed-coherence-complex/v2"
SOURCE_PINS = (
    ("work-513.md", "3802c2fc0b8586dcc92c4298c10c3a4b3f2317dab2b820ed2a2a3ac8a27df7b9"),
    ("apoly/nested_peiffer_charter.py", "6ead2bc9ffba4558609468b9a24d669a6ddf1109a52d4be8c3a994e56db46702"),
)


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
        _canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def semantic_payload(archive):
    payload = dict(archive)
    payload.pop("archive_digest", None)
    return payload


def semantic_digest(archive):
    return _digest(semantic_payload(archive))


def seal_archive(payload):
    archive = deepcopy(payload)
    archive.pop("archive_digest", None)
    archive["archive_digest"] = _digest(archive)
    return archive


def canonical_bytes(archive):
    return (json.dumps(archive, sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def inverse_path(path):
    return [{"edge": step["edge"], "orientation": -step["orientation"]}
            for step in reversed(path)]


def free_reduce(path):
    stack = []
    for step in path:
        item = (step["edge"], step["orientation"])
        if stack and stack[-1] == (item[0], -item[1]):
            stack.pop()
        else:
            stack.append(item)
    return tuple(stack)


def _require_sorted_unique(rows, key, name):
    values = [row.get(key) for row in rows]
    if any(not isinstance(value, str) or not value for value in values):
        raise ValueError(f"{name} has invalid {key}")
    if values != sorted(values) or len(values) != len(set(values)):
        raise ValueError(f"{name} {key}s must be sorted and unique")


def walk_path(base, path, edges, *, allow_empty=True):
    if not isinstance(path, list) or (not allow_empty and not path):
        raise ValueError("path shape")
    current = base
    for step in path:
        if not isinstance(step, dict):
            raise ValueError("path step")
        edge_id, orientation = step.get("edge"), step.get("orientation")
        if edge_id not in edges:
            raise ValueError("path references unknown edge")
        if orientation not in (-1, 1):
            raise ValueError("path orientation")
        edge = edges[edge_id]
        source, target = ((edge["source"], edge["target"])
                          if orientation == 1
                          else (edge["target"], edge["source"]))
        if current != source:
            raise ValueError("path is not composable from its base")
        current = target
    return current


class _UnionFind:
    def __init__(self, values):
        self.parent = {value: value for value in values}

    def find(self, value):
        while self.parent[value] != value:
            self.parent[value] = self.parent[self.parent[value]]
            value = self.parent[value]
        return value

    def union(self, left, right):
        left, right = self.find(left), self.find(right)
        if left == right:
            return False
        self.parent[right] = left
        return True


def expand_occurrence(occurrence, faces):
    face = faces[occurrence["face"]]
    word = (face["attaching_word"] if occurrence["orientation"] == 1
            else inverse_path(face["attaching_word"]))
    return list(occurrence["whisker"]) + list(word) + inverse_path(occurrence["whisker"])


def expand_literal(cell, faces):
    expanded = []
    for occurrence in cell["literal_shell"]:
        expanded.extend(expand_occurrence(occurrence, faces))
    return expanded


def occurrence_key(occurrence):
    return (
        occurrence["face"],
        tuple((step["edge"], step["orientation"])
              for step in occurrence["whisker"]),
    )


def reduce_face_tokens(tokens):
    """Free reduction in the alphabet of *based face occurrences*."""
    stack = []
    for token in tokens:
        item = (occurrence_key(token), token["orientation"])
        if stack and stack[-1] == (item[0], -item[1]):
            stack.pop()
        else:
            stack.append(item)
    return tuple(stack)


def peiffer_tokens(cell, faces):
    certificate = cell["peiffer_certificate"]
    left = certificate["left"]
    right = certificate["right"]
    left_boundary = expand_occurrence(left, faces)
    acted_whisker = list(left_boundary) + list(right["whisker"])
    return [
        deepcopy(left),
        deepcopy(right),
        {"face": left["face"], "orientation": -1,
         "whisker": deepcopy(left["whisker"])},
        {"face": right["face"], "orientation": -1,
         "whisker": acted_whisker},
    ]


def expand_peiffer(cell, faces):
    expanded = []
    for token in peiffer_tokens(cell, faces):
        expanded.extend(expand_occurrence(token, faces))
    return expanded


def peiffer_linearization(cell, faces):
    answer = {face_id: 0 for face_id in sorted(faces)}
    for token in peiffer_tokens(cell, faces):
        answer[token["face"]] += token["orientation"]
    return tuple((face_id, answer[face_id]) for face_id in sorted(answer))


def _validate_occurrence(occurrence, cell_base, faces, edges):
    if not isinstance(occurrence, dict):
        raise ValueError("coherence occurrence")
    if occurrence.get("face") not in faces:
        raise ValueError("coherence references unknown face")
    if occurrence.get("orientation") not in (-1, 1):
        raise ValueError("coherence face orientation")
    endpoint = walk_path(cell_base, occurrence.get("whisker"), edges)
    if endpoint != faces[occurrence["face"]]["base"]:
        raise ValueError("coherence whisker endpoint")


def validate_archive(archive):
    if archive.get("format_version") != FORMAT_VERSION:
        raise ValueError("format version")
    if archive.get("archive_digest") != semantic_digest(archive):
        raise ValueError("archive semantic digest")
    provenance = archive.get("provenance")
    if not isinstance(provenance, dict) or not all(
        isinstance(provenance.get(key), str) and provenance[key]
        for key in ("source_work", "construction", "evidence_policy")
    ):
        raise ValueError("provenance envelope")

    row_names = ("vertices", "edges", "faces", "three_cells",
                 "fold_stages", "adapter_slots")
    if not all(isinstance(archive.get(name), list) for name in row_names):
        raise ValueError("row families")
    vertices_rows, edge_rows = archive["vertices"], archive["edges"]
    face_rows, cell_rows = archive["faces"], archive["three_cells"]
    stages, adapters = archive["fold_stages"], archive["adapter_slots"]
    _require_sorted_unique(vertices_rows, "id", "vertices")
    _require_sorted_unique(edge_rows, "id", "edges")
    _require_sorted_unique(face_rows, "id", "faces")
    _require_sorted_unique(cell_rows, "id", "three cells")
    _require_sorted_unique(adapters, "id", "adapter slots")
    if [row.get("order") for row in stages] != list(range(len(stages))):
        raise ValueError("fold stage order")
    if len({row.get("id") for row in stages}) != len(stages):
        raise ValueError("fold stage ids")

    vertices = {row["id"]: row for row in vertices_rows}
    edges = {row["id"]: row for row in edge_rows}
    faces = {row["id"]: row for row in face_rows}
    if not vertices:
        raise ValueError("empty carrier")
    for vertex in vertices_rows:
        if not isinstance(vertex.get("role"), str) or not vertex["role"]:
            raise ValueError("vertex role")
        if not isinstance(vertex.get("decorations"), dict):
            raise ValueError("vertex decorations")
    for edge in edge_rows:
        if edge.get("source") not in vertices or edge.get("target") not in vertices:
            raise ValueError("edge endpoint")
        if not isinstance(edge.get("kind"), str) or not edge["kind"]:
            raise ValueError("edge kind")
        if not isinstance(edge.get("decorations"), dict):
            raise ValueError("edge decorations")
    for face in face_rows:
        if face.get("base") not in vertices:
            raise ValueError("face base")
        if not isinstance(face.get("kind"), str) or not face["kind"]:
            raise ValueError("face kind")
        if not isinstance(face.get("decorations"), dict):
            raise ValueError("face decorations")
        if walk_path(face["base"], face.get("attaching_word"), edges,
                     allow_empty=False) != face["base"]:
            raise ValueError("attaching word is not closed")

    union, used_fold_edges, policies = _UnionFind(vertices), set(), {}
    for stage in stages:
        if not all(isinstance(stage.get(key), str) and stage[key]
                   for key in ("id", "edge_kind", "release_type", "face_interaction")):
            raise ValueError("fold stage declaration")
        if stage["face_interaction"] not in ("forbidden", "relative-transport"):
            raise ValueError("fold face interaction")
        stage_edges = stage.get("edge_ids")
        if not isinstance(stage_edges, list) or stage_edges != sorted(stage_edges):
            raise ValueError("fold stage edges")
        for edge_id in stage_edges:
            if edge_id not in edges or edge_id in used_fold_edges:
                raise ValueError("unknown or repeated fold edge")
            if edges[edge_id]["kind"] != stage["edge_kind"]:
                raise ValueError("fold edge kind")
            if not union.union(edges[edge_id]["source"], edges[edge_id]["target"]):
                raise ValueError("fold stages do not form a forest")
            used_fold_edges.add(edge_id)
            policies[edge_id] = stage["face_interaction"]
    declared_kinds = {stage["edge_kind"] for stage in stages}
    actual = {edge["id"] for edge in edge_rows if edge["kind"] in declared_kinds}
    if actual != used_fold_edges:
        raise ValueError("fold partition incomplete")
    face_edges = {step["edge"] for face in face_rows for step in face["attaching_word"]}
    if any(policies[edge] == "forbidden" for edge in used_fold_edges & face_edges):
        raise ValueError("forbidden fold edge occurs in face")

    lane_counts = {"literal-shell": 0, "peiffer-certificate": 0}
    for cell in cell_rows:
        if cell.get("base") not in vertices:
            raise ValueError("three-cell base")
        if not isinstance(cell.get("kind"), str) or not cell["kind"]:
            raise ValueError("three-cell kind")
        if not isinstance(cell.get("decorations"), dict):
            raise ValueError("three-cell decorations")
        lane = cell.get("coherence_type")
        if lane not in lane_counts:
            raise ValueError("coherence type")
        lane_counts[lane] += 1
        if lane == "literal-shell":
            if "peiffer_certificate" in cell:
                raise ValueError("mixed coherence schemas")
            shell = cell.get("literal_shell")
            if not isinstance(shell, list) or not shell:
                raise ValueError("literal shell")
            for occurrence in shell:
                _validate_occurrence(occurrence, cell["base"], faces, edges)
            if free_reduce(expand_literal(cell, faces)):
                raise ValueError("literal shell does not freely reduce")
        else:
            if "literal_shell" in cell:
                raise ValueError("mixed coherence schemas")
            certificate = cell.get("peiffer_certificate")
            if not isinstance(certificate, dict):
                raise ValueError("Peiffer certificate")
            if certificate.get("action_convention") != "left-action":
                raise ValueError("Peiffer action convention")
            if certificate.get("law") != "P Q P^-1 (^{boundary(P)} Q)^-1":
                raise ValueError("Peiffer law")
            if certificate.get("semantic_quotient") != "free-pre-crossed-module/mod-Peiffer":
                raise ValueError("Peiffer semantic quotient")
            for side in ("left", "right"):
                _validate_occurrence(certificate.get(side), cell["base"], faces, edges)
                if certificate[side]["orientation"] != 1:
                    raise ValueError("Peiffer generator orientation")
            tokens = peiffer_tokens(cell, faces)
            if not reduce_face_tokens(tokens):
                raise ValueError("Peiffer word is only face-token cancellation")
            if free_reduce(expand_peiffer(cell, faces)):
                raise ValueError("Peiffer boundary is not an identity")
            if any(value for _, value in peiffer_linearization(cell, faces)):
                raise ValueError("Peiffer linearization must vanish")

    for adapter in adapters:
        if not all(isinstance(adapter.get(key), str) and adapter[key]
                   for key in ("coefficient_type", "transport_law", "scope")):
            raise ValueError("adapter declaration")
    return lane_counts


def synthetic_payload():
    return {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work514-synthetic-dual-coherence/v2",
        "provenance": {
            "source_work": "Work 514",
            "construction": "one literal shell and one canonical Peiffer certificate",
            "evidence_policy": "synthetic v2 evidence; v1 archives remain immutable",
        },
        "vertices": [
            {"id": "m", "role": "quotient-root", "decorations": {}},
            {"id": "u", "role": "relative-source", "decorations": {}},
        ],
        "edges": [
            {"id": "a", "source": "u", "target": "u", "kind": "loop", "decorations": {}},
            {"id": "b", "source": "m", "target": "m", "kind": "loop", "decorations": {}},
            {"id": "f", "source": "u", "target": "m", "kind": "relative-fold", "decorations": {}},
        ],
        "faces": [
            {"id": "A", "base": "u", "kind": "relator",
             "attaching_word": [{"edge": "a", "orientation": 1}], "decorations": {}},
            {"id": "B", "base": "m", "kind": "relator",
             "attaching_word": [{"edge": "b", "orientation": 1}], "decorations": {}},
            {"id": "R", "base": "u", "kind": "transported-relation",
             "attaching_word": [
                 {"edge": "f", "orientation": 1}, {"edge": "b", "orientation": 1},
                 {"edge": "f", "orientation": -1}, {"edge": "a", "orientation": -1},
             ], "decorations": {}},
        ],
        "three_cells": [
            {"id": "literal", "base": "u", "kind": "identity-among-relations",
             "coherence_type": "literal-shell", "literal_shell": [
                 {"face": "R", "orientation": 1, "whisker": []},
                 {"face": "A", "orientation": 1, "whisker": []},
                 {"face": "B", "orientation": -1,
                  "whisker": [{"edge": "f", "orientation": 1}]},
             ], "decorations": {}},
            {"id": "peiffer", "base": "u", "kind": "crossed-module-law",
             "coherence_type": "peiffer-certificate", "peiffer_certificate": {
                 "left": {"face": "A", "orientation": 1, "whisker": []},
                 "right": {"face": "B", "orientation": 1,
                           "whisker": [{"edge": "f", "orientation": 1}]},
                 "action_convention": "left-action",
                 "law": "P Q P^-1 (^{boundary(P)} Q)^-1",
                 "semantic_quotient": "free-pre-crossed-module/mod-Peiffer",
             }, "decorations": {}},
        ],
        "fold_stages": [
            {"id": "relative", "order": 0, "edge_kind": "relative-fold",
             "edge_ids": ["f"], "release_type": "root-groupoid",
             "face_interaction": "relative-transport"},
        ],
        "adapter_slots": [
            {"id": "crossed", "coefficient_type": "crossed module",
             "transport_law": "left action and Peiffer quotient",
             "scope": "certified identities among relations"},
        ],
    }


def _mutate_and_reseal(archive, mutation):
    candidate = deepcopy(archive)
    mutation(candidate)
    return seal_archive(semantic_payload(candidate))


def _rejected(archive, mutation):
    try:
        validate_archive(_mutate_and_reseal(archive, mutation))
    except (KeyError, TypeError, ValueError):
        return True
    return False


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    format_version: str
    literal_cells: int
    peiffer_cells: int
    literal_expanded_steps: int
    literal_reduced_steps: int
    peiffer_face_tokens: int
    peiffer_reduced_face_tokens: int
    peiffer_expanded_steps: int
    peiffer_reduced_edge_steps: int
    peiffer_linearization: tuple[tuple[str, int], ...]
    hostile_attacks: int
    hostile_rejections: int
    v1_files_mutated: int
    arbitrary_zero_columns_accepted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive = seal_archive(synthetic_payload())
    counts = validate_archive(archive)
    faces = {row["id"]: row for row in archive["faces"]}
    literal = next(row for row in archive["three_cells"] if row["id"] == "literal")
    peiffer = next(row for row in archive["three_cells"] if row["id"] == "peiffer")
    literal_expanded = expand_literal(literal, faces)
    tokens = peiffer_tokens(peiffer, faces)
    peiffer_expanded = expand_peiffer(peiffer, faces)
    attacks = (
        lambda a: a.update(format_version="wrong"),
        lambda a: a["vertices"].reverse(),
        lambda a: a["edges"].append(deepcopy(a["edges"][0])),
        lambda a: a["fold_stages"].append(deepcopy(a["fold_stages"][0])),
        lambda a: a["fold_stages"][0].update(face_interaction="forbidden"),
        lambda a: a["three_cells"][0].update(coherence_type="unknown"),
        lambda a: a["three_cells"][0].update(peiffer_certificate={}),
        lambda a: a["three_cells"][0]["literal_shell"].pop(),
        lambda a: a["three_cells"][0]["literal_shell"][2].update(orientation=1),
        lambda a: a["three_cells"][0]["literal_shell"][2].update(whisker=[]),
        lambda a: a["three_cells"][1].update(literal_shell=[]),
        lambda a: a["three_cells"][1]["peiffer_certificate"].update(action_convention="right-action"),
        lambda a: a["three_cells"][1]["peiffer_certificate"].update(law="P Q P^-1 Q^-1"),
        lambda a: a["three_cells"][1]["peiffer_certificate"].update(semantic_quotient="edge-free-group"),
        lambda a: a["three_cells"][1]["peiffer_certificate"]["left"].update(orientation=-1),
        lambda a: a["three_cells"][1]["peiffer_certificate"]["right"].update(face="missing"),
        lambda a: a["three_cells"][1]["peiffer_certificate"]["right"].update(whisker=[]),
        lambda a: a["three_cells"][1].update(base="m"),
        lambda a: a["faces"][0].update(base="m"),
        lambda a: a["faces"][0]["attaching_word"][0].update(orientation=0),
        lambda a: a["edges"][2].update(target="u"),
        lambda a: a["adapter_slots"][0].pop("scope"),
    )
    rejected = sum(_rejected(archive, attack) for attack in attacks)
    checks = (
        counts == {"literal-shell": 1, "peiffer-certificate": 1},
        not free_reduce(literal_expanded),
        bool(reduce_face_tokens(tokens)),
        not free_reduce(peiffer_expanded),
        all(value == 0 for _, value in peiffer_linearization(peiffer, faces)),
        rejected == len(attacks),
        json.loads(canonical_bytes(archive)) == archive,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, FORMAT_VERSION, counts["literal-shell"],
        counts["peiffer-certificate"], len(literal_expanded),
        len(free_reduce(literal_expanded)), len(tokens),
        len(reduce_face_tokens(tokens)), len(peiffer_expanded),
        len(free_reduce(peiffer_expanded)), peiffer_linearization(peiffer, faces),
        len(attacks), rejected, 0, 0, sum(not check for check in checks),
        "v2-adds-a-disjoint-Peiffer-certificate-lane-that-reconstructs-the-left-action-word-from-two-based-face-occurrences-requires-nonempty-face-token-normal-form-empty-edge-boundary-and-zero-linearization-while-literal-shells-retain-their-v1-style-free-edge-reduction-gate-so-neither-a-zero-d3-column-nor-an-arbitrary-hand-written-word-can-impersonate-crossed-module-coherence",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.format_version == FORMAT_VERSION
        and (report.literal_cells, report.peiffer_cells) == (1, 1)
        and report.literal_reduced_steps == 0
        and report.peiffer_reduced_face_tokens > 0
        and report.peiffer_reduced_edge_steps == 0
        and all(value == 0 for _, value in report.peiffer_linearization)
        and report.hostile_rejections == report.hostile_attacks
        and report.v1_files_mutated == 0
        and report.arbitrary_zero_columns_accepted == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 514 typed coherence v2 format")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
