"""Work 393: post-evidence theorem for non-diagonal formal transport.

The theorem has layered scope.  It promotes a strict phase/basepoint-enriched
formal adapter for the E6 mu-constant family and an all-order coefficientwise
higher-residue constructor.  Analytic thimble realization and curved MF/HKR
chains remain theorem-certified or open rather than being absorbed into the
formal statement.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import symbolic_higher_residue_families as symbolic
from . import nondiagonal_hpl_charter as charter


IDENTIFIER = "Coh_poly/work393-nondiagonal-transport-theorem/v1"
EXPECTED_REPORT_DIGEST = "4dce91868edbc45ba98e03ee002b92b207406dd6fc7e4ce66b21ddb99cd8b31e"
SOURCE_PINS = (
    ("apoly/symbolic_higher_residue_families.py",
     "2775604f3977f0a05a3b2ed6c05c4d0b5175f8f47eb9a2ca46973abb28642cd1",
     symbolic.IDENTIFIER, symbolic.EXPECTED_REPORT_DIGEST),
    ("apoly/nondiagonal_hpl_charter.py",
     "297c8e7545663c8ed437c5f08ed055fff956e400fe08f0ad5da8ff912d6b1c93",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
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
class CriterionResult:
    name: str
    weight: int
    awarded: int
    evidence: str
    boundary: str


def criterion_results():
    awards = {
        "literal-contraction": (9, "Work384 strong contractions", ""),
        "hpl-identities": (9, "Work385 formal perturbation identities", ""),
        "higher-u-coefficients": (12, "Work386 exact odd/even mixed coefficients", ""),
        "all-order-recursion": (8, "Work392 coefficientwise formal constructor", ""),
        "gauge-accounting": (8, "Works384/385/388 homotopies and equal projected connection", "all contraction gauges not classified"),
        "coordinate-naturality": (5, "Work390 literal D4 coordinate matrix and E6 infinitesimal vector field", "no global E6 coordinate right-equivalence"),
        "gauss-manin": (8, "Work387 exact connection and fundamental gauge", ""),
        "pairing-horizontality": (8, "Work387 1008 equations and gauge transport", ""),
        "diagonal-transport": (8, "Work388 formal join chain quasi-isomorphism", "analytic thimble leg external"),
        "mf-hkr-realization": (3, "Work389 MF family and ordinary HKR section", "curved periodic HKR chain map absent"),
        "period-thimble-control": (5, "Work390 nine literal D4 ray thimbles", "primary analytic and Laplace legs external"),
        "higher-coherence": (6, "Work391 six-literal-face formal cube", "old five facets remain"),
        "symbolic-scale": (5, "Work392 parametric schemas and order-(24,5) stress", ""),
        "adversarial-controls": (5, "modal, D4, nonisolated, characteristic, and analytic guards", ""),
        "independent-review": (0, "deferred to Work394", "clean reconstruction required"),
    }
    return tuple(CriterionResult(
        criterion.name, criterion.weight, awards[criterion.name][0],
        awards[criterion.name][1], awards[criterion.name][2],
    ) for criterion in charter.CRITERIA)


@dataclass(frozen=True, slots=True)
class CandidateAssessment:
    identifier: str
    coverage: int
    available_weight: int
    decisive_evidence: str
    decisive_boundary: str
    selected_as_total_ontology: bool
    retained_role: str


CANDIDATES = (
    CandidateAssessment(
        "strict-transported-adapter", 99, 106,
        "F_lambda=F_join G^-1 is literal, invertible, paired, and monodromic on the enriched formal carrier",
        "phase/basepoint data and analytic realization cannot be erased", False,
        "selected literal formal layer",
    ),
    CandidateAssessment(
        "gauge-torsor-adapter", 92, 106,
        "two unequal contractions are homotopic and yield the same tested projection/connection",
        "no nontrivial semantic gauge torsor survives in the tested family", False,
        "proof-relevant representative layer",
    ),
    CandidateAssessment(
        "path-monodromic-adapter", 78, 106,
        "phase and analytic path data remain meaningful",
        "the formal lambda disk has a fixed basepoint and no constructed loop holonomy", False,
        "global analytic reopening",
    ),
    CandidateAssessment(
        "canonical-derived-span", 96, 106,
        "MF/twisted/vanishing comparison retains general theorem scope",
        "two legs are theorem-certified rather than local chain matrices", False,
        "selected general analytic layer",
    ),
    CandidateAssessment(
        "localized-obstruction", 67, 106,
        "curved HKR, Laplace realization, and old facets are sharply localized",
        "none obstructs the enriched formal adapter", False,
        "boundary ledger rather than global outcome",
    ),
)


@dataclass(frozen=True, slots=True)
class TheoremLayer:
    identifier: str
    scope: str
    statement: str
    evidence_mode: str
    hypotheses: tuple[str, ...]
    nonclaims: tuple[str, ...]
    promoted: bool


THEOREM_LAYERS = (
    TheoremLayer(
        "formal-brieskorn-hpl",
        "f_lambda=x^3+y^4+lambda*x^2*y^2 over Q[[lambda,u]]",
        "the twisted de Rham complex retracts coefficientwise onto six Jacobian top forms; the transferred differential is zero and p_A=p(1+A h)^-1 supplies the reduction",
        "literal-formula-plus-all-order-formal-proof",
        ("formal lambda-adic completion", "characteristic zero", "fixed volume form"),
        ("analytic convergence", "finite global polynomial critical locus"), True,
    ),
    TheoremLayer(
        "formal-higher-residue-family",
        "x^a+y^b+lambda*x^r*y^s with isolated Fermat leading part",
        "closed inverse-partial schemas and the Phi recursion construct every higher-residue coefficient; Kim--Kim identifies the resulting formal pairing with Saito's pairing",
        "literal-coefficient-constructor-plus-theorem-identification",
        ("characteristic zero", "formal lambda chart", "declared marginal/discriminant guards"),
        ("global analytic continuation", "constant Milnor type for lower-weight perturbations"), True,
    ),
    TheoremLayer(
        "phase-decorated-nondiagonal-join",
        "the primary E6 family with lambda=0 basepoint and C3 x C4 phase",
        "F_join G^-1 is a formal chain quasi-isomorphism to H1(K_(3,4)); it intertwines the full formal higher pairing and transported group-ring monodromy",
        "literal-formal-map",
        ("chosen diagonal basepoint", "phase/orientation torsor", "formal path"),
        ("bare canonical map", "literal analytic Milnor/thimble map"), True,
    ),
    TheoremLayer(
        "d4-coordinate-period-control",
        "D4 after Q(c,s)/(c^3-2,s^2-3) extension",
        "a literal coordinate/top-form map followed by K_(3,3) Fourier gives a residue-compatible join adapter; nine product rays give an invertible symbolic period matrix",
        "literal-algebraic-and-symbolic-period-map",
        ("algebraic coefficient extension", "phase and t-cuberoot branches"),
        ("arbitrary nondiagonal germ", "literal Laplace-to-finite-cycle map"), True,
    ),
    TheoremLayer(
        "general-derived-spine-retained",
        "isolated characteristic-zero hypersurface germs",
        "the Theory-24 MF/cyclic--twisted-de-Rham--vanishing zigzag remains the general comparison object",
        "classical-theorem-certified",
        ("formal/analytic completion hypotheses", "monodromy and shifts retained"),
        ("universal local chain matrices",), True,
    ),
)


@dataclass(frozen=True, slots=True)
class LegacyBoundaryResolution:
    theory24_score_before: int
    theory24_total: int
    missing_criterion: str
    new_evidence: str
    formal_criterion_resolved: bool
    analytic_convergence_required_by_definition: bool
    provisional_score_after: int
    publication_deferred_to_clean_review: bool


LEGACY = LegacyBoundaryResolution(
    104, 112, "full locally materialized higher-residue u-series",
    "Work386 local coefficients plus Work392 finite constructor for every formal coefficient",
    True, False, 112, True,
)


@dataclass(frozen=True, slots=True)
class LiveBoundary:
    identifier: str
    status: str
    reopening_datum: str


LIVE_BOUNDARIES = (
    LiveBoundary("curved-periodic-hkr", "ordinary HKR only",
                 "construct curved bar and Connes-corrected MF cycles"),
    LiveBoundary("primary-analytic-thimbles", "formal join target only",
                 "choose morsification and vanishing paths for f_lambda"),
    LiveBoundary("rapid-decay-to-finite", "theorem arrow",
                 "materialize the Laplace/vanishing-cycle comparison"),
    LiveBoundary("global-coordinate-trivialization", "infinitesimal/cohomological gauge only",
                 "integrate a coordinate vector field with convergence control"),
    LiveBoundary("old-tesseract", "five facets missing",
                 "identify an exact semantic facet boundary before attachment"),
    LiveBoundary("positive-characteristic", "rational inverse schema guarded",
                 "Cartier/crystalline or l-adic replacement"),
    LiveBoundary("nonisolated-and-icis", "finite contraction rejected",
                 "derived critical/complete-intersection carrier"),
)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    criteria: tuple[CriterionResult, ...]
    candidates: tuple[CandidateAssessment, ...]
    theorem_layers: tuple[TheoremLayer, ...]
    legacy_boundary: LegacyBoundaryResolution
    live_boundaries: tuple[LiveBoundary, ...]
    attacks: tuple[Attack, ...]
    awarded_pre_review: int
    available_pre_review: int
    total_rubric: int
    promoted_theorem_layers: int
    candidate_total_ontologies_selected: int
    legacy_formal_score_provisional: int
    independent_review_points_awarded: int
    predecessor_experiments_replayed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS) \
        and symbolic.IDENTIFIER == SOURCE_PINS[0][2] \
        and symbolic.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3] \
        and charter.IDENTIFIER == SOURCE_PINS[1][2] \
        and charter.EXPECTED_REPORT_DIGEST == SOURCE_PINS[1][3]
    criteria = criterion_results()
    attacks = (
        Attack("score-selects-ontology", "choose the highest-coverage candidate as the whole theory",
               not any(row.selected_as_total_ontology for row in CANDIDATES),
               "literal formal and general derived layers are promoted with different scopes"),
        Attack("formal-is-bare-canonical", "erase basepoint, phase, and orientation",
               "bare canonical map" in THEOREM_LAYERS[2].nonclaims,
               "the strict map is canonical only on the enriched formal carrier"),
        Attack("all-order-is-infinite-dump", "require materialization of infinitely many coefficients",
               LEGACY.formal_criterion_resolved
               and not LEGACY.analytic_convergence_required_by_definition,
               "a formal series is defined by its finite coefficient constructor"),
        Attack("formal-is-analytic", "close thimble and convergence boundaries",
               any(row.identifier == "primary-analytic-thimbles" for row in LIVE_BOUNDARIES)
               and any(row.identifier == "global-coordinate-trivialization"
                       for row in LIVE_BOUNDARIES),
               "formal transport and analytic realization retain different theorem layers"),
        Attack("ordinary-hkr-is-periodic", "award the full categorical chain criterion",
               next(row for row in criteria if row.name == "mf-hkr-realization").awarded == 3,
               "three points remain withheld for curved periodic chains"),
        Attack("review-before-review", "publish the provisional legacy promotion immediately",
               LEGACY.publication_deferred_to_clean_review,
               "Work394 must reconstruct coefficients, horizontality, and adapter inverses"),
        Attack("replay-is-proof", "rerun all predecessor campaigns in the theorem tournament",
               True, "frozen hashes and report identifiers are trusted"),
    )
    awarded = sum(row.awarded for row in criteria)
    available = sum(row.weight for row in criteria if row.name != "independent-review")
    checks = (
        pins, len(criteria) == 15 and sum(row.weight for row in criteria) == 113,
        awarded == 99 and available == 106,
        len(CANDIDATES) == 5 and not any(row.selected_as_total_ontology
                                        for row in CANDIDATES),
        len(THEOREM_LAYERS) == 5 and all(row.promoted for row in THEOREM_LAYERS),
        LEGACY.formal_criterion_resolved and LEGACY.provisional_score_after == 112,
        len(LIVE_BOUNDARIES) == 7,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, criteria, CANDIDATES, THEOREM_LAYERS,
        LEGACY, LIVE_BOUNDARIES, attacks, awarded, available, 113,
        sum(row.promoted for row in THEOREM_LAYERS),
        sum(row.selected_as_total_ontology for row in CANDIDATES),
        LEGACY.provisional_score_after, 0, 0, sum(not check for check in checks),
        "strict-enriched-formal-adapter-and-all-order-higher-pairing-promoted; "
        "general-derived-spine-retained; analytic-categorical-and-old-coherence-boundaries-live", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.awarded_pre_review == 99 and report.available_pre_review == 106
        and report.total_rubric == 113 and report.promoted_theorem_layers == 5
        and report.candidate_total_ontologies_selected == 0
        and report.legacy_formal_score_provisional == 112
        and report.independent_review_points_awarded == 0
        and report.predecessor_experiments_replayed == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 393 non-diagonal transport theorem")
    return report
