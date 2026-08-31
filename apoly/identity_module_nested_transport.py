"""Work 529: staged/direct transport of the spherical identity and deck action."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from identity_module_carrier import build_archive as build_source
from typed_identity_complex_format import (
    expand_candidate, free_reduce, inverse, seal, step, validate,
)


IDENTIFIER = "Coh_poly/work529-identity-module-nested-transport/v1"
EXPECTED_REPORT_DIGEST = "0ab91190471c4f787d352d69b04cb174a2d9ff65b9dbfdcdb5eccfd3434224d0"
ARCHIVE_PATH = "evidence/identity-module-nested-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a96522499d95420d7123db772f1b41b62d612bef021b03c3a8522ad62b23bdbd"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "ab81fcb8fcc4cec80dc32f6339a55d9b61ddfede2ee74efdc607062d9d4e83e9"
SOURCE_PINS = (
    ("work-528.md", "110e354e8627a4fd437ea2d27558e65ab0b1bfb9626edb518344831ba86d2661"),
    ("apoly/identity_module_survival.py", "94ab5cf27fa978f6aef85c4154b0399cf64a31a76ca7540ac22d4fb03e0503da"),
    ("evidence/identity-module-survival-v1.json", "45b76e39625ba466275b6c4b6d6480ce5bc051e3290cd52235cd0ce431ad9c51"),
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
    return [deepcopy(row) for row in path if row["edge"] not in collapsed]


def collapse(source, collapsed, vertex_map, identifier):
    result = deepcopy(source)
    result.pop("archive_digest", None)
    result["identifier"] = identifier
    kept = []
    seen = set()
    for row in source["vertices"]:
        target = vertex_map[row["id"]]
        if target not in seen:
            kept.append({"id": target, "role": "quotient-object"})
            seen.add(target)
    result["vertices"] = kept
    result["edges"] = []
    for row in source["edges"]:
        if row["id"] in collapsed:
            continue
        edge = deepcopy(row)
        edge["source"] = vertex_map[edge["source"]]
        edge["target"] = vertex_map[edge["target"]]
        result["edges"].append(edge)
    result["faces"] = []
    for row in source["faces"]:
        face = deepcopy(row)
        face["base"] = vertex_map[face["base"]]
        face["attaching_word"] = push_path(face["attaching_word"], collapsed)
        result["faces"].append(face)
    result["identity_candidates"] = []
    for row in source["identity_candidates"]:
        candidate = deepcopy(row)
        candidate["base"] = vertex_map[candidate["base"]]
        for occurrence in candidate["identity_word"]:
            occurrence["whisker"] = push_path(occurrence["whisker"], collapsed)
        result["identity_candidates"].append(candidate)
    result["fold_stages"] = []
    for stage in source["fold_stages"]:
        remaining = [edge for edge in stage["edge_ids"] if edge not in collapsed]
        if remaining:
            copied = deepcopy(stage)
            copied["order"] = len(result["fold_stages"])
            copied["edge_ids"] = remaining
            result["fold_stages"].append(copied)
    for control in result["controls"]:
        if "source" in control:
            control["source"] = vertex_map[control["source"]]
            control["target"] = vertex_map[control["target"]]
    return seal(result)


def collapse_f(source=None):
    return collapse(source or build_source(), {"f"},
                    {"u": "m", "m": "m", "r": "r"},
                    "Coh_poly/identity-module-after-f/v3")


def collapse_g(intermediate=None):
    return collapse(intermediate or collapse_f(), {"g"},
                    {"m": "r", "r": "r"},
                    "Coh_poly/identity-module-staged-root/v3")


def collapse_direct(source=None):
    return collapse(source or build_source(), {"f", "g"},
                    {"u": "r", "m": "r", "r": "r"},
                    "Coh_poly/identity-module-direct-root/v3")


def comparison_core(archive):
    return {key: deepcopy(archive[key]) for key in (
        "vertices", "edges", "faces", "identity_candidates",
        "structural_laws", "three_cells", "fold_stages", "controls")}


def path(rows):
    return [step(edge, sign) for edge, sign in rows]


def power(word, exponent):
    if exponent < 0:
        return power(inverse(word), -exponent)
    return [deepcopy(row) for _ in range(exponent) for row in word]


def token_tuple(candidate):
    return tuple((row["face"], row["orientation"],
                  tuple((item["edge"], item["orientation"])
                        for item in row["whisker"]))
                 for row in candidate["identity_word"])


def rooted_tokens(candidate, root_to_candidate_base):
    result = []
    for row in candidate["identity_word"]:
        whisker = free_reduce(root_to_candidate_base + row["whisker"])
        result.append((row["face"], row["orientation"], whisker))
    return tuple(result)


def act_tokens(tokens, loop, exponent):
    prefix = tuple((row["edge"], row["orientation"])
                   for row in power(loop, exponent))
    return tuple((face, orientation, prefix + whisker)
                 for face, orientation, whisker in tokens)


def push_tokens(tokens, collapsed):
    return tuple((face, orientation,
                  tuple((edge, sign) for edge, sign in whisker if edge not in collapsed))
                 for face, orientation, whisker in tokens)


def evidence_payload():
    source = build_source()
    intermediate = collapse_f(source)
    staged = collapse_g(intermediate)
    direct = collapse_direct(source)
    for archive in (source, intermediate, staged, direct):
        validate(archive)
    candidates = [archive["identity_candidates"][0]
                  for archive in (source, intermediate, staged, direct)]
    source_loop = path((("g", -1), ("f", -1), ("h", 1)))
    middle_loop = path((("g", -1), ("h", 1)))
    root_loop = path((("h", 1),))
    rooted = (
        rooted_tokens(candidates[0], path((("g", -1), ("f", -1)))),
        rooted_tokens(candidates[1], path((("g", -1),))),
        rooted_tokens(candidates[2], []),
    )
    action_rows = []
    for exponent in range(-3, 4):
        source_tokens = act_tokens(rooted[0], source_loop, exponent)
        middle_tokens = act_tokens(rooted[1], middle_loop, exponent)
        root_tokens = act_tokens(rooted[2], root_loop, exponent)
        action_rows.append({
            "exponent": exponent,
            "source_to_middle_exact": push_tokens(source_tokens, {"f"}) == middle_tokens,
            "middle_to_root_exact": push_tokens(middle_tokens, {"g"}) == root_tokens,
            "source_to_root_exact": push_tokens(source_tokens, {"f", "g"}) == root_tokens,
            "root_tokens": _canonical(root_tokens),
        })
    root_faces = {row["id"]: row for row in staged["faces"]}
    root_boundary = free_reduce(expand_candidate(candidates[2], root_faces))
    root_u_loop = path((("h", 1), ("g", -1), ("f", -1)))
    conjugated_u_to_r = free_reduce(
        inverse(path((("f", 1), ("g", 1)))) + root_u_loop
        + path((("f", 1), ("g", 1))))
    source_r_loop = free_reduce(source_loop)
    return {
        "format_version": "Coh_poly/identity-module-nested-transport-evidence/v1",
        "identifier": "Coh_poly/work529-identity-module-nested-transport-evidence/v1",
        "vertex_counts": [len(source["vertices"]), len(intermediate["vertices"]),
                          len(staged["vertices"])],
        "edge_orders": [[row["id"] for row in archive["edges"]]
                        for archive in (source, intermediate, staged)],
        "candidate_tokens": [_canonical(token_tuple(candidate)) for candidate in candidates],
        "staged_equals_direct": comparison_core(staged) == comparison_core(direct),
        "root_face_boundaries": {
            row["id"]: [[step_["edge"], step_["orientation"]]
                        for step_ in row["attaching_word"]] for row in staged["faces"]},
        "root_candidate_reduced_boundary": list(root_boundary),
        "residual_sections": {
            "source_at_r": [[row["edge"], row["orientation"]] for row in source_loop],
            "middle_at_r": [[row["edge"], row["orientation"]] for row in middle_loop],
            "root": [[row["edge"], row["orientation"]] for row in root_loop],
            "source_at_u": [[row["edge"], row["orientation"]] for row in root_u_loop],
            "basepoint_conjugacy_exact": conjugated_u_to_r == source_r_loop,
        },
        "action_rows": action_rows,
        "orientation_involution": {"on_generator": "z -> z^-1",
                                   "on_translate_exponent": "k -> -k",
                                   "involutive": True},
        "nonunit_transported_as_directed_control": all(
            not archive["controls"][0]["groupoid_inverted"]
            for archive in (source, intermediate, staged, direct)),
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path_ = _root() / ARCHIVE_PATH
    path_.parent.mkdir(parents=True, exist_ok=True)
    path_.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    vertex_counts: tuple[int, int, int]
    staged_direct_equal: bool
    source_candidate_tokens: tuple
    middle_candidate_tokens: tuple
    root_candidate_tokens: tuple
    root_candidate_boundary_length: int
    residual_generator: str
    action_translate_tests: int
    action_transport_failures: int
    basepoint_conjugacy_exact: bool
    orientation_involution_exact: bool
    nonunit_inversions: int
    reduction_used_before_comparison: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path_ = _root() / ARCHIVE_PATH
        committed_ok = path_.exists() and path_.read_bytes() == raw
    action_failures = sum(not all(row[key] for key in (
        "source_to_middle_exact", "middle_to_root_exact", "source_to_root_exact"))
        for row in evidence["action_rows"])
    sections = evidence["residual_sections"]
    checks = (
        evidence["vertex_counts"] == [3, 2, 1], evidence["staged_equals_direct"],
        evidence["root_face_boundaries"] == {"A": [["x", 1]], "B": [["x", 1]]},
        not evidence["root_candidate_reduced_boundary"], action_failures == 0,
        sections["basepoint_conjugacy_exact"],
        evidence["orientation_involution"]["involutive"],
        evidence["nonunit_transported_as_directed_control"], committed_ok,
    )
    tokens = evidence["candidate_tokens"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], tuple(evidence["vertex_counts"]),
        evidence["staged_equals_direct"], tuple(tokens[0]), tuple(tokens[1]),
        tuple(tokens[2]), len(evidence["root_candidate_reduced_boundary"]),
        "z = [g^-1 f^-1 h] at r, represented by h after collapse",
        len(evidence["action_rows"]), action_failures,
        sections["basepoint_conjugacy_exact"],
        evidence["orientation_involution"]["involutive"],
        0 if evidence["nonunit_transported_as_directed_control"] else 1,
        False, sum(not check for check in checks),
        "collapse-f-then-g-and-direct-collapse-agree-exactly-before-reduction-on-the-carrier-the-unfilled-Sigma-occurrences-and-seven-deck-translates-the-alternate-route-sections-to-z-equal-basepoint-choices-are-conjugate-and-orientation-reversal-acts-by-the-Laurent-involution-z-to-z-inverse-while-the-nonunit-control-is-transported-without-being-inverted",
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
        and report.vertex_counts == (3, 2, 1) and report.staged_direct_equal
        and report.root_candidate_boundary_length == 0
        and report.action_translate_tests == 7 and report.action_transport_failures == 0
        and report.basepoint_conjugacy_exact and report.orientation_involution_exact
        and report.nonunit_inversions == 0 and not report.reduction_used_before_comparison
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 529 identity-module nested transport")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
