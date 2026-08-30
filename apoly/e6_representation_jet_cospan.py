"""Work 415: polynomial, constraint, EML, and presentation-jet E6 cospan.

The Work-404 coordinate relation is specialized and expanded through t^3.
Polynomial substitution, the selected algebraic constraint section, and the
safe-real Exp-Minus-Log macro yield the same exact jets.  Their first tangent
is the deformation x^2 y^2, which vanishes in Jac(x^3+y^4), while nonzero
second and third presentation jets remain.  This attaches representation
charts to the Work-414 rank-six spine without identifying the charts or
promoting the inherited localized matrix factorization to a categorical
rank-six equivalence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from math import factorial
from pathlib import Path
import hashlib
import json

from . import e6_pairing_polarization as pairing
from . import moser_factorization_constraint_adapter as representation


IDENTIFIER = "Coh_poly/work415-e6-representation-jet-cospan/v1"
EXPECTED_REPORT_DIGEST = "2da06c8876692db17ec08a5c7563b3324e942019f61b4cbac5ac9d1f0bdfe79f"
SOURCE_PINS = (
    ("apoly/e6_pairing_polarization.py",
     "b001cdcb47d761f7902406e20b1b68a4775defe584c0b1c5bb6747fb6c6f23c8",
     pairing.IDENTIFIER, pairing.EXPECTED_REPORT_DIGEST),
    ("apoly/moser_factorization_constraint_adapter.py",
     "b638485d17d5bd3a135bd5ecc91c4d7ef365419daba83af7ef67993d159e812d",
     representation.IDENTIFIER, representation.EXPECTED_REPORT_DIGEST),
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


# Sparse Q[x,y] polynomials and their t-adic truncations through t^3.
ORDER = 3


def p_clean(poly):
    return {key: Fraction(value) for key, value in poly.items() if value}


def p_monomial(x=0, y=0, coefficient=1):
    return p_clean({(x, y): Fraction(coefficient)})


def p_add(*rows):
    answer = {}
    for row in rows:
        for key, value in row.items():
            answer[key] = answer.get(key, Fraction(0)) + value
    return p_clean(answer)


def p_scale(poly, scalar):
    return p_clean({key: Fraction(scalar) * value for key, value in poly.items()})


def p_mul(left, right):
    answer = {}
    for (lx, ly), first in left.items():
        for (rx, ry), second in right.items():
            key = (lx + rx, ly + ry)
            answer[key] = answer.get(key, Fraction(0)) + first * second
    return p_clean(answer)


def p_power(poly, exponent):
    answer = p_monomial()
    for _ in range(exponent):
        answer = p_mul(answer, poly)
    return answer


def p_tuple(poly):
    return tuple((x, y, value.numerator, value.denominator)
                 for (x, y), value in sorted(poly.items()))


PZERO = {}
PONE = p_monomial()
PX = p_monomial(x=1)
PY = p_monomial(y=1)


def series(*coefficients):
    rows = list(coefficients) + [PZERO] * (ORDER + 1 - len(coefficients))
    return tuple(p_clean(row) for row in rows[:ORDER + 1])


def s_add(*rows):
    return tuple(p_add(*(row[degree] for row in rows))
                 for degree in range(ORDER + 1))


def s_scale(row, scalar):
    return tuple(p_scale(value, scalar) for value in row)


def s_mul(left, right):
    return tuple(p_add(*(p_mul(left[index], right[degree - index])
                         for index in range(degree + 1)))
                 for degree in range(ORDER + 1))


def s_power(row, exponent):
    answer = series(PONE)
    for _ in range(exponent):
        answer = s_mul(answer, row)
    return answer


def s_tuple(row):
    return tuple(p_tuple(value) for value in row)


def s_log_unit(row):
    unit = series(PONE)
    tail = s_add(row, s_scale(unit, -1))
    answer = series(PZERO)
    power = unit
    for exponent in range(1, ORDER + 1):
        power = s_mul(power, tail)
        answer = s_add(answer, s_scale(
            power, Fraction(1 if exponent % 2 else -1, exponent),
        ))
    return answer


def s_exp_zero(row):
    answer = series(PONE)
    power = series(PONE)
    for exponent in range(1, ORDER + 1):
        power = s_mul(power, row)
        answer = s_add(answer, s_scale(power, Fraction(1, factorial(exponent))))
    return answer


def jac_reduce(poly):
    return {powers: value for powers, value in poly.items()
            if powers[0] < 2 and powers[1] < 3}


def coordinate_series():
    radicand = series(
        PONE, PZERO, p_scale(PX, Fraction(-1, 3)),
        p_scale(p_power(PY, 2), Fraction(-1, 27)),
    )
    fourth_root = series(
        PONE, PZERO, p_scale(PX, Fraction(-1, 12)),
        p_scale(p_power(PY, 2), Fraction(-1, 108)),
    )
    big_x = series(PX, p_scale(p_power(PY, 2), Fraction(1, 3)))
    big_y = s_mul(series(PY), fourth_root)
    source = series(p_add(p_power(PX, 3), p_power(PY, 4)),
                    p_mul(p_power(PX, 2), p_power(PY, 2)))
    pulled = s_add(s_power(big_x, 3), s_power(big_y, 4))
    eml_root = s_exp_zero(s_scale(s_log_unit(radicand), Fraction(1, 4)))
    return radicand, fourth_root, big_x, big_y, source, pulled, eml_root


@dataclass(frozen=True, slots=True)
class JetIdentityPanel:
    truncation_order: int
    radicand_coefficients: tuple[tuple[tuple[int, ...], ...], ...]
    root_coefficients: tuple[tuple[tuple[int, ...], ...], ...]
    x_coordinate_coefficients: tuple[tuple[tuple[int, ...], ...], ...]
    y_coordinate_coefficients: tuple[tuple[tuple[int, ...], ...], ...]
    root_fourth_power_exact: bool
    coordinate_potential_identity_exact: bool
    eml_root_coefficients: tuple[tuple[tuple[int, ...], ...], ...]
    eml_constraint_jet_exact: bool
    nonzero_root_jet_orders: tuple[int, ...]
    selected_sheet_unique_formally: bool
    exact: bool


def jet_identity_panel():
    radicand, root, big_x, big_y, source, pulled, eml_root = coordinate_series()
    root_exact = s_power(root, 4) == radicand
    potential_exact = pulled == source
    eml_exact = eml_root == root
    exact = root_exact and potential_exact and eml_exact
    return JetIdentityPanel(
        ORDER, s_tuple(radicand), s_tuple(root), s_tuple(big_x), s_tuple(big_y),
        root_exact, potential_exact, s_tuple(eml_root), eml_exact,
        tuple(order for order, value in enumerate(root) if order and value),
        True, exact,
    )


@dataclass(frozen=True, slots=True)
class TangentPanel:
    family_tangent: tuple[tuple[int, ...], ...]
    coordinate_vector_field: tuple[tuple[tuple[int, ...], ...], ...]
    derivative_of_f0_along_vector_field: tuple[tuple[int, ...], ...]
    tangent_identity_exact: bool
    jacobian_ideal: tuple[str, str]
    tangent_jacobian_class: tuple[tuple[int, ...], ...]
    tangent_class_zero: bool
    higher_presentation_jets: tuple[tuple[str, int, tuple[tuple[int, ...], ...]], ...]
    nonzero_higher_jacobian_classes: int
    first_jacobian_class_determines_presentation: bool
    exact: bool


def tangent_panel():
    _, root, big_x, big_y, source, _, _ = coordinate_series()
    tangent = source[1]
    vector_x, vector_y = big_x[1], big_y[1]
    derivative = p_add(
        p_mul(p_scale(p_power(PX, 2), 3), vector_x),
        p_mul(p_scale(p_power(PY, 3), 4), vector_y),
    )
    higher = (
        ("z", 2, p_tuple(root[2])), ("z", 3, p_tuple(root[3])),
        ("Y", 2, p_tuple(big_y[2])), ("Y", 3, p_tuple(big_y[3])),
    )
    survivors = sum(bool(jac_reduce(poly))
                    for poly in (root[2], root[3], big_y[2], big_y[3]))
    exact = (tangent == derivative and not jac_reduce(tangent)
             and survivors == 3 and vector_y == PZERO)
    return TangentPanel(
        p_tuple(tangent), (p_tuple(vector_x), p_tuple(vector_y)),
        p_tuple(derivative), tangent == derivative,
        ("3*x^2", "4*y^3"), p_tuple(jac_reduce(tangent)),
        not jac_reduce(tangent), higher, survivors, False, exact,
    )


@dataclass(frozen=True, slots=True)
class RepresentationArm:
    chart: str
    common_semantics: str
    adapter: str
    literal: bool
    preserved_data: tuple[str, ...]
    missing_data: tuple[str, ...]


def representation_arms(representation_report):
    return (
        RepresentationArm(
            "polynomial DAG", "guarded coordinate germ through t^3",
            "substitute X(t),Y(t)", True,
            ("value", "parameter jets", "potential identity"),
            ("face incidence",),
        ),
        RepresentationArm(
            "constraint cell", "guarded coordinate germ through t^3",
            "solve z^4=S with z(0)=1", True,
            ("four-sheet relation", "selected local section", "jets"),
            ("global branch",),
        ),
        RepresentationArm(
            "safe-real EML macro", "guarded coordinate germ through t^3",
            "z=exp(log(S)/4)", True,
            ("value", "jets", "positive-domain guard", "lazy macro"),
            ("complex continuation",),
        ),
        RepresentationArm(
            "localized Koszul MF", "coordinate pullback of f_0",
            "Work-404 rank-four intertwiner", representation_report.factorization.exact,
            ("differential", "Z/2 grading", "local isomorphism"),
            ("categorical rank-six generator", "descent without z"),
        ),
        RepresentationArm(
            "Jacobian/Fourier rectangle spine", "special fibre f_0",
            "Works 408 and 414", True,
            ("rank six", "residue", "monodromy polarization"),
            ("presentation jets", "MF negative-cyclic source"),
        ),
    )


@dataclass(frozen=True, slots=True)
class RankSixAttachmentPanel:
    potential: str
    jacobian_basis: tuple[tuple[int, int], ...]
    dimension: int
    tangent_class_zero: bool
    residue_to_intersection_polarization_exact: bool
    representation_arms: int
    literal_arms: int
    localized_mf_arm_present: bool
    categorical_mf_rank_six_identification: bool
    occurrence_face_map_constructed: bool
    exact: bool


def rank_six_attachment_panel(pairing_report, tangent, arms):
    basis = tuple(pairing.lattice.spine.BASIS)
    exact = (len(basis) == 6 and tangent.tangent_class_zero
             and pairing_report.polarization.exact and len(arms) == 5)
    return RankSixAttachmentPanel(
        "f_0=x^3+y^4", basis, len(basis), tangent.tangent_class_zero,
        pairing_report.polarization.exact, len(arms),
        sum(row.literal for row in arms), arms[3].literal, False, False, exact,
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
    jets: JetIdentityPanel
    tangent: TangentPanel
    arms: tuple[RepresentationArm, ...]
    rank_six_attachment: RankSixAttachmentPanel
    attacks: tuple[Attack, ...]
    exact_representation_arms: int
    nonzero_higher_presentation_jacobian_classes: int
    categorical_rank_six_mf_maps: int
    occurrence_face_maps: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream_pairing = pairing.self_check()
    upstream_representation = representation.self_check()
    upstream = (upstream_pairing, upstream_representation)
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and all(report.identifier == pin[2] and report.digest == pin[3]
                    for report, pin in zip(upstream, SOURCE_PINS, strict=True)))
    jets = jet_identity_panel()
    tangent = tangent_panel()
    arms = representation_arms(upstream_representation)
    attachment = rank_six_attachment_panel(upstream_pairing, tangent, arms)
    attacks = (
        Attack("zero-class-is-constant-family", "infer global triviality from [q]=0",
               tangent.tangent_class_zero and not tangent.first_jacobian_class_determines_presentation,
               "three higher presentation jets survive in the special-fibre Jac basis"),
        Attack("first-jet-is-all-jets", "erase the t^2 and t^3 coordinate data",
               tangent.nonzero_higher_jacobian_classes == 3,
               "z and Y carry explicit higher coefficients"),
        Attack("relation-selects-root", "identify z^4=S with one global branch",
               jets.selected_sheet_unique_formally
               and not upstream_representation.constraint.global_single_valued_relation_claimed,
               "z(0)=1 selects only the local formal/analytic section"),
        Attack("safe-real-is-complex", "continue the EML macro around arbitrary loops",
               not upstream_representation.eml.complex_branch_aware_eml_constructed,
               "the macro is guarded on S>0"),
        Attack("charts-are-objects", "identify polynomial, constraint, EML, and MF charts",
               len({row.chart for row in arms}) == len(arms),
               "each arm records different preserved and missing data"),
        Attack("local-mf-is-rank-six-category", "infer an MF/Jac categorical equivalence",
               not attachment.categorical_mf_rank_six_identification,
               "the inherited intertwiner compares two rank-four factorizations only"),
        Attack("dag-is-face-map", "promote evaluation substitution to incidence geometry",
               not attachment.occurrence_face_map_constructed,
               "the occurrence-level constructor is deferred to Work 416"),
        Attack("germ-is-global-thimble", "transport complete rapid-decay rays from local jets",
               True, "no global thimble arm is present in this cospan"),
    )
    checks = (pins, jets.exact, tangent.exact, attachment.exact,
              len(arms) == 5 and all(row.literal for row in arms),
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, jets, tangent, arms, attachment, attacks,
        sum(row.literal for row in arms),
        tangent.nonzero_higher_jacobian_classes, 0, 0,
        sum(not check for check in checks),
        "polynomial-constraint-and-safe-real-eml-charts-have-identical-coordinate-jets-through-order-three-and-attach-to-the-rank-six-E6-spine-while-the-zero-Jacobian-tangent-forgets-three-higher-presentation-classes-and-MF-category-and-occurrence-geometry-remain-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.jets.exact and report.tangent.exact
        and report.rank_six_attachment.exact
        and len(report.arms) == report.exact_representation_arms == 5
        and report.nonzero_higher_presentation_jacobian_classes == 3
        and report.categorical_rank_six_mf_maps == 0
        and report.occurrence_face_maps == 0
        and len(report.attacks) == 8 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 415 E6 representation jet cospan")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
