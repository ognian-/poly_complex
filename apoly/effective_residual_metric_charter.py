"""Work 672: charter for the effective--residual metric-fold campaign.

The charter freezes source categories, bounded fixture grammars, hostile
controls, and proof gates before asking which constructions meet them.  A
metric quotient is not presumed conservative.  The campaign instead tests
whether effective geometry, residual fibre geometry, and attachment data can
form a compositional conservative package in explicitly declared sectors.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work672-effective-residual-metric-charter/v1"
ARCHIVE_PATH = "evidence/effective-residual-metric-charter-v1.json"
EXPECTED_REPORT_DIGEST = "105dfd815be8c4fb09b7c63733ac98d586ec6f023eaa9918150f6df8d7201149"
ROOT_COMMIT = "981a0a29e6a016ba233c280a42147f3beedc0e13"
SOURCE_PINS = (
    ("work-671.md", "314925debf9e9cbd3077b9983cfdcc1e7abf41f17d3271976f02103c121a1543"),
    ("theory-46.md", "2966cf2f018ecf00a9acec07bd5d69a026d8c741e33a3f498beec0f549926e4b"),
    ("theorem-ledger-46.json", "71610f06ca90d9e761460050c0789bbf55bf5ad3e2f08ea116a7660fffbb6169"),
    ("residual-transfer-representation-atlas.md", "008c27009fb8cde211a4292afe21eae557bf73fd042963c2f316a26dc974c9c9"),
    ("work-164.md", "edf54a88f1efb32e5c75e5aa49f34554f43e18240e9d949dbfcd5e7345c2aa84"),
    ("work-8.md", "d184ea045c01c19876c05969f32df5cd3f9a2465b4f523e611abb03b86fb4012"),
    ("work-616.md", "dc77289557da0a25f5a6b679f944732c5e6e94ed0e89a9aeb89b21282ba6c599"),
    ("theory-43.md", "1c88bbe6a9bb9fd2a8b51bc642bdd6b1807ae2df4a93088db516d00a1d1d321f"),
    ("theory-44.md", "d628505466de1751f0a24a7326345129c346c7e0245d93f77efaa37825a027e5"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/1102.2950",
    "https://arxiv.org/abs/1708.01545",
    "https://cs.nyu.edu/~mohri/pub/jalc.pdf",
    "https://www.cs.ucdavis.edu/~green/papers/pods07.pdf",
    "https://arxiv.org/abs/2608.22453",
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
    ("typed-fold", "declare source, target, release map, observer, and equivalence notion", "call every surjection a metric quotient"),
    ("marked-fibres", "retain the actual fibre partition or a proved conservative quotient of it", "retain only fibre cardinalities"),
    ("metric-kernel", "record the complete labelled distance kernel before scalarization", "replace it silently by a multiset"),
    ("scalar-observer", "state min, max, average, energy, or another declared scalarization", "speak of the quotient metric without its observer"),
    ("path-closure", "prove metric axioms after the declared closure", "assume minimum fibre separation is a metric"),
    ("provenance", "retain witnesses through alternative and sequential composition", "store only the winning scalar"),
    ("zero-cycle", "bound paths or use a completed provenance object when zero cycles occur", "sum infinitely many witnesses as a finite set"),
    ("conservativity", "give an explicit reconstruction or reflection theorem in the declared category", "call a package conservative because it is richer"),
    ("non-tautology", "identify a smaller sufficient package or label the full kernel baseline as tautological", "rename the source as a residual"),
    ("positive-form", "prove positivity and block invertibility before ordinary Schur elimination", "invert a singular principal block"),
    ("energy-identity", "derive the completed-square identity exactly", "infer distortion from matching dimensions"),
    ("splitting-gauge", "track how coupling changes under a new section or splitting", "call block coordinates intrinsic"),
    ("nested-elimination", "compare one-step and staged elimination on identical retained coordinates", "infer associativity from notation"),
    ("base-change", "state the pullback or compatibility hypothesis for fold squares", "move effective metrics across arbitrary commutative squares"),
    ("singular-range", "retain harmonic kernel and verify the generalized-complement range condition", "use a pseudoinverse without checking range"),
    ("cellular-boundary", "declare retained and interior cells and their incidence", "treat a matrix partition as a geometric boundary"),
    ("boundary-response", "prove equality of minimized interior energy and the effective boundary form", "equate homology preservation with metric preservation"),
    ("Morse-comparison", "compare live Schur transfer with cellular or algebraic Morse reduction", "reuse an original rather than updated operator"),
    ("presentation-metric", "distinguish transported metrics from standard unit-cell metrics", "make unit Hodge spectrum intrinsic"),
    ("factorization-fibre", "retain a marked integral realization orbit or prove a smaller separator", "infer an integral orbit from a real Gram matrix"),
    ("arithmetic-action", "declare the left/right integral equivalence group on factors", "mix orthogonal, unimodular, and signed-permutation orbits"),
    ("local-Euclidean", "verify every local Gram is realizable before using angles or volumes", "derive Euclidean angles from an arbitrary metric triple"),
    ("transport", "give reversible edge transport and its metric compatibility equation", "call a chosen section a connection"),
    ("holonomy", "compute ordered transport around a supplied closed cell boundary", "call open-path mismatch curvature"),
    ("curvature", "state normalization, gauge law, and dimensional support", "rename triangle slack as curvature"),
    ("orbital-compression", "prove the metric kernel is constant on declared diagonal orbits", "compress by symmetry inferred from equal counts"),
    ("object-per-dimension", "type metric objects, couplings, and coherences by cellular degree", "identify formal defect order with cell dimension"),
    ("lineage-adapter", "give an exact functor, reconstruction, or explicit obstruction per lineage", "promote shared vocabulary"),
    ("candidate-free", "seal literal fixtures before intersection properties or ranking", "seed only examples expected to work"),
    ("reflection", "use reflection to expose routes while leaving proofs external", "let reflective visibility certify a theorem"),
    ("negative-controls", "include collisions, singular blocks, phantom shortcuts, and non-flat transport", "test only exact cases"),
    ("publication", "publish theorem scope, counterexamples, and reopenings together", "freeze failed bounded searches as impossibility"),
))


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (672, "charter", "freeze categories, fixture grammars, hostile controls, and proof gates"),
    (673, "finite-metric-correspondence", "construct the conservative labelled fibre-pair metric kernel and lossy quotient observer"),
    (674, "metric-provenance", "lift shortest paths to witness-retaining semiring transfer and test nested composition"),
    (675, "quadratic-residual-fold", "prove positive block reconstruction and exact energy decomposition"),
    (676, "nested-Schur", "prove staged elimination, splitting gauge, and scoped base-change laws"),
    (677, "singular-harmonic", "extend to positive-semidefinite forms while retaining harmonic and range defects"),
    (678, "polyhedral-response", "join cellular Laplacians, Morse elimination, boundary response, and transported Hodge metrics"),
    (679, "local-metric-geometry", "probe local Gram reconstruction, angles, volumes, and subdivision distortion"),
    (680, "factorization-fibres", "classify bounded Gram collisions and test marked arithmetic residual packages"),
    (681, "metric-holonomy", "construct metric-compatible lifts and test face holonomy versus scalar path excess"),
    (682, "orbital-derived-metrics", "compress invariant kernels and type metric residuals by dimension"),
    (683, "lineage-adapters", "test exact adapters to poly, fold, factorization, ETP, EML, path, and reflection"),
    (684, "sealed-census", "seal candidate-free families before cross-family metric-fold queries"),
    (685, "review-cleanroom", "query, attack, and independently reconstruct every proposed theorem part"),
    (686, "publication", "publish Theory, Ledger, Atlas 47 and the living/capstone integration"),
))


@dataclass(frozen=True, slots=True)
class Layer:
    name: str
    statement_to_test: str
    obstruction_control: str


LAYERS = tuple(Layer(*row) for row in (
    ("M0-typed", "metric carrier, fold, observer, and equivalence are declared", "untyped quotient geometry"),
    ("M1-kernel", "marked fibre-pair kernels reconstruct the finite source metric", "unlabelled distance histogram"),
    ("M2-effective", "a declared scalarization gives an effective metric or a typed failure", "minimum separation triangle failure"),
    ("M3-provenance", "path witnesses compose before metric valuation", "winner-only shortest distance"),
    ("M4-quadratic", "effective, vertical, and coupling data reconstruct a positive form", "Schur complement alone"),
    ("M5-compositional", "nested folds agree with one-step elimination under explicit hypotheses", "incompatible retained blocks"),
    ("M6-singular", "harmonic and range data delimit generalized elimination", "unchecked pseudoinverse"),
    ("M7-polyhedral", "effective operators preserve declared boundary energy response", "homology-only comparison"),
    ("M8-realization", "metric data plus marked arithmetic fibre reflects a declared factor orbit", "fixed-Gram collision"),
    ("M9-holonomy", "metric-compatible edge transports yield gauge-controlled closed-face defect", "triangle slack called curvature"),
    ("M10-derived", "orbital and degreewise packages preserve incidence and higher coherence", "independent degreewise metrics"),
    ("M11-lineage", "each imported lineage has a typed adapter or explicit obstruction", "analogy without construction"),
))


@dataclass(frozen=True, slots=True)
class Grammar:
    finite_metric_point_counts: tuple[int, int]
    finite_metric_coordinate_bound: int
    quotient_block_counts: tuple[int, int]
    graph_vertex_counts: tuple[int, int]
    graph_edge_weight_bound: int
    positive_form_dimensions: tuple[int, int]
    positive_form_entry_bound: int
    factor_shapes: tuple[tuple[int, int], ...]
    factor_entry_alphabet: tuple[int, ...]
    symmetry_controls: tuple[str, ...]
    local_cell_controls: tuple[str, ...]
    lineages: tuple[str, ...]
    candidate: None
    score: None
    target_property: None


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    external_references: tuple[str, ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    layers: tuple[Layer, ...]
    grammar: Grammar
    ordinary_metric_descent_assumed: bool
    full_kernel_called_nontrivial_compression: bool
    universal_curvature_claimed: bool
    canonical_factorization_claimed: bool
    unchecked_pseudoinverse_allowed: bool
    reflective_self_certification_allowed: bool
    historical_work_replays: int
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 672 source pin changed: {path}")
    grammar = Grammar(
        finite_metric_point_counts=(3, 8),
        finite_metric_coordinate_bound=16,
        quotient_block_counts=(1, 5),
        graph_vertex_counts=(3, 8),
        graph_edge_weight_bound=9,
        positive_form_dimensions=(2, 7),
        positive_form_entry_bound=6,
        factor_shapes=((1, 2), (2, 2), (2, 3), (3, 3), (3, 4)),
        factor_entry_alphabet=(-3, -2, -1, 0, 1, 2, 3),
        symmetry_controls=("trivial", "C2", "C3", "C4", "Klein-four"),
        local_cell_controls=("interval", "triangle", "quadrilateral", "tetrahedron-boundary", "two-triangle-disk"),
        lineages=("poly", "fold", "factorization", "object-per-dimension", "ETP", "EML", "path", "reflection"),
        candidate=None,
        score=None,
        target_property=None,
    )
    checks = (
        len(GATES) == 32,
        tuple(item.number for item in WORKS) == tuple(range(672, 687)),
        len({item.name for item in WORKS}) == 15,
        len(LAYERS) == 12,
        tuple(item.name.split("-", 1)[0] for item in LAYERS) == tuple(f"M{i}" for i in range(12)),
        grammar.candidate is grammar.score is grammar.target_property is None,
        len(grammar.lineages) == 8,
        len(EXTERNAL_REFERENCES) == 5,
        all(gate.required_evidence and gate.forbidden_shortcut for gate in GATES),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        root_commit=ROOT_COMMIT,
        source_pins=SOURCE_PINS,
        external_references=EXTERNAL_REFERENCES,
        gates=GATES,
        works=WORKS,
        layers=LAYERS,
        grammar=grammar,
        ordinary_metric_descent_assumed=False,
        full_kernel_called_nontrivial_compression=False,
        universal_curvature_claimed=False,
        canonical_factorization_claimed=False,
        unchecked_pseudoinverse_allowed=False,
        reflective_self_certification_allowed=False,
        historical_work_replays=0,
        permanent_dead_ends=0,
        failures=sum(not check for check in checks),
        conclusion=(
            "test-whether-effective-geometry-residual-fibre-geometry-and-"
            "attachment-data-form-conservative-compositional-folds-in-"
            "declared-sectors-without-renaming-the-source-as-the-residual"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "source_pins_exact": True,
        "fifteen_works": len(report.works) == 15,
        "twelve_layers": len(report.layers) == 12,
        "thirty_two_gates": len(report.gates) == 32,
        "candidate_free": report.grammar.candidate is None,
        "no_metric_descent_assumption": not report.ordinary_metric_descent_assumed,
        "full_kernel_baseline_labelled_tautological": not report.full_kernel_called_nontrivial_compression,
        "no_universal_curvature": not report.universal_curvature_claimed,
        "no_canonical_factorization": not report.canonical_factorization_claimed,
        "no_unchecked_pseudoinverse": not report.unchecked_pseudoinverse_allowed,
        "no_reflective_self_certification": not report.reflective_self_certification_allowed,
        "no_historical_replays": report.historical_work_replays == 0,
        "no_permanent_dead_ends": report.permanent_dead_ends == 0,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest: bool = True, check_committed: bool = True) -> Report:
    report = build_report()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        len(report.gates) == 32,
        len(report.works) == 15,
        len(report.layers) == 12,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 672 effective--residual metric charter")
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
