"""Work 419 charter for the E6 curved-bar intersection campaign.

The charter admits several outcomes and freezes the exact interfaces and
stop conditions.  It reads predecessor identifiers and hashes, but does not
execute predecessor builders.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work419-curved-bar-intersection-charter/v1"
EXPECTED_REPORT_DIGEST = "f3742fa6a958f16de3b3939c3c58f9de2c27a6df9a01495c50cb7cdf5a460589"
SOURCE_PINS = (
    ("apoly/e6_intersection_theorem.py",
     "797234dfec1220635f48cfe5f353bfdbf00beff7e553f79b0aa69cda189b6477",
     "Coh_poly/work418-e6-intersection-theorem/v1",
     "8a5d8e66f8180a0f9cacc85bdbc75c85d6718801a4ec6ed7fa6e1ee3bd1720d4"),
    ("apoly/e6_curved_hkr_completion.py",
     "b801ad2d9212d6803b6815144991f79e5cbfd72046082f0d2b72929f5b812427",
     "Coh_poly/work410-e6-curved-hkr-completion/v1",
     "2847e016449b2da53736bd1138e8629fbb95d4a93068b76ae07ac0e23c977390"),
    ("apoly/e6_socle_fold_naturality.py",
     "361d9b922fae25ffafef9868f1eaf11d43e67bf2b876ceebcd18975100246485",
     "Coh_poly/work412-e6-socle-fold-naturality/v1",
     "0cfc43013af22f6ed42cb26cb9fa1328dabf803400fb143672005de080aba98a"),
    ("apoly/e6_adapter_cell_complex.py",
     "410e079b09b23257b762ea6c15f3b368d418fa59ecad7c1accbe7c79e871f1dc",
     "Coh_poly/work417-e6-adapter-cell-complex/v1",
     "f23624b4b0276a9d4f22d34ec4665952059ea7b07b5567b8188d14f379583f86"),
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
class CandidateOutcome:
    identifier: str
    success_condition: str
    value_if_true: str
    stop_condition: str
    preselected: bool


OUTCOMES = (
    CandidateOutcome(
        "mf-sourced-periodic-lift",
        "an explicit Hochschild/Morita source maps to a corrected curved-Connes cycle",
        "closes the categorical MF/negative-cyclic and periodic-naturality facets",
        "source comparison fails or is only theorem-backed", False,
    ),
    CandidateOutcome(
        "horizontal-curved-bar-lift",
        "a normalized bar HPL section realizes the prescribed horizontal class",
        "closes the bar-to-twisted and Moser-natural chain facets",
        "the lift lacks a proved MF Chern-source identification", False,
    ),
    CandidateOutcome(
        "finite-order-bar-resolution",
        "one or more exact perturbation layers are constructed with a recursive obstruction",
        "locates the missing higher words and their growth law",
        "no all-order convergence or completion argument", False,
    ),
    CandidateOutcome(
        "source-level-pbc-span",
        "explicit maps and homotopies compare proof P, bar B, and analytic C sources",
        "upgrades P->H<-C to a chain-level intersection",
        "only a common retract or mapping cylinder is available", False,
    ),
    CandidateOutcome(
        "equivariant-intersection",
        "pairing and Coxeter actions commute through the new source maps",
        "adds an earned higher coherence cell",
        "equivariance exists only after projection to H_E6", False,
    ),
    CandidateOutcome(
        "new-hochschild-cells-required",
        "a rank, degree, or naturality obstruction survives every admitted finite model",
        "specifies the cells required by a later categorical construction",
        "the obstruction is inferred only from absent code", False,
    ),
)


@dataclass(frozen=True, slots=True)
class Interface:
    identifier: str
    source: str
    target: str
    required_witness: str
    forbidden_shortcut: str


INTERFACES = (
    Interface("bar-hkr", "normalized Hochschild bars", "differential forms",
              "literal projection, section, and b-homotopy",
              "ordinary HKR homology is not a curved chain map"),
    Interface("curvature-hpl", "ordinary HKR section", "curved bar cycle",
              "coefficientwise perturbation recursion",
              "one cancelled residual is not an all-order completion"),
    Interface("connes-de-rham", "Connes B", "de Rham d",
              "mixed-complex intertwining or explicit homotopy",
              "curvature-only closedness is not periodicity"),
    Interface("mf-morita", "Hochschild chains of End(K)", "curved commutative bars",
              "chain map, bimodule, or sharply scoped source port",
              "a unary boundary-bulk trace is not categorical HH"),
    Interface("horizontal", "corrected negative-cyclic chain", "Gauss--Manin carrier",
              "the four known residuals cancel after folding",
              "defining the target coefficients is not source naturality"),
    Interface("proof-bar", "proof-occurrence resolution P", "bar resolution B",
              "chain map plus retract compatibility",
              "a shared augmentation alone is not a direct adapter"),
    Interface("bar-analytic", "bar resolution B", "analytic twisted resolution C",
              "chain map or mapping-cylinder comparison with homotopy",
              "isomorphic homology does not identify kernels"),
    Interface("pairing", "bar/MF pairing", "residue/intersection polarization",
              "entrywise or adjointness comparison",
              "nonzero rank is not pairing compatibility"),
    Interface("transport", "Coxeter or Moser action", "source resolutions",
              "chain naturality before projection",
              "minimal equivariance is not automatically source equivariance"),
    Interface("higher-cell", "two source comparison paths", "one coherent diagram",
              "an oriented boundary and checked filler equation",
              "commuting labels do not create a cell"),
)


@dataclass(frozen=True, slots=True)
class Control:
    identifier: str
    mutation: str
    decisive_witness: str


CONTROLS = (
    Control("unit-bars", "allow units in normalized bar slots", "normalization quotient"),
    Control("wrong-b-sign", "remove the cyclic Hochschild face", "b squared"),
    Control("wrong-curvature-sign", "insert f without alternating suspension signs",
            "b b0+b0 b and b0 squared"),
    Control("ignore-connes", "call a curved b-cycle negative-cyclic", "B compatibility"),
    Control("truncate-is-complete", "rename a finite perturbation window as completion",
            "filtration/convergence theorem"),
    Control("unary-is-morita", "use the rank-one trace as the whole categorical source",
            "six-dimensional target admission"),
    Control("target-defined-source", "manufacture a source lift solely from desired projection",
            "independent MF or bar-cycle equation"),
    Control("common-retract-is-map", "infer P<->C from P->H<-C", "direct chain equation"),
    Control("minimal-is-source", "lift Coxeter equivariance by naming it", "differential naturality"),
    Control("fill-open-horns", "attach MF, EML, or thimble facets by adjacency",
            "typed oriented boundary"),
)


SCHEDULE = (
    (419, "charter", "freeze outcomes, interfaces, controls, and stop conditions"),
    (420, "normalized-bar", "construct exact finite multigraded bar splittings"),
    (421, "mixed-hpl", "add curvature and Connes perturbation layers"),
    (422, "mf-source", "probe positive-length End(K) Hochschild/Morita data"),
    (423, "horizontal-lift", "lift the prescribed periodic correction into bars"),
    (424, "moser-naturality", "test source and folded Getzler naturality"),
    (425, "proof-bar", "construct the P-to-B comparison"),
    (426, "bar-analytic", "construct B-to-C comparison or mapping cylinder"),
    (427, "pairing-transport", "test pairings and Coxeter/Moser equivariance"),
    (428, "higher-coherence", "fill earned cells and run orthogonal controls"),
    (429, "independent-theorem", "classify layers and reconstruct independently"),
    (430, "publication", "publish Theory 28, ledger, atlas, capstone, and work note"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    outcomes: tuple[CandidateOutcome, ...]
    interfaces: tuple[Interface, ...]
    controls: tuple[Control, ...]
    schedule: tuple[tuple[int, str, str], ...]
    admission_rank: int
    promotion_gates: int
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
        pins, len(OUTCOMES) == 6, len(INTERFACES) == 10,
        len(CONTROLS) == 10, tuple(row[0] for row in SCHEDULE) == tuple(range(419, 431)),
        not any(row.preselected for row in OUTCOMES),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, OUTCOMES, INTERFACES, CONTROLS,
        SCHEDULE, 6, 10, sum(row.preselected for row in OUTCOMES), 0,
        sum(not check for check in checks),
        "six-competing-outcomes-and-ten-typed-interfaces-govern-a-finite-curved-bar-intersection-campaign-with-no-preselected-ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.outcomes) == 6 and len(report.interfaces) == 10
        and len(report.controls) == 10 and len(report.schedule) == 12
        and report.admission_rank == 6 and report.promotion_gates == 10
        and report.preselected_outcomes == 0
        and report.predecessor_builders_called == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 419 curved-bar intersection charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
