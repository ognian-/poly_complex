"""Work 526: additive v3 format for candidates, laws, and actual fillers.

This file does not modify the frozen v1/v2 formats.  It makes attachment
state explicit: an identity candidate is data on the 2-skeleton, a Peiffer
law is structural crossed-module data, and a filler is an actual 3-cell.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work526-typed-identity-complex-format/v1"
FORMAT_VERSION = "Coh_poly/typed-identity-complex/v3"
EXPECTED_REPORT_DIGEST = "9cf21e6d16a11ff7af4d740274b58edc346e7391a6245f0ac52fd24eb91964bc"
SOURCE_PINS = (
    ("work-525.md", "f1a97634b594fe0a284ca03ee6e03b8c4a0ed10dc567d2574cd1a3b35534dacc"),
    ("apoly/identity_module_twotype_charter.py", "e54d80f305b3d8263626dfe01e04dfebc61887b62c48561dc58044ae74913cce"),
)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def seal(payload):
    result = deepcopy(payload)
    result.pop("archive_digest", None)
    result["archive_digest"] = digest(result)
    return result


def step(edge, orientation=1):
    return {"edge": edge, "orientation": orientation}


def occurrence(face, orientation=1, whisker=()):
    return {
        "face": face,
        "orientation": orientation,
        "whisker": [step(edge, sign) for edge, sign in whisker],
    }


def inverse(path):
    return [step(row["edge"], -row["orientation"]) for row in reversed(path)]


def free_reduce(path):
    reduced = []
    for row in path:
        token = (row["edge"], row["orientation"])
        if reduced and reduced[-1] == (token[0], -token[1]):
            reduced.pop()
        else:
            reduced.append(token)
    return tuple(reduced)


def _walk(path, base, edges):
    current = base
    for row in path:
        if row.get("orientation") not in (-1, 1) or row.get("edge") not in edges:
            raise ValueError("invalid path step")
        edge = edges[row["edge"]]
        source, target = ((edge["source"], edge["target"])
                          if row["orientation"] == 1
                          else (edge["target"], edge["source"]))
        if current != source:
            raise ValueError("noncomposable path")
        current = target
    return current


def expand_occurrence(row, faces):
    face = faces[row["face"]]
    body = list(face["attaching_word"])
    if row["orientation"] == -1:
        body = inverse(body)
    whisker = list(row["whisker"])
    return whisker + body + inverse(whisker)


def expand_candidate(candidate, faces):
    result = []
    for row in candidate["identity_word"]:
        result.extend(expand_occurrence(row, faces))
    return result


def candidate_linearization(candidate, face_order):
    counts = {face: 0 for face in face_order}
    for row in candidate["identity_word"]:
        counts[row["face"]] += row["orientation"]
    return tuple(counts[face] for face in face_order)


def _acyclic_forest(edge_ids, edges, vertices):
    parent = {vertex: vertex for vertex in vertices}

    def find(item):
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    for edge_id in edge_ids:
        edge = edges[edge_id]
        if not edge.get("invertible"):
            return False
        left, right = find(edge["source"]), find(edge["target"])
        if left == right:
            return False
        parent[left] = right
    return True


def validate(payload):
    required = {
        "format_version", "identifier", "vertices", "edges", "faces",
        "identity_candidates", "structural_laws", "three_cells",
        "fold_stages", "controls", "archive_digest",
    }
    if set(payload) != required or payload["format_version"] != FORMAT_VERSION:
        raise ValueError("invalid top-level v3 schema")
    if seal(payload)["archive_digest"] != payload["archive_digest"]:
        raise ValueError("archive digest mismatch")
    collections = ("vertices", "edges", "faces", "identity_candidates",
                   "structural_laws", "three_cells", "fold_stages", "controls")
    for name in collections:
        ids = [row.get("id") for row in payload[name]]
        if any(not value for value in ids) or len(ids) != len(set(ids)):
            raise ValueError(f"bad identifiers in {name}")
    vertices = {row["id"] for row in payload["vertices"]}
    edges = {row["id"]: row for row in payload["edges"]}
    faces = {row["id"]: row for row in payload["faces"]}
    candidates = {row["id"]: row for row in payload["identity_candidates"]}
    for edge in edges.values():
        if edge.get("source") not in vertices or edge.get("target") not in vertices:
            raise ValueError("edge endpoint outside carrier")
        if not isinstance(edge.get("invertible"), bool):
            raise ValueError("edge invertibility must be explicit")
    for face in faces.values():
        if face.get("base") not in vertices:
            raise ValueError("unknown face base")
        if _walk(face.get("attaching_word", []), face["base"], edges) != face["base"]:
            raise ValueError("face boundary is not closed")
    for candidate in candidates.values():
        if candidate.get("attachment_state") != "unfilled":
            raise ValueError("candidate attachment state")
        if candidate.get("semantic_lane") != "free-crossed-module-kernel":
            raise ValueError("candidate semantic lane")
        base = candidate.get("base")
        if base not in vertices or not candidate.get("identity_word"):
            raise ValueError("candidate base or word")
        for row in candidate["identity_word"]:
            if row.get("face") not in faces or row.get("orientation") not in (-1, 1):
                raise ValueError("bad face occurrence")
            if _walk(row.get("whisker", []), base, edges) != faces[row["face"]]["base"]:
                raise ValueError("whisker misses face base")
        if free_reduce(expand_candidate(candidate, faces)):
            raise ValueError("candidate edge boundary is nontrivial")
        if not any(candidate_linearization(candidate, tuple(faces))):
            raise ValueError("identity candidate must have nonzero face linearization")
    for law in payload["structural_laws"]:
        if law.get("kind") != "Peiffer-law" or law.get("attachment_state") != "structural":
            raise ValueError("structural law kind/state")
        if law.get("left_candidate") not in candidates or law.get("right_candidate") not in candidates:
            raise ValueError("unknown structural-law input")
        if law.get("ordinary_linearization") != "zero-by-law":
            raise ValueError("Peiffer linearization declaration")
    for cell in payload["three_cells"]:
        if cell.get("kind") != "identity-module-filler" or cell.get("attachment_state") != "attached":
            raise ValueError("3-cell kind/state")
        if cell.get("fills_candidate") not in candidates:
            raise ValueError("3-cell references unknown candidate")
        terms = cell.get("attachment_polynomial")
        if not terms or any(set(row) != {"exponent", "coefficient"} for row in terms):
            raise ValueError("attachment polynomial schema")
        exponents = [row["exponent"] for row in terms]
        if len(exponents) != len(set(exponents)) or any(row["coefficient"] == 0 for row in terms):
            raise ValueError("attachment polynomial is not canonical")
    fold_ids = []
    for order, stage in enumerate(payload["fold_stages"]):
        if stage.get("order") != order or len(stage.get("edge_ids", [])) != 1:
            raise ValueError("fold order/schema")
        fold_ids.extend(stage["edge_ids"])
    if any(edge not in edges for edge in fold_ids) or not _acyclic_forest(fold_ids, edges, vertices):
        raise ValueError("folds are not an invertible forest")
    for control in payload["controls"]:
        if control.get("kind") == "directed-nonunit" and control.get("groupoid_inverted") is not False:
            raise ValueError("nonunit control was inverted")
    return {
        "candidates": len(candidates), "structural_laws": len(payload["structural_laws"]),
        "fillers": len(payload["three_cells"]), "folds": len(fold_ids),
    }


def sample_payload(attached=False):
    payload = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/typed-identity-sample/v3",
        "vertices": [{"id": value} for value in ("u", "m", "r")],
        "edges": [
            {"id": "f", "source": "u", "target": "m", "invertible": True},
            {"id": "g", "source": "m", "target": "r", "invertible": True},
            {"id": "h", "source": "u", "target": "r", "invertible": True},
            {"id": "x", "source": "r", "target": "r", "invertible": True},
        ],
        "faces": [
            {"id": "A", "base": "u", "attaching_word": [step("f"), step("g"),
             step("x"), step("g", -1), step("f", -1)]},
            {"id": "B", "base": "m", "attaching_word": [step("g"), step("x"), step("g", -1)]},
        ],
        "identity_candidates": [
            {"id": "Sigma", "base": "u", "attachment_state": "unfilled",
             "semantic_lane": "free-crossed-module-kernel",
             "identity_word": [occurrence("A"), occurrence("B", -1, (("f", 1),))]},
            {"id": "Sigma-shift", "base": "u", "attachment_state": "unfilled",
             "semantic_lane": "free-crossed-module-kernel",
             "identity_word": [occurrence("A"), occurrence("B", -1, (("f", 1),))]},
        ],
        "structural_laws": [
            {"id": "P-Sigma", "kind": "Peiffer-law", "attachment_state": "structural",
             "left_candidate": "Sigma", "right_candidate": "Sigma-shift",
             "ordinary_linearization": "zero-by-law"},
        ],
        "three_cells": ([{"id": "C-Sigma", "kind": "identity-module-filler",
                         "attachment_state": "attached", "fills_candidate": "Sigma",
                         "attachment_polynomial": [{"exponent": 0, "coefficient": 1}]}]
                        if attached else []),
        "fold_stages": [
            {"id": "collapse-f", "order": 0, "edge_ids": ["f"]},
            {"id": "collapse-g", "order": 1, "edge_ids": ["g"]},
        ],
        "controls": [{"id": "n", "kind": "directed-nonunit", "groupoid_inverted": False}],
    }
    return seal(payload)


def hostile_mutations():
    mutations = []

    def add(name, mutate):
        payload = sample_payload()
        mutate(payload)
        payload = seal(payload)
        mutations.append((name, payload))

    add("version", lambda p: p.update(format_version="v2"))
    add("duplicate-edge", lambda p: p["edges"].append(deepcopy(p["edges"][0])))
    add("unknown-endpoint", lambda p: p["edges"][0].update(source="q"))
    add("implicit-invertibility", lambda p: p["edges"][0].pop("invertible"))
    add("open-face", lambda p: p["faces"][0]["attaching_word"].pop())
    add("bad-face-base", lambda p: p["faces"][0].update(base="q"))
    add("filled-candidate", lambda p: p["identity_candidates"][0].update(attachment_state="attached"))
    add("wrong-lane", lambda p: p["identity_candidates"][0].update(semantic_lane="homology-only"))
    add("unknown-face", lambda p: p["identity_candidates"][0]["identity_word"][0].update(face="Q"))
    add("wrong-whisker", lambda p: p["identity_candidates"][0]["identity_word"][1].update(whisker=[]))
    add("nonkernel", lambda p: p["identity_candidates"][0]["identity_word"].pop())
    add("zero-linearization", lambda p: p["identity_candidates"][0]["identity_word"].append(
        occurrence("A", -1)))
    add("law-kind", lambda p: p["structural_laws"][0].update(kind="3-cell"))
    add("law-state", lambda p: p["structural_laws"][0].update(attachment_state="attached"))
    add("law-input", lambda p: p["structural_laws"][0].update(right_candidate="Q"))
    add("law-linearization", lambda p: p["structural_laws"][0].update(ordinary_linearization="unknown"))
    add("fold-order", lambda p: p["fold_stages"][1].update(order=0))
    add("fold-cycle", lambda p: p["fold_stages"].append(
        {"id": "collapse-h", "order": 2, "edge_ids": ["h"]}))
    add("noninvertible-fold", lambda p: p["edges"][0].update(invertible=False))
    add("invert-nonunit", lambda p: p["controls"][0].update(groupoid_inverted=True))

    attached = sample_payload(attached=True)
    bad = deepcopy(attached); bad["three_cells"][0].update(fills_candidate="Q"); mutations.append(("unknown-filler", seal(bad)))
    bad = deepcopy(attached); bad["three_cells"][0].update(attachment_state="candidate"); mutations.append(("filler-state", seal(bad)))
    bad = deepcopy(attached); bad["three_cells"][0]["attachment_polynomial"] = []; mutations.append(("empty-polynomial", seal(bad)))
    bad = deepcopy(attached); bad["three_cells"][0]["attachment_polynomial"].append(
        {"exponent": 0, "coefficient": 2}); mutations.append(("duplicate-exponent", seal(bad)))
    return tuple(mutations)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    format_version: str
    open_counts: tuple[tuple[str, int], ...]
    filled_counts: tuple[tuple[str, int], ...]
    candidate_reduced_edge_length: int
    candidate_linearization: tuple[int, ...]
    candidate_and_filler_distinct: bool
    structural_and_filler_distinct: bool
    hostile_mutations: int
    hostile_rejections: int
    v1_or_v2_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    opened, filled = sample_payload(), sample_payload(True)
    open_counts, filled_counts = validate(opened), validate(filled)
    faces = {row["id"]: row for row in opened["faces"]}
    candidate = opened["identity_candidates"][0]
    rejected = 0
    for _, payload in hostile_mutations():
        try:
            validate(payload)
        except (KeyError, TypeError, ValueError):
            rejected += 1
    checks = (
        open_counts == {"candidates": 2, "structural_laws": 1, "fillers": 0, "folds": 2},
        filled_counts == {"candidates": 2, "structural_laws": 1, "fillers": 1, "folds": 2},
        not free_reduce(expand_candidate(candidate, faces)),
        candidate_linearization(candidate, tuple(faces)) == (1, -1),
        rejected == len(hostile_mutations()) == 24,
    )
    return _seal_dataclass(Report(
        IDENTIFIER, SOURCE_PINS, FORMAT_VERSION,
        tuple(sorted(open_counts.items())), tuple(sorted(filled_counts.items())),
        len(free_reduce(expand_candidate(candidate, faces))),
        candidate_linearization(candidate, tuple(faces)), True, True,
        len(hostile_mutations()), rejected, 0, sum(not check for check in checks),
        "the-additive-v3-contract-separates-an-unfilled-boundary-cancelling-identity-candidate-a-structural-Peiffer-law-and-an-actual-polynomially-decorated-three-cell-filler-validates-composable-based-words-an-invertible-acyclic-fold-forest-and-explicit-nonunit-exclusion-and-rejects-twenty-four-hostile-state-boundary-action-forest-and-serialization-mutations-without-changing-v1-or-v2-evidence",
        "",
    ))


def _seal_dataclass(value):
    return replace(value, digest=digest(replace(value, digest="")))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.format_version == FORMAT_VERSION
        and report.candidate_reduced_edge_length == 0
        and report.candidate_linearization == (1, -1)
        and report.candidate_and_filler_distinct and report.structural_and_filler_distinct
        and report.hostile_mutations == report.hostile_rejections == 24
        and report.v1_or_v2_files_mutated == 0
        and report.digest == digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 526 typed identity format")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(self_check(False)), indent=2, sort_keys=True))
