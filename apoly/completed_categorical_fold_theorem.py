"""Work 454 theorem: completed categorical closure and nested fold tower.

This is a read-only aggregation of Works 443--453.  It verifies immutable
source/report pins without importing or replaying predecessor builders.  The
Work-452 suspension correction explicitly supersedes Work 451's naming of the
raw weighted action: the latter is product monodromy and the E6/A2 Coxeter
action is its one-fold-suspended negative.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work454-completed-categorical-fold-theorem/v1"
EXPECTED_REPORT_DIGEST = "54badbc98cf4f7fb6946e68766852b6b75d5d56ad9257d1dfa9fa8355d5586cc"
SOURCE_PINS = (
    ("apoly/categorical_closure_charter.py",
     "1de56c94f2fc2dcdd3f290f449c371a28abf8105530156fd06a6af905527dd6c",
     "Coh_poly/work443-categorical-closure-charter/v1",
     "87094cd00bdcea8b40e6e38ca4042cbc372cdfd988871df1c1f2e41b0f28c44a"),
    ("apoly/diagonal_hkr_sdr.py",
     "0cf0cb047cfe87fc2c829b91a172bbedfcb478182f609c4e3c7351925f9e3fcd",
     "Coh_poly/work444-diagonal-hkr-sdr/v1",
     "84a563786a6cada46c5c4334f736a406f95bf75f0309816a5d4b789c6a043e37"),
    ("apoly/completed_ordered_hpl.py",
     "dd3f88c9b64c066fd5d63ff11db167930517270539e21d6347ffd4b9668b631f",
     "Coh_poly/work445-completed-ordered-hpl/v1",
     "72384ea1b3a2bbafdd90d6e2c1dea08317ca3d7e53cc0a70d26ee01a83eafa6b"),
    ("apoly/factorial_hkr_kernel_contraction.py",
     "e66d4a08e93b11328663dda96cfea2188ad84f086d6388eeac34c974335deb9c",
     "Coh_poly/work446-factorial-hkr-kernel-contraction/v1",
     "091bea3766aa22eaed1125410d545d822d0a3f89fe294d0515301f7b61a70c76"),
    ("apoly/coordinate_order_homotopy.py",
     "3190051903e0bc92e66b117ff2b4e565db9aebda120477f1b4ef2b1e3391c1c7",
     "Coh_poly/work447-coordinate-order-homotopy/v1",
     "9f94455e980a036b4e5590b18aa47720920fba67e25c2f1185cc638145037792"),
    ("apoly/e6_morita_bar_kernel.py",
     "cc319850733c0b8e6d66ab0560425ac68d03d2e26c35e2d1bf19fd41019bcc8e",
     "Coh_poly/work448-e6-morita-bar-kernel/v1",
     "f842b35170fed47681e2978440ae0f5878674cc9469c14319f36d689592cac2e"),
    ("apoly/e6_cyclic_morita_source.py",
     "77de0459ef16486a3129dde94c6717bdc6bbb4c380dabe7a9ca299f8141895b6",
     "Coh_poly/work449-e6-cyclic-morita-source/v1",
     "fd64cf16707dc947281e99f6143fa4d75dd6066239f9ee4c030bba5793268380"),
    ("apoly/e6_categorical_pairing_comparison.py",
     "fc1599dccf51a460b531b40b0213579ea9517b8e67e8bc4cc619b055c08f020c",
     "Coh_poly/work450-e6-categorical-pairing-comparison/v1",
     "ca00f62854d22c2714197a97c23bef2c4ce069f9d8ddc67297a14e3c45376fbd"),
    ("apoly/e6_completed_categorical_symmetry.py",
     "054b2d7fb72394f852baa1a231b3bf50a5b23164c1c6f86eab02ed5009df77ad",
     "Coh_poly/work451-e6-completed-categorical-symmetry/v1",
     "c4d883083bae09e96ba4fc83b9c20856c395a336ee78d0c1b8c446a12a82f090"),
    ("apoly/a2_nonisolated_closure_controls.py",
     "3221a0a59a502762d9266f303f280ca0b59f9c4495b03c54f97dcbd153cd4435",
     "Coh_poly/work452-a2-nonisolated-closure-controls/v1",
     "59d420478ac29d3dd57c33ebfad22259caa4a0f67bf6cb2f0b93731f73e8a13e"),
    ("apoly/completed_fold_higher_adapters.py",
     "d9fb69050dceb1d638f102266175064dd1e434c04a0c12be0ba36a939d49dec8",
     "Coh_poly/work453-completed-fold-higher-adapters/v1",
     "7a4734be0de391aef09d4c0b580af27c3a77c727e25e79c176f098702a6ca7d8"),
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
        "completed-factorial-hkr-sdr", "proved-continuous-special-sdr",
        "factorial HKR and its corrected section form a continuous special deformation retract from product-completed curved negative-cyclic bars to twisted forms",
        ("j=I(qI)^-1", "H_q=(1-jq)H", "qj=1",
         "D H_q+H_q D=1-jq", "qH_q=H_qj=H_q^2=0"),
        "the section remains coordinate-labelled as a representative",
    ),
    TheoremLayer(
        "coordinate-order-coherence", "proved-internal-homotopy",
        "the x-first and y-first factorial sections are homotopic through the completed HKR kernel",
        ("Delta=j_x-j_y", "q Delta=0", "S=H_q Delta",
         "D S+S d=Delta", "first difference has 26 terms"),
        "literal chain representatives are not equal",
    ),
    TheoremLayer(
        "compact-generator-diagonal", "proved-explicit-plus-theorem",
        "End(K), the Morita bar kernel, and K-dual tensor K recover the stabilized diagonal",
        ("16 dg matrix units", "256 Leibniz checks", "4096 associativity checks",
         "1024 balanced evaluation checks", "Dyckerhoff compact-generator theorem"),
        "the infinite bar coend remains virtual",
    ),
    TheoremLayer(
        "categorical-cyclic-source", "proved-chain-map-and-quasi-isomorphism",
        "the second-kind negative-cyclic complex of End(K) maps quasi-isomorphically to the completed bar carrier",
        ("Psi=j sigma tr_nabla iota_*", "192 sign-adapter tests",
         "Chung--Kim--Kim mixed-complex HKR theorem", "six Jacobi modes"),
        "explicit inverse End(K) bar-word cycles are not materialized",
    ),
    TheoremLayer(
        "categorical-pairing", "proved-exact-normalization",
        "the canonical matrix-factorization pairing is negative the Grothendieck residue pairing in two variables",
        ("Brown--Walker sign (-1)^(n(n+1)/2)=-1", "rank-six Gram",
         "determinant -1/2985984", "K_W=-u^2 K_MF"),
        "the theorem uses isolated/proper hypotheses",
    ),
    TheoremLayer(
        "completed-symmetry", "proved-with-suspension-correction",
        "weighted product monodromy acts on the whole completion and the one-fold-suspended negative gives the E6 Coxeter action; geometric and split lifts are homotopic",
        ("slotwise action", "kernel-fixed split action",
         "S=H_q(T_slot-T_split)", "C=-T_weight",
         "E6 exponents 1,4,5,7,8,11"),
        "Work 451's raw-Coxeter nomenclature is superseded by Work 452",
    ),
    TheoremLayer(
        "positive-negative-controls", "proved-A2-and-separated-nonisolate",
        "A2 carries the full rank-two closure while W=x^3 retains completed HKR but loses finite/proper categorical promotion",
        ("A2 rank two and determinant -1/36", "A2 Coxeter order three",
         "nonisolated Jacobi dimensions 1,3,...,13",
         "H^even End=H^odd End=Q[y]"),
        "nonisolated replacement categories and pairings remain open",
    ),
    TheoremLayer(
        "nested-fold-higher-geometry", "proved-special-sdr-and-scoped-ports",
        "bar-to-forms and forms-to-Jacobian retracts compose into a nested semantic fold with strict split-lift and homotopy-pasting coherence",
        ("P=rq", "I=js", "H=H_q+jh_Hq",
         "ker(rq)=ker(q) plus j ker(r)", "orders 6,6,3",
         "two external dg 2-cells and one external dg 3-cell",
         "safe-real EML Euler weights"),
        "native magma ETP, complex LogLift, and suspension parity are not inferred",
    ),
)


@dataclass(frozen=True, slots=True)
class Correction:
    prior_work: int
    corrected_work: int
    prior_object: str
    corrected_identification: str
    preserved_results: tuple[str, ...]
    superseded_claim: str


CORRECTION = Correction(
    451, 452, "weighted coordinate action T_weight",
    "T_weight is Thom--Sebastiani product monodromy; C=-T_weight is the one-fold-suspended E6 Coxeter action",
    ("whole-carrier continuity", "chain equivariance", "pairing preservation",
     "kernel-fixed splitting", "comparison homotopy", "derived transport"),
    "the raw weighted action itself is the integral E6 Coxeter action",
)


@dataclass(frozen=True, slots=True)
class Frontier:
    identifier: str
    status: str
    required_witness: str


FRONTIERS = (
    Frontier("explicit-categorical-inverse", "open-chain-refinement",
             "corrected End(K) negative-cyclic representatives and a displayed inverse/homotopy for Psi"),
    Frontier("complex-eml", "open-typed-port",
             "LogLift/deck semantics and a branch-compatible EML-to-completed comparison"),
    Frontier("global-rapid-decay", "open-global-analysis",
             "thimbles, analytic continuation, and comparison to the local algebraic carrier"),
    Frontier("all-isolated-singularities", "open-parametric-theorem",
             "a hypothesis-level construction beyond the E6 and A2 positive fixtures"),
    Frontier("nonisolated-categorical-replacement", "open-boundary",
             "a nonproper/relative cyclic target and replacement residue pairing"),
    Frontier("complete-local-move-theory", "open-global-theory",
             "generators and coherences for semantic equivalence beyond the constructed fold tower"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    layers: tuple[TheoremLayer, ...]
    correction: Correction
    frontiers: tuple[Frontier, ...]
    theorem_layers: int
    former_work442_frontiers_closed: tuple[str, ...]
    former_work442_frontiers_remaining: tuple[str, ...]
    completed_categorical_closure: bool
    nested_fold_theorem: bool
    explicit_strict_categorical_inverse: bool
    complex_eml_bridge: bool
    universal_global_theory_claimed: bool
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
    closed = ("completed-hkr-kernel", "categorical-morita-source",
              "categorical-pairing", "whole-carrier-symmetry",
              "coordinate-gauge-homotopy")
    remaining = ("complex-eml", "rapid-decay")
    checks = (
        pins, len(LAYERS) == 8, len(FRONTIERS) == 6,
        CORRECTION.prior_work == 451 and CORRECTION.corrected_work == 452,
        len(closed) == 5, len(remaining) == 2,
        all(layer.witnesses and layer.boundary for layer in LAYERS),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, LAYERS, CORRECTION, FRONTIERS,
        len(LAYERS), closed, remaining, True, True, False, False, False, 0,
        sum(not check for check in checks),
        "the-E6-completed-bar-carrier-is-now-continuously-deformation-retract-equivalent-to-twisted-forms-and-through-a-genuine-second-kind-cyclic-Morita-source-to-the-compact-generator-category-with-canonical-pairing-and-suspension-corrected-Coxeter-transport-while-a-second-contracted-fold-to-Jacobian-forms-provides-strictly-composable-lifts-and-three-dimensional-homotopy-coherence-A2-confirms-the-isolated-mechanism-and-the-nonisolate-control-localizes-the-properness-boundary-with-complex-EML-global-rapid-decay-explicit-categorical-inverses-and-complete-local-moves-retained-as-open-ports",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.theorem_layers == len(report.layers) == 8
        and len(report.frontiers) == 6
        and report.correction.corrected_work == 452
        and "product monodromy" in report.correction.corrected_identification
        and len(report.former_work442_frontiers_closed) == 5
        and report.former_work442_frontiers_remaining == ("complex-eml", "rapid-decay")
        and report.completed_categorical_closure and report.nested_fold_theorem
        and not report.explicit_strict_categorical_inverse
        and not report.complex_eml_bridge
        and not report.universal_global_theory_claimed
        and report.predecessor_builders_called == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 454 completed categorical fold theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
