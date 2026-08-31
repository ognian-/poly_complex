"""Work 502: canonical format for finite typed relative 3-complexes.

Unlike the Work-490 format, declared fold edges may occur in face words when
their stage explicitly licenses relative transport.  A 3-cell stores an
ordered shell of signed faces with whisker paths; literal shells must expand
and freely reduce to the empty based edge word.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import tempfile


IDENTIFIER = "Coh_poly/work502-typed-three-complex-format/v1"
EXPECTED_REPORT_DIGEST = "70ab88172e2a637af3a9e9c058141ae7cea4f22541fd9ca6692eee3332513d60"
FORMAT_VERSION = "Coh_poly/typed-three-complex/v1"
SOURCE_PINS = (
    ("work-501.md", "b15153ab2536be30e31de1332bdc0ac37145fdbb037585323979b9d2593c53c3"),
    ("apoly/relative_fold_relator_charter.py", "aad16f37d6b53cadad4ba07d41229eb30d957f36905253354c302410e6dfdeb5"),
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
    archive = dict(payload)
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
        raise ValueError(f"{name} has an invalid {key}")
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


def expand_shell(cell, faces):
    expanded = []
    for term in cell["shell"]:
        face = faces[term["face"]]
        whisker = term["whisker"]
        face_word = (face["attaching_word"] if term["orientation"] == 1
                     else inverse_path(face["attaching_word"]))
        expanded.extend(whisker)
        expanded.extend(face_word)
        expanded.extend(inverse_path(whisker))
    return expanded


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

    vertex_rows = archive.get("vertices")
    edge_rows = archive.get("edges")
    face_rows = archive.get("faces")
    cell_rows = archive.get("three_cells")
    stages = archive.get("fold_stages")
    adapters = archive.get("adapter_slots")
    if not all(isinstance(rows, list) for rows in
               (vertex_rows, edge_rows, face_rows, cell_rows, stages, adapters)):
        raise ValueError("row families")
    _require_sorted_unique(vertex_rows, "id", "vertices")
    _require_sorted_unique(edge_rows, "id", "edges")
    _require_sorted_unique(face_rows, "id", "faces")
    _require_sorted_unique(cell_rows, "id", "three cells")
    _require_sorted_unique(adapters, "id", "adapter slots")
    if not vertex_rows:
        raise ValueError("empty carrier")
    if [row.get("order") for row in stages] != list(range(len(stages))):
        raise ValueError("fold stage order")
    if len({row.get("id") for row in stages}) != len(stages):
        raise ValueError("fold stage ids")

    vertices = {row["id"]: row for row in vertex_rows}
    edges = {row["id"]: row for row in edge_rows}
    faces = {row["id"]: row for row in face_rows}
    for row in vertex_rows:
        if not isinstance(row.get("role"), str) or not row["role"]:
            raise ValueError("vertex role")
        if not isinstance(row.get("decorations"), dict):
            raise ValueError("vertex decorations")
    for row in edge_rows:
        if row.get("source") not in vertices or row.get("target") not in vertices:
            raise ValueError("edge endpoint")
        if not isinstance(row.get("kind"), str) or not row["kind"]:
            raise ValueError("edge kind")
        if not isinstance(row.get("decorations"), dict):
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

    union = _UnionFind(vertices)
    used_fold_edges = set()
    stage_policy = {}
    for stage in stages:
        if not all(isinstance(stage.get(key), str) and stage[key]
                   for key in ("id", "edge_kind", "release_type", "face_interaction")):
            raise ValueError("fold stage declaration")
        if stage["face_interaction"] not in ("forbidden", "relative-transport"):
            raise ValueError("fold face interaction")
        stage_edges = stage.get("edge_ids")
        if not isinstance(stage_edges, list) or stage_edges != sorted(stage_edges):
            raise ValueError("fold stage edges")
        if len(stage_edges) != len(set(stage_edges)):
            raise ValueError("duplicate stage edge")
        for edge_id in stage_edges:
            if edge_id not in edges or edge_id in used_fold_edges:
                raise ValueError("unknown or repeated fold edge")
            edge = edges[edge_id]
            if edge["kind"] != stage["edge_kind"]:
                raise ValueError("fold edge kind")
            if not union.union(edge["source"], edge["target"]):
                raise ValueError("fold stages do not form a forest")
            used_fold_edges.add(edge_id)
            stage_policy[edge_id] = stage["face_interaction"]
    declared_kinds = {stage["edge_kind"] for stage in stages}
    actual_fold_edges = {edge["id"] for edge in edge_rows
                         if edge["kind"] in declared_kinds}
    if actual_fold_edges != used_fold_edges:
        raise ValueError("fold partition incomplete")
    used_in_faces = {step["edge"] for face in face_rows
                     for step in face["attaching_word"]}
    if any(stage_policy[edge_id] == "forbidden" for edge_id in
           used_fold_edges & used_in_faces):
        raise ValueError("forbidden fold edge occurs in face")

    for cell in cell_rows:
        if cell.get("base") not in vertices:
            raise ValueError("three-cell base")
        if not isinstance(cell.get("kind"), str) or not cell["kind"]:
            raise ValueError("three-cell kind")
        if not isinstance(cell.get("decorations"), dict):
            raise ValueError("three-cell decorations")
        shell = cell.get("shell")
        if not isinstance(shell, list) or not shell:
            raise ValueError("three-cell shell")
        for term in shell:
            if term.get("face") not in faces:
                raise ValueError("shell references unknown face")
            if term.get("orientation") not in (-1, 1):
                raise ValueError("shell face orientation")
            whisker = term.get("whisker")
            endpoint = walk_path(cell["base"], whisker, edges)
            if endpoint != faces[term["face"]]["base"]:
                raise ValueError("shell whisker endpoint")
        if free_reduce(expand_shell(cell, faces)):
            raise ValueError("shell is not a literal identity")

    for adapter in adapters:
        if not all(isinstance(adapter.get(key), str) and adapter[key]
                   for key in ("coefficient_type", "transport_law", "scope")):
            raise ValueError("adapter declaration")
    return True


def synthetic_payload():
    return {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work502-synthetic-relative-shell/v1",
        "provenance": {
            "source_work": "Work 502",
            "construction": "literal two-vertex crossing-face and spherical-shell fixture",
            "evidence_policy": "synthetic format test; no Work2 incidence",
        },
        "vertices": [
            {"id": "leaf", "role": "relative-source", "decorations": {}},
            {"id": "root", "role": "quotient-root", "decorations": {}},
        ],
        "edges": [
            {"id": "a", "source": "leaf", "target": "leaf",
             "kind": "local-loop", "decorations": {}},
            {"id": "f", "source": "leaf", "target": "root",
             "kind": "relative-fold", "decorations": {"stage": 0}},
            {"id": "x", "source": "root", "target": "root",
             "kind": "root-loop", "decorations": {}},
        ],
        "faces": [
            {"id": "kill-a", "symbol": "A", "base": "leaf", "kind": "kill",
             "attaching_word": [{"edge": "a", "orientation": 1}],
             "decorations": {"relator": "a"}},
            {"id": "kill-x", "symbol": "X", "base": "root", "kind": "kill",
             "attaching_word": [{"edge": "x", "orientation": 1}],
             "decorations": {"relator": "x"}},
            {"id": "relate-a-x", "symbol": "R", "base": "leaf", "kind": "transported-relation",
             "attaching_word": [
                 {"edge": "f", "orientation": 1},
                 {"edge": "x", "orientation": 1},
                 {"edge": "f", "orientation": -1},
                 {"edge": "a", "orientation": -1},
             ], "decorations": {"relator": "f x f^-1 a^-1"}},
        ],
        "three_cells": [
            {"id": "coherence", "base": "leaf", "kind": "identity-among-relations",
             "shell": [
                 {"face": "relate-a-x", "orientation": 1, "whisker": []},
                 {"face": "kill-a", "orientation": 1, "whisker": []},
                 {"face": "kill-x", "orientation": -1,
                  "whisker": [{"edge": "f", "orientation": 1}]},
             ], "decorations": {"identity": "R A (f X f^-1)^-1"}},
        ],
        "fold_stages": [
            {"id": "relative", "order": 0, "edge_kind": "relative-fold",
             "edge_ids": ["f"], "release_type": "root-groupoid",
             "face_interaction": "relative-transport"},
        ],
        "adapter_slots": [
            {"id": "unit-local-system", "coefficient_type": "group units",
             "transport_law": "reverse-is-inverse; relators-flat; shells-coherent",
             "scope": "oriented paths, faces and whiskered 3-shells"},
        ],
    }


def _mutate_and_reseal(archive, mutation):
    candidate = json.loads(json.dumps(archive))
    mutation(candidate)
    return seal_archive(semantic_payload(candidate))


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    rejected: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    format_version: str
    source_pins: tuple[tuple[str, str], ...]
    canonical_bytes: int
    semantic_digest: str
    roundtrip_exact: bool
    shell_expanded_length: int
    shell_reduced_length: int
    attacks: tuple[Attack, ...]
    attacks_rejected: int
    fold_edges_in_faces_allowed_only_relatively: bool
    based_whiskered_shell_retained: bool
    ordinary_d3_treated_as_complete_shell: bool
    work2_incidence_read: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive = seal_archive(synthetic_payload())
    validate_archive(archive)
    encoded = canonical_bytes(archive)
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "fixture.json"
        path.write_bytes(encoded)
        decoded = json.loads(path.read_bytes())
        roundtrip = canonical_bytes(decoded) == encoded and validate_archive(decoded)

    def rejected(name, mutation):
        try:
            validate_archive(_mutate_and_reseal(archive, mutation))
        except (KeyError, TypeError, ValueError):
            return Attack(name, True)
        return Attack(name, False)

    attacks = (
        rejected("dangling-edge", lambda row: row["edges"][1].update(target="missing")),
        rejected("open-face", lambda row: row["faces"][0].update(
            attaching_word=[{"edge": "f", "orientation": 1}])),
        rejected("bad-face-orientation", lambda row:
                 row["faces"][2]["attaching_word"][0].update(orientation=0)),
        rejected("fold-cycle", lambda row: (
            row["edges"][1].update(source="root", target="root"))),
        rejected("incomplete-fold-partition", lambda row:
                 row["fold_stages"][0].update(edge_ids=[])),
        rejected("forbidden-face-crossing", lambda row:
                 row["fold_stages"][0].update(face_interaction="forbidden")),
        rejected("unknown-shell-face", lambda row:
                 row["three_cells"][0]["shell"][0].update(face="missing")),
        rejected("bad-shell-orientation", lambda row:
                 row["three_cells"][0]["shell"][0].update(orientation=0)),
        rejected("wrong-shell-whisker-end", lambda row:
                 row["three_cells"][0]["shell"][2].update(whisker=[])),
        rejected("missing-shell-term", lambda row:
                 row["three_cells"][0]["shell"].pop()),
        rejected("wrong-shell-order", lambda row:
                 row["three_cells"][0]["shell"].reverse()),
        rejected("wrong-shell-sign", lambda row:
                 row["three_cells"][0]["shell"][2].update(orientation=1)),
        rejected("wrong-shell-base", lambda row:
                 row["three_cells"][0].update(base="root")),
        rejected("missing-adapter-type", lambda row:
                 row["adapter_slots"][0].pop("coefficient_type")),
    )
    tampered = json.loads(encoded)
    tampered["three_cells"][0]["decorations"]["identity"] = "tampered"
    attacks += (Attack("semantic-tamper", _reject_direct(tampered)),)
    compact = json.dumps(archive, sort_keys=True, separators=(",", ":")).encode("ascii")
    attacks += (Attack("byte-semantic-distinction",
                       compact != encoded and json.loads(compact) == archive),)
    cell = archive["three_cells"][0]
    faces = {face["id"]: face for face in archive["faces"]}
    expanded = expand_shell(cell, faces)
    reduced = free_reduce(expanded)
    checks = (
        roundtrip, len(attacks) == 16, all(row.rejected for row in attacks),
        len(expanded) == 8, reduced == (),
    )
    return _seal(Report(
        IDENTIFIER, FORMAT_VERSION, SOURCE_PINS, len(encoded),
        archive["archive_digest"], roundtrip, len(expanded), len(reduced),
        attacks, sum(row.rejected for row in attacks), True, True, False,
        False, sum(not check for check in checks),
        "the-versioned-typed-three-complex-format-retains-oriented-paths-relative-fold-crossing-face-words-and-ordered-signed-whiskered-three-shells-requires-literal-free-reduction-of-each-shell-separates-semantic-from-byte-seals-and-rejects-sixteen-dangling-open-cyclic-forbidden-unknown-miswhiskered-misordered-missigned-misbased-and-tampered-fixtures-without-reading-Work2-or-treating-an-ordinary-d3-vector-as-a-complete-identity-among-relations",
        "",
    ))


def _reject_direct(candidate):
    try:
        validate_archive(candidate)
    except (KeyError, TypeError, ValueError):
        return True
    return False


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.format_version == FORMAT_VERSION and report.roundtrip_exact
        and report.shell_expanded_length == 8 and report.shell_reduced_length == 0
        and report.attacks_rejected == 16
        and report.fold_edges_in_faces_allowed_only_relatively
        and report.based_whiskered_shell_retained
        and not report.ordinary_d3_treated_as_complete_shell
        and not report.work2_incidence_read
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 502 typed three-complex format")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
