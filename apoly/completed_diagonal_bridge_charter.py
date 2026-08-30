"""Work 431: charter for the completed diagonal-bridge campaign.

The campaign perturbs a Koszul--bar comparison rather than constructing the
matrix-factorized, bar, and analytic models independently.  Formal
word-completion, specialization, categorical sourcing, and global analytic
continuation are deliberately separate promotion gates.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work431-completed-diagonal-bridge-charter/v1"
EXPECTED_REPORT_DIGEST = "98e098f9b859605e8836958ba90d2620408d23834a93194d33b62bfba53b1718"
SOURCE_PINS = (
    ("apoly/e6_matrix_factorized_diagonal.py",
     "365b16c2eedbcc0a0fc8e529964003a3e009ab0f7b2a9786c9f1d4f2ee97b08f",
     "Coh_poly/work422-e6-matrix-factorized-diagonal/v1",
     "20aecc6dbea793a0f3ea6dba43263479c4cacccd00a636e9ab5de67f49df15fb"),
    ("apoly/e6_second_bar_coherence.py",
     "d03458a46b2fb9ca1335f2318d178b22041515008e788dbc63de359d20476e3d",
     "Coh_poly/work428-e6-second-bar-coherence/v1",
     "4b6a3ad8ecc4c13831cd8c822ffd99911233d43f10e1f091927251e11a295638"),
    ("apoly/e6_curved_bar_intersection_theorem.py",
     "decab92b058f02cf1d1e37da42af372c64b4de77d16fb306370d6298ab361b86",
     "Coh_poly/work429-e6-curved-bar-intersection-theorem/v1",
     "e3e1b2eb37adf858f8336b32f591999fd43a7460f55233126fcc4012bc4cddca"),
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
class Outcome:
    identifier: str
    promotion_gate: str
    retained_value: str
    nonclaim: str
    preselected: bool = False


OUTCOMES = (
    Outcome("completed-intersection",
            "filtered MF--bar--twisted comparison with coherent source maps",
            "one explicit completed E6 intersection object",
            "no universal theorem for all potentials"),
    Outcome("formal-word-completion",
            "every perturbation coefficient exists and the master equation holds",
            "an all-order pro/word object",
            "no specialization of the curvature parameter to one"),
    Outcome("diagonal-bar-bridge",
            "curved Koszul-to-normalized-bar chain map and homotopy",
            "the missing identity-kernel-to-bar arrow",
            "no End(K) Morita or Chern-source identification"),
    Outcome("categorical-source",
            "a positive-length HH(End(K)) class maps through the diagonal",
            "a six-mode categorical source port",
            "no pairing identification without a trace comparison"),
    Outcome("full-analytic-comparison",
            "factorial HKR intertwines the completed source with df-wedge+u*d",
            "replacement of the finite analytic witness tree",
            "no global rapid-decay or thimble statement"),
    Outcome("equivariant-polarized-bridge",
            "Coxeter, Moser, and both pairings commute through source maps",
            "transported higher cells and categorical polarization",
            "homological equivariance alone is insufficient"),
    Outcome("first-higher-obstruction",
            "a nonzero cohomology class survives the admitted completion",
            "the first exact nonfillable word and its bidegree",
            "no permanent exclusion of richer source data"),
    Outcome("missing-cyclic-datum",
            "the diagonal map exists but Connes/trace compatibility has no source",
            "a precise required bimodule, trace, or Calabi--Yau datum",
            "no claim that matrix factorizations lack such data"),
)


@dataclass(frozen=True, slots=True)
class Interface:
    identifier: str
    source: str
    target: str
    required_witness: str


INTERFACES = (
    Interface("koszul-bar", "diagonal Koszul resolution", "normalized bimodule bars",
              "explicit chain maps, augmentation, and homotopy"),
    Interface("divided-curvature", "Koszul comparison", "MF diagonal comparison",
              "perturbed square with f(x)-f(X) curvature"),
    Interface("bar-curvature", "ordinary normalized bars", "curved bars",
              "alternating insertion and recursive fillers"),
    Interface("connes", "curved bars", "negative-cyclic bars",
              "mixed relation and u-adic/word-completed lift"),
    Interface("completion", "finite perturbation words", "completed word carrier",
              "complete filtration, local finiteness, and master equation"),
    Interface("specialization", "formal curvature parameter", "actual f at t=1",
              "termination, resummation, or an independent topology"),
    Interface("morita-source", "HH(End(K))", "matrix-factorized diagonal",
              "positive-length chain map or explicit bimodule"),
    Interface("chern-source", "categorical periodic class", "completed bar cycle",
              "cycle equation and source identification"),
    Interface("factorial-hkr", "completed normalized bars", "twisted forms",
              "coefficientwise chain map with standard 1/n! convention"),
    Interface("pairing", "MF negative-cyclic trace", "residue/intersection form",
              "entrywise descent or adjoint comparison"),
    Interface("transport", "family/Coxeter source", "completed comparison",
              "chain naturality and oriented higher filler"),
    Interface("typed-side-port", "ETP proof or guarded EML jet", "intersection carrier",
              "signature-preserving adapter, not endpoint equality"),
)


@dataclass(frozen=True, slots=True)
class Completion:
    identifier: str
    carrier: str
    decisive_test: str
    implication: str


COMPLETIONS = (
    Completion("word", "product over perturbation-word depth",
               "finitely many colored words and finite chains in every depth",
               "formal recursive lift"),
    Completion("bar-length", "product over normalized bar length",
               "finite-band differential is componentwise defined",
               "completed Hochschild carrier"),
    Completion("u-adic", "power series in the Connes parameter u",
               "coefficientwise negative-cyclic equation",
               "ordinary negative-cyclic completion"),
    Completion("curvature-t-adic", "power series in an auxiliary curvature t",
               "each perturbation raises t-order",
               "formal deformation from the uncurved comparison"),
    Completion("t-equals-one", "specialization of the formal deformation",
               "termination, algebraic summation, or analytic convergence",
               "literal curved object rather than a formal family"),
)


@dataclass(frozen=True, slots=True)
class Control:
    identifier: str
    forbidden_shortcut: str
    witness: str


CONTROLS = (
    Control("endpoint-is-map", "infer a comparison from common homology", "chain square"),
    Control("finite-is-complete", "rename two exact layers as all-order", "master equation"),
    Control("formal-is-specialized", "put t=1 in an arbitrary formal series", "specialization gate"),
    Control("mf-is-koszul", "forget the divided-difference perturbation", "delta squared"),
    Control("diagonal-is-morita", "identify the kernel with HH(End(K))", "source arrow"),
    Control("hkr-is-strict-unscaled", "drop factorial normalization", "B versus d"),
    Control("homology-pairing-is-categorical", "rename the residue form", "trace comparison"),
    Control("minimal-is-equivariant", "lift Coxeter after projection only", "source naturality"),
    Control("cell-by-adjacency", "declare a higher cell from matching labels", "oriented boundary"),
    Control("replay-as-proof", "treat old report execution as new evidence", "new local equation"),
    Control("eml-endpoint-is-adapter", "equate a local value with a typed compiler", "guarded map"),
    Control("etp-truth-is-constructor", "infer a proof cell from semantic equality", "signature admission"),
)


SCHEDULE = (
    (431, "charter", "separate comparison, completion, source, and specialization gates"),
    (432, "koszul-bar", "construct the uncurved diagonal comparison"),
    (433, "curvature", "perturb the comparison by the E6 divided differences"),
    (434, "word-completion", "construct the symbolic completed perturbation carrier"),
    (435, "negative-cyclic", "add Connes words and classify higher recursion"),
    (436, "categorical-source", "attach HH(End(K)) and a Chern-source candidate"),
    (437, "analytic", "compare with the full factorial-HKR twisted complex"),
    (438, "coherence", "construct the common higher comparison cells"),
    (439, "pairing", "test categorical/residue pairing compatibility"),
    (440, "transport", "test Moser, Gauss--Manin, and Coxeter naturality"),
    (441, "falsifiers", "change gauge and singularity; probe ETP and EML ports"),
    (442, "publication", "independent review, theorem, ledger, atlas, and capstone"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    outcomes: tuple[Outcome, ...]
    interfaces: tuple[Interface, ...]
    completions: tuple[Completion, ...]
    controls: tuple[Control, ...]
    schedule: tuple[tuple[int, str, str], ...]
    preselected_outcomes: int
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
    checks = (
        pins, len(OUTCOMES) == 8, len(INTERFACES) == 12,
        len(COMPLETIONS) == 5, len(CONTROLS) == 12,
        tuple(row[0] for row in SCHEDULE) == tuple(range(431, 443)),
        not any(row.preselected for row in OUTCOMES),
        {row.identifier for row in COMPLETIONS}
        >= {"word", "u-adic", "curvature-t-adic", "t-equals-one"},
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, OUTCOMES, INTERFACES, COMPLETIONS,
        CONTROLS, SCHEDULE, sum(row.preselected for row in OUTCOMES), 0,
        sum(not check for check in checks),
        "eight-competing-outcomes-govern-a-typed-koszul-bar-mf-analytic-campaign-while-formal-completion-specialization-and-categorical-sourcing-remain-independent-gates",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.outcomes) == 8 and len(report.interfaces) == 12
        and len(report.completions) == 5 and len(report.controls) == 12
        and len(report.schedule) == 12 and report.preselected_outcomes == 0
        and report.predecessor_builders_called == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 431 completed diagonal bridge charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
