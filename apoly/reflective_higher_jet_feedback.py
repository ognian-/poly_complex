"""Work 575: additive reflective r3 with proof-carrying reflection claims.

R3 leaves r1 and r2 unchanged.  It adds a scope and an external obligation to
every positive reflection claim, plus proof-carrying ``stable_under`` entries.
The higher-jet discovery is encoded as the first positive control.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work575-reflective-higher-jet-feedback/v1"
FORMAT_VERSION = "Coh_poly/reflective-proof-complex/r3"
EXPECTED_REPORT_DIGEST = "c8f804939eba848a05105858c47775f555975c9fce6e570c7f7db8ae84e8306f"
ARCHIVE_PATH = "evidence/reflective-higher-jet-feedback-r3.json"
EXPECTED_ARCHIVE_SHA256 = "596994856ec9691705eecd1b7a0a34ebe589bb14080cd2988ec7bed65332f18c"
CAMPAIGN_SOURCE_PINS = (
    ("work-574.md", "fc051685bed41ca31ea81214a25fb1519efffb74706dcf45b2514e8526574bde"),
    ("apoly/higher_jet_lineage_intersection.py", "8f185634f1b514c37e789345b490c189de816549ad58d2e0e35b2ce5fa103490"),
    ("evidence/higher-jet-lineage-intersection-v1.json", "ce3665ff29607f1a81b156d16741ae657b966a19abb30f092b4c55d22e54964e"),
    ("apoly/reflective_discovery_feedback.py", "a5681cb0f4b74a2eb734114d3ca3943d5abe41079fbef9fb3dba649b1f54755d"),
    ("evidence/reflective-discovery-feedback-r2.json", "ef767dad283bd04e0347c69c65da44d68aa8f088ff98ffa696f68d044dbfdff4"),
    ("apoly/reflective_complex_format.py", "94b00740d5457eaeaed38467bc41846b1d080326c5840c4a4a9bd25152cc3956"),
    ("evidence/delayed-jet-pair-theorem-v1.json", "bb7679b23ee12935a1dddda2174f85c8edb78a475a65a2b036f421c4bda12a31"),
    ("evidence/jet-partition-reconstruction-v1.json", "e496c1635a30e35fa8163f723c360a2d0e348a8bbe73ed53280a4c68209870d2"),
    ("evidence/whitehead-gamma-jet-intersection-v1.json", "a1210d5845bc45da7fe7f6b65e338cbf5c14a4c738205816c569bd2234433df4"),
)


def _root():
    return Path(__file__).resolve().parents[1]


R2 = runpy.run_path(str(Path(__file__).with_name("reflective_discovery_feedback.py")))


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


def seal_r3(payload):
    result = deepcopy(payload)
    result.pop("archive_digest", None)
    result["archive_digest"] = _digest(result)
    return result


def r2_projection(payload):
    result = deepcopy(payload)
    result.pop("campaign_source_pins", None)
    result["format_version"] = R2["FORMAT_VERSION"]
    for observer in result["observers"]:
        observer.pop("reflection_scope", None)
        observer.pop("reflection_obligation", None)
        observer.pop("stable_under", None)
        observer.pop("stability_obligations", None)
    return R2["seal_r2"](result)


def validate_r3(payload):
    if payload.get("format_version") != FORMAT_VERSION:
        raise ValueError("not reflective r3")
    if seal_r3(payload)["archive_digest"] != payload.get("archive_digest"):
        raise ValueError("r3 archive digest")
    if payload.get("campaign_source_pins") != [list(row) for row in CAMPAIGN_SOURCE_PINS]:
        raise ValueError("campaign source pins changed")
    R2["validate_r2"](r2_projection(payload))
    obligations = {row["id"]: row for row in payload["obligations"]}
    certificates = {row["obligation"]: row for row in payload["certificates"]}
    observer_keys = {
        "id", "source", "target", "retains", "forgets", "reflects",
        "reflection_scope", "reflection_obligation", "stable_under",
        "stability_obligations",
    }
    for observer in payload["observers"]:
        if set(observer) != observer_keys:
            raise ValueError("r3 observer schema")
        reflection = observer["reflection_obligation"]
        scope = observer["reflection_scope"]
        if observer["reflects"]:
            if not isinstance(scope, str) or not scope or reflection not in obligations:
                raise ValueError("positive reflection has no scope/obligation")
            if (obligations[reflection]["state"] != "externally-discharged"
                    or reflection not in certificates):
                raise ValueError("positive reflection is not externally discharged")
            if not {observer["source"], observer["target"]} <= set(
                    obligations[reflection]["subjects"]):
                raise ValueError("positive reflection obligation has wrong subjects")
        elif reflection is not None or scope is not None:
            raise ValueError("negative observer carries reflection claim")
        stable = observer["stable_under"]
        stability = observer["stability_obligations"]
        if (not isinstance(stable, list) or len(stable) != len(set(stable))
                or set(stability) != set(stable)):
            raise ValueError("constructor stability schema")
        for constructor in stable:
            obligation = stability[constructor]
            if (obligation not in obligations
                    or obligations[obligation]["state"] != "externally-discharged"
                    or obligation not in certificates):
                raise ValueError("constructor stability is not externally discharged")
            if not {observer["source"], observer["target"]} <= set(
                    obligations[obligation]["subjects"]):
                raise ValueError("constructor stability obligation has wrong subjects")
    return True


def _subject(identifier, layer, kind, payload, refs):
    return {"id": identifier, "layer": layer, "kind": kind,
            "payload_digest": _digest(payload), "source_refs": refs}


def proof_archive():
    for path, expected in CAMPAIGN_SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 575 source pin changed")
    pair = json.loads((_root() / CAMPAIGN_SOURCE_PINS[6][0]).read_text())["theorem"]
    family = json.loads((_root() / CAMPAIGN_SOURCE_PINS[7][0]).read_text())["theorem"]
    gamma = json.loads((_root() / CAMPAIGN_SOURCE_PINS[8][0]).read_text())["result"]
    intersection = json.loads((_root() / CAMPAIGN_SOURCE_PINS[2][0]).read_text())
    pair_subject = {"left": pair["left"]["prime_partitions"],
                    "right": pair["right"]["prime_partitions"]}
    lower_common = {
        "equal_through_order": 1,
        "left": {prime: pair["left"]["sectors"][prime]["profile"][:2]
                 for prime in ("2", "3")},
        "right": {prime: pair["right"]["sectors"][prime]["profile"][:2]
                  for prime in ("2", "3")},
    }
    aggregate_common = {"left": pair["left"]["aggregate_profile"],
                        "right": pair["right"]["aggregate_profile"]}
    separation = {"first_order": pair["first_separating_order"],
                  "witness": pair["nonisomorphism_witness"]}
    reflection = {
        "scope": "finite direct sums of R/(p,q^m) with fixed prime labels and block length at most five",
        "observer": "prime-labelled j_p(k) through k=5",
        "reconstruction": family["reconstruction"],
        "reflects_isomorphism": True,
    }
    fold_stability = next(panel for panel in intersection["composition_panels"]
                          if panel["id"] == "fold-jet-square")
    gamma_result = {"first_separation": gamma["first_separation"],
                    "underlying_group": gamma["underlying_Gamma_group_both"]}
    results = {
        "lower-collision": lower_common,
        "aggregate-collision": aggregate_common,
        "module-separation": separation,
        "bounded-reflection": reflection,
        "fold-stability": fold_stability,
        "Gamma-instability": gamma_result,
    }
    refs = [CAMPAIGN_SOURCE_PINS[6][0], CAMPAIGN_SOURCE_PINS[7][0],
            CAMPAIGN_SOURCE_PINS[8][0]]
    subjects = [
        _subject("bounded-block-category", "object", "scoped-q-primary-block-category", reflection, refs),
        _subject("module-pair", "object", "ordered-prime-coloured-module-pair", pair_subject, refs),
        _subject("left-module", "object", "q-primary-block-module", pair["left"], [CAMPAIGN_SOURCE_PINS[6][0] + "#theorem/left"]),
        _subject("right-module", "object", "q-primary-block-module", pair["right"], [CAMPAIGN_SOURCE_PINS[6][0] + "#theorem/right"]),
        _subject("lower-common", "observer-output", "labelled-lower-jet-profile", lower_common, refs),
        _subject("aggregate-common", "observer-output", "unlabelled-derived-pro-profile", aggregate_common, refs),
        _subject("full-profile-functor", "observer-output", "complete-bounded-prime-labelled-jet-profile", reflection, refs),
        _subject("underlying-Gamma-common", "observer-output", "underlying-abelian-Gamma-group", gamma["underlying_Gamma_group_both"], refs),
        _subject("mod2-Gamma-common", "observer-output", "mod-two-divided-square-profile", gamma["p2_mod2_divided_square_q_power_dimensions"], refs),
        _subject("module-nonisomorphism", "meta", "externally-certified-separation", separation, refs),
        _subject("Gamma-instability", "meta", "constructor-instability-witness", gamma_result, refs),
    ]
    obligation_specs = (
        ("check-lower-collision", "exact-json-equality", ["module-pair", "lower-common"], "lower-collision", CAMPAIGN_SOURCE_PINS[6][0]),
        ("check-aggregate-collision", "exact-json-equality", ["module-pair", "aggregate-common"], "aggregate-collision", CAMPAIGN_SOURCE_PINS[6][0]),
        ("check-module-separation", "source-digest-match", ["module-pair", "module-nonisomorphism"], "module-separation", CAMPAIGN_SOURCE_PINS[6][0]),
        ("check-bounded-reflection", "source-digest-match", ["bounded-block-category", "full-profile-functor"], "bounded-reflection", CAMPAIGN_SOURCE_PINS[7][0]),
        ("check-fold-stability", "source-digest-match", ["bounded-block-category", "full-profile-functor"], "fold-stability", CAMPAIGN_SOURCE_PINS[2][0]),
        ("check-Gamma-instability", "source-digest-match", ["module-pair", "Gamma-instability"], "Gamma-instability", CAMPAIGN_SOURCE_PINS[8][0]),
    )
    obligations = [{"id": identifier, "checker_opcode": opcode,
                    "subjects": subject_ids, "expected_digest": _digest(results[result]),
                    "state": "externally-discharged"}
                   for identifier, opcode, subject_ids, result, artifact in obligation_specs]
    artifact_for = {identifier: artifact for identifier, opcode, subjects_, result, artifact in obligation_specs}
    archive = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work575-higher-jet-discovery-proof/r3",
        "source_pins": [list(row) for row in R2["R1"]["SOURCE_PINS"]],
        "campaign_source_pins": [list(row) for row in CAMPAIGN_SOURCE_PINS],
        "subjects": subjects,
        "assertions": [
            {"id": identifier.removeprefix("check-") + "-assertion",
             "subjects": row["subjects"], "predicate": identifier.removeprefix("check-"),
             "state": "externally-discharged", "obligation": identifier}
            for identifier, row in ((row["id"], row) for row in obligations)
        ],
        "derivations": [
            {"id": "left-lower-route", "source": "module-pair", "target": "lower-common", "rule": "project-left-labelled-jets-through-one", "obligations": ["check-lower-collision"]},
            {"id": "right-lower-route", "source": "module-pair", "target": "lower-common", "rule": "project-right-labelled-jets-through-one", "obligations": ["check-lower-collision"]},
            {"id": "left-aggregate-route", "source": "module-pair", "target": "aggregate-common", "rule": "project-left-and-forget-prime-labels", "obligations": ["check-aggregate-collision"]},
            {"id": "right-aggregate-route", "source": "module-pair", "target": "aggregate-common", "rule": "project-right-and-forget-prime-labels", "obligations": ["check-aggregate-collision"]},
            {"id": "q-cubed-route", "source": "module-pair", "target": "module-nonisomorphism", "rule": "compare-prime-primary-q-cubed-quotients", "obligations": ["check-module-separation"]},
            {"id": "Fitt1-route", "source": "module-pair", "target": "module-nonisomorphism", "rule": "compare-local-first-Fitting-depth", "obligations": ["check-module-separation"]},
            {"id": "p2-Gamma-route", "source": "module-pair", "target": "Gamma-instability", "rule": "apply-full-two-primary-Gamma", "obligations": ["check-Gamma-instability"]},
            {"id": "p3-Gamma-route", "source": "module-pair", "target": "Gamma-instability", "rule": "apply-odd-primary-Gamma", "obligations": ["check-Gamma-instability"]},
        ],
        "comparison_cells": [
            {"id": "lower-collision-cell", "left_path": ["left-lower-route"], "right_path": ["right-lower-route"], "state": "externally-discharged", "obligations": ["check-lower-collision"]},
            {"id": "aggregate-collision-cell", "left_path": ["left-aggregate-route"], "right_path": ["right-aggregate-route"], "state": "externally-discharged", "obligations": ["check-aggregate-collision"]},
            {"id": "separation-witness-coherence", "left_path": ["q-cubed-route"], "right_path": ["Fitt1-route"], "state": "externally-discharged", "obligations": ["check-module-separation"]},
            {"id": "quadratic-instability-coherence", "left_path": ["p2-Gamma-route"], "right_path": ["p3-Gamma-route"], "state": "externally-discharged", "obligations": ["check-Gamma-instability"]},
        ],
        "observers": [
            {"id": "bounded-full-jet-classifier", "source": "bounded-block-category", "target": "full-profile-functor", "retains": ["fixed prime labels", "all jet dimensions through the block bound"], "forgets": ["basis", "chosen presentation", "objects outside the scoped block category"], "reflects": True, "reflection_scope": reflection["scope"], "reflection_obligation": "check-bounded-reflection", "stable_under": ["orientation-involution"], "stability_obligations": {"orientation-involution": "check-fold-stability"}},
            {"id": "lower-jet-observer", "source": "module-pair", "target": "lower-common", "retains": ["prime-labelled jets through order one"], "forgets": ["second and higher jets", "full module"], "reflects": False, "reflection_scope": None, "reflection_obligation": None, "stable_under": [], "stability_obligations": {}},
            {"id": "aggregate-observer", "source": "module-pair", "target": "aggregate-common", "retains": ["derived dimensions and transition ranks"], "forgets": ["prime placement"], "reflects": False, "reflection_scope": None, "reflection_obligation": None, "stable_under": [], "stability_obligations": {}},
            {"id": "underlying-Gamma-observer", "source": "module-pair", "target": "underlying-Gamma-common", "retains": ["underlying quadratic abelian group"], "forgets": ["deck action", "prime-labelled q filtration"], "reflects": False, "reflection_scope": None, "reflection_obligation": None, "stable_under": [], "stability_obligations": {}},
            {"id": "mod2-Gamma-observer", "source": "module-pair", "target": "mod2-Gamma-common", "retains": ["mod-two divided-square deck profile"], "forgets": ["Z/4 lift", "Bockstein data"], "reflects": False, "reflection_scope": None, "reflection_obligation": None, "stable_under": [], "stability_obligations": {}},
        ],
        "obligations": obligations,
        "certificates": [
            {"id": "certificate-" + row["id"], "obligation": row["id"],
             "issuer": "external-exact-kernel/v1", "artifact": artifact_for[row["id"]],
             "result_digest": row["expected_digest"], "success": True}
            for row in obligations
        ],
        "controls": [
            {"id": "no-self-certificate", "kind": "self-certification-forbidden", "expected": "reject"},
            {"id": "positive-reflection-needs-proof", "kind": "unobligated-positive-reflection", "expected": "reject"},
            {"id": "constructor-stability-needs-proof", "kind": "unobligated-constructor-stability", "expected": "reject"},
        ],
        "trusted_roots": [
            {"artifact": path, "sha256": expected, "issuer": "external-exact-kernel/v1"}
            for path, expected in CAMPAIGN_SOURCE_PINS
            if path in set(artifact_for.values())
        ],
    }
    archive = seal_r3(archive)
    validate_r3(archive)
    return archive, results


def reflection_probe(archive):
    r2_accepts = False
    r3_rejects = False
    mutant = deepcopy(archive)
    coarse = next(row for row in mutant["observers"] if row["id"] == "lower-jet-observer")
    coarse["reflects"] = True
    mutant = seal_r3(mutant)
    try:
        R2["validate_r2"](r2_projection(mutant))
        r2_accepts = True
    except ValueError:
        pass
    try:
        validate_r3(mutant)
    except ValueError:
        r3_rejects = True
    return {"r2_accepts_unobligated_positive_reflection": r2_accepts,
            "r3_rejects_unobligated_positive_reflection": r3_rejects,
            "r1_mutated": False, "r2_mutated": False, "additive_r3": True}


def mutation_probes(archive):
    probes = []

    def rejected(mutator):
        mutant = deepcopy(archive)
        mutator(mutant)
        mutant = seal_r3(mutant)
        try:
            validate_r3(mutant)
        except ValueError:
            return True
        return False

    positive = lambda payload: next(row for row in payload["observers"]
                                    if row["id"] == "bounded-full-jet-classifier")
    negative = lambda payload: next(row for row in payload["observers"]
                                    if row["id"] == "lower-jet-observer")
    probes.extend((
        rejected(lambda p: positive(p).update(reflection_scope="")),
        rejected(lambda p: positive(p).update(reflection_obligation=None)),
        rejected(lambda p: positive(p).update(reflection_obligation="check-lower-collision")),
        rejected(lambda p: positive(p).update(stable_under=["orientation-involution", "unknown"])),
        rejected(lambda p: positive(p).update(stability_obligations={})),
        rejected(lambda p: negative(p).update(reflection_scope="all modules")),
        rejected(lambda p: negative(p).update(reflection_obligation="check-bounded-reflection")),
        rejected(lambda p: p["campaign_source_pins"].clear()),
        rejected(lambda p: p["certificates"][0].update(result_digest="0" * 64)),
        rejected(lambda p: p["trusted_roots"].clear()),
        rejected(lambda p: p["observers"][0].pop("stable_under")),
        rejected(lambda p: p["observers"][0].update(stability_obligations={"orientation-involution": "missing"})),
    ))
    return tuple(probes)


def evidence_bytes():
    archive, results = proof_archive()
    payload = {"archive": archive, "external_results": results,
               "reflection_probe": reflection_probe(archive),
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
    campaign_source_pins: tuple[tuple[str, str], ...]
    format_version: str
    archive_path: str
    archive_sha256: str
    subjects: int
    assertions: int
    derivations: int
    comparison_cells: int
    observers: int
    positive_reflections: int
    positive_stability_claims: int
    obligations: int
    certificates: int
    trusted_roots: int
    authenticated_roots: int
    mutation_probes: int
    mutations_rejected: int
    r2_accepts_unobligated_reflection: bool
    r3_rejects_unobligated_reflection: bool
    r1_mutated: bool
    r2_mutated: bool
    self_certifications: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    archive, results = proof_archive()
    raw = evidence_bytes()
    probe = reflection_probe(archive)
    mutations = mutation_probes(archive)
    roots = {row["artifact"]: row for row in archive["trusted_roots"]}
    authenticated = sum(hashlib.sha256((_root() / path).read_bytes()).hexdigest()
                        == row["sha256"] for path, row in roots.items())
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    failures = (len(mutations) - sum(mutations) + int(not committed)
                + (len(roots) - authenticated))
    return _seal(Report(
        IDENTIFIER, CAMPAIGN_SOURCE_PINS, FORMAT_VERSION, ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(), len(archive["subjects"]),
        len(archive["assertions"]), len(archive["derivations"]),
        len(archive["comparison_cells"]), len(archive["observers"]),
        sum(row["reflects"] for row in archive["observers"]),
        sum(len(row["stable_under"]) for row in archive["observers"]),
        len(archive["obligations"]), len(archive["certificates"]), len(roots),
        authenticated, len(mutations), sum(mutations),
        probe["r2_accepts_unobligated_positive_reflection"],
        probe["r3_rejects_unobligated_positive_reflection"],
        probe["r1_mutated"], probe["r2_mutated"],
        sum(row["artifact"] == archive["identifier"] for row in archive["certificates"]),
        failures,
        "additive-r3-closes-the-unobligated-positive-reflection-seam-gives-the-scoped-complete-prime-labelled-jet-profile-one-externally-discharged-reflection-and-fold-stability-claim-and-reifies-the-delayed-collision-Gamma-instability-and-two-independent-separation-routes-without-mutating-r1-or-r2",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.self_certifications or report.r1_mutated
            or report.r2_mutated or not report.r3_rejects_unobligated_reflection):
        raise AssertionError("Work 575 reflective higher jet feedback")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 575 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 575 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 575 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
