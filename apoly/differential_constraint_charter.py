"""Work 271 charter for the Differential Constraint Complexes campaign.

The charter freezes interfaces and falsifiers before any new comparison is
constructed.  In particular, the letter ``d`` is not allowed to identify a
chain boundary, Hom differential, exterior derivative, ordinary derivation,
or jet tangent map.  Comparisons must be typed and checked on the same bounded
fixtures.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK271_IDENTIFIER = "Coh_poly/work271-differential-constraint-charter/v1"
EXPECTED_REPORT_DIGEST = "192b5b310cab0f01a5f7fb963d986caca8d4ad736ba87125e374febb52964600"
ROOT_COMMIT = "10d0eaf52dd51deb69bdf01abc4627cfe4df65c3"

SOURCE_PINS = (
    ("typed-complex.md", "cb36f8fcc46dacd21ad2dd0bd576c2063cd222428a5db19a94ec652925b46816"),
    ("apoly/scalar_jet_kernel.py", "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f"),
    ("apoly/root_eml_branch_cover.py", "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca"),
    ("apoly/factor_graph_adapter.py", "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2"),
    ("apoly/diagonal_occurrence_fold.py", "5804c62db3f1de7f9102b4b580cae28100b61697ad538a37c1fcaf9b7a8ba543"),
    ("apoly/nonboolean_triangle_geometry.py", "a0414735580ffa2c7767667cb87d81e4e8d3f88912f41cb92cc4d259df9d87c1"),
    ("apoly/taylor_factor_tetrahedron.py", "e472b84aef7f8a39f28fe8b06893e9070715366905a72f711e6ba9f5d144bd71"),
    ("apoly/oriented_tetrahedral_coherence.py", "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d"),
)
IMMUTABLE_PINS = (
    ("theory-16.md", "77342d0581e30fef19a20e6f15207097d1a9072afcecb4eb6ac83ed067369d3c"),
    ("theorem-ledger-16.json", "ae69e0e189d7fbf5f75af574282628d2545895a900bc4211389e1efcf7f25cde"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class TypedOperator:
    identifier: str
    type_signature: str
    defining_law: str
    forbidden_identification: str


OPERATORS = (
    TypedOperator("cellular-boundary", "partial:C_k->C_(k-1)",
                  "partial^2=0", "ordinary derivative of a scalar function"),
    TypedOperator("hom-differential", "delta:Hom^r(C,D)->Hom^(r-1)(C,D)",
                  "delta(f)=d_D f-(-1)^r f d_C; delta^2=0",
                  "exterior derivative without a Hom adapter"),
    TypedOperator("ordinary-derivation", "D:A->M", "D(ab)=D(a)b+aD(b)",
                  "square-zero differential in general"),
    TypedOperator("first-jet", "J1(f):(x,dx)->(f(x),Df_x dx)",
                  "functorial chain rule", "a chain complex indexed by jet order"),
    TypedOperator("exterior-derivative", "d:Omega^k->Omega^(k+1)",
                  "d^2=0 and graded Leibniz", "cellular coboundary before comparison"),
    TypedOperator("integration-pairing", "<-,->:C^k x C_k->R",
                  "<d omega,c>=<omega,partial c>", "an inverse to differentiation"),
)


@dataclass(frozen=True, slots=True)
class Fixture:
    identifier: str
    equations: tuple[str, ...]
    positive_evidence: str
    falsifier: str


FIXTURES = (
    Fixture("regular-localized", ("x*y-1=0",),
            "Jacobian rank one on every solution and guard x!=0",
            "elimination closure forgets the puncture if the guard is dropped"),
    Fixture("branched-singular", ("y^2-x=0",),
            "implicit and EML tangents agree away from y=0",
            "the Jacobian/implicit denominator degenerates at (0,0)"),
    Fixture("nonregular-sequence", ("x^2=0", "x*y=0"),
            "Koszul boundary still squares to zero",
            "positive Koszul homology prevents a resolution claim"),
    Fixture("oriented-simplex", ("partial[v0,v1]=[v1]-[v0]",),
            "cochain pairing proves Stokes and interval FTC",
            "orientation reversal changes both boundary and integral signs"),
    Fixture("formal-ode-jet", ("y1-y0=0", "y(0)=c"),
            "one finite first-jet consistency relation",
            "it does not prove an analytic solution or all-order compatibility"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    identifier: str
    target: str
    fatal_control: str


PROBES = (
    Probe(271, "charter", "freeze typed interfaces and tournament", "preclaim a common calculus"),
    Probe(272, "constraint-composition", "guarded relational gluing and solution carrier", "replace projection by closure"),
    Probe(273, "jacobian-conormal", "dual-number tangent and conormal sequence", "ignore rank loss"),
    Probe(274, "singularity-controls", "regular/singular/domain comparison", "divide at the branch point"),
    Probe(275, "constraint-koszul", "native object-per-dimension constraints and syzygies", "call a nonregular Koszul complex a resolution"),
    Probe(276, "cellular-adapter", "typed Koszul-to-cellular Q/H/K comparison", "identify carrier semantics"),
    Probe(277, "discrete-forms", "cochains, cup/wedge candidate, graded Leibniz", "claim a DGA after a failed product law"),
    Probe(278, "stokes-ftc", "pairing, subdivision, Stokes, interval FTC", "claim indefinite integration"),
    Probe(279, "formal-ode", "finite-jet equation plus initial datum", "infer analytic existence"),
    Probe(280, "eml-fold-ad", "EML JVP and occurrence-fold VJP accumulation", "merge equal values with unequal tangents"),
    Probe(281, "solution-topology", "typed relation/branch/factor/topology comparison", "infer topology from scalar evaluation"),
    Probe(282, "symbolic-family", "closed lazy family if the selected law lifts", "ambient materialization or unjustified closure"),
    Probe(283, "tournament-promotion", "largest exact surviving theorem", "score overrides a fatal falsifier"),
    Probe(284, "independent-publication", "fresh reconstruction and additive publication", "review imports campaign construction"),
)


@dataclass(frozen=True, slots=True)
class Criterion:
    identifier: str
    weight: int
    question: str


CRITERIA = (
    Criterion("typed-exactness", 6, "are every source, target, and law explicit?"),
    Criterion("solution-semantics", 6, "does gluing preserve guarded solution relations?"),
    Criterion("infinitesimal-content", 6, "do Jacobian, jets, and conormal data agree where valid?"),
    Criterion("object-per-dimension", 5, "do higher cells carry native syzygy information?"),
    Criterion("regular-singular-separation", 5, "do rank and nonregular controls fail visibly?"),
    Criterion("stokes-calculus", 5, "are product, pairing, and Stokes laws exact?"),
    Criterion("cross-carrier-adapters", 5, "do adapters preserve laws without erasing types?"),
    Criterion("differentiation-provenance", 4, "does fanout/cotangent accumulation retain occurrence history?"),
    Criterion("lazy-closure", 3, "does the surviving object remain symbolic under finite observations?"),
)


@dataclass(frozen=True, slots=True)
class Controls:
    prior_experiment_replayed: bool
    differentials_conflated: bool
    theorem_preclaimed: bool
    domains_erased: bool
    singularity_divided_away: bool
    nonregular_called_resolution: bool
    analytic_ode_existence_claimed: bool
    indefinite_integration_claimed: bool
    all_carriers_identified: bool
    failed_path_frozen_permanently: bool
    tournament_after_evidence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work271Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    immutable_pins: tuple[tuple[str, str], ...]
    immutable_pins_ok: bool
    operators: tuple[TypedOperator, ...]
    fixtures: tuple[Fixture, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    criterion_weight: int
    controls: Controls
    governing_rule: str
    conclusion: str
    digest: str


def build_work271_report() -> Work271Report:
    return _seal(Work271Report(
        WORK271_IDENTIFIER, ROOT_COMMIT, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        IMMUTABLE_PINS,
        all(_sha(path) == digest for path, digest in IMMUTABLE_PINS),
        OPERATORS, FIXTURES, PROBES, CRITERIA,
        sum(row.weight for row in CRITERIA),
        _seal(Controls(False, False, False, False, False, False, False,
                       False, False, False, True, "")),
        "freeze evidence, not ontology",
        "seek a typed constraint-tangent-resolution-Stokes bridge; retain every failed comparison as a reopening boundary",
        "",
    ))


def verify_work271_report(report: Work271Report, *, freeze_digest: bool = True) -> bool:
    c = report.controls
    controls_ok = not any((c.prior_experiment_replayed, c.differentials_conflated,
                           c.theorem_preclaimed, c.domains_erased,
                           c.singularity_divided_away,
                           c.nonregular_called_resolution,
                           c.analytic_ode_existence_claimed,
                           c.indefinite_integration_claimed,
                           c.all_carriers_identified,
                           c.failed_path_frozen_permanently))
    return (
        report.identifier == WORK271_IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.source_pins_ok and report.immutable_pins_ok
        and len(report.operators) == 6
        and len({row.type_signature for row in report.operators}) == 6
        and {row.identifier for row in report.fixtures}
            == {"regular-localized", "branched-singular", "nonregular-sequence",
                "oriented-simplex", "formal-ode-jet"}
        and tuple(row.work for row in report.probes) == tuple(range(271, 285))
        and report.criterion_weight == 45 and len(report.criteria) == 9
        and controls_ok and c.tournament_after_evidence
        and report.governing_rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest: bool = True) -> Work271Report:
    report = build_work271_report()
    if not verify_work271_report(report, freeze_digest=freeze_digest):
        raise AssertionError("Work-271 differential-constraint charter failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
