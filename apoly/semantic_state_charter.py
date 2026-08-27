"""Work 181 executable charter for semantic-state geometry.

This module freezes the narrow evidence boundary for Works 181--192.  It is
deliberately a charter, not the promised functor construction: sector-specific
targets remain distinct, local diamonds are witnesses rather than inferred
fillers, and the non-Boolean candidate is selected only in Work 187.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path


__all__ = [
    "WORK181_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "EvidenceState", "SemanticSector", "InterfaceField", "SectorProbe",
    "ComparisonControl", "NonBooleanCandidate",
    "Work181SemanticStateCharterReport", "SOURCE_PINS", "INTERFACE_FIELDS",
    "SECTOR_PROBES", "COMPARISON_CONTROLS", "NON_BOOLEAN_CANDIDATES",
    "build_work181_semantic_state_charter_report",
    "verify_work181_semantic_state_charter_report", "focused_attacks",
    "self_check",
]


WORK181_IDENTIFIER = "Coh_poly/work181-semantic-state-charter/v1"
EXPECTED_REPORT_DIGEST = "aaf99191c454fd8bf27563e8c0c63e4d5f85cffa1de6b51319e31e996bc5164c"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str
    role: str


SOURCE_PINS = (
    ArtifactPin(
        170, "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
        "Coh_poly/work170-route-cell-core/v1",
        "1f5ece8a4a8a52166e08890b00bcbd7891bd330a64a9fc128ff39e6ef9ed5d83",
        "factor Q4 and tokenized ideal-route geometry",
    ),
    ArtifactPin(
        175, "apoly/route_cell_naturality.py",
        "cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca",
        "Coh_poly/work175-route-cell-naturality/v1",
        "4f6d690d96752a330c5a196e0c0788e913f310fe3bd0acf5daa9da9ccc3e480f",
        "reindexing and translated-section naturality",
    ),
    ArtifactPin(
        178, "apoly/cross_lineage_route_transfer.py",
        "b7c0ef78cc9504fa2ad6971f0bc3c8d99b092565109cd8951ab72b5dd11f0d2f",
        "Coh_poly/work178-cross-lineage-route-transfer/v1",
        "5c231c6fe6866bc23de3933071e7d1a5592b43e6ed97b5ef63f02f04ad0e2c30",
        "EML sharing fold and HDAG/ETP typed boundaries",
    ),
    ArtifactPin(
        126, "apoly/proof_relevant_derivations.py",
        "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75",
        "work126/proof-relevant-selected-panel/v1",
        "43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d",
        "literal proof-relevant ETP constructors",
    ),
    ArtifactPin(
        136, "apoly/joint_display_work136.py",
        "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15",
        "Coh_poly/work136-joint-display/v1",
        "8aae3b11a47c68a7397c8a87b540bad46f8385e719b06add16def2e24c63627c",
        "pairwise-without-joint control",
    ),
    ArtifactPin(
        141, "apoly/unit_operation_geometry.py",
        "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5",
        "Coh_poly/work141-unit-operation-geometry/v1",
        "912ae2e88f697697385c6d4c64fe5f0119a67f0586c6c25c57ffcd75c4639402",
        "native non-Boolean directed cells",
    ),
    ArtifactPin(
        144, "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
        "Coh_poly/work144-colored-factorization-fibers/v1",
        "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
        "coupled-color open-shell control",
    ),
    ArtifactPin(
        180, "apoly/witnessed_route_synthesis.py",
        "4851e1e658e938d151c7012eb95642c0ddee97a4fa5bf247a30f363af3baf2ab",
        "Coh_poly/work180-witnessed-route-synthesis/v1",
        "04fc568eaaf55a124ec75f510e05391c7562726dd65811ff6afd8925a4eeecde",
        "immediate Theory-9 synthesis boundary",
    ),
)


class EvidenceState(str, Enum):
    PRESENT = "present-on-pinned-evidence"
    TARGET = "construction-target"
    OPTIONAL = "optional-typed-field"
    CONTROL = "negative-control-present"
    NOT_APPLICABLE = "not-applicable-at-this-type"


class SemanticSector(str, Enum):
    FACTOR = "factor-normalization"
    EML = "guarded-safe-real-eml"


@dataclass(frozen=True, slots=True)
class InterfaceField:
    name: str
    typed_role: str
    inference_policy: str
    first_work: int


INTERFACE_FIELDS = (
    InterfaceField("dependency", "finite poset P", "supplied", 181),
    InterfaceField("ideal_category", "thin category J(P)", "constructed-from-P", 182),
    InterfaceField("state", "sector-specific object X(I)", "supplied-or-constructed", 183),
    InterfaceField("cover_update", "typed partial morphism X(I)->X(I+e)", "supplied", 183),
    InterfaceField("guard", "domain predicate stable on a declared arrow", "never-erased", 181),
    InterfaceField("diamond", "equality/comparison for concurrent covers", "witnessed-not-inferred", 182),
    InterfaceField("route_composite", "composite along a maximal chain", "derived-after-coherence", 182),
    InterfaceField("semantic_cell", "comparison of boundary composites", "witnessed", 186),
    InterfaceField("proof_cell", "proof-relevant 2-constructor", "separately-supplied", 186),
    InterfaceField("diagram_map", "object/arrow map with commuting squares", "checked", 185),
    InterfaceField("sharing_fold", "possibly noninjective diagram map", "never-an-isomorphism-by-default", 184),
    InterfaceField("path_pair_cell", "native directed cell between parallel paths", "supplied", 187),
    InterfaceField("metric", "declared carrier geometry", "optional", 189),
    InterfaceField("index", "virtual family and legal schedule", "optional", 190),
)


@dataclass(frozen=True, slots=True)
class SectorProbe:
    identifier: str
    sector: SemanticSector
    dependency_shape: str
    target_signature: str
    ideal_count: int
    complete_route_count: int
    existing_semantic_evidence: tuple[str, ...]
    functor_state: EvidenceState
    guard_state: EvidenceState
    diagram_map_state: EvidenceState
    obligations: tuple[str, ...]


SECTOR_PROBES = (
    SectorProbe(
        "work181/factor-q4", SemanticSector.FACTOR, "four-element antichain",
        "finite affine-F3 states and exact named polynomial releases", 16, 24,
        (
            "four coordinate corrections preserve the named release",
            "all 24 complete routes reach the zero section",
            "coordinate permutations and translated sections have literal checks",
        ),
        EvidenceState.TARGET, EvidenceState.NOT_APPLICABLE,
        EvidenceState.TARGET,
        (
            "make every inclusion a typed composite rather than a value table",
            "prove identities and composition on every face",
            "retain the translated section as part of translation data",
        ),
    ),
    SectorProbe(
        "work181/eml-expanded-shared", SemanticSector.EML,
        "expanded V: u_L,u_R<z; shared DAG: u<z",
        "guarded partial real valuations of E(x,y)=exp(x)-log(y)", 5, 2,
        (
            "expanded and shared terms agree on five safe-real inputs",
            "the ideal fold has three target states and fibers 1,1,3",
            "sharing collapses two routes and one Q2 cell to one route",
        ),
        EvidenceState.TARGET, EvidenceState.PRESENT,
        EvidenceState.TARGET,
        (
            "construct partial valuation objects at every ideal",
            "prove guarded update composition and route independence",
            "classify the noninjective sharing map without calling it an isomorphism",
        ),
    ),
)


@dataclass(frozen=True, slots=True)
class ComparisonControl:
    identifier: str
    source_work: int
    available_boundary: str
    absent_structure: str
    reopening_witness: str


COMPARISON_CONTROLS = (
    ComparisonControl(
        "work181/pairwise-not-joint", 136,
        "equal K_2,2,2 pair supports from two four-history ensembles",
        "one inferred joint triple support",
        "a source history or explicit joint-lift token",
    ),
    ComparisonControl(
        "work181/route-hexagon-no-cube", 171,
        "six routes and all adjacent-swap edges",
        "a supplied three-dimensional filler",
        "a source Boolean 3-cell or proof-relevant higher constructor",
    ),
    ComparisonControl(
        "work181/etp-schedule-not-proof", 178,
        "a fork/join state square from independent Peiffer scheduling",
        "a proof-comparison 2-cell",
        "a literal Work-126 proof constructor with matching typed boundary",
    ),
)


@dataclass(frozen=True, slots=True)
class NonBooleanCandidate:
    identifier: str
    source_work: int
    boundary_profile: str
    count: int
    admitted_dimension: int
    supplied_filler: bool
    known_obstruction: str
    selection_state: EvidenceState


NON_BOOLEAN_CANDIDATES = (
    NonBooleanCandidate(
        "work141/native-bigon", 141, "one edge versus one parallel edge",
        33, 2, True, "ordinary simplicial complexes erase parallel tokens",
        EvidenceState.TARGET,
    ),
    NonBooleanCandidate(
        "work141/native-triangle", 141, "two edges versus one edge",
        9, 2, True, "not an independent-event Q2 boundary",
        EvidenceState.TARGET,
    ),
    NonBooleanCandidate(
        "work141/native-asymmetric-quadrilateral", 141,
        "one edge versus three edges", 6, 2, True,
        "four boundary edges do not imply a square chart", EvidenceState.TARGET,
    ),
    NonBooleanCandidate(
        "work144/coupled-color-open-shell", 144,
        "three supplied squares with colliding subset outcomes", 1, 3, False,
        "eight subsets have five outcomes and no admitted three-cell",
        EvidenceState.CONTROL,
    ),
)


@dataclass(frozen=True, slots=True)
class Work181SemanticStateCharterReport:
    identifier: str
    pins: tuple[ArtifactPin, ...]
    fields: tuple[InterfaceField, ...]
    sectors: tuple[SectorProbe, ...]
    comparison_controls: tuple[ComparisonControl, ...]
    non_boolean_candidates: tuple[NonBooleanCandidate, ...]
    planned_works: tuple[int, ...]
    predecessor_replay_count: int
    universal_target_claimed: bool
    non_boolean_candidate_selected: bool
    constructed_functor_count: int
    constructed_non_boolean_subdivision_count: int
    governing_rule: str
    nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    if isinstance(value, Enum):
        return value.value
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def build_work181_semantic_state_charter_report(
) -> Work181SemanticStateCharterReport:
    return _seal(Work181SemanticStateCharterReport(
        WORK181_IDENTIFIER, SOURCE_PINS, INTERFACE_FIELDS, SECTOR_PROBES,
        COMPARISON_CONTROLS, NON_BOOLEAN_CANDIDATES, tuple(range(181, 193)),
        0, False, False, 0, 0, "freeze evidence, not ontology",
        (
            "a dependency-poset isomorphism does not identify semantic targets",
            "a state diamond does not automatically supply a proof 2-cell",
            "pairwise comparisons do not infer a joint filler",
            "sharing is not assumed invertible or cell-preserving",
            "safe-real EML evidence carries no complex branch transport",
            "a native path-pair cell is not automatically Boolean or cubical",
            "no candidate metric is canonical before Work 189",
            "no indexed schedule is legal without its dependency guard",
            "the charter constructs neither a functor nor a subdivision",
            "no universal semantic category or final ontology is claimed",
        ), "",
    ))


def verify_work181_semantic_state_charter_report(
    report: Work181SemanticStateCharterReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work181SemanticStateCharterReport:
            return False
        if report.identifier != WORK181_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.pins != SOURCE_PINS or report.fields != INTERFACE_FIELDS:
            return False
        if report.sectors != SECTOR_PROBES:
            return False
        if report.comparison_controls != COMPARISON_CONTROLS:
            return False
        if report.non_boolean_candidates != NON_BOOLEAN_CANDIDATES:
            return False
        if report.planned_works != tuple(range(181, 193)):
            return False
        if (report.predecessor_replay_count, report.universal_target_claimed,
                report.non_boolean_candidate_selected,
                report.constructed_functor_count,
                report.constructed_non_boolean_subdivision_count) != (
                    0, False, False, 0, 0):
            return False
        if report.governing_rule != "freeze evidence, not ontology":
            return False
        if len(report.fields) != 14 or len(report.sectors) != 2:
            return False
        if tuple(row.ideal_count for row in report.sectors) != (16, 5):
            return False
        if tuple(row.complete_route_count for row in report.sectors) != (24, 2):
            return False
        if tuple(row.count for row in report.non_boolean_candidates) != (33, 9, 6, 1):
            return False
        if any(row.selection_state is EvidenceState.PRESENT
               for row in report.non_boolean_candidates):
            return False
        if len(report.nonclaims) < 10:
            return False
        if check_files:
            for pin in report.pins:
                path = _root() / pin.path
                if not path.is_file():
                    return False
                if hashlib.sha256(path.read_bytes()).hexdigest() != pin.sha256:
                    return False
        return True
    except (AttributeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work181SemanticStateCharterReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work181_semantic_state_charter_report()
    attacks = (
        ("digest", replace(report, digest="0" * 64)),
        ("universal-target", replace(report, universal_target_claimed=True, digest="")),
        ("premature-selection", replace(report, non_boolean_candidate_selected=True, digest="")),
        ("invented-functor", replace(report, constructed_functor_count=1, digest="")),
        ("invented-subdivision", replace(report, constructed_non_boolean_subdivision_count=1, digest="")),
        ("campaign-replay", replace(report, predecessor_replay_count=1, digest="")),
        ("missing-field", replace(report, fields=report.fields[:-1], digest="")),
        ("erased-control", replace(report, comparison_controls=report.comparison_controls[:-1], digest="")),
        ("selected-open-shell", replace(
            report,
            non_boolean_candidates=report.non_boolean_candidates[:-1] + (
                replace(report.non_boolean_candidates[-1],
                        selection_state=EvidenceState.PRESENT),
            ), digest="",
        )),
        ("wrong-route-count", replace(
            report,
            sectors=(replace(report.sectors[0], complete_route_count=23),)
                    + report.sectors[1:], digest="",
        )),
    )
    return tuple((name, not verify_work181_semantic_state_charter_report(
        candidate if name == "digest" else _seal(candidate),
        check_files=False,
    )) for name, candidate in attacks)


def self_check() -> bool:
    report = build_work181_semantic_state_charter_report()
    return (
        verify_work181_semantic_state_charter_report(report)
        and all(rejected for _, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work181_semantic_state_charter_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 181 semantic-state charter self-check failed")
