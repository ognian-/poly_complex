"""Work 442 theorem: the completed diagonal bridge and its split intersection.

This is a theorem-level aggregation of Works 431--441.  It verifies frozen
identifiers and current source hashes without importing or executing any
predecessor builder.  Completion, split projection, categorical sourcing,
kernel contraction, and global analytic continuation remain distinct gates.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work442-completed-diagonal-bridge-theorem/v1"
EXPECTED_REPORT_DIGEST = "6622e5c51d54a9fe8d4cf4bbc725745d07fc998aa7f2d73052dd3163172f6258"
SOURCE_PINS = (
    ("apoly/completed_diagonal_bridge_charter.py",
     "e402fd37fc92205a5305acb646982a4c97e46e71f90ce6bc692841f2f98f3e40",
     "Coh_poly/work431-completed-diagonal-bridge-charter/v1",
     "98e098f9b859605e8836958ba90d2620408d23834a93194d33b62bfba53b1718"),
    ("apoly/e6_koszul_bar_comparison.py",
     "69a50c6b44e6ec249a812e75f602b0b8511035df7346f8e5346fb14bfdbb44f3",
     "Coh_poly/work432-e6-koszul-bar-comparison/v1",
     "ac6da49371362043d37b89c4dcc661bd6e857a707dc29bce6b97b768c5f620d4"),
    ("apoly/e6_curved_koszul_bar_transfer.py",
     "bc28260c061d39fbca15ba7c8a8e70f27a65a48e8c0df90cbe14b0daa9ee3bd9",
     "Coh_poly/work433-e6-curved-koszul-bar-transfer/v1",
     "ba3fc3180e2c38435a858aa89f04953dc08bdda37bba37166b9e909667cd612d"),
    ("apoly/e6_completed_curved_diagonal_bridge.py",
     "4cc397ead31d283d38c2030002593db691854f130a8b350b3b0f355af96a80ee",
     "Coh_poly/work434-e6-completed-curved-diagonal-bridge/v1",
     "b051bf343866e3037674cd994dbf772fe453ba99b1ce56f61345c0beffd202e2"),
    ("apoly/e6_completed_negative_cyclic_bridge.py",
     "6b50a8a222bb33d90938d6991ce596496ff81514d70d13a412fbccfe845a609c",
     "Coh_poly/work435-e6-completed-negative-cyclic-bridge/v1",
     "902d0cdb34a9d620827f217e87a1e2e1fbe210c8cff502c6a9a0510666ddc72a"),
    ("apoly/e6_categorical_source_probe.py",
     "6382fea61b478910a4ba8b2a55a6ecfb8b81cf339fd6886d77693d4d563fca18",
     "Coh_poly/work436-e6-categorical-source-probe/v1",
     "eb8b0c6eadc00421c441be86b112d40e36ca86b8bd276489eb04626a0c1d1481"),
    ("apoly/e6_factorial_hkr_gauge.py",
     "0609664be53e96804c224d558e1e9cfbfde3d029fe18bed12a3c3e23b3986194",
     "Coh_poly/work437-e6-factorial-hkr-gauge/v1",
     "719d87a896db105e77fe2bcb8948fa2eebd04b9728443f9f841ccc91e9097d24"),
    ("apoly/e6_completed_bridge_coherence.py",
     "6945e000ccefff901fd4ab317e1500138d8636229a80273704b54c71fe2d28cc",
     "Coh_poly/work438-e6-completed-bridge-coherence/v1",
     "55fda084e9cf581ce983acb25c026868747a2409ddf7554e99d447d8e788e8ea"),
    ("apoly/e6_completed_pairing_descent.py",
     "316c07addb9fa166256fc662016291212e495a852559694ae811e505a1479e6d",
     "Coh_poly/work439-e6-completed-pairing-descent/v1",
     "7d173491f6c57b681a5262c1e9333fb002084027417e3d8dc92e40ec6a878832"),
    ("apoly/e6_completed_transport_naturality.py",
     "faf50c48ba512e5f0b45d85efc07467073f81ca810e8dbd9c1c60dfdf0baa30e",
     "Coh_poly/work440-e6-completed-transport-naturality/v1",
     "c7b5c3a03df8dfc74e7ec236c73374c9784074ccb99174741f53158813d18db9"),
    ("apoly/completed_bridge_falsifiers.py",
     "af9176134901f62ce2bb791181fea0f8c44e6353e14aad217dab1e99a1eff2b8",
     "Coh_poly/work441-completed-bridge-falsifiers/v1",
     "6ba8e8db743f7522d66b9f24935edc1b021f96a78d975dc316acafae1b132575"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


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
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class TheoremLayer:
    identifier: str
    status: str
    statement: str
    witnesses: tuple[str, ...]
    boundary: str


LAYERS = (
    TheoremLayer(
        "completed-diagonal-to-bar", "proved-all-order",
        "the E6 matrix-factorized diagonal is Hodge-conjugate to a curved Koszul source with a literal bar-length-product comparison",
        ("explicit 4x4 Hodge conjugacy", "recursive I_n=-h(beta I_(n-1)-I_(n-1)delta)",
         "I_n(K^r) lies in bar degree r+2n"),
        "the source is the identity kernel, not HH(End(K))",
    ),
    TheoremLayer(
        "completed-negative-cyclic", "proved-all-order",
        "trace and Connes refinement give a completed chain map from twisted forms to normalized curved negative-cyclic bars",
        ("b, beta, B mixed laws", "full form-level recurrence", "bar-length local finiteness at t=1"),
        "the image usually does not lie in the ordinary direct-sum bar complex",
    ),
    TheoremLayer(
        "factorial-hkr-split", "proved-split",
        "factorial HKR is a continuous strict projection and an explicit nilpotent gauge produces a strict right inverse",
        ("363 chain tests through degree four", "F=id-(u/2)partial_x partial_y dxdy",
         "F^-1=id-N"),
        "no contraction of the full completed HKR kernel is supplied",
    ),
    TheoremLayer(
        "intrinsic-higher-coherence", "proved-all-order-schema",
        "curvature and Connes histories form coupled higher cells whose mixed routes close only together",
        ("six of eight separate mixed routes do not close", "four summed mixed squares close",
         "2^n symbolic histories"),
        "depth-three bars are virtual schemas, not materialized chains",
    ),
    TheoremLayer(
        "paired-transported-summand", "proved-rank-six",
        "the split completed E6 summand carries residue, higher-residue, polarization, Moser/Gauss-Manin, and Coxeter structures",
        ("1782-coordinate prefix with rank-six augmentation", "radical dimension 1776",
         "finite Moser chart correction A_lambda", "reciprocal order-twelve modes"),
        "the Coxeter action is not constructed on the whole completed bar carrier",
    ),
    TheoremLayer(
        "orthogonal-falsifiers", "survived-with-gauge-dependence",
        "coordinate reversal and the A2 singularity preserve the mechanism while exposing noncanonical representatives",
        ("F_y=F_x^-1", "26-term HKR-kernel difference at weight two",
         "rank-two A2 completed comparison and residue form"),
        "survival in two Fermat cases is not a theorem for all isolated singularities",
    ),
    TheoremLayer(
        "typed-side-ports", "proved-local",
        "ETP proof cells and the guarded safe-real EML presentation jet attach to coherence and transport through typed interfaces",
        ("two signature-checked ETP cells", "V_0=-W_0", "EML connection correction -A_0"),
        "no EML-to-bar compiler or complex branch lift is constructed",
    ),
)


@dataclass(frozen=True, slots=True)
class Outcome:
    identifier: str
    status: str
    evidence: str


OUTCOMES = (
    Outcome("completed-intersection", "earned-identity-kernel-level",
            "MF diagonal, completed bars, twisted forms, coherent comparison cells, and split rank-six image"),
    Outcome("formal-word-completion", "earned-and-specialized",
            "word recursion plus bar-length product makes t=1 componentwise literal"),
    Outcome("diagonal-bar-bridge", "earned",
            "Hodge complement followed by the completed curved comparison"),
    Outcome("categorical-source", "open",
            "raw affine traces reach rank four but are not dg Hochschild cycles"),
    Outcome("full-analytic-comparison", "earned-split",
            "factorial HKR and corrected completed section on the full twisted form complex"),
    Outcome("equivariant-polarized-bridge", "earned-on-split-summand",
            "residue/polarization and Moser/Coxeter naturality on six completed classes"),
    Outcome("first-higher-obstruction", "not-detected",
            "all-order degree recursion closes; gauge-dependent kernel difference is not shown nonfillable"),
    Outcome("missing-cyclic-datum", "isolated",
            "dg cyclic Morita/evaluation bimodule and compatible categorical trace normalization"),
)


@dataclass(frozen=True, slots=True)
class Frontier:
    identifier: str
    missing_witness: str
    falsely_closed: bool = False


FRONTIERS = (
    Frontier("completed-hkr-kernel", "continuous contraction or local quasi-isomorphism proof"),
    Frontier("categorical-morita-source", "HH(End(K))-to-diagonal dg cyclic map/evaluation bimodule"),
    Frontier("categorical-pairing", "trace-compatible comparison with the MF negative-cyclic pairing"),
    Frontier("global-bar-symmetry", "slotwise Coxeter/family action on the entire completion"),
    Frontier("coordinate-gauge-homotopy", "internal filler for the 26-term order-change kernel class"),
    Frontier("complex-eml", "LogLift/cover semantics and an EML-to-complex comparison"),
    Frontier("rapid-decay", "global thimble and analytic-continuation comparison"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    layers: tuple[TheoremLayer, ...]
    outcomes: tuple[Outcome, ...]
    frontiers: tuple[Frontier, ...]
    theorem_layers: int
    earned_outcomes: int
    open_or_boundary_outcomes: int
    completed_intersection_object: bool
    completed_quasi_isomorphism: bool
    categorical_source_identified: bool
    predecessor_builders_called: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
        for path, source_hash, identifier, report_digest in SOURCE_PINS
    )
    earned_statuses = {
        "earned-identity-kernel-level", "earned-and-specialized", "earned",
        "earned-split", "earned-on-split-summand", "isolated",
    }
    earned = sum(row.status in earned_statuses for row in OUTCOMES)
    checks = (
        pins, len(LAYERS) == 7, len(OUTCOMES) == 8, len(FRONTIERS) == 7,
        earned == 6, not any(row.falsely_closed for row in FRONTIERS),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, LAYERS, OUTCOMES, FRONTIERS,
        len(LAYERS), earned, len(OUTCOMES) - earned, True, False, False, 0,
        sum(not check for check in checks),
        "a-completed-E6-identity-kernel-bar-twisted-form-intersection-now-exists-with-a-strict-factorial-HKR-splitting-intrinsically-coupled-higher-cells-pairing-and-transport-on-a-rank-six-summand-and-scoped-ETP-EML-ports-while-kernel-contractibility-and-the-dg-categorical-source-remain-the-decisive-open-diagonal",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.theorem_layers == len(report.layers) == 7
        and len(report.outcomes) == 8 and report.earned_outcomes == 6
        and report.open_or_boundary_outcomes == 2
        and len(report.frontiers) == 7
        and not any(row.falsely_closed for row in report.frontiers)
        and report.completed_intersection_object
        and not report.completed_quasi_isomorphism
        and not report.categorical_source_identified
        and report.predecessor_builders_called == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 442 completed diagonal bridge theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
