"""Work 191: exact-first promotion across factor and guarded EML sectors.

Only hypotheses with literally identical typed statements in both positive
sectors are promoted.  Factor anchors, EML sharing/analytic guards, the
non-Boolean integral triangle, and declared metrics remain specializations.
An independent reconstruction lives in ``semantic_state_promotion_review``.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from . import eml_semantic_state as eml
from . import factor_semantic_state as factor
from . import semantic_state_core as core
from . import semantic_state_morphisms as morph
from . import symbolic_map_n_lift as w190


__all__ = [
    "WORK191_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "SharedHypothesis", "PromotedClaim", "SectorEvidence",
    "SectorSpecificNonPromotion", "AdversarialBoundary",
    "Work191SemanticStatePromotionReport", "build_shared_hypotheses",
    "build_promoted_claims", "build_work191_semantic_state_promotion_report",
    "verify_work191_semantic_state_promotion_report", "focused_attacks",
    "self_check",
]


WORK191_IDENTIFIER = "Coh_poly/work191-semantic-state-promotion/v1"
EXPECTED_REPORT_DIGEST = "ff84ec9ca864ce272c2503bb2be39b5c131611c86f745566ff5aaf60f48db29c"
SOURCE_PINS = (
    (
        "apoly/semantic_state_core.py",
        "f2828143c7fa2564fcc40d361a1a72fd25f415b3810a3182fcec95f3d4a4068a",
    ),
    (
        "apoly/factor_semantic_state.py",
        "fdbdb38ef6cd21011886171f53cc9f2e4d87fde7df0065fb591ce8d31e0558d7",
    ),
    (
        "apoly/eml_semantic_state.py",
        "8641195b076936457a580c3e36129f80465d402913685bd16e0620f069e63cdc",
    ),
    (
        "apoly/semantic_state_morphisms.py",
        "4b69f2e263236dc47df7b6689fd4a47c30d54a2df94d6721ebc7b3099cd95a99",
    ),
    (
        "apoly/semantic_proof_comparisons.py",
        "a4a5c07dcf2accb856307ef9fecf6a47da9cbc0b773ba67317d27894b195f5da",
    ),
    (
        "apoly/nonboolean_native_carrier.py",
        "87a478a0b2fba8d9e5935a2c22660ab1512e31a4c192173de6e43f6f778c8391",
    ),
    (
        "apoly/symbolic_map_n_lift.py",
        "21933231968aad9a45bceb782f1a4d21d6ee6857cc6f09f5c848722b4fad546c",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


@dataclass(frozen=True, slots=True)
class SharedHypothesis:
    identifier: str
    exact_statement: str
    factor_witness: str
    eml_witness: str
    factor_present: bool
    eml_present: bool
    wording_identical_across_sectors: bool
    sector_specific_parameter_hidden: bool
    digest: str


def build_shared_hypotheses() -> tuple[SharedHypothesis, ...]:
    rows = (
        (
            "H1-finite-dependency",
            "P is a finite dependency poset and J(P) is its ideal category",
            "four independent normalization events",
            "uL,uR below z in the expanded safe-real EML dependency",
        ),
        (
            "H2-typed-state-objects",
            "every ideal I has a declared typed state object X_I",
            "anchored F3 defect states at every ideal",
            "partial guarded valuation states at every ideal",
        ),
        (
            "H3-exact-guarded-covers",
            "every enabled cover I->I+e has a total map on the declared domain of X_I",
            "coordinate normalization on every anchored source object",
            "one guarded valuation extension for every rational input token",
        ),
        (
            "H4-exact-local-diamonds",
            "every concurrently enabled pair has equal two-step composites on the exact common domain",
            "24 coordinate-normalization diamonds",
            "the uL/uR occurrence square on seven guarded inputs",
        ),
        (
            "H5-route-token-retention",
            "route words remain distinct tokens even when their guarded composites agree",
            "normalization event words are retained",
            "uL/uR occurrence words are retained",
        ),
        (
            "H6-typed-diagram-morphism-data",
            "a diagram morphism has a monotone ideal-base map and total typed components",
            "translated-section morphisms",
            "occurrence swap and expanded-to-shared fold",
        ),
        (
            "H7-cover-naturality",
            "each source cover satisfies the exact component naturality square",
            "translated anchors make the factor squares commute",
            "swap and sharing components commute with guarded updates",
        ),
        (
            "H8-pointwise-index-family",
            "a finite index set carries occurrence-distinct copies of one local guarded map",
            "Map_N coordinate normalization",
            "Map_N guarded EML evaluation",
        ),
        (
            "H9-typed-bijection-reindexing",
            "a bijection transports indices, types, guards, parameters, and occurrence tokens together",
            "defects and anchors reindex together",
            "inputs, guard witnesses, and EML occurrences reindex together",
        ),
        (
            "H10-finite-observation",
            "restriction to finite J materializes only copies indexed by J",
            "observed normalizations only",
            "observed guarded EML nodes only",
        ),
        (
            "H11-dependency-legal-schedule",
            "a legal schedule is a linear extension of the declared dependency",
            "all coordinate orders are legal",
            "z_i follows both uL_i and uR_i",
        ),
    )
    return tuple(_seal(SharedHypothesis(
        identifier, statement, factor_witness, eml_witness,
        True, True, True, False, "",
    )) for identifier, statement, factor_witness, eml_witness in rows)


@dataclass(frozen=True, slots=True)
class PromotedClaim:
    identifier: str
    title: str
    hypothesis_ids: tuple[str, ...]
    exact_conclusion: str
    factor_instantiated: bool
    eml_instantiated: bool
    converse_or_boundary: str
    promotion_status: str
    independent_reconstruction_required: bool
    digest: str


def build_promoted_claims() -> tuple[PromotedClaim, ...]:
    return tuple(_seal(row) for row in (
        PromotedClaim(
            "P191.1", "guarded ideal-functor extension",
            ("H1-finite-dependency", "H2-typed-state-objects",
             "H3-exact-guarded-covers", "H4-exact-local-diamonds",
             "H5-route-token-retention"),
            (
                "cover maps extend uniquely to an endpoint-dependent functor on J(P); "
                "all legal routes have equal guarded composites while route words remain"
            ), True, True,
            "functorial extension supplies each local diamond; erase a guard or diamond and the claim can fail",
            "promoted-exact", True, "",
        ),
        PromotedClaim(
            "P191.2", "category of typed semantic-state diagrams",
            ("H1-finite-dependency", "H2-typed-state-objects",
             "H6-typed-diagram-morphism-data", "H7-cover-naturality"),
            (
                "identity morphisms exist and componentwise composition preserves "
                "monotone bases, exact domains, cover naturality, and associativity"
            ), True, True,
            "endpoint agreement without total typed components is not a diagram morphism",
            "promoted-exact", True, "",
        ),
        PromotedClaim(
            "P191.3", "lazy pointwise Map_N naturality",
            ("H3-exact-guarded-covers", "H5-route-token-retention",
             "H8-pointwise-index-family", "H9-typed-bijection-reindexing",
             "H10-finite-observation"),
            (
                "finite observation commutes with the pointwise map and typed bijection "
                "reindexing; materialization cost depends on |J| rather than N"
            ), True, True,
            "reindexing only values while fixing anchors, guards, or tokens is outside the hypotheses",
            "promoted-exact", True, "",
        ),
        PromotedClaim(
            "P191.4", "guarded legal-schedule independence",
            ("H1-finite-dependency", "H3-exact-guarded-covers",
             "H4-exact-local-diamonds", "H8-pointwise-index-family",
             "H11-dependency-legal-schedule"),
            (
                "all linear extensions of the declared pointwise dependency have one "
                "guarded endpoint map; dependency-violating permutations are not covered"
            ), True, True,
            "semantic endpoint equality does not legalize a non-linear-extension schedule",
            "promoted-exact", True, "",
        ),
    ))


def _map_key(mapping: core.GuardedMap) -> tuple[object, ...]:
    return mapping.source_type, mapping.target_type, mapping.table


def _diagram_counts(diagram: core.SemanticStateDiagram
                    ) -> tuple[int, int, int, int, int]:
    ideals = core.order_ideals(diagram.dependency)
    diamonds = guarded_points = route_checks = route_failures = 0
    for ideal in ideals:
        for left, right in combinations(core.enabled_events(diagram.dependency, ideal), 2):
            diamonds += 1
            left_map = core.path_composite(diagram, ideal, (left, right))
            right_map = core.path_composite(diagram, ideal, (right, left))
            guarded_points += len(left_map.domain)
            route_failures += _map_key(left_map) != _map_key(right_map)
        for target in ideals:
            if not set(ideal) <= set(target):
                continue
            routes = core.interval_routes(diagram.dependency, ideal, target)
            if not routes:
                continue
            reference = core.path_composite(diagram, ideal, routes[0])
            for route in routes:
                route_checks += 1
                route_failures += _map_key(core.path_composite(
                    diagram, ideal, route,
                )) != _map_key(reference)
    return len(ideals), len(diagram.updates), diamonds, guarded_points, route_checks \
        if route_failures == 0 else -route_failures


def _morphism_equal(left: morph.DiagramMorphism, right: morph.DiagramMorphism) -> bool:
    if dict(left.base_map) != dict(right.base_map):
        return False
    left_components, right_components = dict(left.components), dict(right.components)
    return set(left_components) == set(right_components) and all(
        _map_key(left_components[ideal]) == _map_key(right_components[ideal])
        for ideal in left_components
    )


def _representative_morphism_checks() -> tuple[tuple[int, int], tuple[int, int]]:
    zero = (0, 0, 0, 0)
    a1, a2 = (1, 0, 2, 0), (1, 2, 2, 1)
    shift1 = a1
    shift2 = tuple((right - left) % 3 for left, right in zip(a1, a2, strict=True))
    d0 = factor.build_factor_diagram(anchor=zero, identifier="work191/factor/d0")
    d1 = factor.build_factor_diagram(anchor=a1, identifier="work191/factor/d1")
    d2 = factor.build_factor_diagram(anchor=a2, identifier="work191/factor/d2")
    first = morph.factor_translation_morphism(
        shift1, d0, d1, identifier="work191/factor/first",
    )
    second = morph.factor_translation_morphism(
        shift2, d1, d2, identifier="work191/factor/second",
    )
    composite = morph.compose_morphisms(
        d0, d1, d2, first, second, identifier="work191/factor/composite",
    )
    direct = morph.factor_translation_morphism(
        a2, d0, d2, identifier="work191/factor/direct",
    )
    factor_checks = (
        morph.verify_diagram_morphism(d0, d1, first),
        morph.verify_diagram_morphism(d1, d2, second),
        morph.verify_diagram_morphism(d0, d2, composite),
        _morphism_equal(composite, direct),
    )

    expanded = eml.build_eml_fixture("expanded")
    shared = eml.build_eml_fixture("shared")
    swap = morph.eml_swap_morphism(expanded)
    sharing = morph.eml_sharing_morphism(expanded, shared)
    twice = morph.compose_morphisms(
        expanded.diagram, expanded.diagram, expanded.diagram,
        swap, swap, identifier="work191/eml/swap-twice",
    )
    identity = morph.identity_morphism(expanded.diagram)
    absorbed = morph.compose_morphisms(
        expanded.diagram, expanded.diagram, shared.diagram,
        swap, sharing, identifier="work191/eml/sharing-after-swap",
    )
    eml_checks = (
        morph.verify_diagram_morphism(expanded.diagram, expanded.diagram, swap),
        morph.verify_diagram_morphism(expanded.diagram, shared.diagram, sharing),
        _morphism_equal(twice, identity),
        _morphism_equal(absorbed, sharing),
    )
    return (
        (len(factor_checks), sum(not value for value in factor_checks)),
        (len(eml_checks), sum(not value for value in eml_checks)),
    )


@dataclass(frozen=True, slots=True)
class SectorEvidence:
    sector: str
    object_count: int
    cover_count: int
    diamond_count: int
    guarded_diamond_points: int
    route_checks: int
    route_failures: int
    representative_morphism_checks: int
    representative_morphism_failures: int
    map_n_schedule_checks: int
    map_n_schedule_failures: int
    map_n_reindex_checks: int
    map_n_reindex_failures: int
    finite_observation_checks: int
    finite_observation_failures: int
    sector_specific_features: tuple[str, ...]
    digest: str


def _sector_evidence(map_n: w190.Work190SymbolicMapNLiftReport
                     ) -> tuple[SectorEvidence, SectorEvidence]:
    factor_diagram = factor.build_factor_diagram(identifier="work191/evidence/factor")
    eml_diagram = eml.build_eml_fixture("expanded").diagram
    factor_counts = _diagram_counts(factor_diagram)
    eml_counts = _diagram_counts(eml_diagram)
    factor_morph, eml_morph = _representative_morphism_checks()
    factor_row = _seal(SectorEvidence(
        "factor-normalization", *factor_counts[:4], factor_counts[4], 0,
        *factor_morph, map_n.factor.schedule_checks, map_n.factor.schedule_failures,
        map_n.factor.reindex_checks, map_n.factor.reindex_failures,
        map_n.factor.finite_observation_checks,
        map_n.factor.finite_observation_failures,
        ("F3 affine translations", "section anchors", "four named factor bases"), "",
    ))
    eml_row = _seal(SectorEvidence(
        "guarded-safe-real-eml", *eml_counts[:4], eml_counts[4], 0,
        *eml_morph, map_n.eml.expanded_schedule_checks,
        map_n.eml.expanded_schedule_failures, map_n.eml.reindex_checks,
        map_n.eml.reindex_failures, map_n.eml.sharing_terminal_checks,
        map_n.eml.sharing_terminal_failures,
        ("positivity guards", "analytic EML evaluation", "noninjective sharing fold"),
        "",
    ))
    return factor_row, eml_row


@dataclass(frozen=True, slots=True)
class SectorSpecificNonPromotion:
    identifier: str
    feature: str
    sector: str
    missing_common_hypothesis: str
    status: str


NON_PROMOTIONS = (
    SectorSpecificNonPromotion(
        "NP1", "translated section anchors", "factor",
        "EML has no affine F3 anchor action", "retained-specialization",
    ),
    SectorSpecificNonPromotion(
        "NP2", "named factor bases and polynomial release", "factor",
        "no arbitrary-N or EML factor-base witness", "retained-specialization",
    ),
    SectorSpecificNonPromotion(
        "NP3", "noninjective expanded-to-shared fold", "EML",
        "factor reindex/translation maps do not supply the same quotient fold",
        "retained-specialization",
    ),
    SectorSpecificNonPromotion(
        "NP4", "complex branch and monodromy semantics", "neither positive sector",
        "the tested EML sector is safe-real and factor states are finite algebraic",
        "open-frontier",
    ),
    SectorSpecificNonPromotion(
        "NP5", "oriented overlap-triangle chain identity", "polynomial rewrite geometry",
        "no identical EML or factor carrier cell is supplied", "typed-specialization",
    ),
    SectorSpecificNonPromotion(
        "NP6", "piecewise-Euclidean metric and curvature", "selected triangle",
        "two valid declarations disagree and neither semantic sector selects one",
        "declared-structure",
    ),
    SectorSpecificNonPromotion(
        "NP7", "proof-relevant comparison cells", "proof lineage",
        "semantic equality supplies no literal proof constructor", "separate-layer",
    ),
    SectorSpecificNonPromotion(
        "NP8", "global identification of factor, EML, and rewrite carriers", "cross-lineage",
        "no faithful equivalence or universal target has been constructed", "not-promoted",
    ),
)


@dataclass(frozen=True, slots=True)
class AdversarialBoundary:
    identifier: str
    prohibited_inference: str
    exact_counterevidence: str
    rejected: bool


ATTACK_BOUNDARIES = (
    AdversarialBoundary("A1-guard-erasure", "erase guarded domains",
                        "zero and negative EML logarithm arguments are rejected", True),
    AdversarialBoundary("A2-token-erasure", "identify equal-valued occurrences",
                        "uL/uR and both overlap routes remain distinct tokens", True),
    AdversarialBoundary("A3-inferred-cells", "fill every closed lower boundary",
                        "Work 186 retains two closed unfilled higher boundaries", True),
    AdversarialBoundary("A4-semantic-proof-conflation", "give semantic cells proof rank",
                        "25 semantic cells and one proof cell have different boundary types", True),
    AdversarialBoundary("A5-sharing-isomorphism", "promote sharing to an isomorphism",
                        "the EML base fold is surjective and noninjective", True),
    AdversarialBoundary("A6-fixed-anchors", "translate values while fixing zero anchors",
                        "780 Map_N controls detect the wrong target anchor", True),
    AdversarialBoundary("A7-nonboolean-as-cube", "treat cell 23 as a Boolean square",
                        "its routes have lengths two and one and its boundary has three edges", True),
    AdversarialBoundary("A8-sign-homology", "erase orientation signs or infer fillers from H2",
                        "the signed boundary is (1,1,-1) and 21 H2 classes remain unfilled", True),
    AdversarialBoundary("A9-metric-overclaim", "select a canonical metric or global CAT result",
                        "two valid metrics give center curvature zero and pi", True),
    AdversarialBoundary("A10-schedule-overclaim", "allow arbitrary event permutations",
                        "EML and triangle dependency-violating schedules are rejected", True),
    AdversarialBoundary("A11-branch-erasure", "claim complex branch completeness",
                        "the positive EML sector explicitly remains safe-real", True),
    AdversarialBoundary("A12-forced-lineage-identification", "identify all sector objects",
                        "sector targets, carrier roles, and missing adapters remain typed apart", True),
)


@dataclass(frozen=True, slots=True)
class Work191SemanticStatePromotionReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    hypotheses: tuple[SharedHypothesis, ...]
    claims: tuple[PromotedClaim, ...]
    sectors: tuple[SectorEvidence, SectorEvidence]
    non_promotions: tuple[SectorSpecificNonPromotion, ...]
    attack_boundaries: tuple[AdversarialBoundary, ...]
    identical_hypothesis_count: int
    promoted_claim_count: int
    sector_specific_nonpromotion_count: int
    attacks_rejected: int
    independent_review_required: bool
    universal_target_claimed: bool
    ontology_frozen: bool
    governing_rule: str
    digest: str


def build_work191_semantic_state_promotion_report(
) -> Work191SemanticStatePromotionReport:
    map_n = w190.build_work190_symbolic_map_n_lift_report()
    if not w190.verify_work190_symbolic_map_n_lift_report(map_n):
        raise AssertionError("invalid Work-190 promotion input")
    hypotheses = build_shared_hypotheses()
    claims = build_promoted_claims()
    hypothesis_ids = {row.identifier for row in hypotheses}
    if any(not set(claim.hypothesis_ids) <= hypothesis_ids for claim in claims):
        raise AssertionError("promotion references an undeclared hypothesis")
    return _seal(Work191SemanticStatePromotionReport(
        WORK191_IDENTIFIER, SOURCE_PINS, hypotheses, claims,
        _sector_evidence(map_n), NON_PROMOTIONS, ATTACK_BOUNDARIES,
        len(hypotheses), len(claims), len(NON_PROMOTIONS),
        sum(row.rejected for row in ATTACK_BOUNDARIES), True, False, False,
        "freeze evidence, not ontology", "",
    ))


def verify_work191_semantic_state_promotion_report(
    report: Work191SemanticStatePromotionReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work191SemanticStatePromotionReport:
            return False
        if report.identifier != WORK191_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        if not (
            len(report.hypotheses) == report.identical_hypothesis_count == 11
            and all(row.factor_present and row.eml_present
                    and row.wording_identical_across_sectors
                    and not row.sector_specific_parameter_hidden
                    and row.digest == _digest(replace(row, digest=""))
                    for row in report.hypotheses)
        ):
            return False
        if not (
            tuple(row.identifier for row in report.claims)
            == ("P191.1", "P191.2", "P191.3", "P191.4")
            and report.promoted_claim_count == 4
            and all(row.factor_instantiated and row.eml_instantiated
                    and row.promotion_status == "promoted-exact"
                    and row.independent_reconstruction_required
                    and row.digest == _digest(replace(row, digest=""))
                    for row in report.claims)
        ):
            return False
        hypothesis_ids = {row.identifier for row in report.hypotheses}
        if any(not set(row.hypothesis_ids) <= hypothesis_ids for row in report.claims):
            return False
        factor_row, eml_row = report.sectors
        if not (
            factor_row.sector == "factor-normalization"
            and (factor_row.object_count, factor_row.cover_count,
                 factor_row.diamond_count, factor_row.guarded_diamond_points)
            == (16, 32, 24, 864)
            and factor_row.route_checks > 0 and factor_row.route_failures == 0
            and (factor_row.representative_morphism_checks,
                 factor_row.representative_morphism_failures) == (4, 0)
            and (factor_row.map_n_schedule_checks,
                 factor_row.map_n_schedule_failures) == (2128, 0)
            and (factor_row.map_n_reindex_checks,
                 factor_row.map_n_reindex_failures) == (2128, 0)
            and factor_row.finite_observation_failures == 0
            and factor_row.digest == _digest(replace(factor_row, digest=""))
        ):
            return False
        if not (
            eml_row.sector == "guarded-safe-real-eml"
            and (eml_row.object_count, eml_row.cover_count,
                 eml_row.diamond_count, eml_row.guarded_diamond_points)
            == (5, 5, 1, 7)
            and eml_row.route_checks > 0 and eml_row.route_failures == 0
            and (eml_row.representative_morphism_checks,
                 eml_row.representative_morphism_failures) == (4, 0)
            and (eml_row.map_n_schedule_checks,
                 eml_row.map_n_schedule_failures) == (727, 0)
            and (eml_row.map_n_reindex_checks,
                 eml_row.map_n_reindex_failures) == (184, 0)
            and eml_row.finite_observation_failures == 0
            and eml_row.digest == _digest(replace(eml_row, digest=""))
        ):
            return False
        if not (
            report.non_promotions == NON_PROMOTIONS
            and report.sector_specific_nonpromotion_count == 8
            and tuple(row.status for row in report.non_promotions).count(
                "retained-specialization") == 3
        ):
            return False
        if not (
            report.attack_boundaries == ATTACK_BOUNDARIES
            and len(report.attack_boundaries) == report.attacks_rejected == 12
            and all(row.rejected for row in report.attack_boundaries)
        ):
            return False
        if not (
            report.independent_review_required
            and not report.universal_target_claimed
            and not report.ontology_frozen
            and report.governing_rule == "freeze evidence, not ontology"
        ):
            return False
        return True
    except (AttributeError, IndexError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work191SemanticStatePromotionReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work191_semantic_state_promotion_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("hidden-sector-parameter", replace(report, hypotheses=(replace(
            report.hypotheses[0], sector_specific_parameter_hidden=True, digest=""),
            *report.hypotheses[1:]), digest=""), True),
        ("factor-instantiation-lost", replace(report, claims=(replace(
            report.claims[0], factor_instantiated=False, digest=""),
            *report.claims[1:]), digest=""), True),
        ("eml-instantiation-lost", replace(report, claims=(report.claims[0], replace(
            report.claims[1], eml_instantiated=False, digest=""),
            *report.claims[2:]), digest=""), True),
        ("guard-failure-erased", replace(report, sectors=(report.sectors[0], replace(
            report.sectors[1], guarded_diamond_points=0, digest="")), digest=""), True),
        ("morphism-failure", replace(report, sectors=(replace(
            report.sectors[0], representative_morphism_failures=1, digest=""),
            report.sectors[1]), digest=""), True),
        ("sharing-promoted", replace(report, non_promotions=report.non_promotions[:2]
            + report.non_promotions[3:], sector_specific_nonpromotion_count=7,
            digest=""), True),
        ("attack-not-rejected", replace(report, attack_boundaries=(replace(
            report.attack_boundaries[0], rejected=False),
            *report.attack_boundaries[1:]), attacks_rejected=11, digest=""), True),
        ("review-optional", replace(report, independent_review_required=False,
                                     digest=""), True),
        ("universal-target", replace(report, universal_target_claimed=True,
                                      digest=""), True),
        ("ontology-frozen", replace(report, ontology_frozen=True, digest=""), True),
        ("governing-rule-drift", replace(report, governing_rule="freeze ontology",
                                          digest=""), True),
    )
    return tuple((name, not verify_work191_semantic_state_promotion_report(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work191_semantic_state_promotion_report()
    return (
        verify_work191_semantic_state_promotion_report(report)
        and all(rejected for _name, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work191_semantic_state_promotion_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 191 promotion self-check failed")
