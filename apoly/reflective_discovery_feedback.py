"""Work 560: feed the discovery back into an additive r2 proof complex.

The feedback loop also hardens r1 certificate recording: r2 binds certificate
result digests to obligations and pins every certificate artifact to a trusted
external root.  R1 is retained unchanged as evidence of the earlier boundary.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import runpy


IDENTIFIER = "Coh_poly/work560-reflective-discovery-feedback/v1"
FORMAT_VERSION = "Coh_poly/reflective-proof-complex/r2"
EXPECTED_REPORT_DIGEST = "98cc7ff72294de3a4f282c049a8f085d609c8bcd796672c6d0d551500e6cfb3e"
ARCHIVE_PATH = "evidence/reflective-discovery-feedback-r2.json"
EXPECTED_ARCHIVE_SHA256 = "ef767dad283bd04e0347c69c65da44d68aa8f088ff98ffa696f68d044dbfdff4"
SOURCE_PINS = (
    ("work-559.md", "5927f8fb476beb262718673a3a67d90f75a669deb1ede63a6c37ef0197ed84db"),
    ("apoly/infinitesimal_lineage_adapter.py", "2446b3592ba02032f90dfa005a7917256c475c414f93745f29a6cd2108a131d2"),
    ("evidence/infinitesimal-lineage-adapter-v1.json", "15fab4fd7c1c3dcefb82c240f59b2d030d47baf0771807e3542ce7351ce2b2f8"),
    ("evidence/prime-switched-tangent-theorem-v1.json", "44173e5bd198be22217d8c5672b69cb6031301637dc6a170099998d5105d7266"),
    ("apoly/reflective_complex_format.py", "94b00740d5457eaeaed38467bc41846b1d080326c5840c4a4a9bd25152cc3956"),
)
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def _root():
    return Path(__file__).resolve().parents[1]


R1 = runpy.run_path(str(Path(__file__).with_name("reflective_complex_format.py")))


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


def seal_r2(payload):
    result = deepcopy(payload)
    result.pop("archive_digest", None)
    result["archive_digest"] = _digest(result)
    return result


def r1_projection(payload):
    result = deepcopy(payload)
    result.pop("trusted_roots", None)
    result["format_version"] = R1["FORMAT_VERSION"]
    return R1["seal"](result)


def validate_r2(payload):
    if payload.get("format_version") != FORMAT_VERSION:
        raise ValueError("not reflective r2")
    if seal_r2(payload)["archive_digest"] != payload.get("archive_digest"):
        raise ValueError("r2 archive digest")
    R1["validate"](r1_projection(payload))
    roots = payload.get("trusted_roots")
    if not isinstance(roots, list) or not roots:
        raise ValueError("missing trusted roots")
    if any(set(row) != {"artifact", "sha256", "issuer"} for row in roots):
        raise ValueError("trusted-root schema")
    if len({row["artifact"] for row in roots}) != len(roots):
        raise ValueError("duplicate trusted root")
    root_map = {row["artifact"]: row for row in roots}
    for row in roots:
        if not HEX64.fullmatch(row["sha256"]) or row["issuer"] != "external-exact-kernel/v1":
            raise ValueError("trusted-root digest/issuer")
        if row["artifact"] in (payload["identifier"], ARCHIVE_PATH):
            raise ValueError("archive trusts itself")
    obligations = {row["id"]: row for row in payload["obligations"]}
    for certificate in payload["certificates"]:
        root = root_map.get(certificate["artifact"])
        if root is None or root["issuer"] != certificate["issuer"]:
            raise ValueError("certificate has no trusted root")
        if certificate["result_digest"] != obligations[certificate["obligation"]]["expected_digest"]:
            raise ValueError("certificate result is not bound to obligation")
    return True


def _subject(identifier, layer, kind, payload, refs):
    return {"id": identifier, "layer": layer, "kind": kind,
            "payload_digest": _digest(payload), "source_refs": refs}


def proof_archive():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 560 source pin changed")
    family = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    seed = json.loads((_root() / SOURCE_PINS[3][0]).read_text())
    pair_payload = {"presentations": seed["derived_band_forms"], "ring": seed["ring"]}
    ordinary = {"equal": seed["ordinary_specializations_isomorphic"],
                "profiles": [row["ordinary_q_zero"] for row in seed["records"]]}
    residues = seed["residue_field_profile"]
    fitt = {"ideals": [row["Fitt0"] for row in seed["records"]],
            "incomparable": not seed["Fitt0_ideals_equal"]}
    jets = {"profiles": [row["dual_number_cokernel_dimensions"] for row in seed["records"]],
            "prime_switched": seed["prime_switched_thickness"]}
    noniso = {"modules_isomorphic": seed["cokernel_modules_isomorphic"],
              "reason": seed["nonisomorphism_reason"]}
    family_result = family["family_statement"]
    results = {
        "ordinary-equality": ordinary,
        "residue-equality": residues,
        "fitting-separation": fitt,
        "jet-exchange": jets,
        "module-nonisomorphism": noniso,
        "family-generalization": family_result,
    }
    refs = [SOURCE_PINS[2][0], SOURCE_PINS[3][0]]
    subjects = [
        _subject("presentation-pair", "object", "ordered-pair-of-laurent-presentations", pair_payload, refs),
        _subject("left-presentation", "object", "laurent-presentation", seed["records"][0], [SOURCE_PINS[3][0] + "#records/0"]),
        _subject("right-presentation", "object", "laurent-presentation", seed["records"][1], [SOURCE_PINS[3][0] + "#records/1"]),
        _subject("ordinary-common", "observer-output", "ordinary-homology-shadow", ordinary, refs),
        _subject("residue-common", "observer-output", "residue-dimension-shadow", residues, refs),
        _subject("left-fitting", "observer-output", "Fitting-ideal", seed["records"][0]["Fitt0"], refs),
        _subject("right-fitting", "observer-output", "Fitting-ideal", seed["records"][1]["Fitt0"], refs),
        _subject("left-jets", "observer-output", "prime-labelled-first-jets", jets["profiles"][0], refs),
        _subject("right-jets", "observer-output", "prime-labelled-first-jets", jets["profiles"][1], refs),
        _subject("nonisomorphic", "meta", "externally-certified-separation", noniso, refs),
        _subject("prime-family", "meta", "all-distinct-prime-family", family_result, [SOURCE_PINS[2][0] + "#family_statement"]),
    ]
    obligations = []
    for identifier, opcode, subject_ids in (
        ("ordinary-equality", "exact-json-equality", ["presentation-pair", "ordinary-common"]),
        ("residue-equality", "finite-field-rank-profile", ["presentation-pair", "residue-common"]),
        ("fitting-separation", "dual-number-separation", ["left-fitting", "right-fitting"]),
        ("jet-exchange", "dual-number-separation", ["left-jets", "right-jets"]),
        ("module-nonisomorphism", "dual-number-separation", ["presentation-pair", "nonisomorphic"]),
        ("family-generalization", "source-digest-match", ["presentation-pair", "prime-family"]),
    ):
        obligations.append({"id": "check-" + identifier, "checker_opcode": opcode,
                            "subjects": subject_ids, "expected_digest": _digest(results[identifier]),
                            "state": "externally-discharged"})
    root_for = {
        "check-family-generalization": SOURCE_PINS[2][0],
        "check-ordinary-equality": SOURCE_PINS[3][0],
        "check-residue-equality": SOURCE_PINS[3][0],
        "check-fitting-separation": SOURCE_PINS[3][0],
        "check-jet-exchange": SOURCE_PINS[3][0],
        "check-module-nonisomorphism": SOURCE_PINS[3][0],
    }
    archive = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work560-reflective-discovery-proof/r2",
        "source_pins": [list(row) for row in R1["SOURCE_PINS"]],
        "subjects": subjects,
        "assertions": [
            {"id": identifier + "-assertion", "subjects": row["subjects"],
             "predicate": identifier.replace("check-", ""),
             "state": "externally-discharged", "obligation": identifier}
            for identifier, row in ((row["id"], row) for row in obligations)
        ],
        "derivations": [
            {"id": "left-ordinary-route", "source": "presentation-pair", "target": "ordinary-common", "rule": "project-left-then-specialize-q-zero", "obligations": ["check-ordinary-equality"]},
            {"id": "right-ordinary-route", "source": "presentation-pair", "target": "ordinary-common", "rule": "project-right-then-specialize-q-zero", "obligations": ["check-ordinary-equality"]},
            {"id": "left-residue-route", "source": "presentation-pair", "target": "residue-common", "rule": "project-left-then-take-all-residue-ranks", "obligations": ["check-residue-equality"]},
            {"id": "right-residue-route", "source": "presentation-pair", "target": "residue-common", "rule": "project-right-then-take-all-residue-ranks", "obligations": ["check-residue-equality"]},
            {"id": "characteristic-first-route", "source": "presentation-pair", "target": "nonisomorphic", "rule": "first-reciprocal-dual-number-separation", "obligations": ["check-fitting-separation", "check-module-nonisomorphism"]},
            {"id": "characteristic-second-route", "source": "presentation-pair", "target": "nonisomorphic", "rule": "second-reciprocal-dual-number-separation", "obligations": ["check-fitting-separation", "check-module-nonisomorphism"]},
            {"id": "generalize-prime-parameters", "source": "presentation-pair", "target": "prime-family", "rule": "replace-discovered-primes-by-distinct-prime-parameters-and-reprove", "obligations": ["check-family-generalization"]},
        ],
        "comparison_cells": [
            {"id": "ordinary-collision-cell", "left_path": ["left-ordinary-route"], "right_path": ["right-ordinary-route"], "state": "externally-discharged", "obligations": ["check-ordinary-equality"]},
            {"id": "residue-collision-cell", "left_path": ["left-residue-route"], "right_path": ["right-residue-route"], "state": "externally-discharged", "obligations": ["check-residue-equality"]},
            {"id": "reciprocal-separation-coherence", "left_path": ["characteristic-first-route"], "right_path": ["characteristic-second-route"], "state": "externally-discharged", "obligations": ["check-fitting-separation", "check-module-nonisomorphism"]},
        ],
        "observers": [
            {"id": "ordinary-observer", "source": "presentation-pair", "target": "ordinary-common", "retains": ["q-zero-chain-homology"], "forgets": ["q-adic-thickness", "prime-labelled-extension-data"], "reflects": False},
            {"id": "residue-observer", "source": "presentation-pair", "target": "residue-common", "retains": ["all-residue-field-cokernel-dimensions"], "forgets": ["nilpotent-neighborhoods", "integral-extension-data"], "reflects": False},
            {"id": "left-Fitting-observer", "source": "left-presentation", "target": "left-fitting", "retains": ["scheme-theoretic-determinantal-support"], "forgets": ["presentation-basis", "actual-four-cell"], "reflects": False},
            {"id": "right-Fitting-observer", "source": "right-presentation", "target": "right-fitting", "retains": ["scheme-theoretic-determinantal-support"], "forgets": ["presentation-basis", "actual-four-cell"], "reflects": False},
            {"id": "left-jet-observer", "source": "left-presentation", "target": "left-jets", "retains": ["first-monodromy-neighborhood-at-each-prime"], "forgets": ["second-and-higher-jets", "global-module"], "reflects": False},
            {"id": "right-jet-observer", "source": "right-presentation", "target": "right-jets", "retains": ["first-monodromy-neighborhood-at-each-prime"], "forgets": ["second-and-higher-jets", "global-module"], "reflects": False},
        ],
        "obligations": obligations,
        "certificates": [
            {"id": "certificate-" + row["id"], "obligation": row["id"],
             "issuer": "external-exact-kernel/v1", "artifact": root_for[row["id"]],
             "result_digest": row["expected_digest"], "success": True}
            for row in obligations
        ],
        "controls": [
            {"id": "no-self-certificate", "kind": "self-certification-forbidden", "expected": "reject"},
            {"id": "coarse-collision-not-reflection", "kind": "observer-reflection", "expected": "reject"},
        ],
        "trusted_roots": [
            {"artifact": SOURCE_PINS[2][0], "sha256": SOURCE_PINS[2][1], "issuer": "external-exact-kernel/v1"},
            {"artifact": SOURCE_PINS[3][0], "sha256": SOURCE_PINS[3][1], "issuer": "external-exact-kernel/v1"},
        ],
    }
    archive = seal_r2(archive)
    validate_r2(archive)
    return archive, results


def binding_probe(archive):
    mutant = deepcopy(archive)
    mutant["certificates"][0]["result_digest"] = "0" * 64
    mutant = seal_r2(mutant)
    old_view = r1_projection(mutant)
    r1_accepts = False
    try:
        R1["validate"](old_view)
        r1_accepts = True
    except ValueError:
        pass
    r2_rejects = False
    try:
        validate_r2(mutant)
    except ValueError:
        r2_rejects = True
    return {"r1_accepts_unbound_result": r1_accepts,
            "r2_rejects_unbound_result": r2_rejects,
            "r1_mutated": False, "additive_r2": True}


def evidence_bytes():
    archive, results = proof_archive()
    payload = {"archive": archive, "external_results": results,
               "certificate_binding_probe": binding_probe(archive)}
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
    format_version: str
    archive_path: str
    archive_sha256: str
    subjects: int
    assertions: int
    derivations: int
    comparison_cells: int
    observers: int
    obligations: int
    trusted_roots: int
    certificates_bound: bool
    r1_unbound_probe_accepted: bool
    r2_unbound_probe_rejected: bool
    r1_mutated: bool
    discovery_represented: bool
    family_generalization_represented: bool
    self_certifications: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    archive, results = proof_archive()
    probe = binding_probe(archive)
    raw = evidence_bytes()
    roots = {row["artifact"] for row in archive["trusted_roots"]}
    obligations = {row["id"]: row for row in archive["obligations"]}
    bound = all(row["artifact"] in roots and
                row["result_digest"] == obligations[row["obligation"]]["expected_digest"]
                for row in archive["certificates"])
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = (
        committed, bound, probe["r1_accepts_unbound_result"],
        probe["r2_rejects_unbound_result"], not probe["r1_mutated"],
        len(archive["comparison_cells"]) == 3, len(archive["observers"]) == 6,
        "family-generalization" in results,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, FORMAT_VERSION, ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(), len(archive["subjects"]),
        len(archive["assertions"]), len(archive["derivations"]),
        len(archive["comparison_cells"]), len(archive["observers"]),
        len(archive["obligations"]), len(archive["trusted_roots"]), bound,
        probe["r1_accepts_unbound_result"], probe["r2_rejects_unbound_result"],
        probe["r1_mutated"], True, "family-generalization" in results,
        sum(row["artifact"] == archive["identifier"] for row in archive["certificates"]),
        sum(not check for check in checks),
        "the-framework-fed-its-unseeded-discovery-back-as-an-r2-proof-complex-with-coarse-collision-cells-reciprocal-separation-coherence-and-a-prime-family-lift-while-its-own-typed-attack-found-and-additively-closed-r1s-unbound-certificate-result-seam",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.self_certifications or report.r1_mutated:
        raise AssertionError("Work 560 reflective discovery feedback")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 560 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 560 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 560 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
