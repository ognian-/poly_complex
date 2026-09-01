"""Work 657: charter for the residual-transfer representation campaign.

The campaign asks for a representation theorem in successively larger typed
sectors.  It does not assume that every residual object carries a preferred
kernel, pairing, measure, or dynamics.  Bounded grammars and hostile controls
are fixed before any cross-lineage property query.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work657-residual-transfer-representation-charter/v1"
ARCHIVE_PATH = "evidence/residual-transfer-representation-charter-v1.json"
EXPECTED_REPORT_DIGEST = "6105195fd583dafed83d5419ed8df6c31cd0de23438b2a0176eb9b63a0451688"
ROOT_COMMIT = "a8e2304d9444f15b36333dae91ec97c3494bcfbe"
SOURCE_PINS = (
    ("work-656.md", "62f51e60f67d9f82ce96147f13280cbc25e8dca0408583c80e7f1182b74c5b53"),
    ("theory-45.md", "edc441236ec02528690630f99728d68948d2101c9a0dc7baa5ac2184e725071e"),
    ("theorem-ledger-45.json", "855aaa7ff4d6ac59c92dfdf70ce41969670abe7e415717c2672475a171118ea5"),
    ("residual-groupoid-duality-atlas.md", "586572e861385f43ae7dc8d639c492cbe9fceb0b4886a3b67cd63c06da325589"),
    ("apoly/residual_duality_campaign_capstone.py", "869a82b94f5f3153dc1f10b0ebffa59f10bd2bd7e428804c2e4d03533a785e65"),
    ("evidence/residual-duality-campaign-capstone-v1.json", "c639507262ea819673c82d3430e8f1331ac5db494950bbc228a0cd1fa789af4b"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/1811.02017",
    "https://arxiv.org/abs/0908.4305",
    "https://arxiv.org/abs/0806.1832",
    "https://arxiv.org/abs/1311.3701",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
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
    ("declared-sector", "state the objects, coefficients, maps, and observables on which universality is claimed", "say universal without a category"),
    ("linearity", "prove the proposed transfer is linear on the declared observable module", "extend a linear theorem to nonlinear dynamics"),
    ("action", "supply and certify the residual symmetry action", "infer an action from a group cardinality"),
    ("equivariance", "check commutation with every declared symmetry generator", "call an arbitrary matrix a convolution"),
    ("kernel-extraction", "recover the kernel from the operator by an intrinsic test vector or torsor relation", "choose a coordinate row silently"),
    ("uniqueness", "prove two kernels with the same operator coincide", "infer uniqueness from bounded enumeration"),
    ("torsor", "formulate the commutant without a chosen origin and record the automorphism group", "identify a nonabelian torsor canonically with its acting group"),
    ("dual-object", "construct the character dual as a distinct typed object", "identify A with its dual because their cardinalities agree"),
    ("pairing", "derive a perfect pairing from source data before internal spectral indexing", "make self-duality automatic"),
    ("quadratic-selection", "derive the distinguished phase from a quadratic refinement", "promote every convolution kernel as intrinsic"),
    ("measure", "declare counting, groupoid, or Haar normalization and prove compatibility", "hide normalization in a matrix convention"),
    ("weighted-correspondence", "give both legs, weights, and finite-fibre hypotheses", "call a relation a push-pull map without multiplicities"),
    ("linearization", "derive matrix coefficients from weighted fibres", "assert every span realizes arbitrary signed or complex weights"),
    ("composition", "compare composite spans with convolution by an explicit fibre product", "infer functoriality from matching dimensions"),
    ("base-change", "verify the declared pullback square and Beck--Chevalley equality", "apply base change to a non-cartesian square"),
    ("fold", "derive nested pushforward from finite Fubini", "equate all folds with integration"),
    ("groupoid", "retain arrows, components, and automorphisms in convolution", "replace an action groupoid by its orbit set"),
    ("inertia-normalization", "derive inverse-automorphism weights or state the unweighted alternative", "mix groupoid mass with ordinary counting"),
    ("Morita", "compare equivalent presentations by an explicit bimodule or equivalence", "demand literal algebra isomorphism"),
    ("nonabelian", "replace scalar characters by irreducible matrix blocks", "treat failure of scalar diagonalization as failure of transfer"),
    ("profinite", "construct a cofiltered system and compatible finite kernels", "call unrelated finite operators a limit"),
    ("continuity", "state cylinder/local-constant, bounded, measure, or distribution topology", "claim all continuous operators from finite-level tests"),
    ("derived", "prove degreewise transfers commute with differentials", "put unrelated operators in each dimension"),
    ("coefficient-change", "verify transfer naturality with reduction and the Bockstein", "infer integral compatibility from one field"),
    ("lineage-adapter", "give a typed functor or explicit obstruction for each imported lineage", "promote shared vocabulary"),
    ("candidate-free", "seal literal families before asking which satisfy universality layers", "seed successful examples as targets"),
    ("reflection", "expose candidate factorizations while retaining independent proof obligations", "let the search certify universality"),
    ("publication", "publish positive layers, countermodels, and reopenings together", "freeze an untested extension as impossible"),
))


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (657, "charter", "freeze the universality ladder, grammars, hostile controls, and proof boundaries"),
    (658, "regular-commutant", "prove unique convolution representation for finite regular actions"),
    (659, "torsor-transfer", "construct the basepoint-free torsor commutant and isolate the nonabelian twist"),
    (660, "Fourier-representation", "separate canonical dual diagonalization from source self-duality and quadratic selection"),
    (661, "weighted-correspondences", "linearize decorated spans and classify the represented matrix operators"),
    (662, "fold-base-change", "prove composition, Fubini, Beck--Chevalley, trace, and nested-fold laws"),
    (663, "groupoid-convolution", "retain inertia and test presentation-independent finite groupoid transfer"),
    (664, "nonabelian-blocks", "replace scalar spectra by irreducible blocks and expose the exact abelian boundary"),
    (665, "profinite-completion", "lift compatible kernels and Haar transfer to cylinder observables"),
    (666, "derived-transfer", "construct object-per-dimension chain transfers and coefficient/Bockstein naturality"),
    (667, "poly-XA-adapters", "test operator intrinsicness on attaching-lift torsors despite point-observer no-go results"),
    (668, "arithmetic-adapters", "place quadratic and factorization correspondences inside the transfer algebra"),
    (669, "analytic-adapters", "test EML monodromy, finite path, and externally gated dynamics correspondences"),
    (670, "sealed-intersection-review", "seal the census, query universality layers, attack, and clean-room reconstruct"),
    (671, "publication", "publish Theory/Ledger/Atlas 46 and the living/capstone integration"),
))


@dataclass(frozen=True, slots=True)
class Grammar:
    cyclic_orders: tuple[int, int]
    finite_abelian_order_bound: int
    coefficient_alphabet: tuple[int, ...]
    span_object_sizes: tuple[int, int]
    span_weight_alphabet: tuple[int, ...]
    nonabelian_controls: tuple[str, ...]
    action_groupoid_controls: tuple[str, ...]
    tower_primes: tuple[int, ...]
    tower_depths: tuple[int, int]
    derived_moduli: tuple[int, int]
    derived_ranks: tuple[int, int]
    lineages: tuple[str, ...]
    candidate: None
    score: None
    target_property: None
    universal_label: None


@dataclass(frozen=True, slots=True)
class UniversalityLayer:
    name: str
    statement_to_test: str
    obstruction_control: str


LAYERS = tuple(UniversalityLayer(*row) for row in (
    ("U0-typed", "the transfer sector and observable category are explicit", "an untyped claim of universality"),
    ("U1-representation", "equivariant endomorphisms are uniquely represented by kernels", "a non-equivariant operator"),
    ("U2-spectral", "abelian convolution is canonically diagonal on the separate dual object", "a nonabelian scalar spectrum"),
    ("U3-internal", "source perfect pairing internalizes the dual index", "a bare finite abelian group"),
    ("U4-correspondence", "weighted spans linearize functorially and compose by fibre product", "missing weights or non-cartesian composition"),
    ("U5-groupoid", "inertia-aware transfer is invariant under the declared equivalence notion", "orbit-set collapse"),
    ("U6-limit", "compatible finite transfer defines the cylinder/profinite operator", "an incompatible kernel tower"),
    ("U7-derived", "degreewise transfer is a chain map natural under coefficient change", "operators not commuting with the differential"),
    ("U8-lineage", "a lineage factors through a proved layer by a typed adapter", "analogy without a functor"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    external_references: tuple[str, ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    grammar: Grammar
    layers: tuple[UniversalityLayer, ...]
    global_universality_claimed: bool
    universal_self_duality_claimed: bool
    preferred_kernel_claimed: bool
    all_continuous_operators_claimed: bool
    nonlinear_dynamics_claimed: bool
    reflective_self_certification_allowed: bool
    old_work_replays: int
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 657 source pin changed: {path}")
    grammar = Grammar(
        cyclic_orders=(2, 16),
        finite_abelian_order_bound=32,
        coefficient_alphabet=(-2, -1, 0, 1, 2),
        span_object_sizes=(0, 5),
        span_weight_alphabet=(-2, -1, 0, 1, 2),
        nonabelian_controls=("S3", "D8", "Q8"),
        action_groupoid_controls=("free", "transitive-nonfree", "multiple-orbit", "ineffective"),
        tower_primes=(2, 3),
        tower_depths=(1, 6),
        derived_moduli=(2, 12),
        derived_ranks=(1, 2),
        lineages=("poly", "XA", "ETP", "EML", "fold", "factorization", "object-per-dimension", "path", "dynamics"),
        candidate=None,
        score=None,
        target_property=None,
        universal_label=None,
    )
    checks = (
        len(GATES) == 28,
        tuple(row.number for row in WORKS) == tuple(range(657, 672)),
        len({row.name for row in WORKS}) == 15,
        tuple(row.name for row in LAYERS) == tuple(f"U{i}-{name}" for i, name in enumerate((
            "typed", "representation", "spectral", "internal", "correspondence", "groupoid", "limit", "derived", "lineage",
        ))),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
        grammar.candidate is grammar.score is grammar.target_property is grammar.universal_label is None,
        grammar.finite_abelian_order_bound == 32,
        grammar.nonabelian_controls == ("S3", "D8", "Q8"),
        len(EXTERNAL_REFERENCES) == 4,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        root_commit=ROOT_COMMIT,
        source_pins=SOURCE_PINS,
        external_references=EXTERNAL_REFERENCES,
        gates=GATES,
        works=WORKS,
        grammar=grammar,
        layers=LAYERS,
        global_universality_claimed=False,
        universal_self_duality_claimed=False,
        preferred_kernel_claimed=False,
        all_continuous_operators_claimed=False,
        nonlinear_dynamics_claimed=False,
        reflective_self_certification_allowed=False,
        old_work_replays=0,
        permanent_dead_ends=0,
        failures=sum(not check for check in checks),
        conclusion=(
            "test-universality-as-a-layered-representation-property-of-"
            "equivariant-linear-transfer-and-record-the-first-obstruction-"
            "without-making-pairings-kernels-measures-or-dynamics-automatic"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": {
            "source_pins_exact": True,
            "fifteen_works": len(report.works) == 15,
            "nine_layers": len(report.layers) == 9,
            "twenty_eight_gates": len(report.gates) == 28,
            "candidate_free": report.grammar.candidate is None,
            "no_global_universality_predeclared": not report.global_universality_claimed,
            "no_self_duality_predeclared": not report.universal_self_duality_claimed,
            "no_preferred_kernel_predeclared": not report.preferred_kernel_claimed,
            "no_all_continuous_claim": not report.all_continuous_operators_claimed,
            "no_nonlinear_claim": not report.nonlinear_dynamics_claimed,
            "no_reflective_self_certification": not report.reflective_self_certification_allowed,
            "no_replays": report.old_work_replays == 0,
            "no_permanent_dead_ends": report.permanent_dead_ends == 0,
            "report_internal_checks": report.failures == 0,
        },
    }
    payload["check_count"] = len(payload["checks"])
    payload["passed"] = sum(payload["checks"].values())
    payload["failures"] = payload["check_count"] - payload["passed"]
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True) -> Report:
    report = build_report()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        len(report.gates) == 28,
        len(report.works) == 15,
        len(report.layers) == 9,
        not report.global_universality_claimed,
        not report.universal_self_duality_claimed,
        not report.preferred_kernel_claimed,
        not report.all_continuous_operators_claimed,
        not report.nonlinear_dynamics_claimed,
        not report.reflective_self_certification_allowed,
        report.old_work_replays == 0,
        report.permanent_dead_ends == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 657 residual-transfer representation charter")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
