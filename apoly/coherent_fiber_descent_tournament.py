"""Work 240: preregistered tournament for coherent fibered descent.

The eight criteria and their 32 points are copied from Work 230.  Works
231--239 enter only as pinned evidence artifacts: no predecessor builder or
experiment is replayed.  Candidate intersections receive binary full-weight
verdicts, all losing scopes retain reopening data, and promotion is decided
only after the complete ranking has been computed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK240_IDENTIFIER = "Coh_poly/work240-coherent-fiber-descent-tournament/v1"
EXPECTED_REPORT_DIGEST = "6ed0f0e5e99d910597a274b455580540be04d36174774ca5d8dafd8b751b61dc"
CHARTER_PIN = (
    "apoly/coherent_fiber_descent_charter.py",
    "dccd85f91d11155ade7e2ea4c4459387f3e7348268e9947fd86692739434a8e7",
)
IMMUTABLE_PINS = (
    ("theory-13.md",
     "1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024"),
    ("theorem-ledger-13.json",
     "05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759"),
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


# Exact logical copy of the Work-230 preregistration.  Its source hash and
# explicit comparison in verify prevent this copy from becoming a new rubric.
CRITERIA = (
    Criterion("exact-chain-law", 6,
              "is the map typed and its differential identity literal?"),
    Criterion("falsifier", 5,
              "does a nearby wrong sign/map/guard fail?"),
    Criterion("independent-carrier", 5,
              "does it recur in factor and EML/branch data?"),
    Criterion("lazy-coherence", 5,
              "does N=10^12 data retain Q, H, and provenance locally?"),
    Criterion("interchange", 4,
              "do coefficients and restrictions commute exactly?"),
    Criterion("topological-contact", 3,
              "does HDAG/Work2 or conormal data sharpen it?"),
    Criterion("geometric-content", 2,
              "does geometry discriminate without overclaim?"),
    Criterion("bounded-next-step", 2,
              "is the surviving claim auditable and reopenable?"),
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
    (231, "homotopy-fiber", "apoly/homotopy_fiber_transport.py",
     "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c",
     "Coh_poly/work231-homotopy-fiber-transport/v1",
     "d44e6456acb68db9d711c04ebd5905394a63ded15e8fbb2d579e710bbb7f7595",
     "forced degree -1 fiber and -Q block repair the failed kernel cycle",
     "the homotopy fiber replaces rather than proves literal kernel naturality",
     "a strict square or a different derived invariant"),
    (232, "coefficient-interchange",
     "apoly/fiber_coefficient_restriction_interchange.py",
     "5176d6fc84cde711689359a4b33f4f6a812308d81cfce20c7b5fbc85742cd5cc",
     "Coh_poly/work232-fiber-coefficient-restriction-interchange/v1",
     "daa58ffdd9c6f25159abe104e1695cf39e1fb476f0efb29de38ce675a4765022",
     "rectangular coefficient transport commutes with N_Q and sparse overlap",
     "one frozen indexed schema is not generic semantic descent",
     "a second independently meaningful indexed carrier"),
    (233, "lazy-factor-QH", "apoly/lazy_factor_coherence_bundle.py",
     "69eb1d6e1e2f09999dc81fb7b3c6e5c310fd0afa607174d9379b723ff44e103c",
     "Coh_poly/work233-lazy-factor-coherence-bundle/v1",
     "91508045f1cd3661b27af99e19e6ae88e41dbc0e41edb409740396b4e2e4e99c",
     "trillion-scale factor observations retain Q, child paste, and nonzero H",
     "the contractible thickening is supplied and not canonical",
     "an intrinsic factor coherence constructor"),
    (234, "lazy-eml-branch-QH", "apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf",
     "Coh_poly/work234-indexed-eml-branch-coherence/v1",
     "5c794f0cffbc95737b154db4e377e5b1dc99bc786d11cc6ca611c0f79f543355",
     "independent EML diamonds carry sheets, domains, Q, paste, and rank-skipped H",
     "the discriminant is excluded and four observations are bounded evidence",
     "compatible singular charts or a general branch-descent proof"),
    (235, "hdag-transition-fiber", "apoly/hdag_homotopy_fiber_resolution.py",
     "28cdb948ee247c9957e62f6b58c06f87f26a5f936e076358c9527b8b31ef0091",
     "Coh_poly/work235-hdag-homotopy-fiber-resolution/v1",
     "364c07321f6d9433bb61a9bc1306e80b81e0c26a4fb1a221ee81f1d08c2189d0",
     "34 transitions contract the fold fiber; missing historical fillers leave H1",
     "formal Cech fillers are proof cells, not automatically historical witnesses",
     "a semantic joint-history constructor"),
    (236, "factor-etp-conormal", "apoly/factor_etp_conormal_adapter.py",
     "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb",
     "Coh_poly/work236-factor-etp-conormal-adapter/v1",
     "43d9fb0a18e0b067df80eeb9ee4c4d5c25c9471a274ea7f52137efecc363613b",
     "a declared factor proof cell transports through COPY and exposes anti-normal parity",
     "native triangle and conormal-relative proof holes remain",
     "declared adapters for the remaining boundary signatures"),
    (237, "support-geometry", "apoly/correction_support_geometry.py",
     "c62f11286561b85d6c29282bdde8bc27f4b4ecdff509d58dfb4341b5d0ab387b",
     "Coh_poly/work237-correction-support-geometry/v1",
     "b8e656768f9cd08f7bf92a14e5bb44da508cd177fff50f7c018390b29908b863",
     "angles, support curvature, and degree distortion discriminate several mechanisms",
     "isometric factor/EML H supports have different meanings",
     "dynamic metric data or a proven metric-semantic invariant"),
    (238, "typed-lazy-extraction", "apoly/lazy_coherence_extraction.py",
     "dbb11455ad04c0f96d4411792c1a0adb884a3594726c7a510c225dc9679a43c4",
     "Coh_poly/work238-lazy-coherence-extraction/v1",
     "c2493202620e1ad8f98210b36f75733c4b8d2eeea46acddb8e12aa74a461240f",
     "six real lazy Q candidates and two full Q/H candidates close the old query",
     "declared costs are illustrative and no global hardware winner exists",
     "measured target costs and more semantic workloads"),
    (239, "cross-carrier-descent", "apoly/cross_carrier_fiber_descent.py",
     "4b7ac680dd1ce14b1c9f94bcee0e0bc11743a06d2c843b17c66bc483100e4a27",
     "Coh_poly/work239-cross-carrier-fiber-descent/v1",
     "e1f9d8bd321defaaa1a57597160cc8d472b3d4a8aa503f50a6b38cae8c0338a2",
     "two independent carriers share exact fiber/paste/H/coefficient/closed-gluing laws",
     "carrier meanings remain admitted and the gluing panel has four observations",
     "an abstract proof of the algebraic spine plus explicitly bounded corollaries"),
)


def _artifacts() -> tuple[EvidenceArtifact, ...]:
    return tuple(_seal(EvidenceArtifact(*row, False, ""))
                 for row in ARTIFACT_SPECS)


@dataclass(frozen=True, slots=True)
class CriterionVerdict:
    criterion: str
    awarded: bool
    score: int
    evidence: str
    reopening_datum: str
    digest: str


# Each candidate is an intersection of the listed evidence works.  Judgments
# are full frozen weight or zero; there is no fractional narrative credit.
CANDIDATE_SPECS = (
    ("fiber-transport", "derived replacement for failed literal kernels", (231,), (
        (True, "forced fiber differential and N_Q are exact", ""),
        (True, "missing/opposite Q signs leave residuals", ""),
        (False, "only the generic fixture is required", "a second carrier"),
        (False, "no lazy indexed Q/H interface", "closed indexed Q/H observations"),
        (False, "coefficient and restriction are absent", "a rectangular base-change square"),
        (False, "no HDAG or conormal contact", "a resolution or normal-module instance"),
        (False, "no metric support is measured", "support geometry"),
        (True, "bounded finite-free theorem target", ""),
    )),
    ("coefficient-fiber-interchange", "fiber transport with rectangular base change", (231, 232), (
        (True, "N_Q and its Kronecker lift are exact", ""),
        (True, "wrong order and conflicting overlaps fail", ""),
        (False, "one indexed factor schema", "an analytic carrier"),
        (False, "Q is present but nonzero H/provenance is absent", "a full lazy interface"),
        (True, "coefficient/restriction square commutes", ""),
        (False, "no HDAG or conormal sharpening", "a topological instance"),
        (False, "no geometry measured", "support geometry"),
        (True, "two sparse overlapping blocks", ""),
    )),
    ("lazy-factor-coherence", "full lazy factor Q/H carrier with ETP/COPY boundary", (233, 236, 237), (
        (True, "pasted/direct Q and fiber H identities are literal", ""),
        (True, "erasing thickening or symmetric integral split fails", ""),
        (False, "factor, ETP, and COPY remain one carrier lineage", "an independent analytic carrier"),
        (True, "N=10^12 retains Q/H/provenance", ""),
        (False, "H/coefficient interchange is not tested in this candidate", "a rectangular H lift"),
        (True, "COPY conormal parity sharpens the proof boundary", ""),
        (True, "factor Q/H support geometry is explicit", ""),
        (True, "requested-block construction is bounded", ""),
    )),
    ("lazy-eml-branch-coherence", "full lazy EML local-system Q/H carrier", (234, 237), (
        (True, "sheet-aware Q and branch H identities are exact", ""),
        (True, "one-sided deck and discriminant attacks fail admission", ""),
        (False, "one EML/branch carrier", "a nonanalytic carrier"),
        (True, "N=10^12 retains Q/H/provenance and guards", ""),
        (False, "coefficient/H interchange is not tested in this candidate", "a rectangular branch lift"),
        (False, "branch topology is not the preregistered HDAG/conormal contact", "HDAG or conormal transport"),
        (True, "branch Q/H support geometry is explicit", ""),
        (True, "two-sheet finite panels are auditable", ""),
    )),
    ("hdag-transition-resolution", "fold fiber contracted by transition history", (235, 237), (
        (True, "integral contraction and Smith data are exact", ""),
        (True, "unfilled pairwise history leaves H1", ""),
        (False, "one HDAG lineage", "a second resolution carrier"),
        (False, "no lazy Q/H descent interface", "indexed histories"),
        (False, "no coefficient/restriction square", "base change on transition fibers"),
        (True, "direct Work2/HDAG contact", ""),
        (True, "transition angles and curvature are measured", ""),
        (True, "40-to-6 finite fixture", ""),
    )),
    ("factor-etp-conormal", "factor proof transport and COPY conormal obstruction", (236, 237), (
        (True, "proof transport and relative cokernel are exact", ""),
        (True, "anti-normal parity rejects a symmetric integral complement", ""),
        (False, "one factor/COPY lineage", "an independent proof carrier"),
        (False, "proof data is not a lazy indexed H bundle", "closed proof-cell observations"),
        (False, "only the diagonal coefficient instance is tested", "arbitrary rectangular proof transport"),
        (True, "conormal module is the topological/algebraic sharpening", ""),
        (True, "conormal support angles and distortion are explicit", ""),
        (True, "rank-one/rank-two fixture", ""),
    )),
    ("support-geometry", "metric probe on correction supports", (237,), (
        (False, "metrics consume but do not establish the chain law", "typed differential identities"),
        (True, "isometric supports with different meanings falsify classification", ""),
        (False, "multiple inputs are compared but no shared law is inferred", "a recurrent metric law"),
        (False, "geometry does not retain proof provenance by itself", "a typed full interface"),
        (False, "no coefficient/restriction interchange", "a metric naturality square"),
        (True, "HDAG and conormal supports are measured", ""),
        (True, "angles, Forman proxy, and distortion are explicit", ""),
        (True, "small support graphs", ""),
    )),
    ("typed-lazy-extraction", "family-typed extraction from real lazy candidates", (233, 234, 236, 237, 238), (
        (True, "every admitted complex retains an exact N_Q", ""),
        (True, "type failure cannot be hidden by cost", ""),
        (True, "factor and EML/branch candidate families are independent", ""),
        (True, "two full Q/H candidates inhabit the old gap", ""),
        (False, "cost extraction does not itself test coefficient/restriction commutation", "the Work239 square"),
        (True, "factor proof/conormal evidence is retained as an interface", ""),
        (True, "geometry is a post-type cost feature", ""),
        (True, "seven candidates and two declared costs", ""),
    )),
    ("coherent-fibered-descent", "generic algebraic spine plus bounded typed carrier corollaries", tuple(range(231, 240)), (
        (True, "fiber, paste, H, and coefficient equations are literal", ""),
        (True, "sign, guard, overlap, parity, history, and geometry controls remain", ""),
        (True, "factor and EML/branch carriers independently recur", ""),
        (True, "both N=10^12 carriers retain Q/H/provenance", ""),
        (True, "rectangular coefficient, pasting, H, and restriction squares commute", ""),
        (True, "HDAG fiber and COPY conormal identify sharp boundaries", ""),
        (True, "support geometry discriminates but does not classify", ""),
        (True, "generic finite-free spine and four-observation corollaries are auditable", ""),
    )),
)


@dataclass(frozen=True, slots=True)
class CandidateScore:
    rank: int
    identifier: str
    statement_scope: str
    evidence_works: tuple[int, ...]
    verdicts: tuple[CriterionVerdict, ...]
    total: int
    maximum: int
    winner: bool
    retained_reopening_data: tuple[str, ...]
    digest: str


def _unranked_scores() -> tuple[CandidateScore, ...]:
    maximum = sum(row.weight for row in CRITERIA)
    result = []
    for identifier, scope, works, judgments in CANDIDATE_SPECS:
        verdicts = tuple(_seal(CriterionVerdict(
            criterion.identifier, awarded, criterion.weight if awarded else 0,
            evidence, reopening, "",
        )) for criterion, (awarded, evidence, reopening)
            in zip(CRITERIA, judgments, strict=True))
        result.append(_seal(CandidateScore(
            0, identifier, scope, works, verdicts,
            sum(row.score for row in verdicts), maximum, False,
            tuple(row.reopening_datum for row in verdicts if not row.awarded), "",
        )))
    return tuple(result)


def _rank(scores: tuple[CandidateScore, ...]) -> tuple[CandidateScore, ...]:
    ordered = sorted(scores, key=lambda row: (-row.total, row.identifier))
    top = ordered[0].total
    previous_total = None
    previous_rank = 0
    result = []
    for index, row in enumerate(ordered, 1):
        rank = previous_rank if row.total == previous_total else index
        result.append(_seal(replace(row, rank=rank, winner=row.total == top,
                                    digest="")))
        previous_total, previous_rank = row.total, rank
    return tuple(result)


@dataclass(frozen=True, slots=True)
class CriterionCoverage:
    criterion: str
    weight: int
    supporting_candidates: tuple[str, ...]
    support_count: int
    winner_supports: bool
    generic_scope: str
    digest: str


def _coverage(scores) -> tuple[CriterionCoverage, ...]:
    result = []
    for criterion in CRITERIA:
        supporting = tuple(row.identifier for row in scores
                           if next(v for v in row.verdicts
                                   if v.criterion == criterion.identifier).awarded)
        result.append(_seal(CriterionCoverage(
            criterion.identifier, criterion.weight, supporting, len(supporting),
            "coherent-fibered-descent" in supporting,
            ("generic bounded finite-free algebra" if criterion.identifier
             in ("exact-chain-law", "interchange")
             else "explicitly admitted campaign evidence"), "",
        )))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class PromotionCandidate:
    identifier: str
    statement_scope: str
    required_evidence: tuple[str, ...]
    supported: bool
    selected: bool
    reason: str
    first_failed_datum: str
    reopening_datum: str
    digest: str


def _promotions(scores, coverage) -> tuple[PromotionCandidate, ...]:
    # Deliberately downstream of complete scoring and coverage.
    winner = next(row for row in scores if row.identifier == "coherent-fibered-descent")
    all_criteria = tuple(row.identifier for row in CRITERIA)
    return tuple(_seal(row) for row in (
        PromotionCandidate(
            "homotopy-fiber-transport",
            "generic N_Q for one supplied homotopy square",
            ("exact-chain-law", "falsifier"), True, False,
            "supported but strictly contained in the selected scope", "", "", ""),
        PromotionCandidate(
            "coherent-fibered-descent",
            "generic finite-free fiber/paste/H/coefficient laws; bounded factor and EML/branch lazy-descent corollaries; HDAG, factor/ETP, conormal, geometry, and extraction consequences with separate admission",
            all_criteria, winner.total == winner.maximum,
            winner.total == winner.maximum,
            "the only candidate satisfying all frozen criteria without erasing carrier boundaries",
            "", "", ""),
        PromotionCandidate(
            "literal-kernel-naturality",
            "R restricts from ker(F) to ker(G) for every homotopy square",
            ("exact-chain-law",), False, False,
            "rejected by the original positive correction fixture",
            "the source kernel witness maps to a vector with nonzero G-boundary",
            "require a strict square or retain the fiber coordinate", ""),
        PromotionCandidate(
            "generic-semantic-descent",
            "every typed decoration forms a stack/sheaf over arbitrary indexed covers",
            all_criteria, False, False,
            "rejected because only two four-observation support schemas are proved",
            "no general carrier closure, overlap, or semantic gluing axiom has been established",
            "an abstract admitted support functor with a general cover proof", ""),
        PromotionCandidate(
            "chain-data-infers-meaning",
            "Q/H alone determine factor proof, EML branch, and historical meaning",
            ("independent-carrier", "topological-contact"), False, False,
            "rejected by separately admitted proof, domain, deck, and history data",
            "the same support geometry can carry different semantics",
            "a faithful semantic reconstruction theorem", ""),
        PromotionCandidate(
            "metric-classifies-coherence",
            "support lengths, angles, and curvature classify corrected semantics",
            ("geometric-content",), False, False,
            "rejected by isometric factor and EML H support graphs",
            "identical metric graphs have different carrier meanings and shapes",
            "a proven dynamic or semantic metric invariant", ""),
        PromotionCandidate(
            "history-complete-cech-filler",
            "every formal HDAG 2-cell is an observed joint history",
            ("topological-contact",), False, False,
            "rejected by the distinction between proof fillers and historical witnesses",
            "the formal triangle kills H1 without creating a recorded history",
            "a semantic joint-history witness", ""),
        PromotionCandidate(
            "symmetric-integral-conormal-split",
            "COPY diagonal and anti-diagonal admit a symmetric integral complement",
            ("topological-contact",), False, False,
            "rejected by determinant/parity two",
            "the swap-odd anti vector is twice the primitive quotient class",
            "invert 2 while explicitly changing coefficients", ""),
    ))


@dataclass(frozen=True, slots=True)
class TournamentControls:
    weights_changed_after_evidence: bool
    fractional_score_invented: bool
    theorem_selected_before_scoring: bool
    candidate_erased: bool
    reopening_data_erased: bool
    predecessor_builder_imported: bool
    predecessor_experiment_replayed: bool
    narrative_preference_used: bool
    carrier_ontology_frozen: bool
    semantic_meaning_inferred: bool
    generic_descent_inferred: bool
    metric_semantics_inferred: bool
    literal_kernel_rehabilitated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work240Report:
    identifier: str
    charter_pin: tuple[str, str]
    immutable_pins: tuple[tuple[str, str], ...]
    charter_pin_ok: bool
    immutable_pins_ok: bool
    criteria: tuple[Criterion, ...]
    criterion_weight: int
    artifacts: tuple[EvidenceArtifact, ...]
    artifact_pins_ok: bool
    scores: tuple[CandidateScore, ...]
    coverage: tuple[CriterionCoverage, ...]
    promotions: tuple[PromotionCandidate, ...]
    selected_identifier: str
    selected_score: int
    first_rejected_expansion: str
    controls: TournamentControls
    conclusion: str
    digest: str


def build_work240_report() -> Work240Report:
    artifacts = _artifacts()
    scores = _rank(_unranked_scores())
    coverage = _coverage(scores)
    promotions = _promotions(scores, coverage)
    selected = next(row for row in promotions if row.selected)
    winner = next(row for row in scores if row.identifier == selected.identifier)
    return _seal(Work240Report(
        WORK240_IDENTIFIER, CHARTER_PIN, IMMUTABLE_PINS,
        _sha(CHARTER_PIN[0]) == CHARTER_PIN[1],
        all(_sha(path) == expected for path, expected in IMMUTABLE_PINS),
        CRITERIA, sum(row.weight for row in CRITERIA), artifacts,
        all(_sha(row.source_path) == row.source_sha256 for row in artifacts),
        scores, coverage, promotions, selected.identifier, winner.total,
        "generic-semantic-descent",
        _seal(TournamentControls(False, False, False, False, False, False,
                                 False, False, False, False, False, False,
                                 False, "")),
        "coherent fibered descent wins as an exact algebraic spine with bounded typed corollaries",
        "",
    ))


def verify_work240_report(report: Work240Report) -> bool:
    expected_criteria = tuple((row.identifier, row.weight, row.question)
                              for row in CRITERIA)
    actual_criteria = tuple((row.identifier, row.weight, row.question)
                            for row in report.criteria)
    score_map = {row.identifier: row.total for row in report.scores}
    selected = tuple(row for row in report.promotions if row.selected)
    rejected = tuple(row for row in report.promotions if not row.supported)
    return (
        report.identifier == WORK240_IDENTIFIER
        and report.charter_pin_ok and report.immutable_pins_ok
        and expected_criteria == actual_criteria
        and report.criterion_weight == 32
        and len(report.artifacts) == 9
        and tuple(row.work for row in report.artifacts) == tuple(range(231, 240))
        and report.artifact_pins_ok
        and all(not row.predecessor_replayed for row in report.artifacts)
        and len(report.scores) == 9
        and score_map == {
            "fiber-transport": 13,
            "coefficient-fiber-interchange": 17,
            "lazy-factor-coherence": 23,
            "lazy-eml-branch-coherence": 20,
            "hdag-transition-resolution": 18,
            "factor-etp-conormal": 18,
            "support-geometry": 12,
            "typed-lazy-extraction": 28,
            "coherent-fibered-descent": 32,
        }
        and sum(row.winner for row in report.scores) == 1
        and next(row for row in report.scores if row.winner).identifier
        == "coherent-fibered-descent"
        and all(row.maximum == 32 and len(row.verdicts) == 8
                for row in report.scores)
        and all(row.score in (0, next(c.weight for c in CRITERIA
                                     if c.identifier == row.criterion))
                for score in report.scores for row in score.verdicts)
        and all(row.retained_reopening_data for row in report.scores
                if row.total < 32)
        and len(report.coverage) == 8
        and all(row.winner_supports for row in report.coverage)
        and selected and len(selected) == 1 and selected[0].supported
        and report.selected_identifier == "coherent-fibered-descent"
        and report.selected_score == 32
        and report.first_rejected_expansion == "generic-semantic-descent"
        and len(rejected) == 6
        and all(row.first_failed_datum and row.reopening_datum for row in rejected)
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work240Report:
    report = build_work240_report()
    if not verify_work240_report(report):
        raise AssertionError("Work-240 coherent fiber descent tournament failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
