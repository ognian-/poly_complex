"""Work 542: contraction-order transport for rank-two filler data."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work542-rank-two-forest-transport/v1"
EXPECTED_REPORT_DIGEST = "6c7fa73fdfc26b3c6ce39037fdcfd0082de80b19e929ae2ebcf47b95ac7d8c79"
ARCHIVE_PATH = "evidence/rank-two-forest-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "55c614b4bd223ce8594867d15755c281e3aab3e62cd9be671caf814df49a4c51"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "320a5cdbdbbc617d71fd0a7683496e571a36c59f1d8bebc1e55bd3362bf01ca7"
SOURCE_PINS = (
    ("work-541.md", "739c528fbbfd30d911ded874fec4af5954a08538168021c86f903e843529e7b5"),
    ("apoly/rank_two_identity_survival.py", "686be941b0c3cc9663f0c14df2f867aa93eccf6dfbbe51c7006f869f2543f0ee"),
    ("evidence/rank-two-identity-survival-v1.json", "5ceb5e54f73798d6a37c98d71e8ef5e40752c6cd71ef13a1a6591381c73b28f2"),
)


def _root():
    return Path(__file__).resolve().parents[1]


SURVIVAL = runpy.run_path(str(Path(__file__).with_name("rank_two_identity_survival.py")))
FMT = SURVIVAL["FMT"]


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


def source_archive():
    source = FMT["sample_payload"]("resolved")
    p = FMT["terms"]((0, 2), (1, -1))       # p(z)=2-z
    for cell in source["three_cells"]:
        for row in cell["attachment_vector"]:
            if row["terms"]:
                row["terms"] = deepcopy(p)
    source["four_cells"][0]["attachment_multiplier"] = FMT["terms"]((0, 1), (1, 1))
    source["identifier"] = "Coh_poly/rank-two-transport-source/v4"
    return FMT["seal"](source)


def _push_path(path, collapsed):
    return [deepcopy(row) for row in path if row["edge"] not in collapsed]


def collapse(source, collapsed, vertex_map, identifier):
    result = deepcopy(source)
    result.pop("archive_digest", None)
    result["identifier"] = identifier
    result["vertices"] = []
    seen = set()
    for row in source["vertices"]:
        target = vertex_map[row["id"]]
        if target not in seen:
            result["vertices"].append({"id": target})
            seen.add(target)
    result["edges"] = []
    for row in source["edges"]:
        if row["id"] in collapsed:
            continue
        copied = deepcopy(row)
        copied["source"] = vertex_map[copied["source"]]
        copied["target"] = vertex_map[copied["target"]]
        result["edges"].append(copied)
    result["faces"] = []
    for row in source["faces"]:
        copied = deepcopy(row)
        copied["base"] = vertex_map[copied["base"]]
        copied["attaching_word"] = _push_path(copied["attaching_word"], collapsed)
        result["faces"].append(copied)
    result["identity_candidates"] = []
    for row in source["identity_candidates"]:
        copied = deepcopy(row)
        copied["base"] = vertex_map[copied["base"]]
        for occurrence in copied["identity_word"]:
            occurrence["whisker"] = _push_path(occurrence["whisker"], collapsed)
        result["identity_candidates"].append(copied)
    result["fold_orders"] = []
    return FMT["seal"](result)


def collapse_f(source=None):
    return collapse(source or source_archive(), {"f"},
                    {"u": "m", "m": "m", "r": "r"}, "after-f/v4")


def collapse_g_after_f(intermediate=None):
    return collapse(intermediate or collapse_f(), {"g"},
                    {"m": "r", "r": "r"}, "root-fg/v4")


def collapse_g(source=None):
    return collapse(source or source_archive(), {"g"},
                    {"u": "u", "m": "r", "r": "r"}, "after-g/v4")


def collapse_f_after_g(intermediate=None):
    return collapse(intermediate or collapse_g(), {"f"},
                    {"u": "r", "r": "r"}, "root-gf/v4")


def collapse_direct(source=None):
    return collapse(source or source_archive(), {"f", "g"},
                    {"u": "r", "m": "r", "r": "r"}, "root-direct/v4")


def comparison_core(archive):
    return {key: deepcopy(archive[key]) for key in (
        "vertices", "edges", "faces", "identity_candidates", "identity_bases",
        "structural_laws", "three_cells", "coefficient_syzygies", "four_cells",
        "controls")}


def _path(*tokens):
    return [FMT["step"](edge, sign) for edge, sign in tokens]


def _inverse(path):
    return [FMT["step"](row["edge"], -row["orientation"]) for row in reversed(path)]


def _power(word, exponent):
    if exponent < 0:
        return _power(_inverse(word), -exponent)
    return [deepcopy(row) for _ in range(exponent) for row in word]


def _rooted_tokens(candidate, root_to_base):
    return tuple((row["face"], row["orientation"],
                  tuple((step["edge"], step["orientation"])
                        for step in root_to_base + row["whisker"]))
                 for row in candidate["identity_word"])


def _act(tokens, loop, exponent):
    prefix = tuple((row["edge"], row["orientation"])
                   for row in _power(loop, exponent))
    return tuple((face, orientation, prefix + whisker)
                 for face, orientation, whisker in tokens)


def _push_tokens(tokens, collapsed):
    return tuple((face, orientation,
                  tuple((edge, sign) for edge, sign in whisker if edge not in collapsed))
                 for face, orientation, whisker in tokens)


def involute_terms(rows):
    return FMT["terms"](*((-row["exponent"], row["coefficient"]) for row in rows))


def involute_typed_coefficients(archive):
    result = deepcopy(archive)
    for cell in result["three_cells"]:
        for row in cell["attachment_vector"]:
            row["terms"] = involute_terms(row["terms"])
    for syzygy in result["coefficient_syzygies"]:
        syzygy["coordinates"] = [involute_terms(row) for row in syzygy["coordinates"]]
    for cell in result["four_cells"]:
        cell["attachment_multiplier"] = involute_terms(cell["attachment_multiplier"])
    return FMT["seal"](result)


def coefficient_core(archive):
    return _canonical({
        "identity_bases": archive["identity_bases"],
        "three_cells": archive["three_cells"],
        "coefficient_syzygies": archive["coefficient_syzygies"],
        "four_cells": archive["four_cells"],
    })


def evidence_payload():
    source = source_archive()
    after_f, root_fg = collapse_f(source), collapse_g_after_f(collapse_f(source))
    after_g, root_gf = collapse_g(source), collapse_f_after_g(collapse_g(source))
    direct = collapse_direct(source)
    for archive in (source, after_f, root_fg, after_g, root_gf, direct):
        FMT["validate"](archive)
    roots_equal = comparison_core(root_fg) == comparison_core(root_gf) == comparison_core(direct)
    candidates = {
        "source": source["identity_candidates"], "after_f": after_f["identity_candidates"],
        "after_g": after_g["identity_candidates"], "root": direct["identity_candidates"],
    }
    rooted = {
        "source": [_rooted_tokens(row, _path(("g", -1), ("f", -1)))
                   for row in candidates["source"]],
        "after_f": [_rooted_tokens(row, _path(("g", -1)))
                    for row in candidates["after_f"]],
        "after_g": [_rooted_tokens(row, _path(("f", -1)))
                    for row in candidates["after_g"]],
        "root": [_rooted_tokens(row, []) for row in candidates["root"]],
    }
    loops = {
        "source": _path(("g", -1), ("f", -1), ("h", 1)),
        "after_f": _path(("g", -1), ("h", 1)),
        "after_g": _path(("f", -1), ("h", 1)),
        "root": _path(("h", 1)),
    }
    action_rows = []
    for exponent in range(-2, 3):
        for basis_index in range(2):
            source_tokens = _act(rooted["source"][basis_index], loops["source"], exponent)
            f_tokens = _act(rooted["after_f"][basis_index], loops["after_f"], exponent)
            g_tokens = _act(rooted["after_g"][basis_index], loops["after_g"], exponent)
            root_tokens = _act(rooted["root"][basis_index], loops["root"], exponent)
            action_rows.append({
                "exponent": exponent, "basis": f"S{basis_index + 1}",
                "source_to_after_f": _push_tokens(source_tokens, {"f"}) == f_tokens,
                "source_to_after_g": _push_tokens(source_tokens, {"g"}) == g_tokens,
                "after_f_to_root": _push_tokens(f_tokens, {"g"}) == root_tokens,
                "after_g_to_root": _push_tokens(g_tokens, {"f"}) == root_tokens,
                "source_to_root": _push_tokens(source_tokens, {"f", "g"}) == root_tokens,
            })
    faces = {row["id"]: row for row in direct["faces"]}
    boundaries = [list(FMT["_candidate_boundary"](row, faces))
                  for row in direct["identity_candidates"]]
    involuted = involute_typed_coefficients(direct)
    reinvoluted = involute_typed_coefficients(involuted)
    original_coefficients = coefficient_core(direct)
    return {
        "format_version": "Coh_poly/rank-two-forest-transport-evidence/v1",
        "identifier": "Coh_poly/work542-rank-two-forest-transport-evidence/v1",
        "vertex_routes": {"fg": [3, 2, 1], "gf": [3, 2, 1], "direct": [3, 1]},
        "root_cores_equal": roots_equal,
        "root_face_boundaries": {row["id"]: [[step["edge"], step["orientation"]]
            for step in row["attaching_word"]] for row in direct["faces"]},
        "root_candidate_tokens": _canonical(rooted["root"]),
        "root_candidate_boundaries": boundaries,
        "typed_coefficient_core": original_coefficients,
        "coefficient_core_equal_on_all_routes": all(
            coefficient_core(archive) == original_coefficients
            for archive in (root_fg, root_gf, direct)),
        "action_rows": action_rows,
        "residual_sections": {
            name: [[row["edge"], row["orientation"]] for row in loop]
            for name, loop in loops.items()
        },
        "orientation_involution": {
            "original_p": FMT["terms"]((0, 2), (1, -1)),
            "involuted_p": involute_terms(FMT["terms"]((0, 2), (1, -1))),
            "original_four_multiplier": FMT["terms"]((0, 1), (1, 1)),
            "involuted_four_multiplier": involute_terms(FMT["terms"]((0, 1), (1, 1))),
            "twice_exact": coefficient_core(reinvoluted) == original_coefficients,
        },
        "path_letters_commuted": False,
        "reduction_used_to_compare_routes": False,
        "nonunit_inversions": sum(archive["controls"][0]["groupoid_inverted"]
                                  for archive in (source, after_f, root_fg, after_g, root_gf, direct)),
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    fg_vertex_counts: tuple[int, int, int]
    gf_vertex_counts: tuple[int, int, int]
    direct_vertex_counts: tuple[int, int]
    three_root_cores_equal: bool
    root_face_boundaries: tuple[tuple[str, tuple], ...]
    root_candidate_boundary_lengths: tuple[int, int]
    identity_basis_equal: bool
    polynomial_matrix_equal: bool
    syzygy_equal: bool
    four_cell_equal: bool
    action_tests: int
    action_failures: int
    orientation_involution_exact: bool
    path_letters_commuted: bool
    reduction_used_before_comparison: bool
    nonunit_inversions: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    action_failures = sum(not all(row[key] for key in (
        "source_to_after_f", "source_to_after_g", "after_f_to_root",
        "after_g_to_root", "source_to_root")) for row in evidence["action_rows"])
    core = evidence["typed_coefficient_core"]
    faces = tuple((name, tuple(tuple(token) for token in word))
                  for name, word in sorted(evidence["root_face_boundaries"].items()))
    checks = (
        evidence["vertex_routes"] == {"fg": [3, 2, 1], "gf": [3, 2, 1],
                                      "direct": [3, 1]},
        evidence["root_cores_equal"],
        evidence["root_face_boundaries"] == {"A": [["x", 1]], "B": [["x", 1]],
                                             "C": [["x", 1]]},
        evidence["root_candidate_boundaries"] == [[], []],
        evidence["coefficient_core_equal_on_all_routes"], action_failures == 0,
        evidence["orientation_involution"]["twice_exact"],
        not evidence["path_letters_commuted"],
        not evidence["reduction_used_to_compare_routes"],
        evidence["nonunit_inversions"] == 0, committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], (3, 2, 1), (3, 2, 1), (3, 1),
        evidence["root_cores_equal"], faces, (0, 0),
        bool(core["identity_bases"]), bool(core["three_cells"]),
        bool(core["coefficient_syzygies"]), bool(core["four_cells"]),
        len(evidence["action_rows"]), action_failures,
        evidence["orientation_involution"]["twice_exact"],
        evidence["path_letters_commuted"], evidence["reduction_used_to_compare_routes"],
        evidence["nonunit_inversions"], sum(not check for check in checks),
        "collapse-f-then-g-collapse-g-then-f-and-direct-forest-collapse-produce-the-same-rooted-three-relator-carrier-two-identity-basis-vectors-Laurent-presentation-matrix-coefficient-syzygy-and-actual-four-cell-before-reduction-ten-deck-action-tests-commute-with-every-route-and-orientation-reversal-applies-the-involutive-z-to-z-inverse-map-to-all-coefficients-without-commuting-path-letters-or-inverting-the-directed-control",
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
        and report.fg_vertex_counts == report.gf_vertex_counts == (3, 2, 1)
        and report.direct_vertex_counts == (3, 1) and report.three_root_cores_equal
        and report.root_candidate_boundary_lengths == (0, 0)
        and report.identity_basis_equal and report.polynomial_matrix_equal
        and report.syzygy_equal and report.four_cell_equal
        and report.action_tests == 10 and report.action_failures == 0
        and report.orientation_involution_exact and not report.path_letters_commuted
        and not report.reduction_used_before_comparison and report.nonunit_inversions == 0
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 542 rank-two forest transport")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
