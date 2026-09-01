"""Work 613: discovery charter for metric realization of the Theory-42 family.

The campaign starts from the finite Laurent cellular model, not from an
embedding of its nonregular CW realization.  Every metric is therefore a
typed declaration.  The bounded census has no candidate and no score; its
only job is to expose phenomena that later mathematics must explain.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work613-metric-realization-charter/v1"
EXPECTED_REPORT_DIGEST = "5b1350330f74f8c7273498395995bfe9757f1656af933481910b7ef4b3d7b361"
ROOT_COMMIT = "c2d9c520c3c6915f9dc2ec748a03d45f93b5880e"
SOURCE_PINS = (
    ("work-612.md", "9813471c72ae181410d93350e5aa16456d0b7f66529b805615ee60e3aab79092"),
    ("theory-42.md", "9b9e5478c50a5896f8d951d26f0f863e9bb73cc1e6425f7425c23ac49ca5fa5d"),
    ("orientation-realization-atlas.md", "ae9f40ead10c3b724f46fd0183e3535aea3c8e24b75ed2d893e315e964db7bef"),
    ("apoly/rank_d_cellular_realization.py", "01766d387aaa197496c757cc90b01bca2c261379a5df8285ae1e8a423323a662"),
)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    forbidden_shortcut: str


GATES = tuple(Gate(*row) for row in (
    ("base-change", "construct Z[C_m] matrices by q -> T_m-I and verify every adjacent product", "assume quotient base change is flat"),
    ("cover", "separate the connected finite cyclic cover from the universal cover", "call the finite chain complex exact"),
    ("homology", "prove rational Betti numbers and check integral torsion on bounded controls", "infer torsion from Hodge nullity"),
    ("metric-type", "name cell-basis, weighted-chain, graph, dual, Euclidean, operation, and proof metrics separately", "infer a canonical metric from the carrier"),
    ("hodge", "derive adjoints from declared positive cell weights", "mix incidence and metric coefficients silently"),
    ("orientation", "compare unit-basis behavior with metric transport along an explicit chain equivalence", "equate orientation-free homotopy with unit-cell isometry"),
    ("presentation", "test lift, basis, and stabilization dependence", "call a presentation spectrum a module invariant"),
    ("attaching-lift", "prove the visibility boundary of chain-derived observers and identify the lift torsor", "expect a cellular Laplacian to recover spherical lift choices"),
    ("secondary", "name the first datum beyond cellular chains without claiming its classification", "freeze every unseen lift as permanently irrelevant"),
    ("candidate-free", "freeze ranks, moduli, actions, cover degrees, quotient symmetries, and observables before enumeration", "seed a spectral winner"),
    ("controls", "include prime/composite/even, collapse, orientation, similarity, lift, CRT, and Gamma-nonreflection controls", "rank candidates by resemblance to an old example"),
    ("Fourier", "use Fourier blocks only over characteristic zero and retain an integral matrix reconstruction", "assume semisimplicity modulo primes dividing m"),
    ("adapters", "state carrier, codomain, preserved data, loss, and metric declaration for every lineage map", "identify graph, Hodge, Euclidean, and proof distance"),
    ("promotion", "promote scoped formulas and counterexamples only after independent attacks", "promote a bounded separation rate as completeness"),
    ("clean-room", "reconstruct finite evidence with standard-library exact arithmetic and no historical replay", "replay old works as trust machinery"),
    ("publication", "retain noncanonical metrics and attaching choices as live reopenings", "freeze evidence into ontology"),
))


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (613, "charter", "freeze metric types, discovery grammar, visibility boundaries, and promotion gates"),
    (614, "finite-cover", "construct exact integer boundary matrices for finite cyclic covers and calculate homology"),
    (615, "unit-hodge", "derive unit cellular Laplacians, Fourier blocks, nullities, traces, and exact moments"),
    (616, "orientation-distortion", "derive reversal transport and separate homotopy transport from unit-cell isometry"),
    (617, "metric-census", "enumerate the frozen rank-one/rank-two grammar without a candidate or score"),
    (618, "metric-tournament", "select only property-defined collisions and separations from the census"),
    (619, "observer-intersection", "intersect metric observations with normalized action, CRT, Fitting, and Gamma"),
    (620, "lift-visibility", "prove chain blindness to spherical attaching lifts and expose the first secondary torsor"),
    (621, "metric-adapters", "compare graph, dual, Hodge, Euclidean, operation, and proof geometries with loss contracts"),
    (622, "reflective-r6", "let the typed complex formulate but not certify metric and lift-observer obligations"),
    (623, "promotion", "state only the general metric-realization theorems supported by proofs"),
    (624, "attacks", "attack base change, spectra, orientation, presentation dependence, lift visibility, and adapters"),
    (625, "clean-room", "independently reconstruct the finite cover and selected discoveries without old-work imports"),
    (626, "publication", "publish Theory/Ledger/Atlas 43 and update the living unification documents"),
))


@dataclass(frozen=True, slots=True)
class SearchGrammar:
    rank_one_moduli: tuple[int, int]
    rank_one_actions: str
    rank_two_fields: tuple[int, ...]
    rank_two_actions: str
    cover_degrees: tuple[int, int]
    collapse_cover_degree: int
    discovery_metric: str
    observable: str
    quotient: str
    named_controls_only_after_census: tuple[str, ...]
    candidate: None
    score: None


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    grammar: SearchGrammar
    metric_is_intrinsic_claimed: bool
    quotient_base_change_flat_claimed: bool
    unit_spectrum_module_invariant_claimed: bool
    cellular_laplacian_sees_lift_claimed: bool
    Fourier_modular_semisimplicity_claimed: bool
    old_work_replays: int
    common_metric_ontology_claimed: bool
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    grammar = SearchGrammar(
        (2, 16), "all residues a in Z/N before any property is evaluated",
        (2, 3), "all 2-by-2 matrices, quotiented by GL2 similarity before observation",
        (2, 8), 1, "unit cellular basis on the finite cyclic-cover chain complex",
        "degreewise nullity, trace, and exact spectral moments tr(Delta_k^j) for 1<=j<=4",
        "similarity for marked rows and signed similarity only for orientation-free comparisons",
        ("N=12 actions 1,5,7", "F3 rank-two Gamma-nonreflection pair"),
        None, None,
    )
    checks = (
        len(SOURCE_PINS) == 4,
        len(GATES) == 16,
        tuple(row.number for row in WORKS) == tuple(range(613, 627)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
        grammar.candidate is None and grammar.score is None,
    )
    return seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, WORKS, grammar,
        False, False, False, False, False, 0, False, 0,
        sum(not check for check in checks),
        "the-campaign-will-realize-the-theory-42-laurent-chain-model-on-finite-cyclic-covers-and-use-typed-cellular-metrics-to-discover-what-presentation-geometry-sees-while-proving-that-chain-derived-observers-cannot-see-the-noncanonical-spherical-attaching-lift",
        "",
    ))


def self_check(freeze_digest=True):
    report = build_report()
    checks = (
        report.identifier == IDENTIFIER,
        report.root_commit == ROOT_COMMIT,
        report.failures == 0,
        tuple(row.number for row in report.works) == tuple(range(613, 627)),
        report.grammar.candidate is None and report.grammar.score is None,
        not report.metric_is_intrinsic_claimed,
        not report.quotient_base_change_flat_claimed,
        not report.unit_spectrum_module_invariant_claimed,
        not report.cellular_laplacian_sees_lift_claimed,
        not report.Fourier_modular_semisimplicity_claimed,
        report.old_work_replays == 0,
        not report.common_metric_ontology_claimed,
        report.permanent_dead_ends == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 613 metric realization charter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(self_check(False)), indent=2, sort_keys=True))
