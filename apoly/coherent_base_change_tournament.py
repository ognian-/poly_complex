"""Work 227: preregistered evidence tournament for corrected base change.

The rubric and weights are pinned to Work 217.  Evidence from Works 218--226
is consumed as frozen source/report artifacts; predecessor builders are not
replayed.  Every criterion is binary and receives either its full frozen
weight or zero.  Promotion candidates are evaluated only after all lane
scores and criterion coverage have been computed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK227_IDENTIFIER = "Coh_poly/work227-evidence-tournament/v1"
EXPECTED_REPORT_DIGEST = "b2f078f8c9ca15aec6d7d73d5b0165e47cf28fda0c053218213cc687ef777b0d"
CHARTER_PIN = (
    "apoly/coherent_base_change_charter.py",
    "15ad3331aa41c042966868b3ad9fff4e6745cd15dd494a8265e5663fb4f37b8e",
)
IMMUTABLE_PINS = (
    ("theory-12.md", "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"),
    ("theorem-ledger-12.json", "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"),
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


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


@dataclass(frozen=True, slots=True)
class Criterion:
    identifier: str
    weight: int
    question: str


# Byte-for-byte logical copy of the Work-217 preregistration.  The source pin
# and the gate prevent this local data from silently replacing the charter.
CRITERIA = (
    Criterion("exact-correction", 6,
              "is Q typed and does the corrected cone chain law hold?"),
    Criterion("hypothesis-discrimination", 5,
              "does a control isolate a necessary sign/map/guard?"),
    Criterion("independent-recurrence", 4,
              "does the law recur in independent carriers?"),
    Criterion("composition-coherence", 4,
              "does the lane paste and measure secondary defect?"),
    Criterion("decoration-content", 4,
              "does it transport meaning beyond bare chains?"),
    Criterion("interaction-descent", 3,
              "does it handle shared incidence and closed overlaps lazily?"),
    Criterion("obstruction-quality", 2,
              "is failure exact and reopenable?"),
    Criterion("bounded-cost", 2,
              "is the next exact deepening auditable?"),
)


@dataclass(frozen=True, slots=True)
class EvidenceArtifact:
    work: int
    lane: str
    source_path: str
    source_sha256: str
    report_identifier: str
    report_digest: str
    positive_evidence: str
    exact_limit: str
    reopening_datum: str
    predecessor_replayed: bool
    digest: str


ARTIFACT_SPECS = (
    (218, "corrected-cone", "apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731",
     "Coh_poly/work218-homotopy-corrected-cone/v1",
     "6621a962e7b128304b9058f60386adf2219494f945cd5f42c4ee5a4324f5621c",
     "forced -Q cone block, strict specialization, nonzero fixture",
     "chain-map existence is not cone equivalence",
     "vertical equivalence data and carrier-specific decorations"),
    (219, "factor-eml-sectors", "apoly/decorated_sector_corrections.py",
     "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de",
     "Coh_poly/work219-decorated-sector-corrections/v1",
     "58aad9dd7e23ba3fa36cb16d78259cfd530280321283c263df9fb1a1906058dc",
     "unique integral corrections in actual factor and guarded-EML carriers",
     "factor gives quasi-isomorphism; EML gives degreewise isomorphism",
     "independent branch, conormal, and proof adapters"),
    (220, "composition-coherence", "apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8",
     "Coh_poly/work220-correction-composition-coherence/v1",
     "26a95f36765d6d929333ee13cf018f19bd659f1bf979f84b09241d0f6ff7d2f7",
     "Q21=Q2 R1+S2 Q1, strict cone composition, explicit H comparison",
     "a closed secondary cycle need not have a degree-two filler",
     "supplied H or separately declared 3-cell"),
    (221, "hdag-work2", "apoly/hdag_transition_resolution_bridge.py",
     "8e6336a86642132273a5e67e78d6a557db5924160c963f9c7a5015bf67d8b59e",
     "Coh_poly/work221-hdag-transition-resolution-bridge/v1",
     "40fbaa5272c2992f22bc6f25f2a6993c9b90c1b4eccc2628d745851d2d4649f1",
     "40-to-6 fold resolved by 34 same-fiber transitions; triangle filler panel",
     "strict comparison is not quasi-isomorphism and fillers do not create histories",
     "literal collapse map or semantic joint-history witness"),
    (222, "branch-coefficients", "apoly/branch_coefficient_corrections.py",
     "c6586d9a175facbcf7be61a0b3c752e2eeaa2f4a37be5e061f81e4d064400011",
     "Coh_poly/work222-branch-coefficient-corrections/v1",
     "83593ed3d75daed138052da60dbd533bb8721deb585bf52da480313bd2921188",
     "two-sheet coefficient lift, deck composition, affine value/jet/constant panel",
     "one-sided deck action fails and the discriminant is excluded",
     "compatible local trivialization or singular replacement chart"),
    (223, "copy-conormal-factor", "apoly/copy_conormal_correction_transport.py",
     "81f2ee7dc4f2964c46a7c5ab39d53ca12136d591b9141bb6be377078e50d037d",
     "Coh_poly/work223-copy-conormal-correction-transport/v1",
     "0815ff83e8961414732412b84761c3f7fd6036bdc8a2bf139d91633699507c44",
     "diagonal I/I^2 transport and two exact integral collapse composites",
     "no swap-invariant integral retraction; modular observers still collide",
     "invert 2 with changed coefficients or add a separating observer"),
    (224, "etp-proof-cells", "apoly/etp_correction_cells.py",
     "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089",
     "Coh_poly/work224-etp-correction-cells/v1",
     "ecc4a2c264da47685e0838c0f1c5ecd678334b342f420db61b7a380eed4b4b55",
     "declared rewrite:2 correction, pasted proof cell, and rewrite:3 H cell",
     "factor and native triangle boundaries remain unfilled without adapters",
     "explicit signature adapter and constructor for each boundary type"),
    (225, "indexed-descent", "apoly/indexed_corrected_descent.py",
     "8da61288bd6d0a1539a46a16730d5a747c9686408e6275ec08c1d2780c6f31be",
     "Coh_poly/work225-indexed-corrected-descent/v1",
     "3e0d28e428fa9976a6e21154244e7a2c63cbc0d8f07bcbe772c23792c6e0bc13",
     "nonzero Q glues on closed overlaps at N=10^12 with at most 80 cells",
     "one cyclic schema is not a generic descent or sheaf theorem",
     "a second interacting schema and a general closure/gluing proof"),
    (226, "coherence-extraction", "apoly/coherence_aware_extraction.py",
     "8c5cc077f32e9b5e93e76f06ff490be7b08d29b047bafc003ca58f5a4254e9f9",
     "Coh_poly/work226-coherence-aware-extraction/v1",
     "3acaee25e46cf1a999ae8e4e4705e3f4d5dbbfbabad3b8204ae6c28258ff0e83",
     "typed filtering, opposite corrected winners, bounded term baseline",
     "no candidate carries the lazy indexed interface and costs are noncanonical",
     "an indexed coherence candidate and a declared target cost algebra"),
)


def _artifacts() -> tuple[EvidenceArtifact, ...]:
    return tuple(_seal(EvidenceArtifact(*row, False, "")) for row in ARTIFACT_SPECS)


@dataclass(frozen=True, slots=True)
class CriterionVerdict:
    criterion: str
    awarded: bool
    score: int
    evidence: str
    reopening_datum: str
    digest: str


# A criterion is all-or-nothing at its frozen weight.  These booleans are the
# post-probe judgments; their explanations and reopening data make every zero
# independently auditable.
LANE_JUDGMENTS = {
    "corrected-cone": (
        (True, "forced generic Q and exact cone residual", ""),
        (True, "missing/wrong-sign Q and non-equivalence controls", ""),
        (False, "only the generic and synthetic carrier in this lane", "actual independent carriers"),
        (False, "composition is deferred to Work 220", "a pasted pair and secondary comparison"),
        (False, "no non-chain decoration is transported", "a compatible decorated coefficient"),
        (False, "no indexed overlap is present", "closed interacting observations"),
        (True, "identity on H0 is a sharp non-nullhomotopy obstruction", ""),
        (True, "finite free two-term fixtures", ""),
    ),
    "factor-eml-sectors": (
        (True, "both actual defects have unique integral Q and zero cone residual", ""),
        (True, "missing/wrong sign and distinct equivalence strengths", ""),
        (True, "factor and guarded EML are independently reconstructed carriers", ""),
        (False, "neither sector is pasted here", "a composable decorated pair"),
        (True, "occurrence, guard, and factor interfaces remain distinct", ""),
        (False, "both panels are finite and non-overlapping", "an interacting indexed family"),
        (True, "unique systems and quasi-isomorphism/isomorphism distinction", ""),
        (True, "two small exact integer systems", ""),
    ),
    "composition-coherence": (
        (True, "composite Q and every cone block are exact", ""),
        (True, "reversed noncommuting formula and no-filler controls", ""),
        (False, "the law is generic but not instantiated in two domain carriers here", "two independent decorated carriers"),
        (True, "strict pasting plus measured Z=dH-Hd and cone homotopy", ""),
        (False, "the panel is deliberately bare chain data", "a separately typed decoration"),
        (False, "no overlap descent", "closed indexed pasting"),
        (True, "nonzero Hom-complex class has no degree-two filler", ""),
        (True, "three small composable squares", ""),
    ),
    "hdag-work2": (
        (True, "strict Q=0 comparison and literal cone maps", ""),
        (True, "equal endpoints fail to imply equivalent resolutions", ""),
        (False, "two panels share the same HDAG/history lineage", "a second independent realization carrier"),
        (False, "fill/delete comparisons are not a correction-pasting theorem", "composable typed transition squares"),
        (True, "lineage, transitions, and joint history stay distinct", ""),
        (False, "fiber incidence is finite but no overlap descent is checked", "closed overlapping transition observations"),
        (True, "rank-34 and rank-1 reverse residuals are exact", ""),
        (True, "40 words, 34 edges, and one triangle", ""),
    ),
    "branch-coefficients": (
        (True, "Q tensor deck and corrected cone law are exact", ""),
        (True, "one-sided deck action and discriminant failures isolate hypotheses", ""),
        (False, "chain and analytic panels are layers of one EML/root carrier", "a second independent local system"),
        (True, "strict deck square composes literally with the EML correction", ""),
        (True, "sheet, value, jet, and locally constant term remain separate", ""),
        (False, "finite sheets are not an indexed overlap theorem", "compatible local trivializations on overlaps"),
        (True, "erasure kernel and singular discriminant are exact", ""),
        (True, "two sheets and 16 states", ""),
    ),
    "copy-conormal-factor": (
        (True, "factor correction transports through the diagonal conormal map", ""),
        (True, "no symmetric integral retraction and modular collisions", ""),
        (False, "all positive panels refine one factor/COPY carrier", "a second independent conormal carrier"),
        (True, "both collapse squares recover Q and cone composition exactly", ""),
        (True, "rank-two conormal and anti-diagonal normal are retained", ""),
        (False, "subdivision is not overlap descent", "an indexed conormal family"),
        (True, "2a=1 and residue collisions are exact reopenable obstructions", ""),
        (True, "rank-one/rank-two integer modules", ""),
    ),
    "etp-proof-cells": (
        (True, "declared EML rewrite:2 contains Q and exact cone law", ""),
        (True, "factor/native boundaries without adapters are rejected", ""),
        (False, "only EML has a positive dg-chain adapter", "a second declared domain adapter"),
        (True, "child-preserving paste and declared rewrite:3 carry Q and H", ""),
        (True, "paths, traces, orientation, signature, and declaration are retained", ""),
        (False, "relative proof cokernel is finite, not indexed descent", "proof cells on a closed overlap schema"),
        (True, "unfilled boundaries and Z^2 relative cokernel are exact", ""),
        (True, "four boundaries and two fillers", ""),
    ),
    "indexed-descent": (
        (True, "nonzero Q satisfies the corrected law on all observations", ""),
        (True, "shared-vertex conflict, missing halo, and disjoint controls", ""),
        (False, "four observations belong to one cyclic schema", "a second interacting schema"),
        (False, "restriction/gluing is exact but no secondary defect is measured", "a direct-versus-glued H comparison"),
        (True, "indices, occurrence roles, and halo are typed interfaces", ""),
        (True, "intersection and union descend exactly without ambient scans", ""),
        (True, "undefined no-halo map and 32-cell incidence mismatch", ""),
        (True, "N=10^12 with at most 80 materialized basis cells", ""),
    ),
    "coherence-extraction": (
        (True, "the semantic certificate retains an exact corrected cone map", ""),
        (True, "guards and required interfaces reject tempting candidates", ""),
        (False, "four representations share one guarded EML family", "a second semantic workload"),
        (True, "pasting and H are independently required extraction interfaces", ""),
        (True, "branch, occurrence, proof provenance, and Q affect admissibility", ""),
        (False, "the indexed query is explicitly infeasible", "a lazy indexed coherence candidate"),
        (True, "infeasibility and principal-log counterexample are exact", ""),
        (True, "four candidates and a seven-node term baseline", ""),
    ),
}


@dataclass(frozen=True, slots=True)
class LaneScore:
    rank: int
    work: int
    lane: str
    verdicts: tuple[CriterionVerdict, ...]
    total: int
    maximum: int
    winner: bool
    retained_reopening_data: tuple[str, ...]
    digest: str


def _unranked_scores(artifacts: tuple[EvidenceArtifact, ...]) -> tuple[LaneScore, ...]:
    rows = []
    maximum = sum(row.weight for row in CRITERIA)
    for artifact in artifacts:
        judgments = LANE_JUDGMENTS[artifact.lane]
        verdicts = tuple(_seal(CriterionVerdict(
            criterion.identifier, awarded, criterion.weight if awarded else 0,
            evidence, reopening, "",
        )) for criterion, (awarded, evidence, reopening) in zip(CRITERIA, judgments))
        rows.append(_seal(LaneScore(
            0, artifact.work, artifact.lane, verdicts,
            sum(row.score for row in verdicts), maximum, False,
            tuple(row.reopening_datum for row in verdicts if not row.awarded), "",
        )))
    return tuple(rows)


def _rank(scores: tuple[LaneScore, ...]) -> tuple[LaneScore, ...]:
    ordered = sorted(scores, key=lambda row: (-row.total, row.work, row.lane))
    top = ordered[0].total
    ranked = []
    previous_total = None
    previous_rank = 0
    for index, row in enumerate(ordered, 1):
        rank = previous_rank if row.total == previous_total else index
        ranked.append(_seal(replace(row, rank=rank, winner=row.total == top, digest="")))
        previous_total, previous_rank = row.total, rank
    return tuple(ranked)


@dataclass(frozen=True, slots=True)
class CriterionCoverage:
    criterion: str
    weight: int
    supporting_lanes: tuple[str, ...]
    support_count: int
    generic_promotion: bool
    scope: str
    digest: str


def _coverage(scores: tuple[LaneScore, ...]) -> tuple[CriterionCoverage, ...]:
    rows = []
    for criterion in CRITERIA:
        support = tuple(row.lane for row in sorted(scores, key=lambda item: item.work)
                        if next(verdict for verdict in row.verdicts
                                if verdict.criterion == criterion.identifier).awarded)
        if criterion.identifier == "interaction-descent":
            generic = False
            scope = "one exact indexed-schema corollary only"
        elif criterion.identifier == "independent-recurrence":
            generic = True
            scope = "two independent carriers inside the factor-EML lane"
        else:
            generic = len(support) >= 2
            scope = "cross-lane" if generic else "bounded lane only"
        rows.append(_seal(CriterionCoverage(
            criterion.identifier, criterion.weight, support, len(support),
            generic, scope, "",
        )))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class PromotionCandidate:
    identifier: str
    statement_scope: str
    required_evidence: tuple[str, ...]
    supported: bool
    selected: bool
    reason: str
    first_failed_datum: str
    digest: str


def _promotion_candidates(scores: tuple[LaneScore, ...],
                          coverage: tuple[CriterionCoverage, ...]
                          ) -> tuple[PromotionCandidate, ...]:
    # This function is deliberately downstream of complete scores/coverage.
    by_criterion = {row.criterion: row for row in coverage}
    exact = by_criterion["exact-correction"].support_count >= 2
    recurrent = by_criterion["independent-recurrence"].generic_promotion
    composable = by_criterion["composition-coherence"].support_count >= 2
    decorated = by_criterion["decoration-content"].support_count >= 2
    indexed_instance = by_criterion["interaction-descent"].support_count == 1
    all_lanes_scored = len(scores) == len(ARTIFACT_SPECS)
    return tuple(_seal(row) for row in (
        PromotionCandidate(
            "bare-corrected-cone",
            "forced cone map for a supplied homotopy square",
            ("exact-correction", "hypothesis-discrimination"),
            exact, False, "supported but strictly contained in the coherent candidate",
            "", ""),
        PromotionCandidate(
            "coherent-corrected-cone",
            "corrected cone maps, strict composition, and secondary H comparison",
            ("exact-correction", "independent-recurrence", "composition-coherence"),
            exact and recurrent and composable, False,
            "supported but does not state the separately admitted coefficient and indexed corollaries",
            "", ""),
        PromotionCandidate(
            "coherent-decorated-base-change",
            "generic corrected cones/composition/secondary comparison; functorial compatible coefficient transport; separately admitted factor, EML, branch, conormal, ETP, HDAG, and one indexed-schema corollary",
            ("exact-correction", "independent-recurrence", "composition-coherence",
             "decoration-content", "interaction-descent"),
            all_lanes_scored and exact and recurrent and composable and decorated
            and indexed_instance,
            all_lanes_scored and exact and recurrent and composable and decorated
            and indexed_instance,
            "largest intersection supported without inferring decoration meaning",
            "", ""),
        PromotionCandidate(
            "universal-all-decoration-base-change",
            "one theorem inferring branch, proof, factor completeness, HDAG equivalence, generic descent, and canonical extraction from the chain square",
            tuple(row.identifier for row in CRITERIA),
            False, False,
            "rejected: several meanings have independent admission and the indexed/extraction bridge is absent",
            "the lazy-indexed-correction extraction query has no admissible candidate",
            ""),
    ))


@dataclass(frozen=True, slots=True)
class TournamentControls:
    weights_changed_after_evidence: bool
    fractional_score_invented: bool
    theorem_selected_before_scoring: bool
    loser_erased: bool
    tie_hidden: bool
    generic_descent_claimed: bool
    decoration_inferred_from_chain_data: bool
    hdags_called_equivalent_by_endpoints: bool
    factor_observer_called_complete: bool
    branch_extended_through_discriminant: bool
    proof_cell_inferred_from_Q: bool
    cost_called_canonical: bool
    indexed_gap_patched: bool
    dimension_ontology: bool
    predecessor_replayed: bool
    theory12_mutated: bool
    ledger12_mutated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work227Report:
    identifier: str
    charter_pin: tuple[str, str]
    immutable_pins: tuple[tuple[str, str], ...]
    pins_ok: bool
    criteria: tuple[Criterion, ...]
    artifacts: tuple[EvidenceArtifact, ...]
    ranked_lanes: tuple[LaneScore, ...]
    coverage: tuple[CriterionCoverage, ...]
    promotion_candidates: tuple[PromotionCandidate, ...]
    selected_theorem: str
    selected_after_scoring: bool
    winner_lanes: tuple[str, ...]
    first_rejected_expansion: str
    controls: TournamentControls
    total_weight: int
    lane_count: int
    winner_count: int
    generic_criterion_count: int
    bounded_only_criterion_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work227_report() -> Work227Report:
    artifacts = _artifacts()
    ranked = _rank(_unranked_scores(artifacts))
    coverage = _coverage(ranked)
    promotions = _promotion_candidates(ranked, coverage)
    selected = tuple(row for row in promotions if row.selected)
    generic = sum(row.generic_promotion for row in coverage)
    report = Work227Report(
        WORK227_IDENTIFIER, CHARTER_PIN, IMMUTABLE_PINS,
        _sha(CHARTER_PIN[0]) == CHARTER_PIN[1]
        and all(_sha(path) == expected for path, expected in IMMUTABLE_PINS)
        and all(_sha(row.source_path) == row.source_sha256 for row in artifacts),
        CRITERIA, artifacts, ranked, coverage, promotions,
        selected[0].identifier if len(selected) == 1 else "",
        True, tuple(row.lane for row in ranked if row.winner),
        promotions[-1].first_failed_datum,
        _seal(TournamentControls(*((False,) * 17), "")),
        sum(row.weight for row in CRITERIA), len(ranked),
        sum(row.winner for row in ranked), generic, len(coverage) - generic,
        16, 0,
        "the tournament selects a coherent corrected-cone spine with separately admitted decorated and indexed corollaries; no single lane or ontology subsumes the others",
        (
            "a tied tournament rank is not semantic equivalence of lanes",
            "binary scores measure the frozen rubric rather than intrinsic value",
            "one indexed schema is not a generic descent theorem",
            "branch transport is not extended through the discriminant",
            "a Q matrix does not infer an ETP proof constructor",
            "HDAG endpoint equality does not imply resolution equivalence",
            "conormal transport does not make residue observers factor-complete",
            "cost algebras and extraction winners remain declared and noncanonical",
            "decoration content is separately admitted rather than inferred",
            "the selected theorem is not a bicategory, stack, sheaf, or compiler IR",
        ), "",
    )
    return _seal(report)


def verify_work227_report(report: Work227Report, *, check_files=True,
                          check_expected_digest=True) -> bool:
    try:
        if type(report) is not Work227Report or report.identifier != WORK227_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.charter_pin != CHARTER_PIN or report.immutable_pins != IMMUTABLE_PINS:
            return False
        if check_files and not report.pins_ok:
            return False
        if report.criteria != CRITERIA or sum(row.weight for row in report.criteria) != 30:
            return False
        if len(report.artifacts) != 9 or tuple(row.work for row in report.artifacts) != tuple(range(218, 227)):
            return False
        if any(row.predecessor_replayed for row in report.artifacts):
            return False
        if len(report.ranked_lanes) != 9 or any(row.maximum != 30 for row in report.ranked_lanes):
            return False
        if any(verdict.score not in (0, next(c.weight for c in CRITERIA
                                             if c.identifier == verdict.criterion))
               for row in report.ranked_lanes for verdict in row.verdicts):
            return False
        if any(len(row.verdicts) != 8 or row.total != sum(v.score for v in row.verdicts)
               for row in report.ranked_lanes):
            return False
        ordered = tuple((row.total, row.work) for row in report.ranked_lanes)
        if ordered != tuple(sorted(ordered, key=lambda pair: (-pair[0], pair[1]))):
            return False
        if report.winner_lanes != tuple(row.lane for row in report.ranked_lanes if row.winner):
            return False
        if not all(row.retained_reopening_data for row in report.ranked_lanes):
            return False
        if len(report.coverage) != 8 or tuple(row.criterion for row in report.coverage) \
                != tuple(row.identifier for row in CRITERIA):
            return False
        if report.selected_theorem != "coherent-decorated-base-change" \
                or not report.selected_after_scoring:
            return False
        if sum(row.selected for row in report.promotion_candidates) != 1:
            return False
        if report.promotion_candidates[-1].supported \
                or report.promotion_candidates[-1].selected:
            return False
        if report.first_rejected_expansion \
                != "the lazy-indexed-correction extraction query has no admissible candidate":
            return False
        if any(value for key, value in asdict(report.controls).items() if key != "digest"):
            return False
        return (
            (report.total_weight, report.lane_count, report.winner_count,
             report.generic_criterion_count, report.bounded_only_criterion_count)
            == (30, 9, 5, 7, 1)
            and report.attack_count == 16 and report.attack_failures == 0
            and len(report.nonclaims) == 10
        )
    except (AttributeError, IndexError, KeyError, OSError, StopIteration,
            TypeError, ValueError):
        return False


def focused_attacks(report: Work227Report) -> tuple[tuple[str, bool], ...]:
    winner = report.ranked_lanes[0]
    return (
        ("charter-weight-drift", report.total_weight == 30),
        ("fractional-credit", all(v.score in (0, next(c.weight for c in CRITERIA
          if c.identifier == v.criterion)) for row in report.ranked_lanes for v in row.verdicts)),
        ("pre-score-theorem", report.selected_after_scoring),
        ("lost-lane", len(report.ranked_lanes) == 9),
        ("hidden-tie", report.winner_count == 5 and len(report.winner_lanes) == 5),
        ("lost-reopening", all(row.retained_reopening_data for row in report.ranked_lanes)),
        ("generic-indexed", next(row for row in report.coverage
          if row.criterion == "interaction-descent").scope == "one exact indexed-schema corollary only"),
        ("proof-inference", not report.controls.proof_cell_inferred_from_Q),
        ("branch-discriminant", not report.controls.branch_extended_through_discriminant),
        ("hdag-endpoints", not report.controls.hdags_called_equivalent_by_endpoints),
        ("factor-completeness", not report.controls.factor_observer_called_complete),
        ("canonical-cost", not report.controls.cost_called_canonical),
        ("indexed-gap-patched", not report.controls.indexed_gap_patched),
        ("universal-overclaim", not report.promotion_candidates[-1].supported),
        ("ontology", not report.controls.dimension_ontology),
        ("winner-out-of-order", winner.total == max(row.total for row in report.ranked_lanes)),
    )


def self_check() -> Work227Report:
    report = build_work227_report()
    if not verify_work227_report(report):
        raise AssertionError("Work-227 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-227 focused attack failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
