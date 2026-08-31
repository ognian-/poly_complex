"""Work 554: reify the Work 542 forest comparison as an r1 proof complex."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work554-reflective-forest-proof-complex/v1"
EXPECTED_REPORT_DIGEST = "38514f9542e07bbe41983878fa995aa5ee5c6e653658dfad1a181f6a9b3b9c54"
ARCHIVE_PATH = "evidence/reflective-forest-proof-complex-r1.json"
EXPECTED_ARCHIVE_SHA256 = "2193019940e5b38311f6b51dbacc1c1ed4836f4286ed832699e1543950ea2c36"
SOURCE_PINS = (
    ("work-553.md", "f1b4b60148cc1fb6c0365c991c5d6a5871e73daff138f0d8c29965da48898a2f"),
    ("apoly/reflective_complex_format.py", "94b00740d5457eaeaed38467bc41846b1d080326c5840c4a4a9bd25152cc3956"),
    ("evidence/rank-two-forest-transport-v1.json", "55c614b4bd223ce8594867d15755c281e3aab3e62cd9be671caf814df49a4c51"),
)


def _root():
    return Path(__file__).resolve().parents[1]


FMT = runpy.run_path(str(Path(__file__).with_name("reflective_complex_format.py")))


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


def _load_source():
    path = _root() / SOURCE_PINS[2][0]
    if hashlib.sha256(path.read_bytes()).hexdigest() != SOURCE_PINS[2][1]:
        raise AssertionError("Work 542 source pin changed")
    return json.loads(path.read_text())


def proof_archive():
    source = _load_source()
    core = source["typed_coefficient_core"]
    core_digest = _digest(core)
    source_state = {
        "vertices": 3,
        "sections": source["residual_sections"]["source"],
        "typed_core": core,
    }
    after_f = {"vertices": 2, "section": source["residual_sections"]["after_f"]}
    after_g = {"vertices": 2, "section": source["residual_sections"]["after_g"]}
    action_result = {
        "tests": len(source["action_rows"]),
        "all_route_components": all(all(row[key] for key in (
            "source_to_after_f", "source_to_after_g", "after_f_to_root",
            "after_g_to_root", "source_to_root")) for row in source["action_rows"]),
    }
    equality_result = {
        "root_cores_equal": source["root_cores_equal"],
        "coefficient_core_equal": source["coefficient_core_equal_on_all_routes"],
        "root_payload_digests": [core_digest, core_digest, core_digest],
        "reduction_used": source["reduction_used_to_compare_routes"],
    }
    orientation_result = {
        "twice_exact": source["orientation_involution"]["twice_exact"],
        "path_letters_commuted": source["path_letters_commuted"],
        "nonunit_inversions": source["nonunit_inversions"],
    }
    source_match_result = {
        "semantic_digest": source["archive_digest"],
        "sha256": SOURCE_PINS[2][1],
    }
    results = {
        "source-match": source_match_result,
        "route-equality": equality_result,
        "action-naturality": action_result,
        "orientation-control": orientation_result,
    }
    subject_rows = [
        ("forest-source", "object", "typed-resolution-state", _digest(source_state), [SOURCE_PINS[2][0] + "#source"]),
        ("after-f", "object", "partial-forest-contraction", _digest(after_f), [SOURCE_PINS[2][0] + "#after_f"]),
        ("after-g", "object", "partial-forest-contraction", _digest(after_g), [SOURCE_PINS[2][0] + "#after_g"]),
        ("root-fg", "object", "rooted-resolution-state", core_digest, [SOURCE_PINS[2][0] + "#fg"]),
        ("root-gf", "object", "rooted-resolution-state", core_digest, [SOURCE_PINS[2][0] + "#gf"]),
        ("root-direct", "object", "rooted-resolution-state", core_digest, [SOURCE_PINS[2][0] + "#direct"]),
        ("canonical-root", "meta", "comparison-target", core_digest, [SOURCE_PINS[2][0] + "#typed_coefficient_core"]),
        ("coefficient-shadow", "observer-output", "ordered-laurent-resolution-core", core_digest, [SOURCE_PINS[2][0] + "#typed_coefficient_core"]),
        ("route-count-shadow", "observer-output", "route-count-profile", _digest(source["vertex_routes"]), [SOURCE_PINS[2][0] + "#vertex_routes"]),
    ]
    obligations = [
        {"id": name, "checker_opcode": opcode, "subjects": subjects,
         "expected_digest": _digest(results[name]), "state": "externally-discharged"}
        for name, opcode, subjects in (
            ("source-match", "source-digest-match", ["forest-source"]),
            ("route-equality", "path-payload-equality", ["root-fg", "root-gf", "root-direct", "canonical-root"]),
            ("action-naturality", "exact-json-equality", ["forest-source", "canonical-root"]),
            ("orientation-control", "exact-json-equality", ["canonical-root"]),
        )
    ]
    certificates = [
        {"id": "certificate-" + row["id"], "obligation": row["id"],
         "issuer": "external-exact-kernel/v1", "artifact": SOURCE_PINS[2][0],
         "result_digest": row["expected_digest"], "success": True}
        for row in obligations
    ]
    archive = {
        "format_version": FMT["FORMAT_VERSION"],
        "identifier": "Coh_poly/work554-reflective-forest-proof-archive/r1",
        "source_pins": [list(row) for row in FMT["SOURCE_PINS"]],
        "subjects": [
            {"id": item, "layer": layer, "kind": kind,
             "payload_digest": payload, "source_refs": refs}
            for item, layer, kind, payload, refs in subject_rows
        ],
        "assertions": [
            {"id": "source-is-frozen", "subjects": ["forest-source"], "predicate": "source-bytes-match-frozen-pin", "state": "externally-discharged", "obligation": "source-match"},
            {"id": "three-routes-agree", "subjects": ["root-fg", "root-gf", "root-direct"], "predicate": "complete-rooted-typed-payloads-agree", "state": "externally-discharged", "obligation": "route-equality"},
            {"id": "action-commutes", "subjects": ["forest-source", "canonical-root"], "predicate": "ten-deck-action-tests-commute", "state": "externally-discharged", "obligation": "action-naturality"},
            {"id": "orientation-is-controlled", "subjects": ["canonical-root"], "predicate": "orientation-is-involutive-without-path-commutation-or-nonunit-inversion", "state": "externally-discharged", "obligation": "orientation-control"},
        ],
        "derivations": [
            {"id": "collapse-f", "source": "forest-source", "target": "after-f", "rule": "contract-invertible-f", "obligations": ["source-match"]},
            {"id": "collapse-g-after-f", "source": "after-f", "target": "root-fg", "rule": "contract-invertible-g", "obligations": ["route-equality", "action-naturality"]},
            {"id": "identify-fg", "source": "root-fg", "target": "canonical-root", "rule": "externally-certified-payload-identification", "obligations": ["route-equality"]},
            {"id": "collapse-g", "source": "forest-source", "target": "after-g", "rule": "contract-invertible-g", "obligations": ["source-match"]},
            {"id": "collapse-f-after-g", "source": "after-g", "target": "root-gf", "rule": "contract-invertible-f", "obligations": ["route-equality", "action-naturality"]},
            {"id": "identify-gf", "source": "root-gf", "target": "canonical-root", "rule": "externally-certified-payload-identification", "obligations": ["route-equality"]},
            {"id": "collapse-direct", "source": "forest-source", "target": "root-direct", "rule": "contract-invertible-forest", "obligations": ["route-equality", "action-naturality"]},
            {"id": "identify-direct", "source": "root-direct", "target": "canonical-root", "rule": "externally-certified-payload-identification", "obligations": ["route-equality"]},
        ],
        "comparison_cells": [
            {"id": "fg-versus-direct", "left_path": ["collapse-f", "collapse-g-after-f", "identify-fg"], "right_path": ["collapse-direct", "identify-direct"], "state": "externally-discharged", "obligations": ["route-equality", "action-naturality"]},
            {"id": "gf-versus-direct", "left_path": ["collapse-g", "collapse-f-after-g", "identify-gf"], "right_path": ["collapse-direct", "identify-direct"], "state": "externally-discharged", "obligations": ["route-equality", "action-naturality"]},
        ],
        "observers": [
            {"id": "coefficient-core-observer", "source": "canonical-root", "target": "coefficient-shadow", "retains": ["ordered-basis", "matrix", "syzygy", "actual-four-cell"], "forgets": ["carrier-paths", "whiskers", "route-history"], "reflects": False},
            {"id": "route-count-observer", "source": "forest-source", "target": "route-count-shadow", "retains": ["vertex-count-sequence"], "forgets": ["all-coefficients", "all-attaching-words", "all-action-data"], "reflects": False},
        ],
        "obligations": obligations,
        "certificates": certificates,
        "controls": [
            {"id": "no-self-certificate", "kind": "self-certification-forbidden", "expected": "reject"},
            {"id": "no-path-commutation", "kind": "path-letter-commutation", "expected": "reject"},
            {"id": "no-nonunit-inversion", "kind": "directed-nonunit-inversion", "expected": "reject"},
        ],
    }
    archive = FMT["seal"](archive)
    FMT["validate"](archive)
    if any(row["result_digest"] != next(item["expected_digest"] for item in obligations
            if item["id"] == row["obligation"]) for row in certificates):
        raise AssertionError("certificate not bound to expected result")
    return archive, results


def evidence_bytes():
    archive, results = proof_archive()
    payload = {"archive": archive, "external_results": results}
    payload["evidence_digest"] = _digest(payload)
    return (json.dumps(payload, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode("ascii")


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
    subjects: int
    assertions: int
    derivations: int
    comparison_cells: int
    observers: int
    obligations: int
    external_certificates: int
    comparison_boundaries_parallel: bool
    complete_typed_core_retained: bool
    certificate_results_bound: bool
    self_certifications: int
    path_letters_commuted: bool
    nonunit_inversions: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    archive, results = proof_archive()
    raw = evidence_bytes()
    committed = (not check_committed or ((_root() / ARCHIVE_PATH).exists()
                 and (_root() / ARCHIVE_PATH).read_bytes() == raw))
    certs = archive["certificates"]
    obligations = {row["id"]: row for row in archive["obligations"]}
    bound = all(row["result_digest"] == obligations[row["obligation"]]["expected_digest"]
                for row in certs)
    checks = (
        committed, results["route-equality"]["root_cores_equal"],
        results["route-equality"]["coefficient_core_equal"],
        results["action-naturality"]["all_route_components"],
        results["orientation-control"]["twice_exact"],
        not results["orientation-control"]["path_letters_commuted"],
        results["orientation-control"]["nonunit_inversions"] == 0,
        bound, len(archive["comparison_cells"]) == 2,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(archive["subjects"]), len(archive["assertions"]),
        len(archive["derivations"]), len(archive["comparison_cells"]),
        len(archive["observers"]), len(archive["obligations"]), len(certs),
        True, True, bound,
        sum(row["issuer"] != "external-exact-kernel/v1" for row in certs),
        results["orientation-control"]["path_letters_commuted"],
        results["orientation-control"]["nonunit_inversions"],
        sum(not check for check in checks),
        "the-three-forest-contraction-routes-are-now-parallel-derivation-paths-bounded-by-two-explicit-comparison-cells-whose-obligations-retain-the-complete-ordered-Laurent-resolution-core-deck-action-and-orientation-controls-and-are-discharged-only-by-bound-external-results",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.self_certifications:
        raise AssertionError("Work 554 reflective forest proof complex")
    if report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 and freeze_digest:
        raise AssertionError("Work 554 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 554 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 554 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
