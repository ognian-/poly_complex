"""Work 642: discovery charter for residual groupoids and intrinsic duality.

The campaign freezes its typed finite grammars before asking for canonical
characters, separating invariants, ramification, or transfer structure.
Reflective routes may expose candidates; only subject-specific mathematics
may discharge their external obligations.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work642-residual-groupoid-duality-charter/v1"
EXPECTED_REPORT_DIGEST = "75b807206bac7c288c0d880e3f45e7e5e7125784e2b6910699892d9c00d39d06"
ROOT_COMMIT = "5408b1a87cbe41390e3459bf16c32fab34221793"
SOURCE_PINS = (
    ("work-641.md", "3f70ab0d880b614c98868e480c1cae4bd4577a0d07f6896b278ace0a8063fa50"),
    ("theory-44.md", "d628505466de1751f0a24a7326345129c346c7e0245d93f77efaa37825a027e5"),
    ("theorem-ledger-44.json", "78945ceda03593e3c170da428a5b042a09f4a3becdcd31474227325717d4fd55"),
    ("secondary-fibre-atlas.md", "b365b5bdfd1b99b0b6709487a4937fbc329aafa5541cd7c2323aa6192f29f557"),
    ("apoly/secondary_fibre_campaign_capstone.py", "7b685b902a3ac9c46e45672d56829e53656b737ebca6a31cdcc6a5fc316dee90"),
    ("evidence/secondary-fibre-campaign-capstone-v1.json", "617778739a9af966dd3c09b569bfe16b17c8aadea9b659d02d75dfc408fa16e6"),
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
    ("residual-groupoid", "construct [Fib_b(F)/G_b] from a declared map and certified action", "call an unquotiented kernel the moduli object"),
    ("components", "compute orbit components and exhibit representatives", "infer pi0 from the fibre cardinality"),
    ("inertia", "compute stabilizers objectwise and retain conjugacy transport", "replace stabilizer jumps by a divisor"),
    ("deformation", "derive a tangent or cotangent complex from an algebraic presentation", "label an arbitrary chain complex cotangent"),
    ("integral", "retain integer or Z/N incidence and its torsion", "infer integral behaviour from a field panel"),
    ("Bockstein", "construct the connecting map from an explicit coefficient sequence", "use the word Bockstein for any torsion difference"),
    ("UCT", "state hypotheses and compute Hom and Ext terms with their extension boundary", "identify homology and cohomology groups of equal order"),
    ("XA-action", "compute every declared compatible action on Q_A^pinch and state what remains topological", "promote the pinch quotient as the full homotopy quotient"),
    ("absolute-observer", "prove invariance under the complete action and exhibit nonconstancy", "choose a lift coordinate as an invariant"),
    ("discriminant", "derive L-dual/L and its bilinear or quadratic form from a nondegenerate integral lattice", "call a determinant a discriminant form"),
    ("intrinsic-character", "derive a character from a source pairing or class and prove origin/basis covariance", "select a Fourier mode because it separates a control"),
    ("canonicality", "record all choices and test naturality under the certified groupoid", "equate nonzero with canonical"),
    ("algebraic-moduli", "supply a scheme/stack presentation before cotangent or inertia claims", "promote a finite orbit table to an algebraic stack"),
    ("ramification", "compute a different/Jacobian or cotangent multiplicity on the supplied moduli map", "turn orbit-size jumps alone into a ramification divisor"),
    ("arithmetic-reflection", "prove a restricted invariant is conservative or give the first collision", "promote a bounded absence of collisions"),
    ("profinite", "give a cofiltered system with compatible surjective bonding maps", "call unrelated finite panels an inverse limit"),
    ("measure", "prove normalized finite measures are pushforward-compatible before taking a limit", "assume a path measure from cardinalities"),
    ("transfer", "derive a kernel/correspondence from source dynamics and state its function space", "manufacture dynamics from an arbitrary circulant matrix"),
    ("candidate-free", "seal every bounded literal family before property queries", "seed a canonical pairing or successful classifier"),
    ("intersection", "require a commuting typed diagram and a loss or nonreflection theorem", "promote shared vocabulary"),
    ("reflection", "make candidate edges visible but externally obligated", "permit r8 to certify its own suggestions"),
    ("clean-room", "reconstruct current bounded mathematics without campaign imports or historical replay", "rerun old Works as a trust ritual"),
    ("publication", "publish constructions, obstructions, and live reopenings together", "freeze a failed bounded probe as impossible"),
))


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (642, "charter", "freeze residual-groupoid types, grammars, gates, and external proof boundaries"),
    (643, "probe-grammar", "prove the general component-inertia-deformation-character calculus and instantiate the literal grammar"),
    (644, "integral-ETP", "construct integral and finite-coefficient proof complexes, Bocksteins, and UCT adapters"),
    (645, "XA-action", "compute the bounded compatible action on pinch residues and test absolute observers"),
    (646, "discriminant-duality", "compare Ext, torsion proof groups, lattice discriminant forms, and intrinsic pairings"),
    (647, "intrinsic-characters", "derive and test only source-supplied characters and weights"),
    (648, "algebraic-inertia", "build quotient/moduli laboratories with cotangent and ramification controls"),
    (649, "arithmetic-reflection", "probe discriminant and local arithmetic invariants inside integral Gram fibres"),
    (650, "profinite-integration", "construct compatible cyclic towers, cylinder functions, and normalized pushforwards"),
    (651, "transfer-traces", "derive finite transfer kernels and compare character spectra, traces, and orbit data"),
    (652, "candidate-free-census", "seal every literal family without candidate, score, or target property"),
    (653, "intersection-tournament", "query the sealed census and rank only typed commuting relations"),
    (654, "reflective-r8", "install proved adapters and externally obligated candidate routes"),
    (655, "promotion-review", "promote scoped theorems, attack every boundary, and independently reconstruct controls"),
    (656, "publication", "publish Theory/Ledger/Atlas 45 and the living/capstone integration"),
))


@dataclass(frozen=True, slots=True)
class SearchGrammar:
    coefficient_moduli: tuple[int, int]
    proof_ranks: tuple[int, int]
    proof_entry_bound: int
    XA_moduli: tuple[int, int]
    XA_actions: str
    lattice_rank: int
    lattice_diagonal_bound: int
    lattice_off_diagonal_bound: int
    algebraic_fields: tuple[int, ...]
    algebraic_degrees: tuple[int, int]
    tower_primes: tuple[int, ...]
    tower_depths: tuple[int, int]
    transfer_orders: tuple[int, int]
    transfer_kernel_alphabet: tuple[int, ...]
    quotients_before_observation: tuple[str, ...]
    candidate: None
    score: None
    target_property: None


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    grammar: SearchGrammar
    full_XA_action_claimed: bool
    canonical_weight_claimed: bool
    ramification_divisor_claimed: bool
    arithmetic_classifier_claimed: bool
    analytic_measure_claimed: bool
    transfer_dynamics_claimed: bool
    reflective_self_certification_allowed: bool
    old_work_replays: int
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    grammar = SearchGrammar(
        coefficient_moduli=(2, 12),
        proof_ranks=(1, 2),
        proof_entry_bound=2,
        XA_moduli=(2, 16),
        XA_actions="all affine actions induced by declared source and target units on the rank-one pinch residue; topological completeness withheld",
        lattice_rank=2,
        lattice_diagonal_bound=8,
        lattice_off_diagonal_bound=4,
        algebraic_fields=(2, 3, 5, 7),
        algebraic_degrees=(2, 8),
        tower_primes=(2, 3),
        tower_depths=(1, 5),
        transfer_orders=(2, 12),
        transfer_kernel_alphabet=(-1, 0, 1),
        quotients_before_observation=(
            "literal equality in the census",
            "certified actions retained as groupoid annotations",
            "no unknown topological or algebraic quotient silently applied",
        ),
        candidate=None,
        score=None,
        target_property=None,
    )
    checks = (
        len(SOURCE_PINS) == 6,
        len(GATES) == 23,
        tuple(row.number for row in WORKS) == tuple(range(642, 657)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
        grammar.candidate is grammar.score is grammar.target_property is None,
        grammar.coefficient_moduli == (2, 12),
        grammar.tower_primes == (2, 3),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        root_commit=ROOT_COMMIT,
        source_pins=SOURCE_PINS,
        gates=GATES,
        works=WORKS,
        grammar=grammar,
        full_XA_action_claimed=False,
        canonical_weight_claimed=False,
        ramification_divisor_claimed=False,
        arithmetic_classifier_claimed=False,
        analytic_measure_claimed=False,
        transfer_dynamics_claimed=False,
        reflective_self_certification_allowed=False,
        old_work_replays=0,
        permanent_dead_ends=0,
        failures=sum(not check for check in checks),
        conclusion=(
            "search-the-components-inertia-deformation-and-duality-of-"
            "residual-action-groupoids-before-asking-for-absolute-observers-"
            "canonical-weights-ramification-arithmetic-reflection-or-transfer-"
            "traces-and-require-external-mathematics-for-every-promotion"
        ),
        digest="",
    ))


def self_check(freeze_digest=True):
    report = build_report()
    checks = (
        report.identifier == IDENTIFIER,
        report.root_commit == ROOT_COMMIT,
        report.failures == 0,
        tuple(row.number for row in report.works) == tuple(range(642, 657)),
        report.grammar.candidate is report.grammar.score is report.grammar.target_property is None,
        not report.full_XA_action_claimed,
        not report.canonical_weight_claimed,
        not report.ramification_divisor_claimed,
        not report.arithmetic_classifier_claimed,
        not report.analytic_measure_claimed,
        not report.transfer_dynamics_claimed,
        not report.reflective_self_certification_allowed,
        report.old_work_replays == 0,
        report.permanent_dead_ends == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 642 residual-groupoid duality charter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(self_check(False)), indent=2, sort_keys=True))
