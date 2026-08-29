"""Work 341: discovery charter for Wild Conductor Coherence.

The charter selectively reopens the higher-ramification, permutation-sheaf,
and adapter-coherence lanes left live by Theory 21.  It does not replay the
finite-curve campaign or preclaim a universal carrier.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work341-wild-conductor-coherence-charter/v1"
EXPECTED_REPORT_DIGEST = "6edbbdb49b84414d2aa1e777eb7a7dc8537e15ad83a3f4b72b2b4fd56d59897c"
ROOT_COMMIT = "dcbc257df59f34d0747be5019d1f8f38d6c3c17a"
PINS = (
    ("theory-21.md", "8c26d05a6c57a69449c655fb5412a0c5698d2e65a50798a710668e5191ad9099"),
    ("theorem-ledger-21.json", "d1079aa99499a468bd74979a39373e34feddd2922143eec522e3981d30658d4c"),
    ("finite-curve-adapter-descent-atlas.md", "f98e7fec949c5b0f55ec799bd08edf22a4e708e97bf7fefdd8b3ebbb55f9b030"),
    ("apoly/finite_curve_adapter_descent_theorem.py", "93313347f9c6b36c03e7cb87e2f445a3313616b7279ba959fca8e72baa926e19"),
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
    source: str
    target: str
    law: str
    retained_loss: str


INTERFACES = (
    Interface("inertia-filtration", "lower ramification groups I_r acting on V", "weighted fixed-space defects", "a(V)=sum_r codim(V^I_r)/[I_0:I_r]", "based generators and full field extension"),
    Interface("tame-wild-split", "Artin conductor", "augmentation defect plus Swan", "a=codim(V^I)+Swan", "individual higher jumps after summation"),
    Interface("conductor-different", "permutation representation of a separable local extension", "different/discriminant exponent", "a(Ind 1)=ord(discriminant)", "ordered sheets"),
    Interface("branch-pushforward", "source different lengths", "target conductor divisor", "coeff_y(f_*R_f)=sum_x delta_x", "source occurrence provenance"),
    Interface("permutation-sheaf", "finite etale cover over U", "lisse permutation sheaf V", "boundary invariants are inertia-orbit indicators", "wild depth without Swan decoration"),
    Interface("gos", "lisse sheaf on U", "compact Euler characteristic", "chi_c(U,V)=rank(V)chi_c(U)-sum Swan", "cohomology groups from Euler data alone"),
    Interface("wild-master-euler", "different, sheaf, and boundary invariants", "chi(X)", "chi(X)=d chi(Y)-sum a_y", "carrier identity"),
    Interface("tame-fox", "surface/Fox local system", "Swan-zero face", "ordinary punctured topology is recovered exactly when Swan=0", "wild inertia"),
    Interface("factor-induction", "tower X->Y->Z", "different and induced conductor", "delta_total=delta_g+e_g delta_h", "intermediate blocks after flattening"),
    Interface("bounded-base-change", "Artin-Schreier monomial and a base map", "reduced break", "remove p-power exponents before reading Swan", "general Herbrand/base-change theory"),
    Interface("cotangent", "relative cotangent presentation", "different length", "torsion length equals ord(df) for generically etale curve maps", "vanishing-cycle complex"),
    Interface("vanishing", "total vanishing-cycle conductor", "Artin/Swan defect", "compare on explicitly declared local profiles", "derived equivalence without a map"),
    Interface("conductor-fold", "addressed depth and branch occurrences", "conductor/branch divisor", "weighted local fold followed by finite pushforward", "provenance after collision"),
    Interface("graded-dimension", "ramification depth filtration", "candidate objects by level", "promote a cellular model only with literal boundaries", "automatic object-per-dimension ontology"),
    Interface("eml-boundary", "analytic branch chart", "tame characteristic-zero germ", "EML is optional local syntax", "wild positive-characteristic semantics"),
    Interface("etp-boundary", "conductor proof trace", "declared proof cell", "admission requires a literal conductor-aware constructor", "proof from equality"),
    Interface("symbolic-coherence", "residue-stratified indexed families", "commuting adapter faces", "all formulas evaluate coefficientwise without ambient iteration", "automatic higher cells"),
)


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    model: str
    expected_signal: str
    rejects: str


FIXTURES = (
    Fixture("unramified", "trivial inertia on d sheets", "Artin=Swan=different=0", "degree is branch mass"),
    Fixture("tame-kummer", "z^e=x with p not dividing e", "Artin=e-1 and Swan=0", "all conductor is wild"),
    Fixture("as-break-one", "z^p-z=t^-1", "Artin=2(p-1), Swan=p-1", "cycle defect equals different"),
    Fixture("as-break-m", "z^p-z=t^-m, gcd(m,p)=1", "Artin=(m+1)(p-1)", "degree/orbits determine wild depth"),
    Fixture("equal-orbit-wild-twins", "two Artin-Schreier breaks at fixed p", "same d and c, different Swan", "stalk ranks determine Euler correction"),
    Fixture("finite-wild", "u=s^p(1+s)", "different p, tame defect p-1, Swan excess 1", "Hasse order is the conductor"),
    Fixture("frobenius", "u=s^p", "inseparable rejection", "manufacture a p-sheet local system"),
    Fixture("split-fiber", "several local branches over one target point", "invariant rank is branch count and conductors add", "one cycle per target point"),
    Fixture("positive-genus-unramified", "finite etale cover of a positive-genus curve", "Euler multiplies by degree", "branch data determines genus"),
    Fixture("tower", "two local finite separable stages", "different and Swan transitivity retain the middle", "flatten factorization"),
    Fixture("wild-base-change", "Artin-Schreier under t=s^n", "p-power reduction defeats naive scaling", "Swan always multiplies by n"),
    Fixture("constraint-root", "F(z,x)=z^e-x", "cotangent length and tame conductor agree", "a relation selects a branch"),
    Fixture("fractional-depth", "weighted lower-filtration contributions", "integral total need not give integral cells per level", "graded data is automatically cellular"),
    Fixture("trillion-schema", "m(i)=pi+r on i in [0,10^12)", "residue strata stay virtual", "materialize ambient covers"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    name: str
    target: str
    stop: str


PROBES = tuple(Probe(*row) for row in (
    (341, "charter", "freeze selective thaw, fixtures, and gates", "reopen every old lane"),
    (342, "filtration", "exact Artin/Swan filtration profiles", "infer wild data from orbit count"),
    (343, "different", "local conductor-discriminant adapter", "identify its carriers"),
    (344, "sheaf", "permutation sheaf and invariant branch stalks", "claim ranks determine Swan"),
    (345, "gos", "wild local-to-global Euler descent", "infer cohomology groups from Euler"),
    (346, "tame-shadow", "Work2/Fox specialization and wild correction", "call wild inertia a surface loop"),
    (347, "factor", "tower/induction transitivity", "erase intermediate fields"),
    (348, "base-change", "bounded reduced-break pilot", "claim general wild base change"),
    (349, "cotangent", "constraint/cotangent/vanishing comparison", "claim derived equivalence without a map"),
    (350, "fold-dimension", "conductor fold and graded carrier probe", "force cellular dimensions"),
    (351, "proof-chart", "bounded EML and ETP boundary tests", "promote completeness"),
    (352, "symbolic-cube", "lazy families and supplied coherence faces", "materialize or infer fillers"),
    (353, "promotion", "post-evidence tournament and theorem", "choose a universal carrier by score"),
    (354, "review", "clean reconstruction and additive publication", "replay predecessor experiments"),
))


@dataclass(frozen=True, slots=True)
class Criterion:
    name: str
    weight: int


CRITERIA = tuple(Criterion(*row) for row in (
    ("intrinsic", 7), ("wild-separable", 8), ("local-global", 8),
    ("sheaf-cohomology", 7), ("tame-specialization", 5),
    ("factorization", 7), ("base-change", 6), ("cotangent-derived", 6),
    ("fold-provenance", 5), ("graded-carrier", 4), ("proof-chart-boundary", 3),
    ("higher-coherence", 6), ("symbolic-scale", 5), ("independent-review", 7),
))


@dataclass(frozen=True, slots=True)
class Stop:
    name: str
    trigger: str
    output: str


STOPS = (
    Stop("no-cycle-only-wild", "two equal cycle profiles have unequal different", "retain Swan filtration"),
    Stop("no-inseparable-sheets", "generic separability fails", "Hasse/radicial boundary only"),
    Stop("no-stalk-rank-swan", "restriction diagrams agree but Swan differs", "decorated sheaf required"),
    Stop("no-topological-wild", "surface loops miss higher inertia", "tame specialization only"),
    Stop("no-naive-wild-base-change", "p-power reduction changes the break", "bounded normalized/reduced pilot"),
    Stop("no-derived-by-number", "lengths agree without a chain map", "comparison panel, not equivalence"),
    Stop("no-cells-by-grading", "no boundary operator is supplied", "weighted graded carrier"),
    Stop("no-etp-by-identity", "constructor signature is absent", "external certificate and reopening"),
    Stop("no-eml-in-char-p", "exp/log chart lacks declared semantics", "relation/inertia carrier"),
    Stop("no-ontology-by-tournament", "candidate loses typed information", "adapter cube"),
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
    rubric_weight: int
    stops: tuple[Stop, ...]
    selective_thaw: tuple[str, ...]
    lanes_not_reopened: tuple[str, ...]
    theorem_preclaimed: bool
    tournament_after_evidence: bool
    predecessor_replay_required: bool
    rule: str
    digest: str


def build_report():
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, all(_sha(path) == digest for path, digest in PINS),
        INTERFACES, FIXTURES, PROBES, CRITERIA, sum(row.weight for row in CRITERIA),
        STOPS,
        ("higher-ramification/Swan cells", "permutation constructible pushforward", "higher adapter coherence", "conductor-refined folds"),
        ("EML completeness", "legacy ETP signatures", "external hardware scheduling", "fixed object-per-dimension ontology"),
        False, True, False, "freeze evidence, not ontology", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.pins_ok and len(report.interfaces) == 17 and len(report.fixtures) == 14
        and tuple(row.work for row in report.probes) == tuple(range(341, 355))
        and len(report.criteria) == 14 and report.rubric_weight == 84
        and len(report.stops) == 10 and len(report.selective_thaw) == 4
        and len(report.lanes_not_reopened) == 4 and not report.theorem_preclaimed
        and report.tournament_after_evidence and not report.predecessor_replay_required
        and report.rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 341 wild conductor charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
