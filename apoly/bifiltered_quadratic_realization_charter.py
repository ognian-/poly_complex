"""Work 580: charter for the bifiltered quadratic-realization campaign.

The campaign refines coefficient thickness in two directions and promotes no
quadratic homotopy claim before an actual cellular realization is supplied.
Search remains a conjecture generator; exact mathematics remains external.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work580-bifiltered-quadratic-realization-charter/v1"
EXPECTED_REPORT_DIGEST = "368f8aae089db0fe2f53f1d884e916716d4798b8393c47fe00a528ff032cffef"
ROOT_COMMIT = "4dac0956a3a000465410a02be41e0e6e6a468f2a"
SOURCE_PINS = (
    ("work-579.md", "47bc6d0d0b1a058efc0241e351c72585748181db8c9a11bacc7b6d0cae22fc73"),
    ("theory-40.md", "12752b1be82da0f51657994e70446b2e13dc81b73a433703a23b8baec274ea78"),
    ("theorem-ledger-40.json", "7d7ffcddd27f7ae6aa135d735ec0c5117390b5acf70076f34ec31f00eb8544e3"),
    ("higher-jet-homological-sieve-atlas.md", "b2540183a9c18e36239ed7a21de98029e85960f4bd771ede5ea985795990b429"),
    ("apoly/higher_jet_sieve_capstone.py", "e6da9c96fd681de5a308f6f19f4dc5977f336fb0f9788f3fed8c2c785f21563a"),
    ("typed-complex.md", "503f7bdc42ad6d47e876b77a86ddd833c2d616ea0d0f91b5c618ba180e25311e"),
    ("operation-fold-geometry.md", "97ef7b8098b732c6ea2d6d7b3c64095b9bbca690b047ed71681aad3f63a43311"),
)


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    forbidden_shortcut: str


GATES = (
    Gate("bifiltration", "p-adic depth b and q-adic depth k are separate typed coordinates", "collapse coefficient thickness to a mod-p q-profile"),
    Gate("derived", "ordinary quotient, Tor degrees, and both transition directions are recorded separately", "infer nonflat derived data from H0 alone outside the proved block category"),
    Gate("candidate-free", "prime, exponent colours, block bounds, and within-colour symmetries are frozen before enumeration", "seed the switched partitions"),
    Gate("mixed-coupling", "the selected pair agrees under every declared marginal observer and differs under a mixed bidepth", "select a pair already separated by its underlying group"),
    Gate("reconstruction", "mixed finite differences prove reflection only for split rectangular blocks", "classify arbitrary finite Laurent modules"),
    Gate("unbounded-delay", "a parametric family tests every claimed finite horizon", "infer global completeness from a bounded census"),
    Gate("nonsplit-boundary", "a candidate-free matrix census isolates an extension invariant invisible to scalar profiles", "call a rectangular theorem false outside its hypotheses"),
    Gate("transition", "normalized Bockstein/connecting maps are retained up to similarity", "replace a map by its rank or endpoint dimensions"),
    Gate("quadratic", "Gamma is computed with coefficient exponent and deck action retained in each characteristic", "call quadratic depth transport monotone"),
    Gate("realization", "attaching maps, universal-cover chains, H4/H3 vanishing, and Whitehead hypotheses are discharged", "identify an algebraic Gamma calculation with pi3 conditionally"),
    Gate("lineages", "every poly/fold/ETP/EML/systems/factor/topology adapter has a loss contract", "declare one common ontology"),
    Gate("reflection", "positive reflection, constructor stability, and realization claims each have external obligations", "let the reflective archive certify itself"),
    Gate("attacks", "arithmetic, quotient, extension, Gamma, cellular, and scope mutations are hostile-tested", "count expected rejection as theorem evidence"),
    Gate("clean-room", "a dependency-free checker reconstructs the decisive searches and formulas", "import or execute campaign builders"),
    Gate("publication", "only attacked scoped results enter Theory/Ledger/Atlas 41", "freeze a failed model as a permanent dead end"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (580, "charter", "freeze the bifiltered grammar, observers, realization gate, and campaign boundaries"),
    (581, "exact-bikernel", "compute rectangular p/q quotients, derived homology, and directed transitions exactly"),
    (582, "marginal-controls", "separate p-only, q-only, mixed, derived, and transition observers"),
    (583, "rectangular-census", "enumerate exponent-coloured split blocks modulo declared symmetries without a candidate"),
    (584, "coupling-tournament", "select an unseeded marginal collision by a property-only mixed-depth rule"),
    (585, "coupling-theorem", "prove the selected nonisomorphism and exact mixed-depth witnesses"),
    (586, "mobius-reconstruction", "prove bounded rectangular reconstruction and arbitrary delayed switched families"),
    (587, "extension-census", "enumerate normalized square-zero extension operators modulo similarity"),
    (588, "extension-theorem", "prove scalar-profile collision and connecting-map separation for the nonsplit pair"),
    (589, "quadratic-resonance", "compute Gamma depth transport across coefficient exponents and characteristics"),
    (590, "cellular-realization", "construct finite CW realizations and discharge the Whitehead pi3 gate where valid"),
    (591, "lineage-intersection", "transport the results across all unified lineages with explicit losses"),
    (592, "reflective-r4", "add proof-carrying mixed reconstruction, transition, and realization contracts"),
    (593, "promotion", "state the scoped bifiltered quadratic-realization theorem family"),
    (594, "attacks", "probe arithmetic, search, extension, Gamma, realization, and ontology boundaries"),
    (595, "clean-room", "independently reconstruct the finite discoveries and decisive exact calculations"),
    (596, "publication", "publish Theory/Ledger/Atlas 41 and a read-only capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    ring: str
    rectangular_block: str
    bifiltered_observer: str
    discovery_prime: int
    coefficient_depth_colours: tuple[int, ...]
    q_length_bound: int
    blocks_per_depth: int
    total_q_length_per_depth: int
    Gamma_control_characteristics: tuple[int, ...]
    candidate_seeded: bool
    marginal_survival_proves_equivalence: bool
    pi3_before_realization_allowed: bool
    common_ontology_claimed: bool
    permanent_dead_ends: int
    predecessor_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCE_PINS) == 7,
        len(GATES) == 15,
        tuple(row.number for row in WORKS) == tuple(range(580, 597)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, WORKS,
        "R=Z[z,z^-1], q=z-1",
        "C_(p,a,m)=R/(p^a,q^m)",
        "h_M(b,k)=log_p |M/(p^b M+q^k M)|",
        3, (1, 2), 5, 2, 6, (2, 3, 5),
        False, False, False, False, 0, 0, sum(not check for check in checks),
        "the-campaign-will-use-a-two-coordinate-formal-sieve-to-discover-hidden-p-adic-q-adic-coupling-prove-its-exact-split-boundary-expose-nonsplit-connecting-data-compute-characteristic-sensitive-quadratic-transport-and-require-an-actual-cellular-realization-before-promoting-pi3",
        "",
    ))


def self_check(freeze_digest=True):
    report = build_report()
    checks = (
        report.identifier == IDENTIFIER,
        report.root_commit == ROOT_COMMIT,
        report.failures == 0,
        tuple(row.number for row in report.works) == tuple(range(580, 597)),
        not report.candidate_seeded,
        not report.marginal_survival_proves_equivalence,
        not report.pi3_before_realization_allowed,
        not report.common_ontology_claimed,
        report.permanent_dead_ends == report.predecessor_files_mutated == 0,
        report.digest == _digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 580 bifiltered quadratic-realization charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
