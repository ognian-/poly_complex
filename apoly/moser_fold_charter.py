"""Work 395: discovery charter for Moser--fold geometric realization.

The campaign asks whether Theory 25's formal Gauss--Manin gauge is induced by
an actual coordinate flow, and whether the strong contraction is natural for
that flow.  Formal, analytic, contact, cohomological, and obstructed outcomes
remain distinct and none is preselected.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work395-moser-fold-charter/v1"
EXPECTED_REPORT_DIGEST = "800bc86eb438a2d643c9ed9a5970024dd0b568e6960d6469a40db0d1135139a9"
ROOT_COMMIT = "c88cd47a494b60a82cea6fccd77a3a1475ea4d96"
PINS = (
    ("theory-25.md", "cf89f805213f6b10117ddd20dbc1b0263690717a2b8cc62684c68629a9d64453"),
    ("theorem-ledger-25.json", "ea8570ff87e57bc285496bb3a1ccc5ed1ab9a1771e9250d69affc37cf1278602"),
    ("nondiagonal-transport-adapter-atlas.md", "9ca94dbca15db9c97e63c1dbcbf707efecf67b48a9d297e67c85e45ec93a3f01"),
    ("apoly/nondiagonal_transport_capstone.py", "a025fc296dc08a086d86e6169698652591fe4c4baa8330a2285a6a9e1bc16f51"),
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
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    object: str
    decisive_positive: str
    decisive_falsifier: str
    preselected: bool = False


CANDIDATES = (
    Candidate("analytic-right-equivalence", "a convergent local biholomorphic Moser flow",
              "literal flow, inverse, unit Jacobian, and f_t pullback identity",
              "a nonzero right-equivalence obstruction or divergent-only flow"),
    Candidate("formal-only-equivalence", "a formal coordinate automorphism",
              "all-order jets with no justified common analytic neighborhood",
              "a convergent majorant or holomorphic ODE theorem applies with explicit bounds"),
    Candidate("contact-equivalence", "coordinate flow plus a target unit",
              "the residual is a multiple of f_t but cannot be killed by source flow",
              "a source vector field alone solves the exact Moser equation"),
    Candidate("orthogonal-gauge-discrepancy", "coordinate transport followed by a flat pairing isometry",
              "G and coordinate pullback differ by a nontrivial horizontal orthogonal gauge",
              "their minimal-model matrices agree coefficientwise"),
    Candidate("equivariant-fold", "a natural strong deformation retract over the coordinate-flow groupoid",
              "the fold square commutes up to an explicit coherent homotopy",
              "the residual survives all contraction-gauge homotopies"),
    Candidate("localized-obstruction", "a T1, ramification, analytic, or coherence obstruction",
              "a typed invariant survives all admitted enrichment",
              "the residual vanishes after restoring an omitted unit, torsor, or homotopy"),
)


@dataclass(frozen=True, slots=True)
class Control:
    name: str
    equation: str
    role: str
    guard: str


CONTROLS = (
    Control("E6-primary", "x^3+y^4+t*x^2*y^2", "candidate analytic Moser flow",
            "local chart, orientation, and time path"),
    Control("E6-coordinate-twin", "(x+y^2)^3+y^4", "known triangular coordinate map",
            "distinguish exact substitution from inferred equivalence"),
    Control("quartic-modal", "x^4+y^4+t*x^2*y^2", "nonzero tangent and discriminant control",
            "t^2-4 and path monodromy"),
    Control("D4", "x^3+x*y^2", "algebraically diagonalizable orthogonal route",
            "coefficient extension and phase"),
    Control("nonisolated", "x^2*y", "finite-fold falsifier",
            "infinite Jacobian carrier"),
    Control("ramified-map", "(x,y)->(x^2,y)", "nonunit-Jacobian falsifier",
            "intrinsic ramification divisor"),
    Control("bad-characteristic", "char in {2,3}", "division and ODE fork",
            "no rational formula reuse"),
    Control("generic-Fermat-perturbation", "x^a+y^b+t*x^r*y^s",
            "symbolic tangent-ideal criterion", "weight, isolation, and discriminant"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    name: str
    target: str
    stop: str


PROBES = tuple(Probe(*row) for row in (
    (395, "charter", "freeze outcomes, controls, interfaces, and exact syzygy seed", "preselect analytic triviality"),
    (396, "vector-field", "construct exact Jacobian syzygies and Moser derivations", "infer flow from tangent membership"),
    (397, "formal-flow", "integrate bivariate coordinate jets with inverse and cocycle", "call a truncation an automorphism"),
    (398, "analytic-realization", "prove or delimit holomorphic flow and local domain", "identify formal and analytic existence"),
    (399, "twisted-pullback", "intertwine d, df-wedge, D_u, and volume", "forget the Jacobian determinant"),
    (400, "gauge-comparison", "compare coordinate and HPL/GM transports", "equate cohomology matrices without a chain homotopy"),
    (401, "equivariant-fold", "test naturality of contraction and transferred structure", "rename any retraction as the HDAG fold"),
    (402, "metric-ramification", "transport pairings and measure distortion/ramification", "infer Euclidean angles from a residue form"),
    (403, "thimbles", "push rapid-decay sectors and period characters", "invent finite cycles from rays"),
    (404, "cross-interfaces", "transport MF, polynomial, constraint, and EML-jet carriers", "force one interface to be the ontology"),
    (405, "symbolic-coherence", "generalize criteria and test flow/fold/ETP higher cells", "fill old facets by matching names"),
    (406, "review-publication", "post-evidence theorem, clean reconstruction, and additive publications", "replay predecessors as proof"),
))


@dataclass(frozen=True, slots=True)
class Criterion:
    name: str
    weight: int


CRITERIA = tuple(Criterion(*row) for row in (
    ("exact-syzygy", 8), ("formal-flow", 10), ("formal-inverse-cocycle", 8),
    ("analytic-domain", 10), ("twisted-chain-pullback", 10),
    ("hpl-coordinate-comparison", 10), ("equivariant-fold", 10),
    ("pairing-isometry", 8), ("ramification-distortion", 6),
    ("thimble-period-transport", 8), ("mf-factorization", 6),
    ("poly-system-eml-interfaces", 6), ("higher-coherence", 6),
    ("symbolic-family", 6), ("adversarial-controls", 4),
    ("independent-review", 8),
))


@dataclass(frozen=True, slots=True)
class Stop:
    name: str
    trigger: str
    retained: str


STOPS = (
    Stop("tangent-is-not-flow", "q lies in J(f_t) only coefficientwise", "infinitesimal triviality"),
    Stop("formal-is-not-analytic", "jets exist without a common neighborhood", "formal automorphism"),
    Stop("contact-is-not-right", "a target unit is required", "contact-equivalence adapter"),
    Stop("cohomology-is-not-chain", "minimal matrices agree only after projection", "cohomological comparison"),
    Stop("chain-is-not-topology", "forms pull back without constructed cycles", "analytic de Rham map"),
    Stop("ray-is-not-finite-cycle", "rapid-decay sectors are explicit", "oscillatory thimble route"),
    Stop("jacobian-unit-required", "det Dphi has a zero", "ramified correspondence"),
    Stop("metric-types", "residue and Euclidean metrics are compared", "typed metric adapter"),
    Stop("fold-name", "an SDR exists", "fold-like contraction, pending axiom comparison"),
    Stop("gauge-erasure", "coordinate and HPL frames differ", "orthogonal gauge torsor"),
    Stop("path-erasure", "the parameter domain is punctured", "path-labelled flow"),
    Stop("bad-characteristic", "2 or 3 is noninvertible", "separate wild route"),
    Stop("nonisolated-fold", "Jacobian carrier is infinite", "derived/infinite boundary"),
    Stop("facet-by-label", "a cube resembles an old facet", "unattached coherence cell"),
    Stop("score-selects-result", "one candidate has broader coverage", "layered outcome"),
)


@dataclass(frozen=True, slots=True)
class SeedIdentity:
    family: str
    identity: str
    coefficient_check: tuple[int, int, int]
    exact: bool
    flow_preclaimed: bool


SEED = SeedIdentity(
    "f_t=x^3+y^4+t*x^2*y^2",
    "(1-t^2*x/3)*x^2*y^2=(y^2/3)*f_x-(t*x*y/6)*f_y",
    (1, 0, -1), True, False,
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    pins_ok: bool
    candidates: tuple[Candidate, ...]
    controls: tuple[Control, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    rubric_weight: int
    stops: tuple[Stop, ...]
    seed: SeedIdentity
    outcome_preselected: bool
    theorem_preclaimed: bool
    predecessor_replay_required: bool
    clean_review_required: bool
    rule: str
    failures: int
    digest: str


def build_report():
    pins = all(_sha(path) == digest for path, digest in PINS)
    checks = (
        pins, len(CANDIDATES) == 6, len(CONTROLS) == 8,
        tuple(row.work for row in PROBES) == tuple(range(395, 407)),
        sum(row.weight for row in CRITERIA) == 124,
        len(STOPS) == 15, SEED.exact and not SEED.flow_preclaimed,
        not any(row.preselected for row in CANDIDATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, pins, CANDIDATES, CONTROLS, PROBES,
        CRITERIA, sum(row.weight for row in CRITERIA), STOPS, SEED,
        any(row.preselected for row in CANDIDATES), False, False, True,
        "freeze evidence, not ontology", sum(not check for check in checks), "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.pins_ok and report.rubric_weight == 124
        and not report.outcome_preselected and not report.theorem_preclaimed
        and not report.predecessor_replay_required and report.clean_review_required
        and report.failures == 0 and report.rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 395 Moser--fold charter")
    return report
