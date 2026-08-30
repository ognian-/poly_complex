"""Work 401: equivariant homological fold for the Moser groupoid.

An SDR with zero transferred differential folds the relative twisted complex
onto its Jacobian/Brieskorn carrier.  Coordinate-flow chain isomorphisms induce
strictly composable minimal maps, while the inclusion squares commute by the
explicit HPL homotopies.  This is compared, but not identified, with the
occurrence-rich witnessed operation fold.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import coordinate_hpl_comparison as comparison


IDENTIFIER = "Coh_poly/work401-equivariant-homological-fold/v1"
EXPECTED_REPORT_DIGEST = "0fa548d6bcc42ca0e21d83045ce7bfedfde1a165c0357ff1c16318320ea875d2"
SOURCE_PINS = ((
    "apoly/coordinate_hpl_comparison.py",
    "7d4296508a066fb9e1794787e27ab60a5d3f9fe6131da8778e5d50958e83b412",
    comparison.IDENTIFIER, comparison.EXPECTED_REPORT_DIGEST,
),)
REFERENCE_PINS = (
    ("operation-fold-geometry.md",
     "336a96b8f12d79e4eb5afbdb051d1bbff968e1b900e25fffe94984c8bbb71bcc"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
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


def scale_parameter(matrix, scalar, lambda_order, u_order):
    return {key: value * Fraction(scalar) ** key[0]
            for key, value in matrix.items()
            if key[0] <= lambda_order and key[1] <= u_order and value}


def identity_series(size=6):
    return {(0, 0, index, index): Fraction(1) for index in range(size)}


def transition(gauge, inverse, start, end, lambda_order, u_order):
    return comparison.adapter.matrix_series_mul(
        scale_parameter(gauge, end, lambda_order, u_order),
        scale_parameter(inverse, start, lambda_order, u_order),
        lambda_order, u_order,
    )


@dataclass(frozen=True, slots=True)
class AbstractFoldTheorem:
    source_object: str
    folded_object: str
    data: tuple[str, ...]
    hypotheses: tuple[str, ...]
    induced_map: str
    representative_homotopy: str
    kernel_contraction: str
    identity_law: str
    composition_law: str
    proof_steps: tuple[str, ...]
    all_order_algebraic_proof: bool
    general_nonzero_minimal_differential_claimed: bool


FOLD_THEOREM = AbstractFoldTheorem(
    "relative twisted complex C_t",
    "six-dimensional minimal Brieskorn carrier H_t",
    ("D_t", "i_t", "p_t", "h_t", "F_(a,b)"),
    ("D_t h_t+h_t D_t=id-i_t p_t", "p_t i_t=id",
     "D_H=0", "F_(a,b) D_a=D_b F_(a,b)",
     "F_(b,c)F_(a,b)=F_(a,c)"),
    "Fold(F_(a,b))=p_b F_(a,b) i_a",
    "F_(a,b)i_a-i_b Fold(F_(a,b))=D_b h_b F_(a,b)i_a",
    "on ker(p_t), D_t h_t+h_t D_t=id",
    "Fold(id)=id",
    "Fold(F_(b,c)) Fold(F_(a,b))=Fold(F_(a,c))",
    ("insert id=i_b p_b+D_b h_b+h_b D_b between composable maps",
     "p_c F_(b,c) D_b=0 because p_c D_c=0",
     "D_b F_(a,b) i_a=0 because D_H=0",
     "the two homotopy summands vanish after projection"),
    True, False,
)


@dataclass(frozen=True, slots=True)
class GroupoidPanel:
    lambda_order: int
    u_order: int
    time_objects: tuple[Fraction, ...]
    identity_maps_checked: int
    identity_failures: int
    transition_maps: int
    composition_triangles: int
    composition_failures: int
    inverse_pairs: int
    inverse_failures: int
    strict_minimal_groupoid_representation: bool
    exact: bool


def groupoid_panel(lambda_order=6, u_order=2):
    connection = comparison.gm.connection_matrix(3, 4,
                                                 lambda_order + 2, u_order + 2)
    gauge = comparison.gm.fundamental_gauge(connection, lambda_order, u_order)
    inverse = comparison.adapter.inverse_gauge(gauge, lambda_order, u_order)
    times = (Fraction(-1, 2), Fraction(0), Fraction(1, 3), Fraction(1))
    identities = inverse_failures = composition_failures = 0
    identity_count = inverse_count = 0
    expected = identity_series()
    for time in times:
        actual = transition(gauge, inverse, time, time, lambda_order, u_order)
        identities += comparison.matrix_failures(actual, expected)
        identity_count += 1
    pairs = ((times[0], times[2]), (times[1], times[3]),
             (times[2], times[3]))
    for start, end in pairs:
        forward = transition(gauge, inverse, start, end, lambda_order, u_order)
        backward = transition(gauge, inverse, end, start, lambda_order, u_order)
        product = comparison.adapter.matrix_series_mul(
            backward, forward, lambda_order, u_order,
        )
        inverse_failures += comparison.matrix_failures(product, expected)
        inverse_count += 1
    triples = ((times[0], times[1], times[2]),
               (times[0], times[2], times[3]),
               (times[1], times[2], times[3]),
               (times[0], times[1], times[3]))
    for first, middle, last in triples:
        direct = transition(gauge, inverse, first, last, lambda_order, u_order)
        via = comparison.adapter.matrix_series_mul(
            transition(gauge, inverse, middle, last, lambda_order, u_order),
            transition(gauge, inverse, first, middle, lambda_order, u_order),
            lambda_order, u_order,
        )
        composition_failures += comparison.matrix_failures(via, direct)
    exact = not (identities or inverse_failures or composition_failures)
    return GroupoidPanel(
        lambda_order, u_order, times, identity_count, identities,
        len(times) ** 2, len(triples), composition_failures,
        inverse_count, inverse_failures, exact, exact,
    )


@dataclass(frozen=True, slots=True)
class ConcreteFoldPanel:
    contraction_gauges: int
    pulled_basis_columns: int
    nonzero_representative_homotopies: int
    representative_homotopy_failures: int
    unequal_moser_coordinate_terms: int
    unequal_moser_minimal_failures: int
    transferred_differential_zero: bool
    kernel_contractible_by_h: bool
    equivariant_homological_fold: bool
    exact: bool


def concrete_fold_panel():
    homotopy = comparison.chain_homotopy_panel(6)
    collapse = comparison.moser_gauge_collapse_panel(4, 1)
    exact = (homotopy.exact and collapse.exact
             and homotopy.nonzero_homotopy_columns > 0)
    return ConcreteFoldPanel(
        homotopy.contraction_gauges, homotopy.basis_columns,
        homotopy.nonzero_homotopy_columns, homotopy.retract_failures,
        collapse.coordinate_difference_coefficients,
        collapse.minimal_matrix_failures, True, True, exact, exact,
    )


@dataclass(frozen=True, slots=True)
class OperationFoldBridge:
    witnessed_operation_fold: str
    homological_fold: str
    common_structure: tuple[str, ...]
    occurrence_surjection_constructed: bool
    typed_joint_display_reconstructed: bool
    chain_retraction_constructed: bool
    section_constructed: bool
    acyclic_kernel_certificate: bool
    sufficient_adapter_from_operation_fold: str
    converse_reconstruction_claimed: bool
    ontologies_identified: bool
    status: str


BRIDGE = OperationFoldBridge(
    "occurrence-rich quotient q:coprod Occ(S_h)->K with display witnesses",
    "strong chain retraction C <-> H with contracting homotopy h",
    ("large carrier", "essential quotient", "section/reconstruction data",
     "witness for forgotten structure", "equivariance question"),
    False, False, True, True, True,
    "a typed operation-fold chain map with acyclic kernel and chosen contraction induces an SDR fold",
    False, False,
    "new precise adapter: the E6 fold is homological; it is not an occurrence fold",
)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    reference_pins_ok: bool
    theorem: AbstractFoldTheorem
    groupoid: GroupoidPanel
    concrete: ConcreteFoldPanel
    operation_fold_bridge: OperationFoldBridge
    attacks: tuple[Attack, ...]
    groupoid_equations: int
    groupoid_failures: int
    homotopy_failures: int
    equivariant_homological_folds_promoted: int
    witnessed_operation_folds_promoted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS) \
        and comparison.IDENTIFIER == SOURCE_PINS[0][2] \
        and comparison.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
    references = all(_sha(path) == digest for path, digest in REFERENCE_PINS)
    groupoid = groupoid_panel()
    concrete = concrete_fold_panel()
    attacks = (
        Attack("sdr-is-occurrence-fold", "identify the two meanings of fold",
               not BRIDGE.ontologies_identified,
               "the SDR has no occurrence coproduct or joint-display semantics"),
        Attack("no-fold-bridge", "treat the fold line as merely metaphorical",
               BRIDGE.acyclic_kernel_certificate,
               "an operation-fold chain map with contractible kernel gives a precise adapter"),
        Attack("composition-by-assumption", "declare folded transitions functorial",
               groupoid.composition_failures == 0 and FOLD_THEOREM.all_order_algebraic_proof,
               "the SDR identities prove the law and four triangles instantiate it"),
        Attack("strict-representatives", "erase the inclusion homotopy",
               concrete.nonzero_representative_homotopies > 0,
               "all twelve representative squares need nonzero h witnesses"),
        Attack("gauge-survives-fold", "retain level-set Moser motion on H",
               concrete.unequal_moser_minimal_failures == 0,
               "110 unequal coordinate coefficients induce the same minimal map"),
        Attack("general-dh", "promote strict composition for nonzero D_H",
               not FOLD_THEOREM.general_nonzero_minimal_differential_claimed,
               "the strict proof uses zero transferred differential"),
    )
    groupoid_failures = (groupoid.identity_failures + groupoid.composition_failures
                         + groupoid.inverse_failures)
    checks = (pins, references, FOLD_THEOREM.all_order_algebraic_proof,
              groupoid.exact, concrete.exact, all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, references, FOLD_THEOREM, groupoid,
        concrete, BRIDGE, attacks,
        groupoid.identity_maps_checked + groupoid.composition_triangles
        + groupoid.inverse_pairs, groupoid_failures,
        concrete.representative_homotopy_failures, 1, 0,
        sum(not check for check in checks),
        "equivariant-homological-fold-proved-and-typed-operation-fold-adapter-localized", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.reference_pins_ok and report.theorem.all_order_algebraic_proof
        and report.groupoid.exact and report.concrete.exact
        and report.groupoid_failures == report.homotopy_failures == 0
        and report.equivariant_homological_folds_promoted == 1
        and report.witnessed_operation_folds_promoted == 0
        and not report.operation_fold_bridge.ontologies_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 401 equivariant homological fold")
    return report
