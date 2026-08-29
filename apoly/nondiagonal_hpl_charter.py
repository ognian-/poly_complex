"""Work 383: discovery charter for non-diagonal higher-residue transport.

The campaign starts from the literal diagonal derived-vanishing adapter of
Theory 24 and asks what survives a controlled non-diagonal deformation.  It
does not preselect a canonical map: a strict adapter, a gauge/path torsor, a
derived span, and a genuine obstruction remain competing outcomes.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work383-nondiagonal-hpl-charter/v1"
EXPECTED_REPORT_DIGEST = "0574e6c4ab84ed5f1cdd840bcb87e572dac72b4b5a0889c65ca10941772fa60b"
ROOT_COMMIT = "61dc08abdb29164040436d6f5db54ea9f5eed080"
PINS = (
    ("theory-24.md", "0af93fb1e3a02709ed59dcad895b58cb62d84268855c5f3a8e7fafeeec7e0d64"),
    ("theorem-ledger-24.json", "71a96813d6c91fb3719d401c0f3dc723a886978401a53101ef15e73e079e7225"),
    ("derived-vanishing-adapter-atlas.md", "7b4c1a279a345d3a663456ad19d594e36a89647b17c4f9bfc61ed191f3eb47eb"),
    ("apoly/derived_vanishing_campaign_capstone.py", "91b7752af926f3f73791a5592fb61d4359a80980cff0d7e223237ea53eda313e"),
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
class CandidateOutcome:
    identifier: str
    mathematical_object: str
    decisive_positive: str
    decisive_falsifier: str
    preselected: bool = False


CANDIDATES = (
    CandidateOutcome(
        "strict-transported-adapter",
        "a coordinate-natural chain map over the mu-constant base",
        "literal chain identities, horizontal pairing, and path-independent specialization",
        "two admissible contractions give inequivalent maps after all declared homotopies",
    ),
    CandidateOutcome(
        "gauge-torsor-adapter",
        "a groupoid of contractions and gauge-related comparison maps",
        "explicit gauge conjugacies satisfy cocycle coherence and preserve the pairing",
        "gauge changes alter a semantic invariant rather than only representatives",
    ),
    CandidateOutcome(
        "path-monodromic-adapter",
        "a local-system transport depending on a homotopy class of deformation path",
        "Gauss--Manin holonomy exactly accounts for route dependence",
        "route dependence remains after the discriminant and monodromy are recorded",
    ),
    CandidateOutcome(
        "canonical-derived-span",
        "a completed MF/cyclic--twisted-de-Rham--vanishing zigzag",
        "the span is functorial although no preferred finite chain representative exists",
        "one comparison leg cannot be instantiated or theorem-certified on the family",
    ),
    CandidateOutcome(
        "localized-obstruction",
        "a typed obstruction class or failed compatibility square",
        "the first nonzero residual is invariant under allowed gauge and coordinate changes",
        "the residual disappears after tracking omitted completion, phase, or orientation data",
    ),
)


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    polynomial: str
    role: str
    expected_local_milnor: int | None
    retained_guard: str


FIXTURES = (
    Fixture("diagonal-E6", "x^3+y^4", "literal diagonal source and normalization control", 6,
            "phase, volume orientation, and weighted filtration"),
    Fixture("mu-constant-E6", "x^3+y^4+lambda*x^2*y^2",
            "semiquasihomogeneous non-diagonal transport family", 6,
            "formal-local completion and lambda path"),
    Fixture("nondiagonal-D4", "x^3+x*y^2", "independent weighted-homogeneous control", 4,
            "non-product syntax and orientation"),
    Fixture("morse", "x^2+y^2", "one-dimensional normalization and sign control", 1,
            "volume orientation"),
    Fixture("coordinate-twin", "(x+y^2)^3+y^4",
            "literal triangular right-equivalence control", 6,
            "Jacobian determinant and inverse chart"),
    Fixture("modality-control", "x^4+y^4+lambda*x^2*y^2",
            "family where the parameter need not be removable", 9,
            "discriminant and parameter stratum"),
    Fixture("nonisolated", "x^2*y", "finite-Milnor falsifier", None,
            "no forced contraction onto a finite Jacobian space"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    name: str
    target: str
    stop: str


PROBES = tuple(Probe(*row) for row in (
    (383, "charter", "freeze hypotheses, controls, outcomes, and falsifiers", "preselect canonicity"),
    (384, "koszul-contractions", "literal filtered contractions (i,p,h) and gauge comparisons", "infer an infinite contraction from an unchecked truncation"),
    (385, "hpl-transfer", "apply u*d perturbatively and expose corrected projection/reduction", "call the zero transferred differential a failure"),
    (386, "higher-residue", "materialize higher-u pairing coefficients and recursion", "identify one finite truncation with the completed series"),
    (387, "gauss-manin", "construct lambda connection and test pairing horizontality", "cross the discriminant silently"),
    (388, "adapter-transport", "transport the diagonal Fourier/join adapter", "erase gauge, phase, or path dependence"),
    (389, "mf-hkr", "finite matrix-factorization/cyclic realization", "rename a theorem certificate as a chain matrix"),
    (390, "period-thimble", "independent period/monodromy continuation", "choose thimbles without a torsor"),
    (391, "coherence", "compare algebraic, categorical, and topological routes in higher cells", "fill a missing facet by boundary count"),
    (392, "symbolic-jets", "scale lambda/u recursions without materialization", "promote samples to an all-order law"),
    (393, "promotion", "post-evidence theorem and exact boundary", "optimize a score rather than mathematics"),
    (394, "review", "independent reconstruction and additive publication", "replay campaign builders"),
))


@dataclass(frozen=True, slots=True)
class Criterion:
    name: str
    weight: int


CRITERIA = tuple(Criterion(*row) for row in (
    ("literal-contraction", 9), ("hpl-identities", 9),
    ("higher-u-coefficients", 12), ("all-order-recursion", 8),
    ("gauge-accounting", 8), ("coordinate-naturality", 7),
    ("gauss-manin", 8), ("pairing-horizontality", 8),
    ("diagonal-transport", 8), ("mf-hkr-realization", 6),
    ("period-thimble-control", 7), ("higher-coherence", 6),
    ("symbolic-scale", 5), ("adversarial-controls", 5),
    ("independent-review", 7),
))


@dataclass(frozen=True, slots=True)
class Stop:
    name: str
    trigger: str
    retained_result: str


STOPS = (
    Stop("no-global-for-local", "a polynomial Groebner quotient includes remote critical points", "formal-local filtered model"),
    Stop("no-truncation-to-completion", "only finitely many weights or u-powers were checked", "bounded coefficient theorem"),
    Stop("no-zero-differential-failure", "u*d vanishes on chosen top-form representatives", "inspect corrected projection and pairing"),
    Stop("no-gauge-erasure", "a contraction or splitting was chosen", "gauge-labelled adapter or torsor"),
    Stop("no-path-erasure", "transport crosses or winds around a discriminant", "path-labelled local-system map"),
    Stop("no-leading-is-full", "only K^(0) is computed", "leading higher-residue statement"),
    Stop("no-horizontal-by-symmetry", "a pairing has the right size but its connection equation is unchecked", "non-horizontal pairing panel"),
    Stop("no-right-equivalence-by-mu", "Milnor numbers agree", "numerical deformation shadow"),
    Stop("no-mf-by-potential", "delta^2=f but the cyclic comparison is absent", "curved carrier only"),
    Stop("no-period-without-cycle", "an integral formula lacks oriented cycles and branches", "formal oscillatory expression"),
    Stop("no-facet-by-outline", "a comparison square has no literal/theorem-certified arrows", "open coherence boundary"),
    Stop("no-nonisolated-contraction", "Jacobian quotient is infinite", "explicit obstruction"),
    Stop("no-ontology-by-score", "one route has broader fixture coverage", "typed coexistence of routes"),
)


@dataclass(frozen=True, slots=True)
class StructuralPrediction:
    name: str
    statement: str
    evidence_required: str


PREDICTIONS = (
    StructuralPrediction(
        "top-form-transfer",
        "the HPL differential on Jacobian top forms is zero because d annihilates top forms",
        "literal degree calculation and contraction identities",
    ),
    StructuralPrediction(
        "projection-carries-u",
        "nontrivial u-data enters through p(1+u*d*h)^(-1), reduction, connection, or pairing",
        "at least one explicit nonzero correction or a proved vanishing range",
    ),
    StructuralPrediction(
        "semiquasihomogeneous-locality",
        "the E6 perturbation preserves local mu while the global polynomial quotient may see other critical points",
        "filtered local basis plus an adversarial global/local comparison",
    ),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    pins_ok: bool
    candidates: tuple[CandidateOutcome, ...]
    fixtures: tuple[Fixture, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    rubric_weight: int
    stops: tuple[Stop, ...]
    predictions: tuple[StructuralPrediction, ...]
    theorem_preclaimed: bool
    outcome_preselected: bool
    predecessor_replay_required: bool
    completion_requires_clean_review: bool
    rule: str
    digest: str


def build_report():
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT,
        all(_sha(path) == digest for path, digest in PINS),
        CANDIDATES, FIXTURES, PROBES, CRITERIA,
        sum(row.weight for row in CRITERIA), STOPS, PREDICTIONS,
        False, any(row.preselected for row in CANDIDATES), False, True,
        "freeze evidence, not ontology", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.pins_ok and len(report.candidates) == 5
        and len(report.fixtures) == 7
        and tuple(row.work for row in report.probes) == tuple(range(383, 395))
        and len(report.criteria) == 15 and report.rubric_weight == 113
        and len(report.stops) == 13 and len(report.predictions) == 3
        and not report.theorem_preclaimed and not report.outcome_preselected
        and not report.predecessor_replay_required
        and report.completion_requires_clean_review
        and report.rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 383 non-diagonal HPL charter")
    return report
