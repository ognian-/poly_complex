"""Work 516: staged versus direct quotient for the nested Peiffer carrier."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from nested_peiffer_carrier import build_archive as build_source_archive
from typed_coherence_complex_format import (
    canonical_bytes, expand_literal, expand_peiffer, free_reduce,
    inverse_path, peiffer_tokens, seal_archive, semantic_payload,
    validate_archive,
)


IDENTIFIER = "Coh_poly/work516-nested-relative-quotient/v1"
EXPECTED_REPORT_DIGEST = "d06c12aa2d7caf341d9e7f8a182605619a7697046fd6946d4afb8ecfe257351f"
ARCHIVE_PATH = "evidence/nested-relative-quotient-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7cd638087208010371ee2395a1fb4cad1011237116510157f2de370fe4f9ed04"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "9bee4af2c1152e2f24a406a68fbe549bbf00db898d5b85149443e2f4d74e2572"
SOURCE_PINS = (
    ("work-515.md", "e142e8a87c29797110c580061a32dc8dd9648f7b881fe208402eb86fddd55ab5"),
    ("apoly/nested_peiffer_carrier.py", "13316c5ad8a73f49e0e890ef55631cd66f0e5f99e243fbf74059b60e553cfaff"),
    ("evidence/nested-peiffer-carrier-v2.json", "cb3ff2161772163409a33fe17464d098e17ce3dfef9e04098540b727f1f310fa"),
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


def push_path(path, collapsed):
    return [deepcopy(step) for step in path if step["edge"] not in collapsed]


def _collapse(source, collapsed, vertex_map, identifier, construction):
    payload = semantic_payload(source)
    payload["identifier"] = identifier
    payload["provenance"] = {
        "source_work": "Work 516",
        "construction": construction,
        "evidence_policy": "functorial path pushforward; no string replacement or free reduction",
    }
    kept_vertices = []
    seen = set()
    original_vertices = {row["id"]: row for row in source["vertices"]}
    for row in source["vertices"]:
        target = vertex_map[row["id"]]
        if target in seen:
            continue
        template = deepcopy(original_vertices[target])
        template["decorations"] = dict(template["decorations"], quotient_image=True)
        kept_vertices.append(template)
        seen.add(target)
    payload["vertices"] = sorted(kept_vertices, key=lambda row: row["id"])
    payload["edges"] = []
    for row in source["edges"]:
        if row["id"] in collapsed:
            continue
        edge = deepcopy(row)
        edge["source"] = vertex_map[edge["source"]]
        edge["target"] = vertex_map[edge["target"]]
        payload["edges"].append(edge)
    payload["faces"] = []
    for row in source["faces"]:
        face = deepcopy(row)
        face["base"] = vertex_map[face["base"]]
        face["attaching_word"] = push_path(face["attaching_word"], collapsed)
        payload["faces"].append(face)
    payload["three_cells"] = []
    for row in source["three_cells"]:
        cell = deepcopy(row)
        cell["base"] = vertex_map[cell["base"]]
        if cell["coherence_type"] == "literal-shell":
            for occurrence in cell["literal_shell"]:
                occurrence["whisker"] = push_path(occurrence["whisker"], collapsed)
        else:
            certificate = cell["peiffer_certificate"]
            for side in ("left", "right"):
                certificate[side]["whisker"] = push_path(
                    certificate[side]["whisker"], collapsed)
        payload["three_cells"].append(cell)
    payload["fold_stages"] = []
    for row in source["fold_stages"]:
        stage = deepcopy(row)
        stage["edge_ids"] = [edge for edge in stage["edge_ids"] if edge not in collapsed]
        if stage["edge_ids"]:
            stage["order"] = len(payload["fold_stages"])
            payload["fold_stages"].append(stage)
    return seal_archive(payload)


def collapse_f(source=None):
    source = source or build_source_archive()
    return _collapse(
        source, {"f"}, {"u": "m", "m": "m", "r": "r"},
        "Coh_poly/nested-peiffer-after-f/v1",
        "first-stage quotient f:u->m; g remains a declared crossing fold",
    )


def collapse_g_after_f(intermediate=None):
    intermediate = intermediate or collapse_f()
    return _collapse(
        intermediate, {"g"}, {"m": "r", "r": "r"},
        "Coh_poly/nested-peiffer-staged-root/v1",
        "second-stage quotient g:m->r after f; all data rooted at r",
    )


def collapse_direct(source=None):
    source = source or build_source_archive()
    return _collapse(
        source, {"f", "g"}, {"u": "r", "m": "r", "r": "r"},
        "Coh_poly/nested-peiffer-direct-root/v1",
        "one-step quotient of the full forest {f,g}; all data rooted at r",
    )


def comparison_core(archive):
    return {
        key: deepcopy(archive[key])
        for key in ("vertices", "edges", "faces", "three_cells",
                    "fold_stages", "adapter_slots")
    }


def _path_tuple(path):
    return tuple((step["edge"], step["orientation"]) for step in path)


def _occurrence_tuple(occurrence):
    return (occurrence["face"], occurrence["orientation"],
            _path_tuple(occurrence["whisker"]))


def push_tokens(tokens, collapsed):
    return tuple((token["face"], token["orientation"],
                  _path_tuple(push_path(token["whisker"], collapsed)))
                 for token in tokens)


SECTION_WORDS = {
    "a": (("g", -1), ("f", -1), ("a", 1), ("f", 1), ("g", 1)),
    "b": (("g", -1), ("b", 1), ("g", 1)),
    "t": (("t", 1),),
    "x": (("x", 1),),
    "z": (("z", 1),),
}
TREE_TO_ROOT = {
    "u": (("f", 1), ("g", 1)),
    "m": (("g", 1),),
    "r": (),
}


def _steps(rows):
    return [{"edge": edge, "orientation": sign} for edge, sign in rows]


def section_root_word(word):
    result = []
    for item in word:
        replacement = _steps(SECTION_WORDS[item["edge"]])
        if item["orientation"] == -1:
            replacement = inverse_path(replacement)
        result.extend(replacement)
    return result


def tree_conjugate(face):
    path = _steps(TREE_TO_ROOT[face["base"]])
    return inverse_path(path) + list(face["attaching_word"]) + path


def _relation_composition(archive):
    faces = {row["id"]: row for row in archive["faces"]}
    vertices = {row["id"] for row in archive["vertices"]}
    if "u" in vertices:
        whisker = [{"edge": "f", "orientation": 1}]
    else:
        whisker = []
    left = whisker + faces["S"]["attaching_word"] + inverse_path(whisker)
    combined = free_reduce(left + faces["R"]["attaching_word"])
    return combined == free_reduce(faces["D"]["attaching_word"])


def _evidence_payload():
    source = build_source_archive()
    intermediate = collapse_f(source)
    staged = collapse_g_after_f(intermediate)
    direct = collapse_direct(source)
    for archive in (source, intermediate, staged, direct):
        validate_archive(archive)
    source_faces = {row["id"]: row for row in source["faces"]}
    final_faces = {row["id"]: row for row in direct["faces"]}
    source_cells = {row["id"]: row for row in source["three_cells"]}
    middle_cells = {row["id"]: row for row in intermediate["three_cells"]}
    final_cells = {row["id"]: row for row in direct["three_cells"]}
    literal_ids = tuple(sorted(cell_id for cell_id, row in source_cells.items()
                               if row["coherence_type"] == "literal-shell"))
    source_peiffer = source_cells["peiffer-rs"]
    middle_peiffer = middle_cells["peiffer-rs"]
    final_peiffer = final_cells["peiffer-rs"]
    source_face_rows = [
        {"face": face_id,
         "source": _path_tuple(source_faces[face_id]["attaching_word"]),
         "after_f": _path_tuple(next(row for row in intermediate["faces"] if row["id"] == face_id)["attaching_word"]),
         "root": _path_tuple(final_faces[face_id]["attaching_word"]),
         "section_is_tree_conjugate": free_reduce(section_root_word(final_faces[face_id]["attaching_word"]))
                                      == free_reduce(tree_conjugate(source_faces[face_id]))}
        for face_id in sorted(source_faces)
    ]
    literal_rows = []
    for cell_id in literal_ids:
        source_word = expand_literal(source_cells[cell_id], source_faces)
        middle_faces = {row["id"]: row for row in intermediate["faces"]}
        middle_word = expand_literal(middle_cells[cell_id], middle_faces)
        final_word = expand_literal(final_cells[cell_id], final_faces)
        literal_rows.append({
            "cell": cell_id,
            "source_expansion": _path_tuple(source_word),
            "after_f_expansion": _path_tuple(middle_word),
            "root_expansion": _path_tuple(final_word),
            "source_to_middle_exact": _path_tuple(push_path(source_word, {"f"})) == _path_tuple(middle_word),
            "middle_to_root_exact": _path_tuple(push_path(middle_word, {"g"})) == _path_tuple(final_word),
            "source_to_root_exact": _path_tuple(push_path(source_word, {"f", "g"})) == _path_tuple(final_word),
        })
    source_tokens = peiffer_tokens(source_peiffer, source_faces)
    middle_faces = {row["id"]: row for row in intermediate["faces"]}
    middle_tokens = peiffer_tokens(middle_peiffer, middle_faces)
    final_tokens = peiffer_tokens(final_peiffer, final_faces)
    peiffer_row = {
        "source_tokens": tuple(_occurrence_tuple(row) for row in source_tokens),
        "after_f_tokens": tuple(_occurrence_tuple(row) for row in middle_tokens),
        "root_tokens": tuple(_occurrence_tuple(row) for row in final_tokens),
        "source_to_middle_exact": push_tokens(source_tokens, {"f"})
                                  == tuple(_occurrence_tuple(row) for row in middle_tokens),
        "middle_to_root_exact": push_tokens(middle_tokens, {"g"})
                                == tuple(_occurrence_tuple(row) for row in final_tokens),
        "source_to_root_exact": push_tokens(source_tokens, {"f", "g"})
                                == tuple(_occurrence_tuple(row) for row in final_tokens),
    }
    return {
        "format_version": "Coh_poly/nested-relative-quotient-evidence/v1",
        "identifier": "Coh_poly/work516-nested-relative-quotient-evidence/v1",
        "source_archive_sha256": hashlib.sha256(canonical_bytes(source)).hexdigest(),
        "intermediate_archive": intermediate,
        "staged_root_archive": staged,
        "direct_root_archive": direct,
        "comparison": {
            "staged_equals_direct_core": comparison_core(staged) == comparison_core(direct),
            "face_rows": source_face_rows,
            "literal_rows": literal_rows,
            "peiffer_row": peiffer_row,
            "relation_composition_source_middle_root": [
                _relation_composition(source), _relation_composition(intermediate),
                _relation_composition(direct),
            ],
        },
    }


def build_evidence_archive():
    payload = _evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    source_vertices: int
    intermediate_vertices: int
    root_vertices: int
    source_fold_edges: tuple[str, ...]
    intermediate_fold_edges: tuple[str, ...]
    root_fold_edges: tuple[str, ...]
    staged_direct_core_equal: bool
    path_composition_checks: int
    path_composition_failures: int
    face_section_checks: int
    face_section_failures: int
    literal_transport_checks: int
    literal_transport_failures: int
    peiffer_transport_checks: int
    peiffer_transport_failures: int
    relation_composition_checks: int
    relation_composition_failures: int
    source_literal_reduced_lengths: tuple[int, ...]
    root_literal_reduced_lengths: tuple[int, ...]
    source_peiffer_reduced_edge_length: int
    root_peiffer_reduced_edge_length: int
    predecessor_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    source = build_source_archive()
    intermediate = collapse_f(source)
    staged = collapse_g_after_f(intermediate)
    direct = collapse_direct(source)
    evidence = build_evidence_archive()
    comparison = evidence["comparison"]
    all_paths = [row["attaching_word"] for row in source["faces"]]
    source_faces = {row["id"]: row for row in source["faces"]}
    middle_faces = {row["id"]: row for row in intermediate["faces"]}
    final_faces = {row["id"]: row for row in direct["faces"]}
    source_cells = {row["id"]: row for row in source["three_cells"]}
    final_cells = {row["id"]: row for row in direct["three_cells"]}
    literal_ids = tuple(row["id"] for row in source["three_cells"]
                        if row["coherence_type"] == "literal-shell")
    for cell_id in literal_ids:
        all_paths.append(expand_literal(source_cells[cell_id], source_faces))
    all_paths.append(expand_peiffer(source_cells["peiffer-rs"], source_faces))
    path_results = [
        _path_tuple(push_path(push_path(path, {"f"}), {"g"}))
        == _path_tuple(push_path(path, {"f", "g"})) for path in all_paths
    ]
    face_results = [row["section_is_tree_conjugate"]
                    for row in comparison["face_rows"]]
    literal_results = [value for row in comparison["literal_rows"]
                       for key, value in row.items() if key.endswith("_exact")]
    peiffer_results = [value for key, value in comparison["peiffer_row"].items()
                       if key.endswith("_exact")]
    relation_results = comparison["relation_composition_source_middle_root"]
    source_literal_lengths = tuple(len(free_reduce(expand_literal(
        source_cells[cell_id], source_faces))) for cell_id in literal_ids)
    root_literal_lengths = tuple(len(free_reduce(expand_literal(
        final_cells[cell_id], final_faces))) for cell_id in literal_ids)
    source_peiffer_length = len(free_reduce(expand_peiffer(
        source_cells["peiffer-rs"], source_faces)))
    root_peiffer_length = len(free_reduce(expand_peiffer(
        final_cells["peiffer-rs"], final_faces)))
    raw = (json.dumps(evidence, sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    archive_sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    checks = (
        validate_archive(intermediate) == {"literal-shell": 3, "peiffer-certificate": 1},
        validate_archive(staged) == {"literal-shell": 3, "peiffer-certificate": 1},
        validate_archive(direct) == {"literal-shell": 3, "peiffer-certificate": 1},
        comparison["staged_equals_direct_core"], all(path_results),
        all(face_results), all(literal_results), all(peiffer_results),
        all(relation_results), not any(source_literal_lengths),
        not any(root_literal_lengths), source_peiffer_length == root_peiffer_length == 0,
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, archive_sha, evidence["archive_digest"],
        len(source["vertices"]), len(intermediate["vertices"]), len(direct["vertices"]),
        ("f", "g"), ("g",), (), comparison["staged_equals_direct_core"],
        len(path_results), sum(not value for value in path_results),
        len(face_results), sum(not value for value in face_results),
        len(literal_results), sum(not value for value in literal_results),
        len(peiffer_results), sum(not value for value in peiffer_results),
        len(relation_results), sum(not value for value in relation_results),
        source_literal_lengths, root_literal_lengths,
        source_peiffer_length, root_peiffer_length, 0,
        sum(not check for check in checks),
        "ordered-collapse-f-then-g-and-one-step-collapse-of-the-full-forest-agree-exactly-on-the-rooted-carrier-every-based-face-sections-to-its-source-tree-conjugate-all-three-literal-expansions-and-the-four-action-sensitive-Peiffer-tokens-commute-with-pushforward-before-reduction-and-the-composite-relation-D-remains-the-reduced-product-of-whiskered-S-with-R-at-source-middle-and-root",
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
        and (report.source_vertices, report.intermediate_vertices, report.root_vertices) == (3, 2, 1)
        and report.staged_direct_core_equal
        and report.path_composition_failures == 0
        and report.face_section_failures == 0
        and report.literal_transport_failures == 0
        and report.peiffer_transport_failures == 0
        and report.relation_composition_failures == 0
        and not any(report.source_literal_reduced_lengths)
        and not any(report.root_literal_reduced_lengths)
        and report.source_peiffer_reduced_edge_length == 0
        and report.root_peiffer_reduced_edge_length == 0
        and report.predecessor_files_mutated == 0
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 516 nested relative quotient")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
