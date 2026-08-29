"""Work 355: discovery charter for Jacobian--Trace--Vanishing Coherence.

The charter reopens the missing cotangent/vanishing bridge from Theory 22,
but refuses to privilege a direct chain map.  Trace duality, residue pairing,
Jacobian determinants, and depth grading compete as possible mediators.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work355-jacobian-trace-vanishing-charter/v1"
EXPECTED_REPORT_DIGEST = "cf2fa6cec5fb3d8c4848a69c805d0ebd7073b9fcbc7743e2acad3ea3fe6e0ec7"
ROOT_COMMIT = "b29ddf59f5878d9a3d784b2a44ab42be51ea08e5"
PINS = (
    ("theory-22.md", "586f926874572302750c00589b37f5bcfb48ce92761ec60f620e13c43c3948a6"),
    ("theorem-ledger-22.json", "94011a7c57269ff76ceb5b051cd1fdd4c79094ca3401fb0d912f4082571a7cbc"),
    ("wild-conductor-coherence-atlas.md", "6ff4eded381edc76f3ff476d61ef3f0aac6d4167b0ecda4b4822aa11a823a6d6"),
    ("apoly/wild_conductor_campaign_capstone.py", "c2778487cb4065a71cc1c97fe5768911790d1b3f5236b3bf6de25f1f1cd12820"),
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
    carrier: str
    hoped_for_bridge: str
    decisive_positive: str
    decisive_falsifier: str
    preselected: bool


CANDIDATES = (
    CandidateMediator(
        "trace-dual-residue", "inverse different, trace dual, and residue pairing",
        "different as defect of perfect algebraic integration",
        "literal perfect pairing natural under towers and compatible with the Jacobian generator",
        "degenerate pairing in a declared finite separable fixture", False),
    CandidateMediator(
        "direct-cotangent-vanishing", "cotangent/Koszul complex and a declared vanishing complex",
        "chain-level comparison rather than equal Euler lengths",
        "literal natural chain map with a proved quasi-isomorphism on a nontrivial class",
        "only ranks or Euler characteristics agree", False),
    CandidateMediator(
        "jacobian-determinant", "determinant/Fitting line of a finite relation system",
        "systems of equations to different and conductor",
        "coordinate-change invariant determinant and exact factorization/base-change transport",
        "non-complete-intersection or cancellation control destroys the proposed invariant", False),
    CandidateMediator(
        "depth-rees-grading", "ramification filtration, Rees object, or associated graded",
        "wild depth to an object-per-dimension differential",
        "intrinsic differential or convergent spectral sequence with conductor Euler total",
        "weights grade correctly but no canonical differential exists", False),
    CandidateMediator(
        "determinant-k-theory", "determinant line or K0 class of the cotangent complex",
        "stable carrier when chain-level equivalence is too strong",
        "additive triangle, multiplicative tower law, and compatible trace orientation",
        "class records only the already-known scalar without new transport", False),
)


@dataclass(frozen=True, slots=True)
class Interface:
    name: str
    source: str
    target: str
    required_law: str
    retained_loss: str


INTERFACES = (
    Interface("derivative-different", "monogenic local relation", "Kähler different", "ord(f')=delta", "choice of generator up to a unit"),
    Interface("different-trace-dual", "finite separable extension", "inverse different", "D^-1={x:Tr(xB) subset A}", "chosen lattice basis"),
    Interface("trace-residue", "finite complete intersection", "residue functional", "trace is a Jacobian-weighted residue", "orientation/volume form"),
    Interface("system-cotangent", "several equations", "Jacobian/Koszul carrier", "regular sequence gives the declared finite complex", "arbitrary non-CI systems"),
    Interface("jacobian-fitting", "cotangent presentation", "determinant/Fitting defect", "top Fitting generator is the Jacobian determinant", "full complex after determinant"),
    Interface("critical-vanishing", "critical map germ", "shifted vanishing carrier", "Jacobian length equals bounded Milnor rank", "geometric cycles without a theorem"),
    Interface("graph-versus-map", "smooth graph relation", "critical projection", "absolute graph singularity may vanish while relative criticality does not", "choice of projection"),
    Interface("tame-fox", "tame critical vanishing", "Work2/Fox defect", "Milnor rank=e-1=Swan-zero conductor", "wild inertia"),
    Interface("wild-total-dimension", "ordinary specialization cone plus Swan", "Artin conductor", "dim ordinary+dim wild=a", "actual RPhi sheaf"),
    Interface("tower-cotangent", "composable finite maps", "transitivity sequence", "lengths and supplied maps realize delta_total=delta_g+e_g delta_h", "non-lci maps"),
    Interface("tower-trace", "composable finite algebras", "composite integration", "Tr_CA=Tr_BA o Tr_CB", "intermediate block after flattening"),
    Interface("base-change", "normalized tame or AS monomial change", "transported bridge", "all guards and reductions move with the carrier", "general wild base change"),
    Interface("double-grading", "homological degree and ramification depth", "bigraded carrier", "Euler fold recovers conductor", "canonical vertical differential"),
    Interface("occurrence-determinant", "signed Jacobian expansion terms", "determinant/different", "poly face sum folds with cancellation", "individual terms after aggregation"),
    Interface("eml-jet", "supplied analytic branch chart", "finite jet", "chain rule agrees with relational derivative", "positive-characteristic exp/log"),
    Interface("etp-proof", "trace, residue, and chain certificates", "declared proof boundary", "literal constructor signature required", "proof from equality"),
    Interface("adjacent-cubes", "conductor cube plus Jacobian/trace cube", "glued cubical complex", "common face cancels and boundary squared is zero", "automatic four-cell"),
    Interface("symbolic-system", "indexed relation and residue schemas", "virtual family", "polynomial formulas transport without enumeration", "all concrete bases"),
)


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    model: str
    expected_signal: str
    rejects: str


FIXTURES = (
    Fixture("quadratic-trace", "Q[t]/(t^2-2)", "trace Gram determinant equals discriminant", "trace dual is arbitrary"),
    Fixture("cubic-trace", "Q[t]/(t^3-t-1)", "nondegenerate trace dual and derivative norm", "monomials diagonalize trace"),
    Fixture("tame-dvr", "u=s^e in characteristic prime to e", "ord(du/ds)=e-1", "graph singularity carries the defect"),
    Fixture("finite-wild-dvr", "u=s^p(1+s)", "different p, ordinary defect p-1, Swan 1", "trace pairing is tame-only"),
    Fixture("frobenius", "u=s^p", "derivative and separable trace degenerate", "invent a vanishing equivalence"),
    Fixture("fermat-ci", "x^a+y^b", "Jacobian algebra length (a-1)(b-1)", "one equation means one-dimensional carrier"),
    Fixture("coupled-ci", "two coupled finite equations", "Jacobian determinant survives coordinate units", "diagonal syntax is intrinsic"),
    Fixture("non-ci", "(x^2,xy) in k[x,y]", "visible Koszul syzygy", "every equation list is regular"),
    Fixture("A-k", "z^(k+1) critical function", "Milnor rank k in good characteristic", "smooth graph has the same absolute singularity"),
    Fixture("bad-characteristic", "z^p in characteristic p", "Jacobian quotient is not finite", "Milnor formula ignores characteristic"),
    Fixture("residue-socle", "k[x,y]/(x^(a-1),y^(b-1))", "perfect complementary-monomial pairing", "dimension equality supplies orientation"),
    Fixture("tower", "u=t^a, t=s^b", "literal cotangent sequence and trace transitivity", "flatten the intermediate stage"),
    Fixture("wild-base-change", "Artin-Schreier under t=s^n", "p-reduced break", "raw degree scaling"),
    Fixture("wild-twin", "same ordinary cone, unequal Swan", "filtered vanishing shadows differ", "Work2 sees wild depth"),
    Fixture("determinant-cancellation", "Jacobian terms with equal leading valuation", "signed cancellation raises order", "minimum term valuation is determinant order"),
    Fixture("double-grading", "chain degree times filtration depth", "valid K0 fold but no forced vertical differential", "grading is a bicomplex"),
    Fixture("two-cube-gluing", "two oriented cubes sharing a face", "shared face cancels", "two cubes fill a tesseract"),
    Fixture("trillion-ci-schema", "two exponent parameters over large domains", "quadratic Milnor formula stays virtual", "materialize the quotient basis"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    name: str
    target: str
    stop: str


PROBES = tuple(Probe(*row) for row in (
    (355, "charter", "freeze candidates, fixtures, rubric, and stops", "preselect the direct map"),
    (356, "trace-dual", "derivative/different/discriminant/trace duality", "ignore inseparable degeneration"),
    (357, "systems", "cotangent and Koszul carriers for finite systems", "promote arbitrary equation lists"),
    (358, "residue", "literal residue and trace integration pairings", "infer geometry from dimension"),
    (359, "milnor", "bounded Jacobian-to-vanishing chain models", "call a basis naming canonical"),
    (360, "critical-map", "tame Fox and wild total-dimension specialization", "confuse graph singularity with critical projection"),
    (361, "filtered-vanishing", "ordinary cone plus Swan carrier", "claim an actual RPhi complex"),
    (362, "naturality", "tower and bounded base-change compatibility", "generalize Herbrand"),
    (363, "double-grade", "homological-degree by depth probe", "invent a differential"),
    (364, "determinant-fold", "poly occurrence and factorization folds", "ignore cancellation"),
    (365, "proof-chart", "EML jets and ETP boundary tests", "mutate frozen constructors"),
    (366, "higher-gluing", "adjacent cubes and a four-dimensional obstruction", "infer a tesseract filler"),
    (367, "symbolic", "lazy complete-intersection families", "enumerate bases"),
    (368, "promotion", "post-evidence tournament and bounded theorem", "choose ontology by score"),
    (369, "review", "clean reconstruction and additive publication", "replay predecessor experiments"),
))


@dataclass(frozen=True, slots=True)
class Criterion:
    name: str
    weight: int


CRITERIA = tuple(Criterion(*row) for row in (
    ("intrinsic-relation", 7), ("trace-duality", 8), ("systems-ci", 7),
    ("integration-residue", 7), ("vanishing-map", 8), ("tame-topology", 6),
    ("wild-arithmetic", 7), ("factorization-tower", 7), ("base-change", 6),
    ("double-grading", 6), ("fold-provenance", 5), ("proof-chart", 4),
    ("higher-coherence", 7), ("symbolic-scale", 5), ("independent-review", 7),
))


@dataclass(frozen=True, slots=True)
class Stop:
    name: str
    trigger: str
    output: str


STOPS = (
    Stop("no-length-to-chain", "only Euler lengths agree", "retain numeric comparison"),
    Stop("no-trace-inseparable", "trace pairing degenerates", "separable boundary"),
    Stop("no-arbitrary-koszul", "regular-sequence test fails", "non-CI syzygy witness"),
    Stop("no-milnor-bad-char", "Jacobian quotient is not finite", "characteristic guard"),
    Stop("no-graph-critical-confusion", "graph gradient contains a unit", "relative projection carrier"),
    Stop("no-rphi-by-shadow", "only ordinary cone plus Swan dimension is built", "filtered K0 carrier"),
    Stop("no-general-wild-base-change", "fixture leaves AS monomial family", "bounded reduced-break law"),
    Stop("no-bicomplex-by-grading", "no vertical differential is intrinsic", "bigraded K0 object"),
    Stop("no-valuation-without-cancellation", "leading determinant terms cancel", "signed occurrence fold"),
    Stop("no-etp-by-truth", "native constructor signature is absent", "external proof cell"),
    Stop("no-four-cell-by-two-cubes", "only a common face cancels", "glued 3-complex and obstruction"),
    Stop("no-ontology-by-tournament", "candidate loses typed information", "adapter complex"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    pins_ok: bool
    candidates: tuple[CandidateMediator, ...]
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
    tournament_after_evidence: bool
    predecessor_replay_required: bool
    rule: str
    digest: str


def build_report():
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, all(_sha(path) == digest for path, digest in PINS),
        CANDIDATES, INTERFACES, FIXTURES, PROBES, CRITERIA,
        sum(row.weight for row in CRITERIA), STOPS,
        ("cotangent-to-vanishing adapter", "trace/inverse-different duality",
         "finite-system Jacobian/Koszul carrier", "ramification-depth grading",
         "adjacent conductor coherence cells"),
        ("general analytic integration", "arbitrary singularity theory",
         "general wild nearby cycles", "hardware extraction"),
        False, any(row.preselected for row in CANDIDATES), True, False,
        "freeze evidence, not ontology", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.pins_ok and len(report.candidates) == 5
        and len(report.interfaces) == 18 and len(report.fixtures) == 18
        and tuple(row.work for row in report.probes) == tuple(range(355, 370))
        and len(report.criteria) == 15 and report.rubric_weight == 97
        and len(report.stops) == 12 and len(report.selective_thaw) == 5
        and len(report.lanes_not_reopened) == 4
        and not report.theorem_preclaimed and not report.mediator_preselected
        and report.tournament_after_evidence and not report.predecessor_replay_required
        and report.rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 355 Jacobian trace vanishing charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
