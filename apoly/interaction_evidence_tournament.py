"""Work 201: preregistered evidence tournament for Works 194--200.

The criteria and maximum weights are imported verbatim from Work 193.  This
module scores the frozen reports without replaying them, retains evidence and
reopening data for every lane, computes the Pareto frontier, and freezes the
Work-202 deepening directive.  Scores select a research allocation; they do
not turn the winning lanes into an ontology or permanently reject the rest.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import branch_semantic_transport as w196
from . import displayed_state_totalization as w194
from . import factor_observable_probe as w198
from . import fold_chain_cones as w199
from . import interaction_atlas_charter as w193
from . import interaction_observable_screen as w200
from . import native_etp_proof_lift as w197
from . import nonconstant_native_patch as w195


__all__ = [
    "WORK201_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "CriterionRubric", "CriterionScore", "LaneStanding",
    "SensitivityRecord", "DeepeningDirective", "TournamentControls",
    "Work201InteractionEvidenceTournamentReport",
    "build_work201_interaction_evidence_tournament_report",
    "verify_work201_interaction_evidence_tournament_report",
    "focused_attacks", "self_check",
]


WORK201_IDENTIFIER = "Coh_poly/work201-interaction-evidence-tournament/v1"
EXPECTED_REPORT_DIGEST = "4887a755c69898924387317027b8bd3993213ec43f1f535a55ac944cbd6d6338"
SOURCE_PINS = (
    ("apoly/interaction_atlas_charter.py",
     "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4"),
    ("apoly/displayed_state_totalization.py",
     "ff52c0e798773434dc8c8d2d3e653a53c515f23fc62fea58992d108a415c9dd0"),
    ("apoly/nonconstant_native_patch.py",
     "1bde5e47f7833ebe3004f58dbd037fd1b74c4eedca1ae8094da9a27b35246c71"),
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
class CriterionRubric:
    name: str
    maximum: int
    preregistered_rule: str
    operational_grade: str


RUBRICS = tuple(CriterionRubric(
    row.name, row.weight, row.scoring_rule, operational,
) for row, operational in zip(w193.TOURNAMENT_CRITERIA, (
    "one point per explicitly mapped charter field, capped at five",
    "five for exact guarded/integral computation; four when the central observable is an explicitly declared proxy",
    "one point per independent sector or representation carrying the same law, capped at four",
    "one point each for typed failure, computable witness, minimal falsifier, and named reopening datum",
    "three for a new cross-layer relation, two for a new bounded realization of a standard construction, one for restatement",
    "two for a local pointwise law already expressible without ambient enumeration, one for a plausible but branch/proof-limited lift",
    "two for a bounded deterministic construction, one for a materially heavier bounded search, zero for an unbounded requirement",
), strict=True))


@dataclass(frozen=True, slots=True)
class CriterionScore:
    criterion: str
    maximum: int
    awarded: int
    evidence: str


@dataclass(frozen=True, slots=True)
class LaneStanding:
    lane: str
    work: int
    report_identifier: str
    report_digest: str
    scores: tuple[CriterionScore, ...]
    score_vector: tuple[int, ...]
    total: int
    competition_rank: int
    pareto_frontier: bool
    selected_for_deepening: bool
    positive_evidence: str
    negative_control: str
    reopening_datum: str
    losing_lane_retained: bool
    permanently_rejected: bool
    digest: str


LANE_ROWS = (
    (
        "displayed-totalization", 194, w194.WORK194_IDENTIFIER,
        w194.EXPECTED_REPORT_DIGEST, (5, 5, 2, 4, 2, 2, 2),
        (
            "dependency, state, totalization, projection, and fold maps are literal",
            "all finite lifts and naturality squares are exact",
            "factor and EML sectors instantiate the construction",
            "partiality and nonfull sharing have exact witnesses and reopening adapters",
            "finite category-of-elements is standard but its typed two-panel realization is new here",
            "the construction is pointwise over a finite dependency base",
            "bounded deterministic enumeration",
        ),
        "three literal totalizations and two factor isomorphisms plus one lossy EML fold",
        "partial guarded update is rejected and sharing is nonfull",
        "a typed partial totalization or a compatible lifted-cell constructor",
    ),
    (
        "native-directed-incidence", 195, w195.WORK195_IDENTIFIER,
        w195.EXPECTED_REPORT_DIGEST, (4, 5, 1, 4, 3, 2, 2),
        (
            "native, semantic, integral-chain, and Stokes fields meet",
            "literal Work-44 tokens and integral boundaries are exact",
            "one native polynomial sector is instantiated",
            "Boolean coercion and inferred fillers have exact absent-witness controls",
            "a nonconstant semantic carrier on a supplied triangle-square patch is new",
            "the local patch law can be mapped pointwise",
            "five vertices, six edges, and two faces",
        ),
        "a supplied non-Boolean disk carries the nonconstant polynomial x",
        "the adjacent square neither Booleanizes nor fills the overlap triangle",
        "one of seven retained neighboring cells or a larger literal carrier",
    ),
    (
        "branch-local-system", 196, w196.WORK196_IDENTIFIER,
        w196.EXPECTED_REPORT_DIGEST, (5, 5, 2, 4, 3, 1, 2),
        (
            "relation, cover, EML, germs, jets, and transport are explicitly mapped",
            "the finite cocycle, cover, deck map, and jets are exact",
            "algebraic-cover and analytic/EML representations recur",
            "nonzero H1, no section, branch erasure, and discriminant reopening are explicit",
            "the five-view cellular transport package is new",
            "a pointwise lift is plausible but global branching needs indexed overlap data",
            "sixteen states and sixteen edges",
        ),
        "one nontrivial two-sheet cellular local system transports five representations",
        "branch erasure preserves square values but destroys holonomy",
        "an actual sheaf/germ carrier or an admissible discriminant extension",
    ),
    (
        "etp-proof-boundary", 197, w197.WORK197_IDENTIFIER,
        w197.EXPECTED_REPORT_DIGEST, (4, 5, 2, 4, 3, 1, 2),
        (
            "native, semantic, ETP-proof, and relative-chain fields meet",
            "four boundaries and the rank-three cokernel are exact",
            "native and ETP sectors share one structural comparison",
            "three graded missing-witness classes name exact reopening data",
            "the proof-rank ladder and native relative class are new",
            "symbolic lift waits on a signature-preserving constructor",
            "four boundaries and one declared filler",
        ),
        "one macro proof cell and three differently graded unfilled boundaries",
        "semantic equality and even exact proof paths do not create a constructor",
        "a Peiffer constructor, then a signature-preserving native adapter",
    ),
    (
        "valuation-factor-geometry", 198, w198.WORK198_IDENTIFIER,
        w198.EXPECTED_REPORT_DIGEST, (4, 5, 3, 4, 3, 2, 2),
        (
            "polynomial semantics, factor observables, COPY defects, and native decoration meet",
            "factor signatures, valuations, Minkowski sums, and F3 identities are exact",
            "polynomial, occurrence-factor, and native-carrier representations recur",
            "two coarse-observable collisions and rejected projections name reopeners",
            "prime-factor decomposition of COPY representation error is new",
            "valuation and diagonal laws are pointwise/indexable",
            "six polynomials and 81 finite assignments",
        ),
        "COPY projection errors factor through the occurrence prime xR-xL",
        "Newton, valuation, and tropical equality do not determine factors",
        "a separating observable family or a richer typed projection retaining the defect",
    ),
    (
        "fold-relative-topology", 199, w199.WORK199_IDENTIFIER,
        w199.EXPECTED_REPORT_DIGEST, (5, 5, 3, 4, 3, 2, 2),
        (
            "fold, occurrence/history, integral chain, cone, and joint-display fields meet",
            "three chain maps, kernels, cones, and a history nerve are exact over Z",
            "EML, factor normalization, and HDAG sectors instantiate typed folds",
            "acyclic-loss and rank-34/missing-joint counterexamples name the needed presentation",
            "the representation dependence of fold-cone history loss is new",
            "chain maps and local folds admit pointwise indexed replication",
            "bounded matrices of maximum rank 49",
        ),
        "EML/factor acyclic kernels contrast with HDAG H1 rank 34 and a joint-history H1 class",
        "acyclic cone does not imply faithful history, and formal fill does not imply a joint source",
        "a typed occurrence-resolution schema relating the chain presentation to the semantic diagonal",
    ),
    (
        "metric-stability-cost", 200, w200.WORK200_IDENTIFIER,
        w200.EXPECTED_REPORT_DIGEST, (5, 4, 4, 4, 3, 2, 2),
        (
            "Jacobian, stability, path, fold metric, Hodge, curvature, cost, and schedule maps interact",
            "all finite algebra is exact, while numerical error is explicitly a declared proxy",
            "factor, EML, branch, native, HDAG, and affine-schedule sectors recur",
            "metric/cost forks and discriminant/path controls provide witnesses and reopeners",
            "the diagonal law linking COPY, EML sharing, Jacobians, and stability is new",
            "the diagonal and schedule laws are local and lazy-indexable",
            "bounded exact matrices and six schedule instances",
        ),
        "the occurrence diagonal preserves derivatives while changing declared stability and cost",
        "same semantics does not select metric, curvature, stability model, or implementation winner",
        "a typed diagonal-fold theorem with explicit error norm and chain-resolution hypotheses",
    ),
)


def _dominates(left: tuple[int, ...], right: tuple[int, ...]) -> bool:
    return all(a >= b for a, b in zip(left, right, strict=True)) \
        and any(a > b for a, b in zip(left, right, strict=True))


def _competition_rank(total: int, totals: tuple[int, ...]) -> int:
    return 1 + sum(value > total for value in totals)


def _standings() -> tuple[LaneStanding, ...]:
    totals = tuple(sum(row[4]) for row in LANE_ROWS)
    maximum = max(totals)
    vectors = tuple(row[4] for row in LANE_ROWS)
    results = []
    for index, row in enumerate(LANE_ROWS):
        (lane, work, identifier, report_digest, vector, evidence,
         positive, control, reopening) = row
        scores = tuple(CriterionScore(
            rubric.name, rubric.maximum, awarded, evidence_row,
        ) for rubric, awarded, evidence_row in zip(
            RUBRICS, vector, evidence, strict=True,
        ))
        frontier = not any(_dominates(other, vector)
                           for offset, other in enumerate(vectors) if offset != index)
        selected = sum(vector) == maximum
        results.append(_seal(LaneStanding(
            lane, work, identifier, report_digest, scores, vector, sum(vector),
            _competition_rank(sum(vector), totals), frontier, selected,
            positive, control, reopening, not selected, False, "",
        )))
    return tuple(results)


@dataclass(frozen=True, slots=True)
class SensitivityRecord:
    omitted_criterion: str
    winner_lanes: tuple[str, ...]
    maximum_reduced_score: int
    factor_lane_joins_frontier: bool


def _sensitivity(standings: tuple[LaneStanding, ...]) -> tuple[SensitivityRecord, ...]:
    rows = []
    for index, rubric in enumerate(RUBRICS):
        reduced = tuple(row.total - row.score_vector[index] for row in standings)
        maximum = max(reduced)
        winners = tuple(row.lane for row, score in zip(standings, reduced, strict=True)
                        if score == maximum)
        rows.append(SensitivityRecord(
            rubric.name, winners, maximum,
            "valuation-factor-geometry" in winners,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class DeepeningDirective:
    selected_lanes: tuple[str, str]
    supporting_lane: str
    interaction_name: str
    exact_law_target: str
    factor_instance: str
    eml_instance: str
    chain_hypothesis: str
    stability_hypothesis: str
    symbolic_lift_target: str
    bounded_retry_rule: str
    rejected_overreach: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class TournamentControls:
    weights_changed_after_results: bool
    losing_lanes_deleted: bool
    score_tie_broken_by_unregistered_criterion: bool
    pareto_frontier_forced_to_single_lane: bool
    selected_lanes_identified_as_one_ontology: bool
    factor_lane_permanently_rejected: bool
    cross_layer_theorem_claimed_before_work202: bool
    symbolic_family_materialized_in_tournament: bool


@dataclass(frozen=True, slots=True)
class Work201InteractionEvidenceTournamentReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    charter_identifier: str
    charter_digest: str
    rubrics: tuple[CriterionRubric, ...]
    total_weight: int
    standings: tuple[LaneStanding, ...]
    pareto_frontier: tuple[str, ...]
    selected_lanes: tuple[str, ...]
    sensitivity: tuple[SensitivityRecord, ...]
    directive: DeepeningDirective
    controls: TournamentControls
    retained_lane_count: int
    permanently_rejected_lane_count: int
    theorem_claim_count: int
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in SOURCE_PINS
    )


def build_work201_interaction_evidence_tournament_report(
) -> Work201InteractionEvidenceTournamentReport:
    standings = _standings()
    frontier = tuple(row.lane for row in standings if row.pareto_frontier)
    selected = tuple(row.lane for row in standings if row.selected_for_deepening)
    directive = _seal(DeepeningDirective(
        ("fold-relative-topology", "metric-stability-cost"),
        "valuation-factor-geometry", "typed diagonal occurrence fold",
        "for a differentiable occurrence map H and diagonal Delta, D(H o Delta)=DH o DDelta; if the declared occurrence-resolution kernel is acyclic, its chain fold is a quasi-isomorphism",
        "H(xL,y,xR,z)=xL*y+xR*z with Delta(x,y,z)=(x,y,x,z)",
        "H(uL,uR)=exp(uL)-log(uR) on uR>0 with Delta(u)=(u,u)",
        "a degreewise-surjective chain map with explicitly acyclic integral kernel, checked separately in each sector",
        "independent versus diagonal-correlated first-order errors compared by the triangle inequality in a declared norm",
        "a lazy Map_N family whose observations commute with diagonal semantics, tangents, and chain folds",
        "if the combined statement fails, weaken to the largest exact subset and retry on the same two bounded panels without inventing cells",
        (
            "not every semantic fold has an acyclic kernel",
            "not every equal function has a unique numerical error model",
            "factor, EML, and HDAG occurrence objects are not identified",
            "no hardware-optimal representation is selected without a cost algebra",
        ), "",
    ))
    return _seal(Work201InteractionEvidenceTournamentReport(
        WORK201_IDENTIFIER, SOURCE_PINS, w193.WORK193_IDENTIFIER,
        w193.EXPECTED_REPORT_DIGEST, RUBRICS, sum(row.maximum for row in RUBRICS),
        standings, frontier, selected, _sensitivity(standings), directive,
        TournamentControls(False, False, False, False, False, False, False, False),
        len(standings), sum(row.permanently_rejected for row in standings), 0,
        (
            "scores allocate the next bounded campaign; they do not measure mathematical truth",
            "the two winners are complementary Pareto points, not one merged carrier",
            "the factor lane remains active supporting evidence despite its score of 23",
            "a leave-one-criterion-out tie does not retroactively change preregistered weights",
            "no cross-layer theorem or indexed lift is claimed before Work 202",
            "no losing lane or reopening datum is discarded",
            "the tournament does not assert superiority over e-graphs or compiler frameworks",
        ), "",
    ))


def verify_work201_interaction_evidence_tournament_report(
    report: Work201InteractionEvidenceTournamentReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work201InteractionEvidenceTournamentReport:
            return False
        if report.identifier != WORK201_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if check_files and not _pins_valid():
            return False
        if report.charter_identifier != w193.WORK193_IDENTIFIER \
                or report.charter_digest != w193.EXPECTED_REPORT_DIGEST:
            return False
        if report.rubrics != RUBRICS or tuple((row.name, row.maximum)
                for row in report.rubrics) != tuple((row.name, row.weight)
                for row in w193.TOURNAMENT_CRITERIA):
            return False
        if report.total_weight != 25 or len(report.standings) != 7:
            return False
        expected = {
            "displayed-totalization": ((5, 5, 2, 4, 2, 2, 2), 22, 4, False),
            "native-directed-incidence": ((4, 5, 1, 4, 3, 2, 2), 21, 6, False),
            "branch-local-system": ((5, 5, 2, 4, 3, 1, 2), 22, 4, False),
            "etp-proof-boundary": ((4, 5, 2, 4, 3, 1, 2), 21, 6, False),
            "valuation-factor-geometry": ((4, 5, 3, 4, 3, 2, 2), 23, 3, False),
            "fold-relative-topology": ((5, 5, 3, 4, 3, 2, 2), 24, 1, True),
            "metric-stability-cost": ((5, 4, 4, 4, 3, 2, 2), 24, 1, True),
        }
        for row in report.standings:
            vector, total, rank, selected = expected[row.lane]
            if not (
                row.score_vector == vector and row.total == total
                and row.competition_rank == rank
                and row.selected_for_deepening == selected
                and row.pareto_frontier == selected
                and row.losing_lane_retained == (not selected)
                and not row.permanently_rejected
                and len(row.scores) == 7
                and tuple(score.awarded for score in row.scores) == vector
                and all(0 <= score.awarded <= score.maximum and score.evidence
                        for score in row.scores)
                and row.positive_evidence and row.negative_control and row.reopening_datum
            ):
                return False
        if report.pareto_frontier != report.selected_lanes \
                or report.selected_lanes != (
                    "fold-relative-topology", "metric-stability-cost"):
            return False
        if len(report.sensitivity) != 7:
            return False
        sensitivity = {row.omitted_criterion: row for row in report.sensitivity}
        if not (
            sensitivity["literal-interaction"].winner_lanes == (
                "valuation-factor-geometry", "fold-relative-topology",
                "metric-stability-cost")
            and sensitivity["literal-interaction"].factor_lane_joins_frontier
            and all(row.winner_lanes for row in report.sensitivity)
        ):
            return False
        directive = report.directive
        if not (
            directive.selected_lanes == report.selected_lanes
            and directive.supporting_lane == "valuation-factor-geometry"
            and directive.interaction_name == "typed diagonal occurrence fold"
            and "D(H o Delta)=DH o DDelta" in directive.exact_law_target
            and "xL*y+xR*z" in directive.factor_instance
            and "exp(uL)-log(uR)" in directive.eml_instance
            and "acyclic integral kernel" in directive.chain_hypothesis
            and "triangle inequality" in directive.stability_hypothesis
            and "lazy Map_N" in directive.symbolic_lift_target
            and len(directive.rejected_overreach) == 4
        ):
            return False
        if any(asdict(report.controls).values()):
            return False
        return (
            report.retained_lane_count == 7
            and report.permanently_rejected_lane_count == 0
            and report.theorem_claim_count == 0
            and len(report.nonclaims) == 7
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work201InteractionEvidenceTournamentReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work201_interaction_evidence_tournament_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("weight-changed", replace(report, total_weight=26, digest=""), True),
        ("factor-deleted", replace(report, standings=tuple(
            row for row in report.standings if row.lane != "valuation-factor-geometry"),
            digest=""), True),
        ("fold-score-inflated", replace(report, standings=tuple(
            replace(row, total=25) if row.lane == "fold-relative-topology" else row
            for row in report.standings), digest=""), True),
        ("metric-exactness-inflated", replace(report, standings=tuple(
            replace(row, score_vector=(5, 5, 4, 4, 3, 2, 2))
            if row.lane == "metric-stability-cost" else row
            for row in report.standings), digest=""), True),
        ("single-winner-forced", replace(report,
            selected_lanes=("fold-relative-topology",), digest=""), True),
        ("pareto-erased", replace(report,
            pareto_frontier=("fold-relative-topology",), digest=""), True),
        ("loser-rejected", replace(report, permanently_rejected_lane_count=1,
            digest=""), True),
        ("reopening-erased", replace(report, standings=tuple(
            replace(row, reopening_datum="") if row.lane == "etp-proof-boundary" else row
            for row in report.standings), digest=""), True),
        ("theorem-premature", replace(report, theorem_claim_count=1, digest=""), True),
        ("ontology-merged", replace(report, controls=replace(
            report.controls, selected_lanes_identified_as_one_ontology=True),
            digest=""), True),
        ("factor-permanently-rejected", replace(report, controls=replace(
            report.controls, factor_lane_permanently_rejected=True), digest=""), True),
        ("law-overreached", replace(report, directive=replace(
            report.directive, rejected_overreach=()), digest=""), True),
    )
    return tuple((label, not verify_work201_interaction_evidence_tournament_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work201InteractionEvidenceTournamentReport:
    report = build_work201_interaction_evidence_tournament_report()
    if not verify_work201_interaction_evidence_tournament_report(report):
        raise AssertionError("Work201 verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work201 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
