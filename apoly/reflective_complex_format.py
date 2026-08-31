"""Work 553: additive r1 format for bounded reflective proof complexes.

R1 is not v5 of the carrier format.  It is a separate meta-level envelope
whose subjects may point at v1--v4 archives.  Validation proves only typing,
incidence, path composability, and certificate provenance.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work553-reflective-complex-format/v1"
FORMAT_VERSION = "Coh_poly/reflective-proof-complex/r1"
EXPECTED_REPORT_DIGEST = "87b4c8f926b8c341c6f68597697bbddab3ab36c17b220b77ca729c6d742f0940"
SOURCE_PINS = (
    ("work-552.md", "f73574079cb2ece0c798d60483ff0f8ee6013cc54abe6e9f4825866a1585ddcb"),
    ("apoly/reflective_typed_complex_charter.py", "ccf02ede9ca78ca67534e017271b3d0516a974d72051b47b4f512ae190e8f897"),
)


TOP_LEVEL = {
    "format_version", "identifier", "source_pins", "subjects", "assertions",
    "derivations", "comparison_cells", "observers", "obligations",
    "certificates", "controls", "archive_digest",
}
SUBJECT_KEYS = {"id", "layer", "kind", "payload_digest", "source_refs"}
ASSERTION_KEYS = {"id", "subjects", "predicate", "state", "obligation"}
DERIVATION_KEYS = {"id", "source", "target", "rule", "obligations"}
COMPARISON_KEYS = {"id", "left_path", "right_path", "state", "obligations"}
OBSERVER_KEYS = {"id", "source", "target", "retains", "forgets", "reflects"}
OBLIGATION_KEYS = {"id", "checker_opcode", "subjects", "expected_digest", "state"}
CERTIFICATE_KEYS = {"id", "obligation", "issuer", "artifact", "result_digest", "success"}
CONTROL_KEYS = {"id", "kind", "expected"}
LAYERS = {"object", "meta", "observer-output"}
ASSERTION_STATES = {"open", "externally-discharged"}
COMPARISON_STATES = {"candidate", "externally-discharged"}
OBLIGATION_STATES = {"open", "externally-discharged"}
OPCODES = {
    "exact-json-equality", "laurent-matrix-product-zero", "signed-minors",
    "path-payload-equality", "finite-field-rank-profile", "dual-number-separation",
    "source-digest-match",
}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def canonical(value):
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


def _ids(rows, name):
    ids = [row.get("id") for row in rows]
    if any(not isinstance(value, str) or not value for value in ids):
        raise ValueError(f"missing identifier in {name}")
    if len(ids) != len(set(ids)):
        raise ValueError(f"duplicate identifier in {name}")
    return set(ids)


def _path_endpoints(path, derivations):
    if not path:
        raise ValueError("comparison path is empty")
    rows = []
    for edge_id in path:
        if edge_id not in derivations:
            raise ValueError("comparison cites unknown derivation")
        rows.append(derivations[edge_id])
    if any(left["target"] != right["source"] for left, right in zip(rows, rows[1:])):
        raise ValueError("comparison path is not composable")
    return rows[0]["source"], rows[-1]["target"]


def validate(payload):
    if set(payload) != TOP_LEVEL or payload.get("format_version") != FORMAT_VERSION:
        raise ValueError("invalid reflective r1 top level")
    if seal(payload)["archive_digest"] != payload["archive_digest"]:
        raise ValueError("archive digest mismatch")
    if payload.get("source_pins") != [list(row) for row in SOURCE_PINS]:
        raise ValueError("source pins changed")

    categories = ("subjects", "assertions", "derivations", "comparison_cells",
                  "observers", "obligations", "certificates", "controls")
    id_sets = {name: _ids(payload[name], name) for name in categories}
    flat_ids = [identifier for ids in id_sets.values() for identifier in ids]
    if len(flat_ids) != len(set(flat_ids)):
        raise ValueError("identifiers are not globally disjoint")

    expected_keys = {
        "subjects": SUBJECT_KEYS, "assertions": ASSERTION_KEYS,
        "derivations": DERIVATION_KEYS, "comparison_cells": COMPARISON_KEYS,
        "observers": OBSERVER_KEYS, "obligations": OBLIGATION_KEYS,
        "certificates": CERTIFICATE_KEYS, "controls": CONTROL_KEYS,
    }
    for name, keys in expected_keys.items():
        if any(set(row) != keys for row in payload[name]):
            raise ValueError(f"invalid {name} row schema")

    subjects = {row["id"]: row for row in payload["subjects"]}
    assertions = {row["id"]: row for row in payload["assertions"]}
    derivations = {row["id"]: row for row in payload["derivations"]}
    obligations = {row["id"]: row for row in payload["obligations"]}
    certificates = {row["id"]: row for row in payload["certificates"]}
    all_subjects = set(subjects)

    for row in subjects.values():
        if row["layer"] not in LAYERS or not row["kind"]:
            raise ValueError("subject layer/kind")
        if not HEX64.fullmatch(row["payload_digest"]):
            raise ValueError("subject payload digest")
        if not isinstance(row["source_refs"], list) or not row["source_refs"]:
            raise ValueError("subject source provenance")

    for row in obligations.values():
        if row["checker_opcode"] not in OPCODES or row["state"] not in OBLIGATION_STATES:
            raise ValueError("obligation opcode/state")
        if not row["subjects"] or not set(row["subjects"]) <= all_subjects:
            raise ValueError("obligation subjects")
        if not HEX64.fullmatch(row["expected_digest"]):
            raise ValueError("obligation expected digest")

    cert_by_obligation = {}
    for row in certificates.values():
        if row["obligation"] not in obligations:
            raise ValueError("certificate obligation")
        if row["issuer"] != "external-exact-kernel/v1":
            raise ValueError("certificate issuer is not external")
        if not row["artifact"] or not HEX64.fullmatch(row["result_digest"]):
            raise ValueError("certificate artifact/digest")
        if row["success"] is not True or row["obligation"] in cert_by_obligation:
            raise ValueError("certificate success/uniqueness")
        cert_by_obligation[row["obligation"]] = row["id"]

    for row in obligations.values():
        discharged = row["state"] == "externally-discharged"
        if discharged != (row["id"] in cert_by_obligation):
            raise ValueError("obligation/certificate state mismatch")

    for row in assertions.values():
        if not row["subjects"] or not set(row["subjects"]) <= all_subjects:
            raise ValueError("assertion subjects")
        if row["state"] not in ASSERTION_STATES or row["obligation"] not in obligations:
            raise ValueError("assertion state/obligation")
        if (row["state"] == "externally-discharged") != (
                obligations[row["obligation"]]["state"] == "externally-discharged"):
            raise ValueError("assertion discharge mismatch")

    state_ids = all_subjects | set(assertions)
    for row in derivations.values():
        if row["source"] not in state_ids or row["target"] not in state_ids or not row["rule"]:
            raise ValueError("derivation endpoints/rule")
        if not set(row["obligations"]) <= set(obligations):
            raise ValueError("derivation obligations")

    for row in payload["comparison_cells"]:
        left = _path_endpoints(row["left_path"], derivations)
        right = _path_endpoints(row["right_path"], derivations)
        if left != right:
            raise ValueError("comparison paths have different boundaries")
        if row["state"] not in COMPARISON_STATES or not row["obligations"]:
            raise ValueError("comparison state/obligations")
        if not set(row["obligations"]) <= set(obligations):
            raise ValueError("comparison obligations")
        discharged = all(obligations[item]["state"] == "externally-discharged"
                         for item in row["obligations"])
        if (row["state"] == "externally-discharged") != discharged:
            raise ValueError("comparison discharge mismatch")

    for row in payload["observers"]:
        if row["source"] not in all_subjects or row["target"] not in all_subjects:
            raise ValueError("observer endpoints")
        if subjects[row["target"]]["layer"] != "observer-output":
            raise ValueError("observer target layer")
        if not row["retains"] or not row["forgets"] or not isinstance(row["reflects"], bool):
            raise ValueError("observer retention contract")

    if not any(row["kind"] == "self-certification-forbidden" and row["expected"] == "reject"
               for row in payload["controls"]):
        raise ValueError("missing self-certification control")
    return True


def _sample_archive():
    source = {"state": "source", "basis": ["S1", "S2"]}
    root = {"state": "root", "basis": ["S1", "S2"]}
    projection = {"state": "observer", "rank": 2}
    source_digest, root_digest, projection_digest = map(digest, (source, root, projection))
    obligation_result = {"left": root_digest, "right": root_digest, "equal": True}
    result_digest = digest(obligation_result)
    archive = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/reflective-proof-complex/sample-r1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "subjects": [
            {"id": "source", "layer": "object", "kind": "typed-resolution-state", "payload_digest": source_digest, "source_refs": ["sample:source"]},
            {"id": "root", "layer": "object", "kind": "typed-resolution-state", "payload_digest": root_digest, "source_refs": ["sample:root"]},
            {"id": "rank-shadow", "layer": "observer-output", "kind": "rank-profile", "payload_digest": projection_digest, "source_refs": ["sample:rank"]},
        ],
        "assertions": [
            {"id": "route-equality", "subjects": ["source", "root"], "predicate": "all-routes-have-same-root-payload", "state": "externally-discharged", "obligation": "check-root"},
        ],
        "derivations": [
            {"id": "staged-a", "source": "source", "target": "root", "rule": "contract-f-then-g", "obligations": ["check-root"]},
            {"id": "direct", "source": "source", "target": "root", "rule": "contract-forest-directly", "obligations": ["check-root"]},
        ],
        "comparison_cells": [
            {"id": "route-cell", "left_path": ["staged-a"], "right_path": ["direct"], "state": "externally-discharged", "obligations": ["check-root"]},
        ],
        "observers": [
            {"id": "rank-observer", "source": "root", "target": "rank-shadow", "retains": ["basis-rank"], "forgets": ["basis-order", "coefficients", "topological-realization"], "reflects": False},
        ],
        "obligations": [
            {"id": "check-root", "checker_opcode": "exact-json-equality", "subjects": ["root"], "expected_digest": result_digest, "state": "externally-discharged"},
        ],
        "certificates": [
            {"id": "external-root-certificate", "obligation": "check-root", "issuer": "external-exact-kernel/v1", "artifact": "sample-external.json", "result_digest": result_digest, "success": True},
        ],
        "controls": [
            {"id": "no-self-certificate", "kind": "self-certification-forbidden", "expected": "reject"},
        ],
    }
    return seal(archive)


def build_report():
    archive = _sample_archive()
    validate(archive)
    mutations = []

    def rejected(mutator):
        probe = deepcopy(archive)
        mutator(probe)
        probe = seal(probe)
        try:
            validate(probe)
        except ValueError:
            return True
        return False

    mutations.extend((
        rejected(lambda p: p["subjects"][0].update(layer="certificate")),
        rejected(lambda p: p["subjects"][0].update(payload_digest="not-a-digest")),
        rejected(lambda p: p["subjects"][0].update(source_refs=[])),
        rejected(lambda p: p["certificates"][0].update(issuer="represented-complex")),
        rejected(lambda p: p["certificates"][0].update(success=False)),
        rejected(lambda p: p["certificates"].clear()),
        rejected(lambda p: p["obligations"][0].update(checker_opcode="eval-arbitrary-code")),
        rejected(lambda p: p["obligations"][0].update(subjects=["missing"])),
        rejected(lambda p: p["assertions"][0].update(state="open")),
        rejected(lambda p: p["derivations"][0].update(target="missing")),
        rejected(lambda p: p["comparison_cells"][0].update(left_path=[])),
        rejected(lambda p: p["comparison_cells"][0].update(right_path=["staged-a", "direct"])),
        rejected(lambda p: p["observers"][0].update(target="root")),
        rejected(lambda p: p["observers"][0].update(forgets=[])),
        rejected(lambda p: p["controls"].clear()),
        rejected(lambda p: p["assertions"][0].update(id="source")),
    ))
    report = {
        "identifier": IDENTIFIER,
        "format_version": FORMAT_VERSION,
        "source_pins": [list(row) for row in SOURCE_PINS],
        "sample_archive_digest": archive["archive_digest"],
        "subject_layers": sorted(LAYERS),
        "checker_opcodes": sorted(OPCODES),
        "mutation_count": len(mutations),
        "mutations_rejected": sum(mutations),
        "self_certification_allowed": False,
        "r1_reinterprets_v1_v4": False,
        "r1_is_component_v5": False,
        "failures": sum(not item for item in mutations),
        "conclusion": "reflective-r1-separates-represented-subjects-assertions-derivations-comparison-cells-observers-obligations-and-external-certificates-while-validating-only-structure-and-provenance",
    }
    report["digest"] = digest(report)
    return report


def self_check(freeze_digest=True):
    report = build_report()
    if report["failures"] or report["mutations_rejected"] != 16:
        raise AssertionError("Work 553 reflective format")
    expected = report.pop("digest")
    if expected != digest(report):
        raise AssertionError("Work 553 report digest")
    report["digest"] = expected
    if freeze_digest and expected != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 553 frozen digest")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(self_check(False)), indent=2, sort_keys=True))
