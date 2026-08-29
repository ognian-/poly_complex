"""Work 327 preregistration for Intrinsic Finite-Curve Adapter Descent."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work327-finite-curve-adapter-descent-charter/v1"
EXPECTED_REPORT_DIGEST = "037ba4dc0149d9aec6eb1970421760defbb32f66b07e9d56ff78eaa41ffcec43"
ROOT_COMMIT = "4e7491d4ebe11de9e4f492feb582112b62757a65"
PINS = (
    ("theory-20.md", "ff01dfb704ca8ec02ed6a38e17b4b589936836a8264859af87eb6bf64f4d15e9"),
    ("theorem-ledger-20.json", "fece51685e066c284d5f8b560e87ec1af14b19000a99b9273fc5fa3b6bdb9789"),
    ("branched-cover-hurwitz-fox-atlas.md", "e74f11588edea1bb37861a19d0e802c1c50b7cd32339cea4faecdd407cb99f79"),
    ("apoly/branch_profile_transport_theorem.py", "3ed8ffb47d73544574eeb82b24616f3cf577a0109c713af3bfd81d7170007c24"),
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
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Interface:
    name: str
    signature: str
    law: str
    nonidentity: str


INTERFACES = (
    Interface("intrinsic-ramification", "finite separable f:X->Y and Omega_X/Y", "Fitt_0(Omega_X/Y) defines R_f", "not a coordinate derivative"),
    Interface("branch-discriminant", "R_f and finite pushforward", "B_f=f_*R_f with declared discriminant comparison", "not ordered monodromy"),
    Interface("rational-projective", "rational f:P1->P1", "all poles and finite points enter symmetrically", "not one infinity n-cycle"),
    Interface("positive-genus", "finite maps of smooth projective curves", "2g_X-2=n(2g_Y-2)+deg R_f", "not sphere bookkeeping"),
    Interface("constructible-pushforward", "intersection-stable basis and f_*Q_X", "restriction and finite gluing axioms", "not a sheaf by stalk table"),
    Interface("surface-hurwitz-fox", "surface generators, branch meridians, right Fox derivative", "d1*d2=rho(relator)-I", "not the punctured-sphere formula"),
    Interface("normalized-base-change", "normalization of X times_Y Y'", "gcd components and residual local degree", "not naïve divisor pullback"),
    Interface("composition", "X->Y->Z", "R_hog=R_g+g^*R_h and branch pushforward", "not flattened constraints"),
    Interface("intermediate-factor", "intermediate covers and fiber blocks", "factorization induces invariant block systems", "not polynomial factorization alone"),
    Interface("global-curvature", "branched pullback cone metric", "conical Gauss-Bonnet matches Riemann-Hurwitz", "not a canonical metric"),
    Interface("germ-eml", "relation, ordered germs, optional local EML chart", "path-labelled charts carry monodromy", "not EML for every algebraic germ"),
    Interface("occurrence-fold", "local ramification occurrences", "pushforward folds occurrences into B_f", "not HDAG-history identity"),
    Interface("proof-admission", "Fox/spectral trace and frozen ETP signatures", "admit only literal constructors", "not equality-implies-proof"),
    Interface("symbolic-descent", "genus/branch/subdivision schemas", "restriction, reindexing, and adapters remain virtual", "not materialized instances"),
)


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    equation: str
    signal: str
    falsifier: str


FIXTURES = (
    Fixture("identity", "P1 -> P1", "degree one and zero ramification", "force a branch carrier"),
    Fixture("rational-double", "x=t+1/t", "two finite simple branches and two unramified poles", "retain polynomial infinity cycle"),
    Fixture("elliptic-double", "y^2=x(x-1)(x-lambda)", "degree-two map from genus one with four branches", "use sphere source Euler characteristic"),
    Fixture("cyclic-cubic", "y^3=x(x-1)", "genus-one three-sheet cover with three total branches", "infer double-cover behavior"),
    Fixture("elliptic-isogeny", "[2]:E->E", "degree four and zero ramification", "identify degree with branch mass"),
    Fixture("composition", "X->P1->P1", "ramification transitivity and blocks", "flatten intermediate cover"),
    Fixture("normalized-pullback", "t^e=s^m, 1<=e,m<=8", "gcd components and residual degree", "pull back e-1 unchanged"),
    Fixture("same-divisor-different-monodromy", "cycle types (2,2) and (3,1)", "equal defect with different branch structure", "invert scalar adapters"),
    Fixture("disconnected", "disjoint finite covers", "local data without global transitivity", "infer connectedness from local defects"),
    Fixture("wild", "t^p and t^p-t in characteristic p", "inseparable and wild-infinity boundaries", "extend tame descent silently"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    name: str
    target: str
    stop: str


PROBES = tuple(Probe(*row) for row in (
    (327, "charter", "freeze interfaces, fixtures, and gates", "preclaim a universal carrier"),
    (328, "intrinsic", "different/Fitting/ramification carriers", "equate them without hypotheses"),
    (329, "rational", "nonpolynomial projective profiles", "retain one infinity cycle"),
    (330, "genus", "positive-genus Riemann-Hurwitz", "infer genus from degree alone"),
    (331, "sheaf", "finite intersection-stable constructible pushforward", "claim a sheaf from stalk ranks"),
    (332, "surface-fox", "surface relator and twisted Fox chains", "reuse sphere suffixes"),
    (333, "base-change", "normalized gcd descent", "use naïve ramification pullback"),
    (334, "factorization", "composition and intermediate blocks", "erase the middle curve"),
    (335, "curvature", "global conical Gauss-Bonnet adapter", "declare metric uniqueness"),
    (336, "germ-fold", "relation/germ/EML/fold comparison", "force elementary solvability"),
    (337, "proof", "ETP admission for Fox and spectra", "promote semantic equality"),
    (338, "symbolic", "virtual finite-curve families", "materialize N=10^12"),
    (339, "promotion", "post-evidence tournament and theorem", "choose ontology by score alone"),
    (340, "review", "independent reconstruction and publication", "review through campaign builders"),
))


@dataclass(frozen=True, slots=True)
class Criterion:
    name: str
    weight: int


CRITERIA = tuple(Criterion(*row) for row in (
    ("typed", 6), ("intrinsic", 6), ("rational", 5), ("positive-genus", 6),
    ("sheaf-descent", 6), ("surface-fox", 6), ("base-change", 7),
    ("composition-factor", 6), ("curvature", 5), ("germ-fold", 4),
    ("proof-reopening", 3), ("symbolic-scale", 5), ("independent-review", 6),
))


@dataclass(frozen=True, slots=True)
class Stop:
    name: str
    trigger: str
    output: str


STOPS = (
    Stop("no-coordinate-ontology", "only a coordinate derivative is computed", "coordinate chart only"),
    Stop("no-sheaf-by-stalk", "intersection/gluing law absent", "finite diagram only"),
    Stop("no-naive-base-change", "pullback is ramified or nonnormal", "normalized local law"),
    Stop("no-monodromy-from-divisor", "only multiplicity survives", "defect adapter only"),
    Stop("no-metric-ontology", "metric choice changes", "declared observer chart"),
    Stop("no-eml-by-algebraicity", "no elementary local expression", "relation and germ carriers"),
    Stop("no-etp-by-equality", "frozen signature mismatch", "missing constructor"),
    Stop("no-tame-wild-transfer", "different or separability changes", "publish exact boundary"),
    Stop("no-ontology-by-tournament", "candidate has a fatal type failure", "retain an adapter atlas"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    pins_ok: bool
    interfaces: tuple[Interface, ...]
    fixtures: tuple[Fixture, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    weight: int
    stops: tuple[Stop, ...]
    theorem_preclaimed: bool
    tournament_after_evidence: bool
    failed_path_frozen: bool
    rule: str
    digest: str


def build_report():
    return _seal(Report(
        IDENTIFIER,
        ROOT_COMMIT,
        all(_sha(path) == digest for path, digest in PINS),
        INTERFACES,
        FIXTURES,
        PROBES,
        CRITERIA,
        sum(item.weight for item in CRITERIA),
        STOPS,
        False,
        True,
        False,
        "freeze evidence, not ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.pins_ok
        and len(report.interfaces) == 14
        and len(report.fixtures) == 10
        and tuple(probe.work for probe in report.probes) == tuple(range(327, 341))
        and report.weight == 71
        and len(report.stops) == 9
        and not report.theorem_preclaimed
        and report.tournament_after_evidence
        and not report.failed_path_frozen
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 327 charter")
    return report
