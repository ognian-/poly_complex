"""Work 370: discovery charter for Derived Vanishing Adapter Coherence.

The charter reopens the eight-point natural-vanishing obstruction from
Theory 23, but does not assume that a direct Jacobian-algebra map is the
correct solution.  Direct Koszul, twisted de Rham, Brieskorn/Gauss--Manin,
matrix-factorization/cyclic, and explicit thimble routes compete.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work370-derived-vanishing-adapter-charter/v1"
EXPECTED_REPORT_DIGEST = "f33398d8002f6be6a4f2ab3c43a18d345ec901e713745f64ba2dea4fe1a1782f"
ROOT_COMMIT = "ff15c391f0e4f3176120dd702425778bfb5cce9f"
PINS = (
    ("theory-23.md", "6144e0bebfdf482659931d8b9ef8097a1a4113cf9af4ca1097e58692aac9c86c"),
    ("theorem-ledger-23.json", "d6bee998e30f46b2b9e24e42783d4b185c74dda0f2d10dbee1c0efc82707474c"),
    ("jacobian-trace-vanishing-atlas.md", "291e5684dc82c8b48143f5f83c5d61e51f63b16b3de14c510048a3e751a0381b"),
    ("apoly/jtv_campaign_capstone.py", "ea2c6b59281e92cd268ac32056aceb0bf82d7326c4729c8d0ea39a9177af9435"),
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
class CandidateMediator:
    identifier: str
    source_object: str
    target_object: str
    hoped_for_bridge: str
    decisive_positive: str
    decisive_falsifier: str
    preselected: bool


CANDIDATES = (
    CandidateMediator(
        "direct-koszul-vanishing",
        "finite Koszul/Jacobian complex",
        "cellular or sheaf-theoretic vanishing-cycle complex",
        "a literal comparison without completion or categorical detour",
        "coordinate-natural chain map and quasi-isomorphism on a nontrivial family",
        "only dimensions agree or the map depends on an untracked vanishing-path basis",
        False,
    ),
    CandidateMediator(
        "twisted-de-rham-v-filtration",
        "(Omega((u)), df-wedge + u*d) with its u/V filtrations",
        "formal microlocal vanishing cycles",
        "the missing map appears only after retaining the de Rham differential and filtration",
        "literal square-zero complexes plus a natural filtered derived comparison",
        "comparison exists only after forgetting monodromy, filtration, or pairing",
        False,
    ),
    CandidateMediator(
        "brieskorn-gauss-manin",
        "Brieskorn lattice inside the Gauss--Manin system",
        "vanishing cohomology local system",
        "period transport supplies the geometric realization of residue classes",
        "explicit connection, monodromy, and specialization maps compatible with residue",
        "a basis of periods exists but no coordinate-natural lattice map is supplied",
        False,
    ),
    CandidateMediator(
        "matrix-factorization-cyclic",
        "dg category of matrix factorizations and its Hochschild/cyclic complexes",
        "twisted de Rham and vanishing cohomology",
        "categorical periodicization retains both Jacobian and topological information",
        "bounded chain models whose HH, HP, pairings, and comparison maps commute",
        "only abstract category-level isomorphism is cited without a realizable adapter",
        False,
    ),
    CandidateMediator(
        "explicit-thimble-period",
        "Jacobian monomials and residue forms",
        "oriented thimbles or reduced fiber chains",
        "period integration directly produces a comparison matrix",
        "invertible monodromy-equivariant period matrices with tracked path/orientation torsors",
        "the apparent map changes under unrecorded root ordering or path choice",
        False,
    ),
    CandidateMediator(
        "canonical-derived-zigzag",
        "full Koszul/twisted/categorical adapter span",
        "vanishing cycles with monodromy",
        "no direct map is canonical, but the composite span is",
        "a natural zigzag with quasi-isomorphisms and coherent pairing/factorization squares",
        "the zigzag merely concatenates unrelated rank isomorphisms",
        False,
    ),
)


@dataclass(frozen=True, slots=True)
class LiteratureRoute:
    identifier: str
    primary_source: str
    supplied_bridge: str
    campaign_obligation: str


LITERATURE_ROUTES = (
    LiteratureRoute(
        "efimov-mf-cyclic",
        "arXiv:1212.2859",
        "HH of matrix factorizations to (Omega,df-wedge), and periodic cyclic homology to vanishing cohomology under Riemann--Hilbert",
        "instantiate finite chain models and record all completions and monodromy twists",
    ),
    LiteratureRoute(
        "shklyarov-higher-residue",
        "arXiv:1306.4878",
        "canonical matrix-factorization pairing to the higher residue pairing",
        "check normalization, parity, orientation, and bounded examples",
    ),
    LiteratureRoute(
        "sabbah-saito-microlocal",
        "arXiv:1212.0436",
        "formal microlocal twisted de Rham formula for vanishing cycles",
        "separate the classical theorem from finite evidence and expose its hypotheses",
    ),
    LiteratureRoute(
        "schefers-derived-v",
        "arXiv:2310.09979",
        "derived V-filtered equivalence between algebraic formal twisted de Rham and vanishing cycles",
        "identify which part can become a literal typed-complex adapter",
    ),
)


@dataclass(frozen=True, slots=True)
class Interface:
    name: str
    source: str
    target: str
    required_law: str
    retained_loss: str


INTERFACES = (
    Interface("jacobian-koszul", "Jacobian algebra", "df-wedge Koszul complex", "top cohomology is Jac(f) times a volume form", "chosen top form"),
    Interface("koszul-twisted", "(Omega,df-wedge)", "(Omega[[u]],df-wedge+u*d)", "the two differentials anticommute and total square is zero", "u-adic completion"),
    Interface("twisted-specialization", "u-adic twisted complex", "Jacobian/Koszul special fiber", "u=0 recovers df-wedge", "Gauss--Manin transport"),
    Interface("twisted-microlocal", "formal twisted de Rham", "vanishing-cycle object", "filtered derived comparison with monodromy", "analytic/RH realization"),
    Interface("brieskorn-lattice", "top forms modulo df-wedge dOmega", "Gauss--Manin system", "lattice injection and connection are explicit", "choice of coordinate t"),
    Interface("gauss-manin-vanishing", "flat cohomology bundle", "Milnor-fiber cohomology", "period transport realizes local-system monodromy", "vanishing paths and integral lattice"),
    Interface("mf-koszul", "matrix-factorization category", "Hochschild complex", "bounded model recovers df-wedge cohomology", "objects after Hochschild fold"),
    Interface("mf-cyclic", "mixed Hochschild complex", "periodic cyclic complex", "Connes differential supplies the u*d direction", "u-periodic completion"),
    Interface("cyclic-vanishing", "periodic cyclic complex", "vanishing cohomology", "Riemann--Hilbert comparison retains monodromy twist", "integral lattice"),
    Interface("residue-higher", "Grothendieck residue pairing", "higher residue pairing", "u=0 leading coefficient agrees", "higher u-coefficients"),
    Interface("higher-intersection", "higher residue/period pairing", "intersection or Seifert form", "normalization and monodromy relation are explicit", "orientation and parity signs"),
    Interface("ak-fourier", "A_k Jacobian monomials", "reduced chains on k+1 roots", "comparison is invertible and monodromy-equivariant", "root phase/path torsor"),
    Interface("coordinate", "right-equivalent germs", "transported adapters", "comparison square commutes", "Jacobian unit and volume orientation"),
    Interface("stabilization", "f", "f+q^2", "comparison respects suspension/Knorrer-type shift", "parity and sign shift"),
    Interface("thom-sebastiani", "f and g", "f+g", "tensor product comparison commutes", "Koszul signs and degree shift"),
    Interface("factorization", "composed or block relation", "intermediate adapter", "trace, determinant, and comparison retain the middle block", "flattened factor address"),
    Interface("systems-icis", "regular multi-equation system", "vanishing carrier", "complete-intersection boundary is declared", "arbitrary singular systems"),
    Interface("object-per-dimension", "df-wedge degree and de Rham degree", "genuine bicomplex", "horizontal/vertical anticommutation and total D_u^2=0", "geometric cell realization"),
    Interface("eml-jet", "local analytic chart", "twisted derivative data", "jet chain rule feeds df and d coherently", "global branches"),
    Interface("etp-proof", "comparison certificates", "proof boundary", "literal map/quasi-isomorphism signature", "native frozen admission"),
    Interface("adjacent-cubes", "JTV cube plus comparison faces", "higher coherence complex", "shared faces cancel with boundary squared zero", "four-cell filler"),
    Interface("wild-boundary", "positive-characteristic relation", "filtered shadow", "unsupported analytic steps remain absent", "actual l-adic nearby cycles"),
    Interface("symbolic", "indexed singularity schemas", "virtual comparisons", "maps and guards transform coefficientwise", "concrete bases and paths"),
)


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    model: str
    expected_signal: str
    rejects: str


FIXTURES = (
    Fixture("A1", "z^2", "one-dimensional comparison with sign/orientation", "dimension alone is a map"),
    Fixture("A2", "z^3", "two Fourier modes and cyclic monodromy", "ordered roots are canonical"),
    Fixture("A5", "z^6", "five nontrivial modes", "all basis maps are natural"),
    Fixture("fermat-23", "x^2+y^3", "Thom--Sebastiani tensor rank two", "rank proves tensor coherence"),
    Fixture("fermat-34", "x^3+y^4", "six-dimensional residue/period carrier", "diagonal syntax is intrinsic"),
    Fixture("fermat-57", "x^5+y^7", "twenty-four-dimensional symbolic comparison", "materialize every period"),
    Fixture("coordinate-twin", "z^(k+1) and (c z)^(k+1)", "Jacobian and vanishing transports commute with a tracked phase", "discard the scaling torsor"),
    Fixture("right-equivalent", "f and f after a triangular coordinate change", "determinant unit and volume form cancel", "raw monomial basis is invariant"),
    Fixture("stabilization", "f(x)+y^2", "suspension with parity/orientation shift", "unchanged chain degree"),
    Fixture("ts-pair", "x^a plus y^b", "tensor comparison recovers Fermat rank", "multiply only Euler numbers"),
    Fixture("morsification", "z^(k+1)-epsilon z", "critical points and thimbles retain monodromy", "paths are invisible"),
    Fixture("nonquasihomogeneous", "x^3+y^4+x^2 y^2", "finite Jacobian and nontrivial filtration", "weighted homogeneity is required everywhere"),
    Fixture("nonisolated", "x^2 y", "Jacobian quotient is not finite", "force Milnor promotion"),
    Fixture("bad-characteristic", "z^p in characteristic p", "complex analytic adapter rejected", "reuse exp/log or Milnor fiber"),
    Fixture("regular-icis", "two regular equations in three variables", "Koszul carrier retained with an ICIS boundary", "hypersurface theorem applies verbatim"),
    Fixture("nonregular-system", "(x^2,xy)", "positive Koszul H1 blocks promotion", "every system has vanishing cycles"),
    Fixture("pairing-sign", "reverse volume orientation", "residue/higher pairing transports", "pairing normalization is automatic"),
    Fixture("two-cube-extension", "attach comparison cube to Work-366 exterior", "literal shared-face cancellation", "one new cube fills a tesseract"),
    Fixture("eml-chart", "supplied characteristic-zero EML jet", "df and d agree with the chart chain rule", "EML supplies monodromy"),
    Fixture("trillion-ak", "k affine over a large index domain", "rank and spectral formulas remain virtual", "enumerate roots or periods"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    name: str
    target: str
    stop: str


PROBES = tuple(Probe(*row) for row in (
    (370, "charter", "freeze routes, fixtures, rubric, and stops", "preselect matrix factorizations"),
    (371, "explicit-Ak", "literal monodromy-equivariant Fourier/chain models", "hide root/path choices"),
    (372, "twisted-de-rham", "genuine df-wedge by d bicomplex and u-adic total", "infer vanishing cycles from square-zero alone"),
    (373, "matrix-factorization", "bounded MF/Hochschild/cyclic carrier", "cite abstract equivalence as a local map"),
    (374, "pairings", "residue, higher residue, and topological pairing compatibility", "normalize by dimension"),
    (375, "naturality", "coordinate, right-equivalence, and stabilization squares", "discard torsors or parity"),
    (376, "thom-sebastiani", "tensor/factorization and Work2 specialization", "compare only ranks"),
    (377, "systems", "ICIS and nonregular boundary probes", "generalize the hypersurface theorem"),
    (378, "proof-coherence", "EML jets, ETP map cells, and adjacent cubes", "admit proof without map data"),
    (379, "wild-boundary", "retain the exact characteristic boundary", "invent l-adic nearby cycles"),
    (380, "symbolic", "lazy families of comparison complexes and maps", "materialize roots or bases"),
    (381, "promotion", "post-evidence tournament and earned theorem", "choose ontology by score"),
    (382, "review", "clean reconstruction and additive publication", "replay predecessor experiments"),
))


@dataclass(frozen=True, slots=True)
class Criterion:
    name: str
    weight: int


CRITERIA = tuple(Criterion(*row) for row in (
    ("literal-complex", 8), ("quasi-isomorphism", 10),
    ("coordinate-naturality", 9), ("monodromy", 8),
    ("residue-higher-pairing", 8), ("topological-pairing", 7),
    ("stabilization", 6), ("thom-sebastiani", 8),
    ("factorization", 7), ("object-differential", 7),
    ("systems-boundary", 6), ("work2-tame", 5),
    ("wild-boundary", 5), ("proof-coherence", 6),
    ("symbolic-scale", 5), ("independent-review", 7),
))


@dataclass(frozen=True, slots=True)
class Stop:
    name: str
    trigger: str
    output: str


STOPS = (
    Stop("no-rank-to-map", "only dimensions or Euler totals agree", "retain invariant comparison"),
    Stop("no-jacobian-zero-complex", "Jac(f)[0] needs a noncanonical splitting", "use the full Koszul/twisted carrier"),
    Stop("no-square-zero-to-geometry", "D_u^2=0 but no comparison morphism exists", "promote bicomplex only"),
    Stop("no-period-without-paths", "period matrix depends on thimble choices", "record the path/orientation torsor"),
    Stop("no-pairing-by-dimension", "forms have equal rank but unequal matrices", "retain both pairings"),
    Stop("no-monodromy-forgetting", "comparison loses the monodromy action", "ungraded shadow only"),
    Stop("no-completion-erasure", "equivalence appears only after u-completion or inversion", "state the completed category"),
    Stop("no-coordinate-by-basis", "a basis identification fails a right-equivalence square", "basis-relative chart"),
    Stop("no-ts-by-product", "only Milnor numbers multiply", "numeric Thom--Sebastiani shadow"),
    Stop("no-stabilization-without-shift", "parity or orientation changes", "typed suspension adapter"),
    Stop("no-hypersurface-to-icis", "multi-equation vanishing theory is unsupplied", "regular-system boundary"),
    Stop("no-complex-to-wild", "route uses analytic RH or exp/log", "positive-characteristic boundary"),
    Stop("no-etp-by-citation", "a theorem is named without literal map data", "external literature certificate"),
    Stop("no-four-cell-by-new-face", "fewer than all missing cubes are constructed", "larger open cubical boundary"),
    Stop("no-ontology-by-tournament", "candidate wins by breadth", "typed canonical zigzag"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    pins_ok: bool
    candidates: tuple[CandidateMediator, ...]
    literature_routes: tuple[LiteratureRoute, ...]
    interfaces: tuple[Interface, ...]
    fixtures: tuple[Fixture, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    rubric_weight: int
    stops: tuple[Stop, ...]
    selective_thaw: tuple[str, ...]
    lanes_not_reopened: tuple[str, ...]
    theorem_preclaimed: bool
    mediator_preselected: bool
    direct_map_required: bool
    canonical_zigzag_allowed: bool
    predecessor_replay_required: bool
    rule: str
    digest: str


def build_report():
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, all(_sha(path) == digest for path, digest in PINS),
        CANDIDATES, LITERATURE_ROUTES, INTERFACES, FIXTURES, PROBES, CRITERIA,
        sum(row.weight for row in CRITERIA), STOPS,
        ("natural Jacobian-to-vanishing comparison",
         "twisted de Rham object-per-dimension differential",
         "matrix-factorization/cyclic mediator",
         "higher residue and topological pairings",
         "missing adjacent coherence faces"),
        ("general nonisolated singularities", "general ICIS theorem",
         "positive-characteristic nearby cycles", "hardware extraction"),
        False, any(row.preselected for row in CANDIDATES), False, True, False,
        "freeze evidence, not ontology", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.pins_ok and len(report.candidates) == 6
        and len(report.literature_routes) == 4 and len(report.interfaces) == 23
        and len(report.fixtures) == 20
        and tuple(row.work for row in report.probes) == tuple(range(370, 383))
        and len(report.criteria) == 16 and report.rubric_weight == 112
        and len(report.stops) == 15 and len(report.selective_thaw) == 5
        and len(report.lanes_not_reopened) == 4
        and not report.theorem_preclaimed and not report.mediator_preselected
        and not report.direct_map_required and report.canonical_zigzag_allowed
        and not report.predecessor_replay_required
        and report.rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 370 derived vanishing adapter charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
