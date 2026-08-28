"""Work 213: preregistered six-lane evidence tournament.

The seven probes are scored as six lanes by aggregating the two factor probes
(Works 206 and 211), which share one factor/COPY carrier.  All other probes
remain separate.  Scores use the Work-205 weights without revision.  The
interacting-index lane wins; the theorem candidate combines its interaction
and lazy closure with the independent factor and EML resolution witnesses.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK213_IDENTIFIER = "Coh_poly/work213-base-change-evidence-tournament/v1"
EXPECTED_REPORT_DIGEST = "6752069f0a670277738972dcca98f4acf0689a4c1610eb77476e94632814862c"
SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/factor_resolution_base_change.py",
     "74be99a2fcc93c3125d7860cb6be42ee1deee98539226e3a669c64f8d697843f"),
    ("apoly/eml_resolution_base_change.py",
     "fd1a4b8f9860276abb825944af6eaedfc8d23edc0c9d4655f2a73a97c2c54e52"),
    ("apoly/interacting_indexed_base_change.py",
     "d595d46e87c2d426f7830f9bcc1aac40361681c7e02069805a6993629125ecdf"),
    ("apoly/branch_diagonal_base_change.py",
     "41f0068113d1f85122d2292b833fc35632f29b247045e2a4a854a1edbc04141d"),
    ("apoly/peiffer_additive_extension.py",
     "b0bfe6e34d95fd31b4ae1b20fe2afe55cf4881ad4f4434f56e01ddd6b0e3e284"),
    ("apoly/copy_conormal_factor_separator.py",
     "882b0a546b7f828988f747f6630a20aafbab36b14d9d629192175bb8aa907052"),
    ("apoly/target_specific_extraction.py",
     "25ba3d6f5b2546b6bd1c472cb4a8e8b9526be2c5e295c0c362325554cc2e4e3d"),
)

CRITERIA = (
    ("literal-base-change", 5), ("exactness", 5),
    ("hypothesis-discrimination", 4), ("cross-lineage-recurrence", 3),
    ("obstruction-quality", 4), ("lazy-scalability", 2),
    ("construction-cost", 2),
)


def _root() -> Path: return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list): return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
        separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()


def _seal(value): return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class EvidenceAnchor:
    work: int
    lane: str
    report_identifier: str
    report_digest: str
    contribution: str
    positive_count: int
    falsifier_count: int


ANCHORS = (
    EvidenceAnchor(206, "factor", "Coh_poly/work206-factor-resolution-base-change/v1",
        "c2e4c3ae0fdc37bd236a1bc378f5e0c7c4f8f3bb150f3f3fc3255f31094ab164",
        "subdivision square, kernel/cone retract, broken target square", 1, 1),
    EvidenceAnchor(207, "eml", "Coh_poly/work207-eml-resolution-base-change/v1",
        "1ee49a86913d92af66eb19cee7d6e377d9aa89078b8b0f9b40343850a63b3301",
        "unimodular split square, kernel contraction, twisted square", 1, 1),
    EvidenceAnchor(208, "interacting-index",
        "Coh_poly/work208-interacting-indexed-base-change/v1",
        "77b23195b7a0778d4efa7ccb031047b95d4386ad3a588fc373e8bb6968a9f01e",
        "shared incidence, closure halo, trillion-scale translation", 1, 2),
    EvidenceAnchor(209, "branch", "Coh_poly/work209-branch-diagonal-base-change/v1",
        "1f981d72a16024c9cc8345535ea2a1d9612de303db4fd56f27da1a7bb7398be8",
        "affine deck correction, jets, one-sided and discriminant controls", 2, 3),
    EvidenceAnchor(210, "proof", "Coh_poly/work210-peiffer-additive-extension/v1",
        "ac72bd1fe46f8aa030eb0efd05a8ebc725d5a3f480c4ab0dcdb1facaf6a0bbfe",
        "one constructor, coker rank drop, native holes retained", 1, 4),
    EvidenceAnchor(211, "factor", "Coh_poly/work211-copy-conormal-factor-separator/v1",
        "f23fbdb89b86450d028c8574af3b00153f0421989460bce7450f179369879720",
        "prime COPY conormal transport and two new modular collisions", 2, 2),
    EvidenceAnchor(212, "observer", "Coh_poly/work212-target-specific-extraction/v1",
        "ca08d90682198aae14aaed0cb1590e1888b948d83b0db3bf9a7f91e3f34a1868",
        "opposite cost winners, typed audit filter, e-graph baseline", 2, 3),
)


@dataclass(frozen=True, slots=True)
class ScoreComponent:
    criterion: str
    points: int
    maximum: int
    evidence: str
    shortfall_or_reopening: str


@dataclass(frozen=True, slots=True)
class LaneScore:
    identifier: str
    works: tuple[int, ...]
    aggregation_rule: str
    components: tuple[ScoreComponent, ...]
    total: int
    maximum: int
    positive_count: int
    falsifier_count: int
    rank: int
    selected_for_deepening: bool
    digest: str


def _lane(identifier, works, aggregation, points, evidence, shortfalls,
          positives, falsifiers, rank, selected=False):
    components = tuple(ScoreComponent(name, score, maximum, proof, reopening)
        for (name, maximum), score, proof, reopening
        in zip(CRITERIA, points, evidence, shortfalls, strict=True))
    return _seal(LaneScore(identifier, works, aggregation, components,
                           sum(points), sum(row[1] for row in CRITERIA),
                           positives, falsifiers, rank, selected, ""))


def _lanes():
    return (
        _lane("factor", (206, 211),
            "same factor/COPY carrier; resolution and conormal probes aggregate",
            (5, 5, 4, 3, 4, 0, 1),
            ("literal subdivision fold square", "integral and symbolic identities",
             "rank-one broken square isolates interface", "poly/COPY/chain recurrence",
             "broken square plus coefficient-7/31 collisions", "finite panels only",
             "next deepening needs generic algebra"),
            ("", "", "", "", "", "lift schema to shared indexed family",
             "abstract proof remains nontrivial"), 3, 3, 2),
        _lane("eml", (207,), "one guarded EML resolution probe",
            (5, 5, 4, 2, 4, 0, 2),
            ("literal displayed/split fold square", "unimodular chain and cone isomorphisms",
             "triangular twist isolates fold commutation", "EML/diagonal/chain recurrence",
             "rank-(1,1,0) square defect", "finite one-input panel",
             "generic isomorphism lemma is bounded"),
            ("", "", "", "add independent factor sector", "",
             "construct indexed EML gluing", ""), 1, 1, 2),
        _lane("interacting-index", (208,), "one shared-incidence lazy family",
            (5, 5, 4, 3, 4, 2, 1),
            ("actual source/target states shared", "all finite chain squares exact",
             "disjoint and missing-halo controls", "factor/base-change/index recurrence",
             "H0 separation and escaped boundary", "zero scans at N=10^12",
             "generic closure theorem needs abstraction"),
            ("", "", "", "", "", "",
             "must combine with a second resolution sector"), 1, 2, 1, True),
        _lane("branch", (209,), "one root-local-system diagonal probe",
            (3, 5, 4, 3, 4, 0, 2),
            ("literal equivariance square, not chain resolution", "exact affine correction and jet",
             "one-sided value/jet split", "root/EML/diagonal recurrence",
             "pi*i defect and discriminant", "finite phase carrier",
             "bounded correction theorem already explicit"),
            ("add resolution-level branch base change", "", "", "", "",
             "lazy chart observation remains open", ""), 2, 3, 4),
        _lane("proof", (210,), "one additive proof-constructor probe",
            (1, 5, 4, 2, 4, 0, 2),
            ("boundary extension, not carrier base change", "exact Smith module",
             "wrong paths and native holes rejected", "ETP/native recurrence",
             "two surviving cokernel classes", "finite inventory",
             "one-constructor iteration is cheap"),
            ("needs signature-preserving carrier adapter", "", "", "", "",
             "indexed proof family absent", ""), 1, 4, 6),
        _lane("observer", (212,), "one exact certificate with two cost algebras",
            (2, 5, 4, 3, 4, 1, 2),
            ("extracts representatives but constructs no new resolution", "exact symbolic certificate",
             "opposite winners and typed rejection", "EML/compiler/e-graph recurrence",
             "unguarded complex counterexample", "bounded representation, no ambient family",
             "cost algebra iteration is cheap"),
            ("needs execution-level base-change map", "", "", "", "",
             "lift costs over indexed observation", ""), 2, 3, 4),
    )


@dataclass(frozen=True, slots=True)
class PromotionCandidate:
    selected_lane: str
    selected_score: int
    runner_up_lanes: tuple[str, ...]
    theorem_name: str
    theorem_scope: str
    independent_witness_sectors: tuple[str, str]
    indexed_corollary_source: str
    mandatory_hypotheses: tuple[str, ...]
    mandatory_conclusions: tuple[str, ...]
    excluded_fields: tuple[str, ...]
    falsifier_requirements: tuple[str, ...]
    theorem_already_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TournamentControls:
    rubric_changed_after_evidence: bool
    seventh_probe_silently_dropped: bool
    factor_probes_double_counted_as_lanes: bool
    score_used_as_theorem_proof: bool
    branch_folded_into_chain_hypothesis: bool
    proof_constructor_inferred: bool
    factor_observable_called_complete: bool
    cost_algebra_called_canonical: bool
    failed_lane_frozen_permanently: bool
    ontology_selected: bool


@dataclass(frozen=True, slots=True)
class Work213TournamentReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    criteria: tuple[tuple[str, int], ...]
    criterion_weight_total: int
    anchors: tuple[EvidenceAnchor, ...]
    probe_count: int
    lane_count: int
    lanes: tuple[LaneScore, ...]
    promotion_candidate: PromotionCandidate
    controls: TournamentControls
    selected_lane_count: int
    tied_runner_up_count: int
    discoveries: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid():
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
               for path, expected in SOURCE_PINS)


def build_work213_tournament_report():
    lanes = _lanes()
    promotion = _seal(PromotionCandidate(
        "interacting-index", 24, ("factor", "eml"),
        "typed interacting resolution base change",
        "finite free integral chain folds under a strictly commuting vertical comparison; "
        "isomorphism and compatible deformation-retract variants, followed by finite "
        "incidence-closed indexed observation",
        ("factor subdivision square", "guarded EML split square"),
        "Work208 cyclic shared-incidence family",
        (
            "literal chain complexes and horizontal chain folds",
            "strictly commuting forward and collapse squares",
            "vertical chain isomorphisms or compatible deformation retract data",
            "fold-compatible homotopies for the retract variant",
            "literal semantic guard and typed interface preservation",
            "incidence closure before any indexed observation",
        ),
        (
            "restricted kernel comparison",
            "induced mapping-cone comparison",
            "isomorphism or deformation-retract conclusion matching the hypotheses",
            "objectwise indexed corollary with zero ambient enumeration",
        ),
        ("branch transport", "proof constructors", "factor completeness",
         "canonical cost", "dimension ontology"),
        ("good vertical maps with a noncommuting fold square",
         "disjoint local copies with equal semantics",
         "observation missing a boundary halo"),
        False, "",
    ))
    return _seal(Work213TournamentReport(
        WORK213_IDENTIFIER, SOURCE_PINS, CRITERIA, sum(row[1] for row in CRITERIA),
        ANCHORS, 7, len(lanes), lanes, promotion,
        TournamentControls(False, False, False, False, False, False, False,
                           False, False, False),
        sum(row.selected_for_deepening for row in lanes),
        sum(row.total == 22 for row in lanes),
        (
            "shared incidence plus lazy closure is the only lane scoring full scalability",
            "factor and EML provide the two independent resolution sectors needed for promotion",
            "branch, proof, factor-observable, and observer fields remain typed decorations or corollaries",
            "the winning theorem should have strict-isomorphism and compatible-retract variants",
        ),
        (
            "tournament score is not a proof of the promoted theorem",
            "the factor aggregation is declared and does not double-count a seventh lane",
            "runner-up lanes remain open research directions",
            "branch equivariance is not inferred from chain base change",
            "proof repair is not inferred from a commuting square",
            "factor collisions prevent completeness claims",
            "observer costs remain target declarations",
            "no carrier or dimension ontology is selected",
        ), "",
    ))


def verify_work213_tournament_report(report: Work213TournamentReport,
                                     *, check_files=True, check_expected_digest=True):
    try:
        if type(report) is not Work213TournamentReport \
                or report.identifier != WORK213_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")): return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST: return False
        if check_files and not _pins_valid(): return False
        if report.criteria != CRITERIA or report.criterion_weight_total != 25 \
                or report.anchors != ANCHORS or (report.probe_count, report.lane_count) != (7, 6):
            return False
        if tuple(row.identifier for row in report.lanes) != (
                "factor", "eml", "interacting-index", "branch", "proof", "observer"):
            return False
        if tuple(row.total for row in report.lanes) != (22, 22, 24, 21, 18, 21) \
                or tuple(row.rank for row in report.lanes) != (2, 2, 1, 4, 6, 4):
            return False
        for lane in report.lanes:
            if lane.maximum != 25 or len(lane.components) != 7 \
                    or lane.total != sum(row.points for row in lane.components): return False
            if tuple((row.criterion, row.maximum) for row in lane.components) != CRITERIA:
                return False
            if any(row.points < 0 or row.points > row.maximum for row in lane.components):
                return False
        if tuple(row.selected_for_deepening for row in report.lanes) \
                != (False, False, True, False, False, False): return False
        promotion = report.promotion_candidate
        if promotion.selected_lane != "interacting-index" or promotion.selected_score != 24 \
                or promotion.runner_up_lanes != ("factor", "eml") \
                or promotion.independent_witness_sectors \
                    != ("factor subdivision square", "guarded EML split square") \
                or len(promotion.mandatory_hypotheses) != 6 \
                or len(promotion.mandatory_conclusions) != 4 \
                or len(promotion.falsifier_requirements) != 3 \
                or promotion.theorem_already_claimed:
            return False
        return (not any(asdict(report.controls).values())
                and (report.selected_lane_count, report.tied_runner_up_count) == (1, 2)
                and len(report.discoveries) == 4 and len(report.nonclaims) == 8)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError): return False


def focused_attacks(report: Work213TournamentReport | None = None):
    report = report or build_work213_tournament_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("rubric-weight-changed", replace(report, criterion_weight_total=24, digest=""), True),
        ("probe-dropped", replace(report, probe_count=6, digest=""), True),
        ("lane-added", replace(report, lane_count=7, digest=""), True),
        ("winner-rescored", replace(report, lanes=report.lanes[:2] + (replace(
            report.lanes[2], total=22), *report.lanes[3:]), digest=""), True),
        ("two-winners", replace(report, lanes=(replace(report.lanes[0],
            selected_for_deepening=True), *report.lanes[1:]), digest=""), True),
        ("theorem-preclaimed", replace(report, promotion_candidate=replace(
            report.promotion_candidate, theorem_already_claimed=True), digest=""), True),
        ("second-sector-erased", replace(report, promotion_candidate=replace(
            report.promotion_candidate, independent_witness_sectors=("factor", "factor")),
            digest=""), True),
        ("falsifier-erased", replace(report, promotion_candidate=replace(
            report.promotion_candidate, falsifier_requirements=()), digest=""), True),
        ("score-is-proof", replace(report, controls=replace(
            report.controls, score_used_as_theorem_proof=True), digest=""), True),
        ("branch-folded-in", replace(report, controls=replace(
            report.controls, branch_folded_into_chain_hypothesis=True), digest=""), True),
        ("proof-inferred", replace(report, controls=replace(
            report.controls, proof_constructor_inferred=True), digest=""), True),
        ("factor-complete", replace(report, controls=replace(
            report.controls, factor_observable_called_complete=True), digest=""), True),
        ("canonical-cost", replace(report, controls=replace(
            report.controls, cost_algebra_called_canonical=True), digest=""), True),
        ("ontology-selected", replace(report, controls=replace(
            report.controls, ontology_selected=True), digest=""), True),
    )
    return tuple((label, not verify_work213_tournament_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check():
    report = build_work213_tournament_report()
    if not verify_work213_tournament_report(report):
        raise AssertionError("Work213 tournament verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work213 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check(); print(result.identifier); print(result.digest)
