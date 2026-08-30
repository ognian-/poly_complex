"""Work 429: layered theorem for the curved-bar intersection campaign.

This module classifies exactly what Works 419--428 earned.  It reads frozen
source identifiers and hashes but does not execute predecessor builders.
Finite perturbation windows, macro resolutions, and categorical source ports
remain separately typed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work429-e6-curved-bar-intersection-theorem/v1"
EXPECTED_REPORT_DIGEST = "e3e1b2eb37adf858f8336b32f591999fd43a7460f55233126fcc4012bc4cddca"
SOURCE_PINS = (
    ("apoly/curved_bar_intersection_charter.py",
     "7b079b40697eb2cd407597fbbb10c273e963ce38ee63b91ce7ed02462485126a",
     "Coh_poly/work419-curved-bar-intersection-charter/v1",
     "f3742fa6a958f16de3b3939c3c58f9de2c27a6df9a01495c50cb7cdf5a460589"),
    ("apoly/e6_normalized_bar_splitting.py",
     "2a323a12024af0949b22bb93c09cd7d892ee643c9c17b80fcf8a0e6d5511770d",
     "Coh_poly/work420-e6-normalized-bar-splitting/v1",
     "895844d2144ac47d52c4e0cd10172aa56c179119473b3ab75ab1e8c608b315c6"),
    ("apoly/e6_mixed_bar_hpl.py",
     "7cb83b1be9812682fd7c4dcaea78af52f72eb4d0b72ddfd05a6314db1d8d2715",
     "Coh_poly/work421-e6-mixed-bar-hpl/v1",
     "3d862546906bb407dc96fe02038700bd7e22bcb03ebf740ee45163733c5c7cca"),
    ("apoly/e6_matrix_factorized_diagonal.py",
     "365b16c2eedbcc0a0fc8e529964003a3e009ab0f7b2a9786c9f1d4f2ee97b08f",
     "Coh_poly/work422-e6-matrix-factorized-diagonal/v1",
     "20aecc6dbea793a0f3ea6dba43263479c4cacccd00a636e9ab5de67f49df15fb"),
    ("apoly/e6_horizontal_bar_lift.py",
     "6ed9cce3bc9643891e9d7dda09c2bd94a828bca75589035dee1bd50f4feaef26",
     "Coh_poly/work423-e6-horizontal-bar-lift/v1",
     "6044dae79ac3cf49535765621e50827f929d7a61007d638c5913b8f4b2433dc5"),
    ("apoly/e6_bar_moser_connection.py",
     "f239503a20d232f0fb938a1494ec9e1442b0955a203aeffae5ccf7781b1d5380",
     "Coh_poly/work424-e6-bar-moser-connection/v1",
     "97f9e731828822fa0a0510ff8b1d8d06e0321eb29cb4ac107d5169e4ba3e5563"),
    ("apoly/e6_proof_bar_biresolution.py",
     "747275a5622fb118e41a40da2ceee92fcc30dc2f334005add497c5245175e4e2",
     "Coh_poly/work425-e6-proof-bar-biresolution/v1",
     "5a2171f392fd94f74ae50ceee9af13581c52cae416de3d5c7b791bda3c593da9"),
    ("apoly/e6_proof_bar_analytic_triresolution.py",
     "9fb05e99ba9cf599e34def8583421e3a99c01df467bb1898c48b7187b1cfb9e5",
     "Coh_poly/work426-e6-proof-bar-analytic-triresolution/v1",
     "25dcc3594e8650f0398c3f9379a5e90ef4776e3f22e66bcf957c74a096390e5d"),
    ("apoly/e6_triresolution_polarization.py",
     "34251eb74f36e21004341f1ef66751948c4d42c5ba2be5309bccad25bf42eb5f",
     "Coh_poly/work427-e6-triresolution-polarization/v1",
     "d938e6762793c2c9ae85eb53e9deb4694299b739a2b78daa3f2d3d5312323ded"),
    ("apoly/e6_second_bar_coherence.py",
     "d03458a46b2fb9ca1335f2318d178b22041515008e788dbc63de359d20476e3d",
     "Coh_poly/work428-e6-second-bar-coherence/v1",
     "4b6a3ad8ecc4c13831cd8c822ffd99911233d43f10e1f091927251e11a295638"),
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
    literal_witnesses: tuple[str, ...]
    boundary: str


LAYERS = (
    TheoremLayer(
        "normalized-mixed-bar", "proved-finite-window",
        "standard factorial HKR intertwines Connes B with de Rham d and the first mixed perturbation layer splits for all six E6 classes",
        ("442 first-layer filler terms", "27 factorial HKR equations",
         "six exact second curvature-Connes fillers with 535 terms"),
        "third tails are nonzero; no convergence or all-order completion theorem",
    ),
    TheoremLayer(
        "matrix-factorized-source", "proved-port",
        "the stabilized diagonal of x^3+y^4 is a literal rank-six identity-kernel trace port",
        ("4 by 4 odd factorization squares to f_left-f_right",
         "diagonal regular sequence 3x^2,4y^3", "six-dimensional quotient"),
        "End(K)-to-diagonal and diagonal-to-bar chain maps remain absent",
    ),
    TheoremLayer(
        "horizontal-moser", "proved-finite-window",
        "the four prescribed horizontal coefficients have standard-HKR bar representatives and localized Moser transport is strict before folding",
        ("four exact rational corrections", "38 bar commutator tests",
         "180 Cartan/form equations"),
        "the transported jet is not a completed MF-sourced negative-cyclic cycle",
    ),
    TheoremLayer(
        "three-source-resolution", "proved-macro",
        "proof, normalized-bar equation, and analytic HPL witness sources admit a common four-term SDR resolution",
        ("378-837-615-150 triresolution", "150 necessary cubes",
         "exact projections to P tensor B and the analytic witness tree"),
        "the analytic factor is the Work-400 finite witness window, not the full twisted complex",
    ),
    TheoremLayer(
        "equivariant-polarized-resolution", "proved-after-stabilization",
        "a contractible uniformization makes the common resolution equivariant for Coxeter monodromy and the residue/intersection polarization",
        ("432-972-726-180 uniform resolution", "330 naive missing images repaired",
         "180 Coxeter four-prisms", "pairing radical equals the 426-dimensional kernel"),
        "the descended form is homological and is not yet the MF categorical pairing",
    ),
    TheoremLayer(
        "recursive-higher-cells", "proved-second-layer",
        "all curvature-Connes second residuals and the unit pure-curvature second residual split into normalized fillers",
        ("450 mixed residual terms to 535 fillers",
         "320 unit residual terms to 726 fillers",
         "427 fu^2, 889 f^2u, and 10148 f^3 next-tail terms"),
        "the perturbation grid reopens and its second-layer cells are not yet equivariantly stabilized",
    ),
)


@dataclass(frozen=True, slots=True)
class OutcomeDecision:
    identifier: str
    status: str
    evidence: str
    ontology_frozen: bool


OUTCOMES = (
    OutcomeDecision("mf-sourced-periodic-lift", "open-strengthened-source",
                    "matrix-factorized diagonal and rank-six trace port exist; the two Morita/bar arrows do not", False),
    OutcomeDecision("horizontal-curved-bar-lift", "finite-window-established",
                    "four horizontal coefficients lift and are Moser-natural through the declared jet", False),
    OutcomeDecision("finite-order-bar-resolution", "established",
                    "two mixed layers and one full unit curvature layer split, with explicit recursive tails", False),
    OutcomeDecision("source-level-pbc-span", "macro-established",
                    "a literal triresolution compares P, B, and the finite analytic HPL witness resolution", False),
    OutcomeDecision("equivariant-intersection", "established-after-stabilization",
                    "Coxeter and polarization lift through all degrees after an explicit contractible repair", False),
    OutcomeDecision("new-hochschild-cells-required", "recursive-cells-exhibited",
                    "six mixed two-cells and nonzero third words are explicit, but no permanent obstruction is declared", False),
)


@dataclass(frozen=True, slots=True)
class InterfaceDecision:
    identifier: str
    status: str
    witness: str


INTERFACES = (
    InterfaceDecision("bar-hkr", "literal-finite", "normalized projections, sections, and exact multigraded b-fillers"),
    InterfaceDecision("curvature-hpl", "literal-two-layers", "first layer for six classes; full second mixed layer and unit pure layer"),
    InterfaceDecision("connes-de-rham", "literal", "standard 1/n! HKR gives 27/27 equations"),
    InterfaceDecision("mf-morita", "source-port-only", "stabilized diagonal exists; chain arrows remain open"),
    InterfaceDecision("horizontal", "literal-finite", "four corrected bar representatives fold to the prescribed coefficients"),
    InterfaceDecision("proof-bar", "literal", "126-195-75 common biresolution with 75 squares"),
    InterfaceDecision("bar-analytic", "literal-macro", "378-837-615-150 triresolution with 150 cubes"),
    InterfaceDecision("pairing", "literal-homological", "pullback radical is the augmentation kernel and C=GD descends"),
    InterfaceDecision("transport", "literal-after-stabilization", "M and D commute with d and h in every degree"),
    InterfaceDecision("higher-cell", "literal-finite", "75 squares, 150 cubes, 180 transport prisms, and six mixed bar cells"),
)


@dataclass(frozen=True, slots=True)
class Frontier:
    identifier: str
    missing_witness: str
    falsely_closed: bool


FRONTIERS = (
    Frontier("all-order-negative-cyclic", "filtration/convergence or recursive closed formula", False),
    Frontier("mf-to-bar", "End(K)-diagonal Morita map and diagonal-normalized-bar trace map", False),
    Frontier("full-analytic-source", "comparison with the full relative twisted complex beyond the finite witness tree", False),
    Frontier("second-layer-equivariance", "uniform attachment of the six uneven mixed cells and their products", False),
    Frontier("categorical-pairing", "MF negative-cyclic pairing comparison", False),
    Frontier("global-rapid-decay", "complete analytic thimble/continuation chains", False),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    layers: tuple[TheoremLayer, ...]
    outcomes: tuple[OutcomeDecision, ...]
    interfaces: tuple[InterfaceDecision, ...]
    frontiers: tuple[Frontier, ...]
    theorem_layers: int
    earned_outcomes: int
    open_or_partial_outcomes: int
    literal_interfaces: int
    falsely_closed_frontiers: int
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
    earned = sum(row.status in {
        "established", "macro-established", "established-after-stabilization",
        "finite-window-established", "recursive-cells-exhibited",
    } for row in OUTCOMES)
    partial = len(OUTCOMES) - earned
    literal = sum(row.status.startswith("literal") for row in INTERFACES)
    checks = (
        pins, len(LAYERS) == 6, len(OUTCOMES) == 6,
        len(INTERFACES) == 10, len(FRONTIERS) == 6,
        not any(row.ontology_frozen for row in OUTCOMES),
        not any(row.falsely_closed for row in FRONTIERS),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, LAYERS, OUTCOMES, INTERFACES,
        FRONTIERS, len(LAYERS), earned, partial, literal,
        sum(row.falsely_closed for row in FRONTIERS), 0,
        sum(not check for check in checks),
        "a-finite-window-curved-bar-intersection-theorem-now-connects-normalized-HKR-MF-diagonal-horizontal-Moser-proof-bar-analytic-resolutions-and-E6-polarization-through-explicit-higher-cells-while-all-order-categorical-and-global-analytic-promotions-remain-typed-frontiers",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.theorem_layers == len(report.layers) == 6
        and len(report.outcomes) == 6
        and report.earned_outcomes == 5
        and report.open_or_partial_outcomes == 1
        and len(report.interfaces) == 10 and report.literal_interfaces == 9
        and len(report.frontiers) == 6 and report.falsely_closed_frontiers == 0
        and report.predecessor_builders_called == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 429 E6 curved-bar intersection theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
