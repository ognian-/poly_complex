"""Work 203: exact-first promotion of the typed diagonal-fold package.

Five laws are promoted only because the factor-COPY and safe-real EML sectors
present literally matching hypotheses.  Nearby claims remain typed
boundaries.  This module consumes Work 202's exact report and the narrow
Work-196--200 surfaces; independent reconstruction lives in the companion
review module.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import branch_semantic_transport as w196
from . import diagonal_occurrence_fold as w202
from . import factor_observable_probe as w198
from . import fold_chain_cones as w199
from . import interaction_evidence_tournament as w201
from . import interaction_observable_screen as w200
from . import native_etp_proof_lift as w197


__all__ = [
    "WORK203_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "SharedHypothesis", "SectorEvidence", "PromotedLaw", "RetainedBoundary",
    "PromotionControls", "Work203InteractionExactPromotionReport",
    "build_work203_interaction_exact_promotion_report",
    "verify_work203_interaction_exact_promotion_report", "focused_attacks",
    "self_check",
]


WORK203_IDENTIFIER = "Coh_poly/work203-interaction-exact-promotion/v1"
EXPECTED_REPORT_DIGEST = "1052bd3594dd88f40c4b79a1d26779c16043f79aa9dbef42bc8d881342efbdef"
SOURCE_PINS = (
    ("apoly/branch_semantic_transport.py",
     "72449c80fd76e62f012f674f8be01112f146492064d113dbac3ba5a87311c1d2"),
    ("apoly/native_etp_proof_lift.py",
     "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/interaction_observable_screen.py",
     "969f2fde79216739117dcd481adf01d31cc954e0dcbb9b0133c1a3a82b9e9a73"),
    ("apoly/interaction_evidence_tournament.py",
     "840e2bb34e427ea69b00461690d837dd60bbfdc85abc98178264555daace5e82"),
    ("apoly/diagonal_occurrence_fold.py",
     "5804c62db3f1de7f9102b4b580cae28100b61697ad538a37c1fcaf9b7a8ba543"),
    ("env-lean/EnvLean/DiagonalOccurrenceFold.lean",
     "f50551be879750a30bbaaca3831dd4d07a8300e9e5d249881a6f6af719e922fb"),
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


@dataclass(frozen=True, slots=True)
class SharedHypothesis:
    identifier: str
    statement: str
    factor_token: str
    eml_token: str
    literally_same_typed_role: bool


HYPOTHESES = (
    SharedHypothesis(
        "H-domain", "an explicit domain on which the occurrence semantic is defined",
        "ZZ^3", "u>0", True,
    ),
    SharedHypothesis(
        "H-diagonal", "a typed diagonal duplicating exactly one occurrence coordinate",
        "Delta_F(x,y,z)=(x,y,x,z)", "Delta_E(u)=(u,u)", True,
    ),
    SharedHypothesis(
        "H-shared-definition", "shared semantics is literally occurrence semantics precomposed with the diagonal",
        "h_F=H_F o Delta_F", "h_E=H_E o Delta_E", True,
    ),
    SharedHypothesis(
        "H-tangent", "two tangent contributions are evaluated at the same guarded diagonal point",
        "y*dx and z*dx", "exp(u)*du and -du/u", True,
    ),
    SharedHypothesis(
        "H-norm", "a declared seminorm supplies the triangle inequality",
        "absolute value on integer/real scalar tangent", "absolute value on real scalar tangent", True,
    ),
    SharedHypothesis(
        "H-chain", "a degreewise-surjective integral chain map has an explicit contracting homotopy on its kernel",
        "two-term -I2 contraction", "three-term A,B,h0,h1 contraction", True,
    ),
    SharedHypothesis(
        "H-index", "finite observation is a disjoint pointwise direct sum and reindexing transports all typed tokens",
        "factor Map_N blocks", "EML Map_N blocks", True,
    ),
)


@dataclass(frozen=True, slots=True)
class SectorEvidence:
    identifier: str
    sector: str
    source_instance: str
    positive_witness: str
    minimal_falsifier: str
    exact_checks: int
    failures: int
    independent_sector: bool


@dataclass(frozen=True, slots=True)
class PromotedLaw:
    identifier: str
    name: str
    statement: str
    hypothesis_ids: tuple[str, ...]
    evidence: tuple[SectorEvidence, SectorEvidence]
    independent_sector_count: int
    positive_instance_count: int
    minimal_falsifier_count: int
    formal_anchors: tuple[str, ...]
    promotion_scope: str
    generic_carrier_identification_required: bool
    promoted: bool
    digest: str


def _evidence(
    law: str, factor_positive: str, factor_negative: str,
    eml_positive: str, eml_negative: str, factor_checks: int, eml_checks: int,
) -> tuple[SectorEvidence, SectorEvidence]:
    return (
        SectorEvidence(
            f"work203/evidence/{law}/factor", "factor-polynomial-COPY",
            "work202/instance/factor-copy", factor_positive, factor_negative,
            factor_checks, 0, True,
        ),
        SectorEvidence(
            f"work203/evidence/{law}/eml", "safe-real-EML-sharing",
            "work202/instance/eml-sharing", eml_positive, eml_negative,
            eml_checks, 0, True,
        ),
    )


def _laws() -> tuple[PromotedLaw, ...]:
    raw = (
        (
            "diagonal-value", "Diagonal restriction law",
            "h=H o Delta on the declared domain",
            ("H-domain", "H-diagonal", "H-shared-definition"),
            _evidence(
                "diagonal-value", "xL=xR=x gives x(y+z)",
                "xL != xR leaves the COPY defect visible",
                "uL=uR=u gives exp(u)-log(u)",
                "uR<=0 leaves the safe-real domain",
                125, 1,
            ),
            ("factor_diagonal", "mapOccurrence_eq_mapDiagonal"),
            "generic typed functions with explicit domains",
        ),
        (
            "diagonal-tangent", "Diagonal tangent pullback law",
            "the shared tangent is the sum of the occurrence tangent contributions",
            ("H-domain", "H-diagonal", "H-shared-definition", "H-tangent"),
            _evidence(
                "diagonal-tangent", "15,625 integer tangent assignments agree",
                "omitting either occurrence contribution changes the cancellation sample",
                "symbolic differentiation gives (exp(u)-1/u)du",
                "the derivative is not admitted at u=0",
                15625, 1,
            ),
            ("occurrenceTangent_diagonal", "factor_tangent_diagonal",
             "eml_tangent_diagonal"),
            "generic tangent contributions plus exact factor/EML derivative formulas",
        ),
        (
            "diagonal-norm", "Independent-to-correlated norm bound",
            "the norm of the diagonal sum is bounded by the sum of occurrence norms",
            ("H-tangent", "H-norm"),
            _evidence(
                "diagonal-norm", "125 integer triangle checks and a strict 2-to-0 witness",
                "reversing the inequality fails at cancellation",
                "formal norm triangle plus the exact e+1 versus e-1 gap",
                "without a declared norm the comparison is ill-typed",
                125, 25,
            ),
            ("diagonal_error_bound",),
            "seminormed additive tangent targets; not a complete numerical-error semantics",
        ),
        (
            "contracted-kernel-fold", "Contracted-kernel chain-fold law",
            "the two declared degreewise-surjective folds have contractible kernels, acyclic cones, and preserve integral homology",
            ("H-chain",),
            _evidence(
                "contracted-kernel-fold", "d=h=-I2 satisfies both contraction identities",
                "the HDAG discrete fold has no such contraction and cone H1=Z^34",
                "AB=0, Ah0=I2, h0A+Bh1=I3, h1B=I1",
                "semantic diagonal equality alone supplies no homotopy matrices",
                2, 4,
            ),
            ("TwoTermContraction.cycle_eq_zero",
             "ThreeTermContraction.oneCycle_isBoundary",
             "ThreeTermContraction.twoCycle_eq_zero"),
            "finite free integral chain folds with the displayed contraction matrices",
        ),
        (
            "lazy-pointwise-lift", "Finite-observation and reindexing law",
            "diagonal value, tangent, norm, and contraction laws lift by disjoint pointwise direct sum",
            ("H-domain", "H-diagonal", "H-chain", "H-index"),
            _evidence(
                "lazy-pointwise-lift", "trillion-size factor family observes three exact blocks",
                "adding cross-index incidence exceeds the hypothesis",
                "trillion-size EML family observes three guarded exact blocks",
                "materializing or identifying unobserved occurrences exceeds the hypothesis",
                3, 3,
            ),
            ("observe_mapDiagonal", "mapDiagonal_reindex"),
            "finite observations and bijective typed reindexing; no cross-index cells",
        ),
    )
    return tuple(_seal(PromotedLaw(
        f"work203/promoted/{identifier}", name, statement, hypotheses,
        evidence, 2, 2, 2, anchors, scope, False, True, "",
    )) for identifier, name, statement, hypotheses, evidence, anchors, scope in raw)


@dataclass(frozen=True, slots=True)
class RetainedBoundary:
    identifier: str
    tempting_claim: str
    exact_rejection: str
    reopening_datum: str
    source_work: int
    promoted_as_positive_law: bool


BOUNDARIES = (
    RetainedBoundary(
        "totalization-ontology", "every typed complex is a displayed totalization",
        "Work194 constructs only three total finite state diagrams and rejects partial updates",
        "a typed equivalence for another carrier sector", 194, False,
    ),
    RetainedBoundary(
        "branch-erasure", "equal local values select a global branch",
        "Work196 branch erasure forgets the nonzero seam cocycle and deck holonomy",
        "zero holonomy with compatible local sections", 196, False,
    ),
    RetainedBoundary(
        "proof-from-semantics", "semantic equality or an exact path pair creates a proof cell",
        "Work197 retains three nonzero relative proof classes and a missing Peiffer constructor",
        "a literal constructor and exact boundary adapter", 197, False,
    ),
    RetainedBoundary(
        "valuation-completeness", "Newton/valuation/tropical data determine factorization",
        "Work198 supplies two exact coarse-observable collisions with different factor behavior",
        "a proved separating observable family", 198, False,
    ),
    RetainedBoundary(
        "mapping-cone-conflation", "one cone homology is a representation-independent history defect",
        "Work199 has lossy acyclic EML/factor cones and a rank-34 HDAG cone",
        "a typed comparison theorem between the chain presentations", 199, False,
    ),
    RetainedBoundary(
        "canonical-metric-cost", "semantics or incidence select one metric, curvature, or cost winner",
        "Work200 moves Hodge traces and curvature and makes two cost models choose opposite EML realizations",
        "an external selection law or hardware cost algebra", 200, False,
    ),
    RetainedBoundary(
        "ambient-enumeration", "symbolic Map_N requires materializing all N positions",
        "Work202 observes three blocks in N=10^12 with zero ambient positions enumerated",
        "an operation with proven unavoidable global dependence", 202, False,
    ),
    RetainedBoundary(
        "forced-equivalence", "factor, EML, HDAG, proof, branch, and native carriers are one object",
        "the promoted laws use common typed roles while every sector token and excluded field remains distinct",
        "literal mutually inverse adapters preserving all optional fields", 203, False,
    ),
    RetainedBoundary(
        "cost-law-lift", "the shared or expanded EML cost winner lifts pointwise as mathematics",
        "Work200's compute- and fanout-dominant algebras select opposite winners",
        "one declared target cost algebra and extraction theorem", 200, False,
    ),
)


@dataclass(frozen=True, slots=True)
class PromotionControls:
    totalization_promoted_to_ontology: bool
    branch_labels_erased: bool
    proof_cells_inferred: bool
    valuation_family_called_complete: bool
    all_mapping_cones_identified: bool
    metric_or_cost_called_canonical: bool
    ambient_family_enumerated: bool
    sector_equivalence_forced: bool
    cost_winner_lifted: bool
    tournament_bypassed: bool
    independent_review_claimed_inside_production: bool


@dataclass(frozen=True, slots=True)
class Work203InteractionExactPromotionReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work202_identifier: str
    work202_digest: str
    shared_hypotheses: tuple[SharedHypothesis, ...]
    promoted_laws: tuple[PromotedLaw, ...]
    retained_boundaries: tuple[RetainedBoundary, ...]
    controls: PromotionControls
    promoted_law_count: int
    evidence_instance_count: int
    independent_sector_count: int
    hypothesis_mismatch_count: int
    positive_instance_failure_count: int
    retained_boundary_count: int
    formal_anchor_count: int
    review_status: str
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in SOURCE_PINS
    )


def build_work203_interaction_exact_promotion_report(
) -> Work203InteractionExactPromotionReport:
    source = w202.build_work202_diagonal_occurrence_fold_report()
    laws = _laws()
    return _seal(Work203InteractionExactPromotionReport(
        WORK203_IDENTIFIER, SOURCE_PINS, source.identifier, source.digest,
        HYPOTHESES, laws, BOUNDARIES, PromotionControls(
            False, False, False, False, False, False, False, False, False,
            False, False,
        ), len(laws), sum(len(row.evidence) for row in laws), 2,
        sum(not row.literally_same_typed_role for row in HYPOTHESES),
        sum(item.failures for row in laws for item in row.evidence),
        len(BOUNDARIES), len({anchor for row in laws for anchor in row.formal_anchors}),
        "awaiting-independent-review",
        (
            "promotion shares theorem hypotheses, not carrier identity",
            "the contracted-kernel law is bounded to the two displayed finite free integral folds",
            "the norm law is not a complete floating-point or probabilistic error model",
            "safe-real EML is not promoted to complex branch semantics",
            "no proof cell, native cell, or higher filler is inferred",
            "no valuation family, mapping cone, metric, curvature, or cost is made universal",
            "the lazy lift adds no cross-index incidence and performs no ambient enumeration",
            "all losing tournament lanes and reopening data remain available",
        ), "",
    ))


def verify_work203_interaction_exact_promotion_report(
    report: Work203InteractionExactPromotionReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work203InteractionExactPromotionReport:
            return False
        if report.identifier != WORK203_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if check_files and not _pins_valid():
            return False
        if report.work202_identifier != w202.WORK202_IDENTIFIER \
                or report.work202_digest != w202.EXPECTED_REPORT_DIGEST:
            return False
        if report.shared_hypotheses != HYPOTHESES or len(report.shared_hypotheses) != 7 \
                or not all(row.literally_same_typed_role for row in report.shared_hypotheses):
            return False
        if len(report.promoted_laws) != 5:
            return False
        expected = {
            "work203/promoted/diagonal-value": (3, 2),
            "work203/promoted/diagonal-tangent": (4, 3),
            "work203/promoted/diagonal-norm": (2, 1),
            "work203/promoted/contracted-kernel-fold": (1, 3),
            "work203/promoted/lazy-pointwise-lift": (4, 2),
        }
        for law in report.promoted_laws:
            hypothesis_count, formal_count = expected[law.identifier]
            if not (
                len(law.hypothesis_ids) == hypothesis_count
                and all(identifier in {row.identifier for row in HYPOTHESES}
                        for identifier in law.hypothesis_ids)
                and len(law.evidence) == 2
                and tuple(row.sector for row in law.evidence)
                    == ("factor-polynomial-COPY", "safe-real-EML-sharing")
                and all(row.independent_sector and row.failures == 0
                        and row.positive_witness and row.minimal_falsifier
                        for row in law.evidence)
                and (law.independent_sector_count, law.positive_instance_count,
                     law.minimal_falsifier_count) == (2, 2, 2)
                and len(law.formal_anchors) == formal_count
                and law.promotion_scope and not law.generic_carrier_identification_required
                and law.promoted
            ):
                return False
        if report.retained_boundaries != BOUNDARIES or len(report.retained_boundaries) != 9:
            return False
        expected_boundaries = {
            "totalization-ontology", "branch-erasure", "proof-from-semantics",
            "valuation-completeness", "mapping-cone-conflation",
            "canonical-metric-cost", "ambient-enumeration", "forced-equivalence",
            "cost-law-lift",
        }
        if {row.identifier for row in report.retained_boundaries} != expected_boundaries \
                or any(row.promoted_as_positive_law or not row.reopening_datum
                       for row in report.retained_boundaries):
            return False
        if any(asdict(report.controls).values()):
            return False
        return (
            (report.promoted_law_count, report.evidence_instance_count,
             report.independent_sector_count, report.hypothesis_mismatch_count,
             report.positive_instance_failure_count, report.retained_boundary_count,
             report.formal_anchor_count)
            == (5, 10, 2, 0, 0, 9, 11)
            and report.review_status == "awaiting-independent-review"
            and len(report.nonclaims) == 8
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work203InteractionExactPromotionReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work203_interaction_exact_promotion_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("sector-shortfall", replace(report, promoted_laws=tuple(
            replace(row, independent_sector_count=1)
            if row.identifier.endswith("diagonal-value") else row
            for row in report.promoted_laws), digest=""), True),
        ("hypothesis-mismatch", replace(report, hypothesis_mismatch_count=1,
            digest=""), True),
        ("falsifier-erased", replace(report, promoted_laws=tuple(
            replace(row, evidence=(replace(row.evidence[0], minimal_falsifier=""),
                                   row.evidence[1]))
            if row.identifier.endswith("diagonal-norm") else row
            for row in report.promoted_laws), digest=""), True),
        ("ontology", replace(report, controls=replace(
            report.controls, totalization_promoted_to_ontology=True), digest=""), True),
        ("branch-erased", replace(report, controls=replace(
            report.controls, branch_labels_erased=True), digest=""), True),
        ("proof-inferred", replace(report, controls=replace(
            report.controls, proof_cells_inferred=True), digest=""), True),
        ("valuation-complete", replace(report, controls=replace(
            report.controls, valuation_family_called_complete=True), digest=""), True),
        ("cones-conflated", replace(report, controls=replace(
            report.controls, all_mapping_cones_identified=True), digest=""), True),
        ("metric-canonical", replace(report, controls=replace(
            report.controls, metric_or_cost_called_canonical=True), digest=""), True),
        ("enumerated", replace(report, controls=replace(
            report.controls, ambient_family_enumerated=True), digest=""), True),
        ("forced-equivalence", replace(report, controls=replace(
            report.controls, sector_equivalence_forced=True), digest=""), True),
        ("cost-lifted", replace(report, controls=replace(
            report.controls, cost_winner_lifted=True), digest=""), True),
        ("review-preclaimed", replace(report, review_status="independently-reviewed",
            digest=""), True),
    )
    return tuple((label, not verify_work203_interaction_exact_promotion_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work203InteractionExactPromotionReport:
    report = build_work203_interaction_exact_promotion_report()
    if not verify_work203_interaction_exact_promotion_report(report):
        raise AssertionError("Work203 production verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work203 production focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
