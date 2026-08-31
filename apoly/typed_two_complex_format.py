"""Work 490: canonical format for a finite typed presentation 2-complex.

The format retains oriented one-cells and ordered based attaching words.
Fold stages are optional rooted-forest edges disjoint from every face word.
Adapter slots declare coefficient/transport interfaces without fixing one
ontology.  Canonical byte serialization and semantic sealing are separate.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import tempfile


IDENTIFIER = "Coh_poly/work490-typed-two-complex-format/v1"
EXPECTED_REPORT_DIGEST = "e7d661c76d818483408f28eecb7023ab68553a61351f79808ca11c0f6d82815c"
FORMAT_VERSION = "Coh_poly/typed-two-complex/v1"
SOURCE_PINS = (
    ("work-489.md", "f0294b6a49dddb6dedea9d2340c4e3a3b31bfdd80a16746ed313874de072bb4f"),
    ("apoly/higher_incidence_intersection_charter.py", "1b567f5a55a994897eb3d3c6a55d48a44e884b635fc0cc5ce54c1e12055cdccc"),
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
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"),
                         ensure_ascii=True)
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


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


def _require_sorted_unique(rows, key, name):
    values = [row.get(key) for row in rows]
    if any(not isinstance(value, str) or not value for value in values):
        raise ValueError(f"{name} has an invalid {key}")
    if values != sorted(values) or len(values) != len(set(values)):
        raise ValueError(f"{name} {key}s must be sorted and unique")


def _walk_face(face, edges):
    base = face.get("base")
    if base is None:
        raise ValueError("face base missing")
    current = base
    word = face.get("attaching_word")
    if not isinstance(word, list) or not word:
        raise ValueError("attaching word must be nonempty")
    for step in word:
        edge_id = step.get("edge")
        orientation = step.get("orientation")
        if edge_id not in edges:
            raise ValueError("attaching word references unknown edge")
        if orientation not in (-1, 1):
            raise ValueError("attaching orientation must be +1 or -1")
        edge = edges[edge_id]
        source, target = ((edge["source"], edge["target"])
                          if orientation == 1
                          else (edge["target"], edge["source"]))
        if current != source:
            raise ValueError("attaching word is not composable from its base")
        current = target
    if current != base:
        raise ValueError("attaching word is not closed")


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

    vertices_rows = archive.get("vertices")
    edge_rows = archive.get("edges")
    face_rows = archive.get("faces")
    stages = archive.get("fold_stages")
    adapters = archive.get("adapter_slots")
    if not all(isinstance(rows, list)
               for rows in (vertices_rows, edge_rows, face_rows, stages, adapters)):
        raise ValueError("row families")
    _require_sorted_unique(vertices_rows, "id", "vertices")
    _require_sorted_unique(edge_rows, "id", "edges")
    _require_sorted_unique(face_rows, "id", "faces")
    _require_sorted_unique(adapters, "id", "adapter slots")
    if [row.get("order") for row in stages] != list(range(len(stages))):
        raise ValueError("fold stages must have contiguous order")
    if len({row.get("id") for row in stages}) != len(stages):
        raise ValueError("fold stage ids")

    vertices = {row["id"]: row for row in vertices_rows}
    edges = {row["id"]: row for row in edge_rows}
    if not vertices:
        raise ValueError("empty carrier")
    for row in vertices_rows:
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
        _walk_face(face, edges)

    used_fold_edges = set()
    union = _UnionFind(vertices)
    face_edges = {step["edge"] for face in face_rows
                  for step in face["attaching_word"]}
    for stage in stages:
        if not all(isinstance(stage.get(key), str) and stage[key]
                   for key in ("id", "edge_kind", "release_type")):
            raise ValueError("fold-stage declaration")
        stage_edges = stage.get("edge_ids")
        if not isinstance(stage_edges, list) or stage_edges != sorted(stage_edges):
            raise ValueError("fold-stage edges")
        if len(stage_edges) != len(set(stage_edges)):
            raise ValueError("duplicate stage edge")
        for edge_id in stage_edges:
            if edge_id not in edges or edge_id in used_fold_edges:
                raise ValueError("unknown or repeated fold edge")
            edge = edges[edge_id]
            if edge["kind"] != stage["edge_kind"]:
                raise ValueError("fold-stage edge kind")
            if edge_id in face_edges:
                raise ValueError("fold edge occurs in an attaching word")
            if not union.union(edge["source"], edge["target"]):
                raise ValueError("fold stages do not form a forest")
            used_fold_edges.add(edge_id)

    declared_fold_kinds = {stage["edge_kind"] for stage in stages}
    actual_fold_edges = {edge["id"] for edge in edge_rows
                         if edge["kind"] in declared_fold_kinds}
    if actual_fold_edges != used_fold_edges:
        raise ValueError("fold-stage partition incomplete")

    for adapter in adapters:
        if not all(isinstance(adapter.get(key), str) and adapter[key]
                   for key in ("coefficient_type", "transport_law", "scope")):
            raise ValueError("adapter declaration")
    return True


def synthetic_payload():
    return {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work490-synthetic-kill-loop/v1",
        "provenance": {
            "source_work": "Work 490",
            "construction": "literal two-vertex whiskered loop fixture",
            "evidence_policy": "synthetic contract test; no Work2 incidence",
        },
        "vertices": [
            {"id": "leaf", "role": "choice-presentation", "decorations": {}},
            {"id": "root", "role": "history-root", "decorations": {}},
        ],
        "edges": [
            {"id": "a", "source": "root", "target": "root",
             "kind": "core-loop", "decorations": {"generator": "a"}},
            {"id": "w", "source": "leaf", "target": "root",
             "kind": "choice-fold", "decorations": {}},
        ],
        "faces": [
            {"id": "kill-a", "base": "root", "kind": "relation",
             "attaching_word": [{"edge": "a", "orientation": 1}],
             "decorations": {"relator": "a"}},
        ],
        "fold_stages": [
            {"id": "choice", "order": 0, "edge_kind": "choice-fold",
             "edge_ids": ["w"], "release_type": "component-root"},
        ],
        "adapter_slots": [
            {"id": "unit-local-system", "coefficient_type": "group units",
             "transport_law": "reverse-is-inverse",
             "scope": "oriented one-cells with face-word flatness"},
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
    attacks: tuple[Attack, ...]
    attacks_rejected: int
    attaching_words_retained: bool
    boundary_matrices_treated_as_sufficient: bool
    fold_cycles_accepted: bool
    fold_edges_in_faces_accepted: bool
    adapter_ontology_fixed: bool
    work2_incidence_read: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive = seal_archive(synthetic_payload())
    encoded = canonical_bytes(archive)
    validate_archive(archive)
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
        rejected("dangling-endpoint", lambda row: row["edges"][1].update(target="missing")),
        rejected("duplicate-edge-id", lambda row: row["edges"][1].update(id="a")),
        rejected("wrong-orientation", lambda row: row["faces"][0]["attaching_word"][0].update(orientation=0)),
        rejected("open-word", lambda row: row["faces"][0].update(
            attaching_word=[{"edge": "w", "orientation": -1}])),
        rejected("basepoint-mismatch", lambda row: row["faces"][0].update(base="leaf")),
        rejected("face-uses-fold-edge", lambda row: row["faces"][0].update(
            base="leaf", attaching_word=[{"edge": "w", "orientation": 1},
                                          {"edge": "w", "orientation": -1}])),
        rejected("fold-loop-cycle", lambda row: (
            row["fold_stages"][0]["edge_ids"].append("a"),
            row["edges"][0].update(kind="choice-fold"))),
        rejected("repeated-fold-edge", lambda row: row["fold_stages"].append({
            "id": "again", "order": 1, "edge_kind": "choice-fold",
            "edge_ids": ["w"], "release_type": "root"})),
        rejected("incomplete-fold-partition", lambda row: row["fold_stages"][0].update(edge_ids=[])),
        rejected("missing-adapter-type", lambda row: row["adapter_slots"][0].pop("coefficient_type")),
    )
    tampered = json.loads(encoded)
    tampered["vertices"][0]["role"] = "tampered"
    try:
        validate_archive(tampered)
        digest_attack = Attack("unsealed-semantic-tamper", False)
    except ValueError:
        digest_attack = Attack("unsealed-semantic-tamper", True)
    attacks += (digest_attack,)
    compact = json.dumps(archive, sort_keys=True, separators=(",", ":")).encode("ascii")
    serialization_distinguished = json.loads(compact) == archive and compact != encoded
    attacks += (Attack("serialization-drift-distinguished", serialization_distinguished),)
    checks = (
        roundtrip, len(attacks) == 12, all(row.rejected for row in attacks),
        archive["faces"][0]["attaching_word"] == [{"edge": "a", "orientation": 1}],
        len(encoded) > 0,
    )
    return _seal(Report(
        IDENTIFIER, FORMAT_VERSION, SOURCE_PINS, len(encoded),
        archive["archive_digest"], roundtrip, attacks,
        sum(row.rejected for row in attacks), True, False, False, False,
        False, False, sum(not check for check in checks),
        "a-canonical-versioned-finite-two-complex-format-retains-oriented-edges-ordered-based-attaching-words-sequential-forest-fold-stages-and-open-typed-adapter-slots-with-separate-semantic-and-byte-seals-while-twelve-hostile-fixtures-reject-dangling-duplicate-open-misoriented-basepoint-fold-cycle-face-crossing-partition-adapter-and-serialization-failures-without-reading-or-retrofitting-work2",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.format_version == FORMAT_VERSION and report.roundtrip_exact
        and report.attacks_rejected == 12 and report.attaching_words_retained
        and not report.boundary_matrices_treated_as_sufficient
        and not report.fold_cycles_accepted and not report.fold_edges_in_faces_accepted
        and not report.adapter_ontology_fixed and not report.work2_incidence_read
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 490 typed two-complex format")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
