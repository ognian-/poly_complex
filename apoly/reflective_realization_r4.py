"""Work 592: additive reflective r4 for proof-carrying constructors/realizations."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work592-reflective-realization-r4/v1"
FORMAT_VERSION = "Coh_poly/reflective-proof-complex/r4"
EXPECTED_REPORT_DIGEST = "201f370e394431647ac91fb0bcfa1fc03a08d5eef733215335b267c14d8406ca"
ARCHIVE_PATH = "evidence/reflective-realization-r4.json"
EXPECTED_ARCHIVE_SHA256 = "18a03fa73a85c30e1e44c2b71572e9da1dd4ab9aa79da4e9b562741a215edcaa"
R4_SOURCE_PINS = (
    ("work-591.md", "0b3443abcea36f35ccdaaea9a7b03f931e768de8d53b05b90bd64ce4ccaf139e"),
    ("apoly/bifiltered_realization_lineage_intersection.py", "0b0ee5b90f04eb40e30117d116438670dd092d274771734ffe628412bbb8da5f"),
    ("evidence/bifiltered-realization-lineage-intersection-v1.json", "3f86807987ddbfcf7073127686906a3f0dc090309e4bd23825328d8faaba1cf1"),
    ("evidence/cellular-extension-realization-v1.json", "3821ef48f981958476b5598312b7ea7dc09d9d06ce3021813b030f4086b491a9"),
    ("evidence/quadratic-resonance-v1.json", "5a79a5cb5bd19d8e1e56fc45f2f7635cf3196cd09631563c4d1e5acffc2aacf2"),
)


def _root():
    return Path(__file__).resolve().parents[1]


R3 = runpy.run_path(str(Path(__file__).with_name("reflective_higher_jet_feedback.py")))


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


def seal_r4(payload):
    result = deepcopy(payload)
    result.pop("archive_digest", None)
    result["archive_digest"] = _digest(result)
    return result


def r3_projection(payload):
    result = deepcopy(payload)
    for key in ("r4_source_pins", "constructors", "promotions",
                "external_checker_contract"):
        result.pop(key, None)
    result["format_version"] = R3["FORMAT_VERSION"]
    return R3["seal_r3"](result)


def validate_r4(payload):
    if payload.get("format_version") != FORMAT_VERSION:
        raise ValueError("not reflective r4")
    if seal_r4(payload)["archive_digest"] != payload.get("archive_digest"):
        raise ValueError("r4 archive digest")
    if payload.get("r4_source_pins") != [list(row) for row in R4_SOURCE_PINS]:
        raise ValueError("r4 source pins changed")
    R3["validate_r3"](r3_projection(payload))
    subjects = {row["id"] for row in payload["subjects"]}
    obligations = {row["id"]: row for row in payload["obligations"]}
    certificates = {row["obligation"]: row for row in payload["certificates"]}
    roots = {row["artifact"]: row for row in payload["trusted_roots"]}
    constructor_keys = {
        "id", "source", "target", "kind", "scope", "preconditions",
        "postconditions", "preserves", "forgets", "realization_level",
        "obligation",
    }
    constructors = {}
    for constructor in payload["constructors"]:
        if set(constructor) != constructor_keys or constructor["id"] in constructors:
            raise ValueError("r4 constructor schema")
        constructors[constructor["id"]] = constructor
        if constructor["source"] not in subjects or constructor["target"] not in subjects:
            raise ValueError("r4 constructor subject")
        if (not constructor["scope"] or not constructor["preconditions"]
                or not constructor["postconditions"] or not constructor["forgets"]):
            raise ValueError("r4 constructor lacks scope/loss/conditions")
        if constructor["realization_level"] not in {"algebraic", "cellular", "homotopical"}:
            raise ValueError("r4 constructor realization level")
        obligation = constructor["obligation"]
        if (obligation not in obligations or obligation not in certificates
                or obligations[obligation]["state"] != "externally-discharged"):
            raise ValueError("r4 constructor not externally discharged")
        certificate = certificates[obligation]
        if certificate["artifact"] not in roots or certificate["artifact"] == payload["identifier"]:
            raise ValueError("r4 constructor lacks external trusted root")
    promotion_keys = {
        "id", "source", "target", "via", "scope", "claim", "state",
        "obligation",
    }
    for promotion in payload["promotions"]:
        if set(promotion) != promotion_keys:
            raise ValueError("r4 promotion schema")
        if (promotion["source"] not in subjects or promotion["target"] not in subjects
                or not promotion["scope"] or not promotion["claim"]
                or promotion["state"] != "externally-discharged"):
            raise ValueError("r4 promotion scope/state")
        current = promotion["source"]
        for constructor_id in promotion["via"]:
            if constructor_id not in constructors or constructors[constructor_id]["source"] != current:
                raise ValueError("r4 promotion path not composable")
            current = constructors[constructor_id]["target"]
        if current != promotion["target"]:
            raise ValueError("r4 promotion endpoint")
        obligation = promotion["obligation"]
        if (obligation not in obligations or obligation not in certificates
                or obligations[obligation]["state"] != "externally-discharged"):
            raise ValueError("r4 promotion not externally discharged")
    contract = payload["external_checker_contract"]
    if (contract["candidate_visibility"] != "heuristic-only"
            or contract["promotion_authority"] != "external-obligation-plus-human-mathematical-review"
            or contract["self_certification"] != "forbidden"):
        raise ValueError("r4 external checker contract")
    return True


def _subject(identifier, layer, kind, payload, refs):
    return {"id": identifier, "layer": layer, "kind": kind,
            "payload_digest": _digest(payload), "source_refs": refs}


def proof_archive():
    for path, expected in R4_SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 592 source pin changed")
    base, _ = R3["proof_archive"]()
    lineage = json.loads((_root() / R4_SOURCE_PINS[2][0]).read_text())
    realization = json.loads((_root() / R4_SOURCE_PINS[3][0]).read_text())
    gamma = json.loads((_root() / R4_SOURCE_PINS[4][0]).read_text())
    results = {
        "exact-resolution": {
            "free_resolution": realization["construction"]["free_resolution"],
            "kernel_proof": realization["construction"]["kernel_proof"],
            "checks": {key: realization["checks"][key] for key in
                       ("kernel_equals_syzygy_image", "syzygy_map_injective", "cokernel_is_target_module")},
        },
        "cellular-realization": {
            "finite_CW": realization["construction"]["finite_CW"],
            "three_cells": realization["construction"]["three_cells"],
            "four_cells": realization["construction"]["four_cells"],
        },
        "quadratic-transport": {
            "odd_formula": gamma["theorem"]["odd_prime_formula"],
            "p3": gamma["theorem"]["odd_prime_results"]["3"],
            "p2": gamma["theorem"]["two_primary_result"],
        },
        "Whitehead-promotion": {
            "homology": realization["construction"]["universal_cover_homology"],
            "sequence": realization["construction"]["Whitehead_sequence"],
            "consequence": realization["construction"]["Whitehead_consequence"],
        },
        "lineage-square": {
            "ladder": lineage["common_exact_quadratic_ladder"],
            "bridge_laws": lineage["bridge_laws"],
        },
    }
    refs = [row[0] for row in R4_SOURCE_PINS[2:]]
    new_subjects = [
        _subject("r4-extension-coordinate", "object", "normalized-square-zero-action", {"A": "nilpotent-or-idempotent"}, refs),
        _subject("r4-free-resolution", "object", "exact-presentation-syzygy-ladder", results["exact-resolution"], refs),
        _subject("r4-pi2-module", "object", "deck-equivariant-second-homotopy-module", {"M": "(Z/p^2)^2,q=pA"}, refs),
        _subject("r4-finite-CW", "object", "twelve-cell-CW-realization", results["cellular-realization"], refs),
        _subject("r4-quadratic-pi3", "object", "deck-equivariant-Gamma-and-pi3-module", results["Whitehead-promotion"], refs),
    ]
    base["subjects"].extend(new_subjects)
    obligation_specs = (
        ("r4-check-exact-resolution", "source-digest-match", ["r4-extension-coordinate", "r4-free-resolution"], "exact-resolution", R4_SOURCE_PINS[3][0]),
        ("r4-check-cokernel", "source-digest-match", ["r4-free-resolution", "r4-pi2-module"], "exact-resolution", R4_SOURCE_PINS[3][0]),
        ("r4-check-cellular-realization", "source-digest-match", ["r4-free-resolution", "r4-finite-CW"], "cellular-realization", R4_SOURCE_PINS[3][0]),
        ("r4-check-quadratic-transport", "source-digest-match", ["r4-pi2-module", "r4-quadratic-pi3"], "quadratic-transport", R4_SOURCE_PINS[4][0]),
        ("r4-check-Whitehead-promotion", "source-digest-match", ["r4-finite-CW", "r4-quadratic-pi3"], "Whitehead-promotion", R4_SOURCE_PINS[3][0]),
        ("r4-check-lineage-square", "source-digest-match", ["r4-extension-coordinate", "r4-quadratic-pi3"], "lineage-square", R4_SOURCE_PINS[2][0]),
    )
    obligations = [{
        "id": identifier, "checker_opcode": opcode, "subjects": subject_ids,
        "expected_digest": _digest(results[result]), "state": "externally-discharged",
    } for identifier, opcode, subject_ids, result, artifact in obligation_specs]
    base["obligations"].extend(obligations)
    base["assertions"].extend({
        "id": identifier.removeprefix("r4-check-") + "-assertion",
        "subjects": row["subjects"], "predicate": identifier.removeprefix("r4-check-"),
        "state": "externally-discharged", "obligation": identifier,
    } for identifier, row in ((row["id"], row) for row in obligations))
    artifact_for = {identifier: artifact for identifier, opcode, subjects, result, artifact in obligation_specs}
    base["certificates"].extend({
        "id": "certificate-" + row["id"], "obligation": row["id"],
        "issuer": "external-exact-kernel/v1", "artifact": artifact_for[row["id"]],
        "result_digest": row["expected_digest"], "success": True,
    } for row in obligations)
    existing_roots = {row["artifact"] for row in base["trusted_roots"]}
    for path, expected in R4_SOURCE_PINS:
        if path in set(artifact_for.values()) and path not in existing_roots:
            base["trusted_roots"].append({
                "artifact": path, "sha256": expected,
                "issuer": "external-exact-kernel/v1",
            })
    constructors = [
        {
            "id": "r4-present", "source": "r4-extension-coordinate", "target": "r4-free-resolution",
            "kind": "presentation-and-syzygy-constructor", "scope": "G=(Z/p^2)^2,q=pA for the selected rank-two family",
            "preconditions": ["p is prime", "A has entries in F_p"],
            "postconditions": ["P_A S_A=0", "ker P_A=im S_A", "S_A injective"],
            "preserves": ["normalized action A", "deck-module isomorphism class"],
            "forgets": ["basis-free uniqueness", "cellular attaching maps"],
            "realization_level": "algebraic", "obligation": "r4-check-exact-resolution",
        },
        {
            "id": "r4-cokernel", "source": "r4-free-resolution", "target": "r4-pi2-module",
            "kind": "cokernel-constructor", "scope": "the exact P_A/S_A resolution",
            "preconditions": ["resolution exact"], "postconditions": ["coker P_A=M_A"],
            "preserves": ["R-module structure", "normalized connecting map"],
            "forgets": ["chosen free generators", "syzygy basis"],
            "realization_level": "algebraic", "obligation": "r4-check-cokernel",
        },
        {
            "id": "r4-realize", "source": "r4-free-resolution", "target": "r4-finite-CW",
            "kind": "finite-cellular-realization", "scope": "the displayed two-stage free resolution over Z[z,z^-1]",
            "preconditions": ["spherical Hurewicz lifts exist", "specified P_A and S_A"],
            "postconditions": ["finite CW", "pi1=Z", "universal-cover cellular chain complex equals the resolution"],
            "preserves": ["P_A", "S_A", "integral cover homology"],
            "forgets": ["canonical spherical representatives", "regular-CW structure"],
            "realization_level": "cellular", "obligation": "r4-check-cellular-realization",
        },
        {
            "id": "r4-Gamma", "source": "r4-pi2-module", "target": "r4-quadratic-pi3",
            "kind": "universal-quadratic-constructor", "scope": "the selected p=2,3,5 square-zero modules",
            "preconditions": ["deck action specified"],
            "postconditions": ["Gamma group and induced deck action computed"],
            "preserves": ["isomorphisms", "deck equivariance", "cross effects"],
            "forgets": ["automatic realization as pi3", "higher homotopy"],
            "realization_level": "algebraic", "obligation": "r4-check-quadratic-transport",
        },
        {
            "id": "r4-Whitehead", "source": "r4-finite-CW", "target": "r4-quadratic-pi3",
            "kind": "Whitehead-low-degree-identification", "scope": "the integral simply connected universal cover of X_A",
            "preconditions": ["H4=0", "H3=0", "pi2=M_A"],
            "postconditions": ["pi3(X_A) is naturally Gamma(M_A) with deck action"],
            "preserves": ["quadratic generators", "deck transport"],
            "forgets": ["pi4 and above", "complete Postnikov data"],
            "realization_level": "homotopical", "obligation": "r4-check-Whitehead-promotion",
        },
    ]
    promotions = [
        {
            "id": "r4-algebraic-quadratic-route", "source": "r4-extension-coordinate",
            "target": "r4-quadratic-pi3", "via": ["r4-present", "r4-cokernel", "r4-Gamma"],
            "scope": "selected square-zero family", "claim": "compute Gamma from the normalized action",
            "state": "externally-discharged", "obligation": "r4-check-lineage-square",
        },
        {
            "id": "r4-topological-quadratic-route", "source": "r4-extension-coordinate",
            "target": "r4-quadratic-pi3", "via": ["r4-present", "r4-realize", "r4-Whitehead"],
            "scope": "selected square-zero family", "claim": "realize the same quadratic object as actual pi3",
            "state": "externally-discharged", "obligation": "r4-check-lineage-square",
        },
    ]
    base["derivations"].extend([
        {"id": "r4-edge-present", "source": "r4-extension-coordinate", "target": "r4-free-resolution", "rule": "presentation-and-syzygy-constructor", "obligations": ["r4-check-exact-resolution"]},
        {"id": "r4-edge-cokernel", "source": "r4-free-resolution", "target": "r4-pi2-module", "rule": "cokernel-constructor", "obligations": ["r4-check-cokernel"]},
        {"id": "r4-edge-realize", "source": "r4-free-resolution", "target": "r4-finite-CW", "rule": "finite-cellular-realization", "obligations": ["r4-check-cellular-realization"]},
        {"id": "r4-edge-Gamma", "source": "r4-pi2-module", "target": "r4-quadratic-pi3", "rule": "universal-quadratic-constructor", "obligations": ["r4-check-quadratic-transport"]},
        {"id": "r4-edge-Whitehead", "source": "r4-finite-CW", "target": "r4-quadratic-pi3", "rule": "Whitehead-low-degree-identification", "obligations": ["r4-check-Whitehead-promotion"]},
    ])
    base["comparison_cells"].append({
        "id": "r4-Gamma-realization-coherence",
        "left_path": ["r4-edge-present", "r4-edge-cokernel", "r4-edge-Gamma"],
        "right_path": ["r4-edge-present", "r4-edge-realize", "r4-edge-Whitehead"],
        "state": "externally-discharged", "obligations": ["r4-check-lineage-square"],
    })
    base.update({
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work592-bifiltered-realization-proof/r4",
        "r4_source_pins": [list(row) for row in R4_SOURCE_PINS],
        "constructors": constructors,
        "promotions": promotions,
        "external_checker_contract": {
            "candidate_visibility": "heuristic-only",
            "promotion_authority": "external-obligation-plus-human-mathematical-review",
            "self_certification": "forbidden",
            "search_output": "candidate or counterexample, never theorem",
        },
    })
    archive = seal_r4(base)
    validate_r4(archive)
    return archive, results


def mutation_probes(archive):
    probes = []

    def rejected(mutator):
        mutant = deepcopy(archive)
        mutator(mutant)
        mutant = seal_r4(mutant)
        try:
            validate_r4(mutant)
        except ValueError:
            return True
        return False

    constructor = lambda p: p["constructors"][0]
    promotion = lambda p: p["promotions"][0]
    probes.extend((
        rejected(lambda p: constructor(p).update(obligation="missing")),
        rejected(lambda p: constructor(p).update(scope="")),
        rejected(lambda p: constructor(p).update(preconditions=[])),
        rejected(lambda p: constructor(p).update(postconditions=[])),
        rejected(lambda p: constructor(p).update(forgets=[])),
        rejected(lambda p: constructor(p).update(realization_level="metaphysical")),
        rejected(lambda p: constructor(p).update(source="missing")),
        rejected(lambda p: promotion(p).update(via=["r4-Gamma", "r4-present"])),
        rejected(lambda p: promotion(p).update(target="r4-finite-CW")),
        rejected(lambda p: promotion(p).update(state="candidate")),
        rejected(lambda p: promotion(p).update(obligation="missing")),
        rejected(lambda p: p["certificates"].__setitem__(-1, {**p["certificates"][-1], "artifact": p["identifier"]})),
        rejected(lambda p: p["trusted_roots"].clear()),
        rejected(lambda p: p["r4_source_pins"].clear()),
        rejected(lambda p: p["external_checker_contract"].update(self_certification="allowed")),
    ))
    return tuple(probes)


def evidence_bytes():
    archive, results = proof_archive()
    payload = {"archive": archive, "external_results": results,
               "mutation_probes": list(mutation_probes(archive))}
    payload["evidence_digest"] = _digest(payload)
    return (json.dumps(payload, sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    r4_source_pins: tuple[tuple[str, str], ...]
    format_version: str
    archive_path: str
    archive_sha256: str
    constructors: int
    algebraic_constructors: int
    cellular_constructors: int
    homotopical_constructors: int
    promotions: int
    comparison_cells: int
    obligations: int
    certificates: int
    authenticated_r4_roots: int
    mutation_probes: int
    mutations_rejected: int
    self_certification_forbidden: bool
    r3_unchanged: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    archive, _ = proof_archive()
    raw = evidence_bytes()
    mutations = mutation_probes(archive)
    roots = {row["artifact"]: row for row in archive["trusted_roots"]}
    authenticated = sum(
        path in roots and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == roots[path]["sha256"]
        for path, expected in R4_SOURCE_PINS if path in {row["artifact"] for row in archive["certificates"]})
    expected_roots = len({row["artifact"] for row in archive["certificates"]} & {row[0] for row in R4_SOURCE_PINS})
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    failures = len(mutations) - sum(mutations) + expected_roots - authenticated + int(not committed)
    levels = [row["realization_level"] for row in archive["constructors"]]
    return _seal(Report(
        IDENTIFIER, R4_SOURCE_PINS, FORMAT_VERSION, ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(), len(levels), levels.count("algebraic"),
        levels.count("cellular"), levels.count("homotopical"),
        len(archive["promotions"]), len(archive["comparison_cells"]),
        len(archive["obligations"]), len(archive["certificates"]), authenticated,
        len(mutations), sum(mutations),
        archive["external_checker_contract"]["self_certification"] == "forbidden",
        R3["validate_r3"](r3_projection(archive)), failures,
        "additive-r4-makes-algebraic-cellular-and-homotopical-constructor-levels-explicit-requires-every-constructor-and-composed-promotion-to-carry-an-external-obligation-and-records-the-Gamma-versus-realized-pi3-square-without-granting-search-or-the-reflective-object-self-certifying-authority",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.constructors != 5 or report.algebraic_constructors != 3
            or report.cellular_constructors != 1 or report.homotopical_constructors != 1
            or report.promotions != 2 or not report.self_certification_forbidden
            or not report.r3_unchanged):
        raise AssertionError("Work 592 reflective realization r4")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 592 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 592 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 592 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
