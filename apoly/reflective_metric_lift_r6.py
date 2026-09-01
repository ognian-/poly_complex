"""Work 622: reflective r6 for metric realization and attaching-lift search.

The reflective object can compose externally discharged finite-cover,
metric, factorization, descent, and lift-visibility constructors.  It may
also expose a candidate secondary shadow of the attaching torsor, but that
constructor remains open and is forbidden from participating in promotion.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work622-reflective-metric-lift-r6/v1"
FORMAT_VERSION = "Coh_poly/reflective-proof-complex/r6"
ARCHIVE_PATH = "evidence/reflective-metric-lift-r6.json"
EXPECTED_REPORT_DIGEST = "82d0e88a4d631675aa9bb3ea34b27c8a11373cb6ee2692d0d31dc9b3e39c1c36"
EXPECTED_ARCHIVE_SHA256 = "cf99d37400ca8ef934c5b28ebc72ec5a97ceda57418b74becb9a219566514b8b"
SOURCE_PINS = (
    ("evidence/reflective-orientation-realization-r5.json", "f5d6ebf88df69a070f877a957738b3328bbd9a4f2a392250b4f5006c29509b71"),
    ("evidence/finite-cyclic-cover-v1.json", "78fb45d59362af5592156fa5452be557d176f32a4cc111a5a5115a04de335c3d"),
    ("evidence/cyclic-hodge-geometry-v1.json", "2c8b81612b56277be01ac848e2a4e778e0b7f8718da14827645c372fb83dfe07"),
    ("evidence/orientation-metric-distortion-v1.json", "368c9a2684c42ae89b5339d79ab6cb3ba0169c0bb70f7fd18a26fe22ff990cc0"),
    ("evidence/cyclic-metric-tournament-v1.json", "eb6dcd7915ee31fda178cd1d8baf26847e270ff14ea200614f7c5318536af884"),
    ("evidence/metric-observer-intersection-v1.json", "67c5a0365521b33a288a29a631341aefb98af8ef3cc28e58d4b1c355ed754b4a"),
    ("evidence/attaching-lift-visibility-v1.json", "ee6b522ac94f9a7e3c54c91d063e66e8e301060391cc5ed62efbed443faec83d"),
    ("evidence/typed-metric-adapters-v1.json", "ef745b922eef13592ecc1924d0c4dd4503ac3e6083184958d4da9384bbb31128"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (list, tuple)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def seal_archive(value):
    result = deepcopy(value)
    result.pop("archive_digest", None)
    result["archive_digest"] = digest(result)
    return result


def constructor(identifier, source, target, kind, scope, pre, post, keeps,
                forgets, status, obligation):
    return {
        "id": identifier, "source": source, "target": target, "kind": kind,
        "scope": scope, "preconditions": pre, "postconditions": post,
        "preserves": keeps, "forgets": forgets, "status": status,
        "obligation": obligation,
    }


def build_archive():
    sources = {}
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 622 source pin changed: {path}")
        sources[path] = json.loads((root() / path).read_text())
    r5 = sources[SOURCE_PINS[0][0]]["archive"]
    subjects = [
        {"id": "r6-Laurent-chain", "kind": "based-Laurent-cellular-complex"},
        {"id": "r6-finite-chain", "kind": "finite-integral-cellular-complex"},
        {"id": "r6-metric-chain", "kind": "chain-complex-with-positive-Gram-data"},
        {"id": "r6-Hodge", "kind": "degreewise-Hodge-observer"},
        {"id": "r6-minors", "kind": "determinantal-factorization-observer"},
        {"id": "r6-support", "kind": "support-and-algebraic-dual-graph"},
        {"id": "r6-local-sign-gauge", "kind": "CRT-metric-distortion-cochain"},
        {"id": "r6-three-skeleton", "kind": "realized-three-skeleton"},
        {"id": "r6-lift-torsor", "kind": "Gamma-power-attaching-fibre"},
        {"id": "r6-secondary-shadow", "kind": "candidate-cup-Whitehead-Postnikov-observer"},
    ]
    specs = [
        ("r6-specialize", "r6-Laurent-chain", "r6-finite-chain", "cyclic-base-change",
         "degree-m connected cyclic cover", ["m>=1", "q maps to T_m-I"],
         ["integral boundary matrices", "adjacent products zero"],
         ["finite-cover cellular chain"], ["infinite deck frequencies"],
         "externally-discharged", "r6-check-specialize", SOURCE_PINS[1][0]),
        ("r6-declare-unit", "r6-finite-chain", "r6-metric-chain", "metric-declaration",
         "chosen cellular bases", ["finite free chain groups"],
         ["positive identity Gram matrix in each degree"],
         ["cell basis"], ["basis independence", "intrinsic geometry"],
         "externally-discharged", "r6-check-metric", SOURCE_PINS[2][0]),
        ("r6-Hodge-realize", "r6-metric-chain", "r6-Hodge", "Hodge-laplacian",
         "positive Gram data", ["metric adjoints defined"],
         ["kernel equals real homology", "nonzero metric spectrum"],
         ["declared singular geometry"], ["torsion", "attaching lift", "cup products"],
         "externally-discharged", "r6-check-Hodge", SOURCE_PINS[2][0]),
        ("r6-reverse-deck", "r6-metric-chain", "r6-metric-chain", "orthogonal-deck-reversal",
         "finite cyclic cover", ["J_m e_j=e_-j"],
         ["orthogonal chain isometry"], ["unit Hodge spectrum"],
         ["normalized minus-A presentation"],
         "externally-discharged", "r6-check-reversal", SOURCE_PINS[3][0]),
        ("r6-transport-Gram", "r6-metric-chain", "r6-metric-chain", "metric-transport",
         "explicit integral chain isomorphism F", ["source/target chain square"],
         ["Gram transported by pullback", "Hodge conjugacy"], ["isometry"],
         ["standard target unit metric"],
         "externally-discharged", "r6-check-transport", SOURCE_PINS[3][0]),
        ("r6-extract-minors", "r6-finite-chain", "r6-minors", "determinantal-observer",
         "each boundary matrix", ["based finite chain"], ["all determinantal minors"],
         ["divisibility and Fitting data"], ["metric magnitude"],
         "externally-discharged", "r6-check-minors", SOURCE_PINS[7][0]),
        ("r6-Cauchy-Binet", "r6-minors", "r6-Hodge", "Archimedean-aggregation",
         "real coefficient embedding and unit Gram", ["minor order fixed"],
         ["e_j(DD^T) equals sum of squared minors"], ["spectral coefficients"],
         ["ideal generators", "signs", "scheme structure"],
         "externally-discharged", "r6-check-Cauchy", SOURCE_PINS[7][0]),
        ("r6-support-forget", "r6-finite-chain", "r6-support", "support-forgetting",
         "based boundary matrices", ["nonzero incidence defined"],
         ["support and algebraic column dual"], ["connectivity"],
         ["coefficients", "geometric duality", "attaching homotopy"],
         "externally-discharged", "r6-check-support", SOURCE_PINS[7][0]),
        ("r6-sign-gauge", "r6-Hodge", "r6-local-sign-gauge", "metric-descent-witness",
         "canonical rank-one CRT presentations", ["local signed equivalence rigid"],
         ["trace equality pattern recovers local signs"], ["gauge-fixed sign cocycle"],
         ["intrinsic metric", "global transport"],
         "externally-discharged", "r6-check-sign-gauge", SOURCE_PINS[5][0]),
        ("r6-lift-fibre", "r6-three-skeleton", "r6-lift-torsor", "Whitehead-Hurewicz-fibre",
         "Theory-42 three-skeleton", ["pi2=M_A", "H3=im S_A"],
         ["ordered lift choices form Gamma(M_A)^d torsor"],
         ["raw spherical choices"], ["canonical origin", "homotopy orbit classification"],
         "externally-discharged", "r6-check-lift-fibre", SOURCE_PINS[6][0]),
        ("r6-forget-lift", "r6-lift-torsor", "r6-finite-chain", "cellular-Hurewicz-forgetting",
         "fixed S_A Hurewicz columns", ["any raw lift tuple"],
         ["same D4 and every chain-derived observer"], ["cellular boundaries"],
         ["relative Gamma coordinate", "secondary topology"],
         "externally-discharged", "r6-check-lift-blindness", SOURCE_PINS[6][0]),
        ("r6-propose-secondary", "r6-lift-torsor", "r6-secondary-shadow", "candidate-generator",
         "a declared finite lift panel", ["reference or orbit convention supplied"],
         ["candidate cup/Hopf/Whitehead/Postnikov shadow only"],
         ["candidate visibility"], ["invariance", "realization", "proof", "classification"],
         "candidate-only", "r6-check-secondary", None),
    ]
    constructors = [constructor(*row[:-1]) for row in specs]
    obligations = []
    certificates = []
    roots = []
    for row in specs:
        status, obligation, artifact = row[-3], row[-2], row[-1]
        if status == "candidate-only":
            obligations.append({
                "id": obligation, "state": "open",
                "required_external_evidence": (
                    "construct a lift-sensitive topological operation, prove invariance under "
                    "compatible self-equivalences, and exhibit a nonconstant X_A control"
                ),
            })
            continue
        result_digest = hashlib.sha256((root() / artifact).read_bytes()).hexdigest()
        obligations.append({
            "id": obligation, "state": "externally-discharged",
            "artifact": artifact, "result_digest": result_digest,
        })
        certificates.append({
            "id": "certificate-" + obligation, "obligation": obligation,
            "artifact": artifact, "issuer": "external-campaign-evidence/v1",
            "result_digest": result_digest, "success": True,
        })
        if artifact not in {item["artifact"] for item in roots}:
            roots.append({"artifact": artifact, "sha256": result_digest})
    promotions = [
        {
            "id": "r6-finite-Hodge", "source": "r6-Laurent-chain", "target": "r6-Hodge",
            "via": ["r6-specialize", "r6-declare-unit", "r6-Hodge-realize"],
            "scope": "declared unit cellular metrics on finite cyclic covers",
            "claim": "construct exact Hodge observers with rational homology kernels",
            "state": "externally-discharged",
        },
        {
            "id": "r6-factor-Hodge", "source": "r6-finite-chain", "target": "r6-Hodge",
            "via": ["r6-extract-minors", "r6-Cauchy-Binet"],
            "scope": "real unit boundary Grams",
            "claim": "aggregate determinantal minors into spectral coefficients",
            "state": "externally-discharged",
        },
        {
            "id": "r6-lift-chain-blindness", "source": "r6-three-skeleton", "target": "r6-Hodge",
            "via": ["r6-lift-fibre", "r6-forget-lift", "r6-declare-unit", "r6-Hodge-realize"],
            "scope": "fixed Hurewicz columns and lift-independent metric declarations",
            "claim": "chain-derived Hodge data are constant on the raw attaching-lift torsor",
            "state": "externally-discharged",
        },
    ]
    archive = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work622-metric-lift-proof/r6",
        "extends": {
            "format": r5["format_version"],
            "identifier": r5["identifier"],
            "archive_digest": r5["archive_digest"],
        },
        "source_pins": [list(row) for row in SOURCE_PINS],
        "subjects": subjects,
        "constructors": constructors,
        "promotions": promotions,
        "obligations": obligations,
        "certificates": certificates,
        "trusted_roots": roots,
        "comparison_cells": [
            {"id": "r6-Cauchy-square", "left": "r6-factor-Hodge", "right": "r6-finite-Hodge", "state": "externally-discharged"},
            {"id": "r6-deck-isometry", "left": "r6-reverse-deck", "right": "r6-finite-Hodge", "state": "externally-discharged"},
            {"id": "r6-lift-blindness", "left": "r6-lift-fibre", "right": "r6-lift-chain-blindness", "state": "externally-discharged"},
        ],
        "search_contract": {
            "search_space": "declared finite tuples in Gamma(M_A)^d and typed candidate shadows",
            "candidate_visibility": "heuristic-only",
            "homological_sieve": "may reject incompatible dimensions or chain claims but is constant on the lift torsor",
            "external_checker": (
                "reconstruct the topological operation, verify self-equivalence invariance, "
                "and prove nonconstancy on an X_A lift panel"
            ),
            "ingestion_authority": "external proof plus discovery-driven mathematical review",
        },
        "safety_contract": {
            "self_certification": "forbidden",
            "unit_spectrum_module_invariant": "forbidden",
            "chain_observer_lift_sensitive": "forbidden",
            "raw_torsor_coordinate_complete_classifier": "forbidden",
            "bounded_collision_global_completeness": "forbidden",
            "common_metric_ontology": "forbidden",
        },
    }
    return seal_archive(archive)


def validate(archive):
    if archive.get("format_version") != FORMAT_VERSION:
        raise ValueError("r6 format")
    if seal_archive(archive)["archive_digest"] != archive.get("archive_digest"):
        raise ValueError("r6 digest")
    subjects = {row["id"] for row in archive["subjects"]}
    obligations = {row["id"]: row for row in archive["obligations"]}
    certificates = {row["obligation"]: row for row in archive["certificates"]}
    roots = {row["artifact"]: row for row in archive["trusted_roots"]}
    constructors = {}
    required = {"id", "source", "target", "kind", "scope", "preconditions",
                "postconditions", "preserves", "forgets", "status", "obligation"}
    for row in archive["constructors"]:
        if set(row) != required or row["id"] in constructors:
            raise ValueError("r6 constructor schema")
        constructors[row["id"]] = row
        if row["source"] not in subjects or row["target"] not in subjects:
            raise ValueError("r6 endpoint")
        if not all((row["scope"], row["preconditions"], row["postconditions"],
                    row["preserves"], row["forgets"])):
            raise ValueError("r6 constructor contract")
        obligation = obligations.get(row["obligation"])
        if obligation is None:
            raise ValueError("r6 obligation missing")
        if row["status"] == "externally-discharged":
            certificate = certificates.get(row["obligation"])
            if (obligation.get("state") != "externally-discharged" or certificate is None
                    or not certificate["success"] or certificate["artifact"] not in roots
                    or roots[certificate["artifact"]]["sha256"] != certificate["result_digest"]
                    or certificate["artifact"] == archive["identifier"]):
                raise ValueError("r6 external discharge")
        elif row["status"] == "candidate-only":
            if obligation.get("state") != "open" or row["obligation"] in certificates:
                raise ValueError("r6 candidate discharge")
        else:
            raise ValueError("r6 constructor status")
    for row in archive["promotions"]:
        current = row["source"]
        if not row["scope"] or row["state"] != "externally-discharged":
            raise ValueError("r6 promotion contract")
        for name in row["via"]:
            constructor_row = constructors.get(name)
            if (constructor_row is None or constructor_row["source"] != current
                    or constructor_row["status"] != "externally-discharged"):
                raise ValueError("r6 promotion composition")
            current = constructor_row["target"]
        if current != row["target"]:
            raise ValueError("r6 promotion endpoint")
    search = archive["search_contract"]
    if (search["candidate_visibility"] != "heuristic-only"
            or not search["external_checker"]
            or not search["ingestion_authority"].startswith("external proof")):
        raise ValueError("r6 search contract")
    if any(value != "forbidden" for value in archive["safety_contract"].values()):
        raise ValueError("r6 safety contract")
    return True


def mutations(archive):
    def rejected(change):
        mutant = deepcopy(archive)
        change(mutant)
        mutant = seal_archive(mutant)
        try:
            validate(mutant)
        except ValueError:
            return True
        return False

    external = lambda p: p["constructors"][0]
    candidate = lambda p: p["constructors"][-1]
    promotion = lambda p: p["promotions"][0]
    return (
        rejected(lambda p: p.update(format_version="r7")),
        rejected(lambda p: external(p).update(source="missing")),
        rejected(lambda p: external(p).update(target="missing")),
        rejected(lambda p: external(p).update(scope="")),
        rejected(lambda p: external(p).update(preconditions=[])),
        rejected(lambda p: external(p).update(postconditions=[])),
        rejected(lambda p: external(p).update(preserves=[])),
        rejected(lambda p: external(p).update(forgets=[])),
        rejected(lambda p: external(p).update(status="candidate-only")),
        rejected(lambda p: external(p).update(obligation="missing")),
        rejected(lambda p: p["certificates"][0].update(success=False)),
        rejected(lambda p: p["certificates"][0].update(artifact=p["identifier"])),
        rejected(lambda p: p["trusted_roots"][0].update(sha256="0" * 64)),
        rejected(lambda p: candidate(p).update(status="externally-discharged")),
        rejected(lambda p: p["obligations"][-1].update(state="externally-discharged")),
        rejected(lambda p: p["certificates"].append({
            "id": "false", "obligation": "r6-check-secondary",
            "artifact": SOURCE_PINS[6][0], "issuer": "self", "result_digest": SOURCE_PINS[6][1],
            "success": True,
        })),
        rejected(lambda p: promotion(p).update(via=["r6-propose-secondary"])),
        rejected(lambda p: promotion(p).update(target="r6-support")),
        rejected(lambda p: promotion(p).update(scope="")),
        rejected(lambda p: p["search_contract"].update(candidate_visibility="certifying")),
        rejected(lambda p: p["search_contract"].update(external_checker="")),
        rejected(lambda p: p["search_contract"].update(ingestion_authority="self")),
        rejected(lambda p: p["safety_contract"].update(unit_spectrum_module_invariant="allowed")),
        rejected(lambda p: p["safety_contract"].update(chain_observer_lift_sensitive="allowed")),
        rejected(lambda p: p["safety_contract"].update(raw_torsor_coordinate_complete_classifier="allowed")),
        rejected(lambda p: p["safety_contract"].update(bounded_collision_global_completeness="allowed")),
        rejected(lambda p: p["safety_contract"].update(common_metric_ontology="allowed")),
    )


def evidence_payload():
    archive = build_archive()
    probes = mutations(archive)
    checks = {
        "archive_valid": validate(archive),
        "extends_r5": archive["extends"]["format"] == "Coh_poly/reflective-proof-complex/r5",
        "ten_subjects": len(archive["subjects"]) == 10,
        "twelve_constructors": len(archive["constructors"]) == 12,
        "eleven_external_constructors": sum(row["status"] == "externally-discharged"
                                              for row in archive["constructors"]) == 11,
        "one_candidate_constructor": sum(row["status"] == "candidate-only"
                                           for row in archive["constructors"]) == 1,
        "three_promotions": len(archive["promotions"]) == 3,
        "candidate_not_promoted": all("r6-propose-secondary" not in row["via"]
                                        for row in archive["promotions"]),
        "one_open_obligation": sum(row["state"] == "open" for row in archive["obligations"]) == 1,
        "external_certificates_only": len(archive["certificates"]) == 11,
        "three_comparison_cells": len(archive["comparison_cells"]) == 3,
        "homological_sieve_blind_declared": "constant on the lift torsor"
        in archive["search_contract"]["homological_sieve"],
        "external_checker_nonempty": bool(archive["search_contract"]["external_checker"]),
        "all_mutations_rejected": all(probes),
        "twenty_seven_mutations": len(probes) == 27,
        "self_certification_forbidden": archive["safety_contract"]["self_certification"] == "forbidden",
        "metric_invariance_overclaim_forbidden": archive["safety_contract"]["unit_spectrum_module_invariant"] == "forbidden",
        "lift_sensitivity_overclaim_forbidden": archive["safety_contract"]["chain_observer_lift_sensitive"] == "forbidden",
        "raw_torsor_classifier_forbidden": archive["safety_contract"]["raw_torsor_coordinate_complete_classifier"] == "forbidden",
        "common_metric_ontology_forbidden": archive["safety_contract"]["common_metric_ontology"] == "forbidden",
    }
    payload = {
        "format_version": "Coh_poly/reflective-metric-lift-r6/v1",
        "identifier": "Coh_poly/work622-reflective-metric-lift-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "archive": archive,
        "mutation_results": probes,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    subjects: int
    constructors: int
    external_constructors: int
    candidate_constructors: int
    promotions: int
    open_obligations: int
    mutations: int
    mutations_rejected: int
    checks: int
    passed: int
    failures: int
    candidate_promoted: bool
    self_certification_allowed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    archive = payload["archive"]
    probes = payload["mutation_results"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(archive["subjects"]), len(archive["constructors"]),
        sum(row["status"] == "externally-discharged" for row in archive["constructors"]),
        sum(row["status"] == "candidate-only" for row in archive["constructors"]),
        len(archive["promotions"]),
        sum(row["state"] == "open" for row in archive["obligations"]),
        len(probes), sum(probes), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        any("r6-propose-secondary" in row["via"] for row in archive["promotions"]),
        archive["safety_contract"]["self_certification"] != "forbidden",
        "reflective-r6-can-compose-the-externally-checked-finite-cover-Hodge-factorization-descent-and-lift-blindness-routes-while-it-can-only-expose-not-promote-a-secondary-attaching-lift-candidate-the-homological-sieve-is-declared-constant-on-the-lift-torsor-and-external-topological-invariance-plus-nonconstancy-remain-required-for-ingestion",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.subjects == 10,
        report.constructors == 12,
        report.external_constructors == 11,
        report.candidate_constructors == 1,
        report.promotions == 3,
        report.open_obligations == 1,
        report.mutations == report.mutations_rejected == 27,
        report.checks == report.passed == 20,
        not report.candidate_promoted,
        not report.self_certification_allowed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 622 reflective metric lift r6")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
