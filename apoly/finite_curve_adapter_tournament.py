"""Work 339a: frozen post-evidence finite-curve organizing tournament.

No evidence builder is imported or replayed here.  The Work 327 rubric is
copied verbatim, source/report pins are checked, and fatal type losses veto a
candidate independently of its numerical score.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work339-finite-curve-adapter-tournament/v1"
EXPECTED_REPORT_DIGEST = "4f528e090d3ca6173f9c4c0db3baf5fd1b78ff3e694a1fbb936c89cc28b54036"
CHARTER_PIN = (
    "apoly/finite_curve_charter.py",
    "0b29aa44efdb21eb3a53689a7eb4a359a979bc0e02f1206b83158b24b38891f0",
    "Coh_poly/work327-finite-curve-adapter-descent-charter/v1",
    "037ba4dc0149d9aec6eb1970421760defbb32f66b07e9d56ff78eaa41ffcec43",
)


@dataclass(frozen=True, slots=True)
class EvidencePin:
    work: int
    source_path: str
    source_sha256: str
    report_identifier: str
    report_digest: str
    load_bearing_fact: str


EVIDENCE = (
    EvidencePin(328, "apoly/intrinsic_curve_ramification.py", "65fe81bfaa681bf6e4e0d2077fa3b8e429184bcbaf86df750a7917ce7e82ec4a", "Coh_poly/work328-intrinsic-curve-ramification/v1", "464b85697dc26540f66c92c4a2b36c3abf7df758f2a4b601d0b2ac1df88fa251", "different/Fitting is intrinsic for separable maps; wild excess splits from e-1"),
    EvidencePin(329, "apoly/rational_curve_profiles.py", "1aa125341d8772b40d859050f33f0f82dc557919c1d967d6fc0f202d170bf9e9", "Coh_poly/work329-rational-curve-profiles/v1", "18472f09b5fd38e584786daaefc629e29a09cd9e5df7110337604c5abaf8795b", "rational projective maps invalidate a distinguished polynomial infinity cycle"),
    EvidencePin(330, "apoly/positive_genus_transport.py", "762b94ef34573d05113227085c2f04d4881d5559de4312bfdb60eb461f08ae02", "Coh_poly/work330-positive-genus-transport/v1", "a1800df8a05cc2bf51bb135841f1664e28d6588e3a5a315dd4eeb8405dfdcd89", "Riemann-Hurwitz and surface monodromy survive positive genus and unramified covers"),
    EvidencePin(331, "apoly/finite_constructible_pushforward.py", "9587d83a8ae43f1a20568148e01d7ed04725a06d3772ebbcef4b3aea2817c14c", "Coh_poly/work331-finite-constructible-pushforward/v1", "ed23f0e0f07095a937b81f23bada824f4abf9d13287dfa0f3b6d0da41271249f", "a declared finite intersection-stable basis satisfies genuine restriction and gluing laws"),
    EvidencePin(332, "apoly/surface_hurwitz_fox.py", "7f174e8815ca61e3ef9fcef10095d9c9e0bcd1fabdcb4ac3d46b47cfbedf5302", "Coh_poly/work332-surface-hurwitz-fox/v1", "f4ceb66dd9906d11f2df71214997db2a6353f224874022018536e9519d945f7a", "right Fox derivatives handle commutators, punctures, and closed-surface H2"),
    EvidencePin(333, "apoly/normalized_curve_base_change.py", "3edaae567256ab8d008f58911d6bce5961e5ecf7a8a566d2a2d240277cf6033a", "Coh_poly/work333-normalized-curve-base-change/v1", "93a9bc9d2fe92bf26c5fb731acf2c780de91f297a3bc1b60bf7802fe478c4f9a", "normalization of t^e=s^m yields gcd components, residual degree, and defect e-gcd"),
    EvidencePin(334, "apoly/finite_curve_composition.py", "1ddda9629d309f4d5e87a35ea110f56b4c25d5e6f171a68f862e2e80d6da30c4", "Coh_poly/work334-finite-curve-composition/v1", "a19ff5c28ac88d9e76923d6c6c30ccf2475f3a6173bb58d3ee07697e64e2ad7d", "different transitivity and block systems retain the intermediate curve"),
    EvidencePin(335, "apoly/global_curve_curvature.py", "7fd8fec811b7984b95c3ba72ebcf5e8a698a2f5cbccc8f083b103de35e6b6951", "Coh_poly/work335-global-curve-curvature/v1", "efed369ca8b0604b3d3cec537f389f0c501ece2f4d91a09e88e067b9743e15c5", "conical correction -deg R turns smooth pullback mass into chi(X)"),
    EvidencePin(336, "apoly/curve_germ_eml_fold.py", "3c9fe1d678291c5a715451b2202c3a43abb91cae326e61a95c48cc48568ba53e", "Coh_poly/work336-curve-germ-eml-fold/v1", "947f5bd2a63f91037dc8a4ad9058009e1c3600347f7e61fedfa2ca816c5b4d59", "ordered germs and factors share deck action; folds recover local and branch divisors"),
    EvidencePin(337, "apoly/finite_curve_etp_admission.py", "1c28f81b5af9869d801e7910da53f90187ab7f7af325ffd1da154fb8fe41db39", "Coh_poly/work337-finite-curve-etp-admission/v1", "6a6150b5fe905447acd92d6edd4c7fc121e89d3435e91f4b6b011850519700bf", "27 exact plain traces match no frozen ETP constructor and sharpen two reopenings"),
    EvidencePin(338, "apoly/symbolic_finite_curve_families.py", "ba1cdd3d94abb388bc82213206ab7080ed6f8cfa6f668082b1956e4cfeaaeed1", "Coh_poly/work338-symbolic-finite-curve-families/v1", "796f7a49fef45eef5fb153a2daacae7cfa58c9b7187fa4467f75e0a57b8d91f1", "four trillion-member families and six base-change strata stay unmaterialized"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                         separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Criterion:
    identifier: str
    weight: int


CRITERIA = (
    Criterion("typed", 6), Criterion("intrinsic", 6), Criterion("rational", 5),
    Criterion("positive-genus", 6), Criterion("sheaf-descent", 6),
    Criterion("surface-fox", 6), Criterion("base-change", 7),
    Criterion("composition-factor", 6), Criterion("curvature", 5),
    Criterion("germ-fold", 4), Criterion("proof-reopening", 3),
    Criterion("symbolic-scale", 5), Criterion("independent-review", 6),
)


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    organizing_claim: str
    criterion_passes: tuple[bool, ...]
    criterion_points: tuple[int, ...]
    score: int
    fatal_falsifier: str | None
    exact_scoped_sector: bool
    promotion_eligible: bool
    selected: bool
    status: str
    retained_satellites: tuple[str, ...]
    reopening_datum: str


def _candidate(identifier, claim, passes, fatal, exact, selected, status, satellites, reopening):
    points = tuple(criterion.weight if passed else 0
                   for criterion, passed in zip(CRITERIA, passes, strict=True))
    score = sum(points)
    eligible = exact and fatal is None and passes[0] and passes[1] and score >= 45
    return Candidate(identifier, claim, passes, points, score, fatal, exact,
                     eligible, selected, status, satellites, reopening)


@dataclass(frozen=True, slots=True)
class Controls:
    evidence_builders_imported: bool
    evidence_reports_replayed: bool
    rubric_changed_after_evidence: bool
    independent_review_awarded_early: bool
    score_overrode_fatal_falsifier: bool
    losing_paths_erased: bool
    ontology_frozen: bool
    theorem_preclaimed: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    charter_pin: tuple[str, str, str, str]
    charter_pin_ok: bool
    evidence: tuple[EvidencePin, ...]
    evidence_pins_ok: bool
    criteria: tuple[Criterion, ...]
    rubric_weight: int
    available_pre_review_weight: int
    candidates: tuple[Candidate, ...]
    selected_identifier: str
    selected_score: int
    highest_raw_score: int
    selected_is_highest_eligible: bool
    unique_selected: bool
    controls: Controls
    theorem_scope: str
    conclusion: str
    digest: str


def build_report():
    candidates = (
        _candidate(
            "ramification-divisor-spine",
            "the intrinsic different/Fitting divisor organizes algebraic descent while monodromy, sheaf, Fox, metric, and fold data remain typed satellites",
            (True, True, True, True, False, False, True, True, True, True, True, True, False),
            None, True, True, "promote-as-spine",
            ("monodromy-groupoid", "constructible-pushforward", "surface-presentation", "occurrence-fold"),
            "extend the finite-site sheaf and topological satellites without identifying them with the divisor",
        ),
        _candidate(
            "monodromy-groupoid-organizer",
            "based paths, sheet transport, cycle defects, and blocks organize the whole finite-curve campaign",
            (True, False, True, True, True, True, True, True, False, True, True, True, False),
            "wild different excess and inseparable maps have no classical sheet-groupoid reflection",
            True, False, "strong-tame-sector-vetoed-globally",
            ("ramification-divisor", "constructible-pushforward", "surface-presentation"),
            "add wild inertia/Swan data or restrict the claimed organizer to tame topological covers",
        ),
        _candidate(
            "constructible-sheaf-organizer",
            "the finite pushforward sheaf and its cohomology organize local branches and global cover data",
            (True, True, True, True, True, True, False, False, False, False, False, True, False),
            "only the declared finite basis was proved; normalized base change and divisor multiplicity are not reconstructed from stalk data",
            True, False, "bounded-site-sector",
            ("ramification-divisor", "surface-presentation", "monodromy-groupoid"),
            "prove base-change/composition on a larger constructible derived category",
        ),
        _candidate(
            "surface-presentation-organizer",
            "the product-of-commutators relator and right Fox complex organize all finite maps",
            (True, False, True, True, False, True, False, True, False, False, True, True, False),
            "a topological presentation neither defines the intrinsic different nor covers inseparable/wild algebraic maps",
            True, False, "topological-sector",
            ("monodromy-groupoid", "constructible-pushforward"),
            "supply arithmetic fundamental-group and wild-coefficient extensions",
        ),
        _candidate(
            "occurrence-fold-organizer",
            "ordered relation occurrences and their folds organize local ramification, factors, and global branch aggregation",
            (True, True, True, True, False, False, False, True, True, True, False, True, False),
            "fold output forgets based monodromy and does not itself supply sheaf gluing or surface relations",
            True, False, "local-provenance-sector",
            ("ramification-divisor", "ordered-germs", "factorization"),
            "construct faithful joint-history adapters to global topological and sheaf carriers",
        ),
    )
    eligible_scores = [candidate.score for candidate in candidates if candidate.promotion_eligible]
    selected = next(candidate for candidate in candidates if candidate.selected)
    controls = Controls(False, False, False, False, False, False, False, False)
    return _seal(Report(
        IDENTIFIER, CHARTER_PIN,
        _sha(CHARTER_PIN[0]) == CHARTER_PIN[1], EVIDENCE,
        all(_sha(row.source_path) == row.source_sha256 for row in EVIDENCE),
        CRITERIA, sum(row.weight for row in CRITERIA),
        sum(row.weight for row in CRITERIA if row.identifier != "independent-review"),
        candidates, selected.identifier, selected.score,
        max(candidate.score for candidate in candidates),
        selected.score == max(eligible_scores), sum(candidate.selected for candidate in candidates) == 1,
        controls,
        "finite separable smooth-projective curves, with tame/topological, finite-site, metric, EML, ETP, and symbolic clauses only under their declared hypotheses",
        "the ramification divisor is the widest exact intrinsic spine at 53/65 available points; the monodromy organizer scores 54 but is globally vetoed by wild/inseparable fixtures, so the promoted theorem must remain a typed adapter descent rather than a carrier identification",
        "",
    ))


def verify(report, freeze_digest=True):
    selected = next(candidate for candidate in report.candidates if candidate.selected)
    monodromy = next(candidate for candidate in report.candidates if candidate.identifier == "monodromy-groupoid-organizer")
    return (
        report.identifier == IDENTIFIER and report.charter_pin_ok and report.evidence_pins_ok
        and len(report.evidence) == 11 and tuple(row.work for row in report.evidence) == tuple(range(328, 339))
        and len(report.criteria) == 13 and report.rubric_weight == 71
        and report.available_pre_review_weight == 65 and len(report.candidates) == 5
        and selected.identifier == "ramification-divisor-spine" and selected.score == 53
        and selected.promotion_eligible and report.selected_is_highest_eligible
        and report.highest_raw_score == monodromy.score == 54 and monodromy.fatal_falsifier is not None
        and not monodromy.promotion_eligible and report.unique_selected
        and not any(asdict(report.controls).values())
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 339 finite-curve tournament")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
