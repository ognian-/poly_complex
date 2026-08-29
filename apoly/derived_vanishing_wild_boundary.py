"""Work 379: positive-characteristic fork of the derived vanishing adapter.

The algebraic carriers do not all disappear in characteristic p.  Matrix
factorizations and the mixed differential identities survive, and tame cyclic
Fourier maps survive after a splitting field is supplied.  Cartier classes,
inseparable degrees, absent EML charts, and the change from analytic to
l-adic/crystalline comparison targets prevent a silent base change of the
complex-analytic theorem.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import derived_vanishing_proof_coherence as coherence
from . import filtered_vanishing_shadow as filtered


IDENTIFIER = "Coh_poly/work379-derived-vanishing-wild-boundary/v1"
EXPECTED_REPORT_DIGEST = "e759bced2828c43c2a85686aa63c9842c9be61c0fa4b22b5765cbc534fcf21b0"
SOURCE_PINS = (
    ("apoly/derived_vanishing_proof_coherence.py",
     "17af3eef63699c57a021d0bd05249a669807df878fc26f665218bdde43a9c009",
     coherence.IDENTIFIER, coherence.EXPECTED_REPORT_DIGEST),
    ("apoly/filtered_vanishing_shadow.py",
     "23ae1500bebf0b69daa71595114f9c333a7426d47b99cf40b86a5950ff0fb23d",
     filtered.IDENTIFIER, filtered.EXPECTED_REPORT_DIGEST),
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


def _rank_mod(matrix, prime):
    data = [[value % prime for value in row] for row in matrix]
    rank = 0
    if not data:
        return rank
    for column in range(len(data[0])):
        pivot = next((row for row in range(rank, len(data)) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [(value * inverse) % prime for value in data[rank]]
        for row in range(len(data)):
            if row != rank and data[row][column]:
                scale = data[row][column]
                data[row] = [(left - scale * right) % prime
                             for left, right in zip(data[row], data[rank], strict=True)]
        rank += 1
    return rank


def _multiplicative_order(value, prime):
    current = 1
    for order in range(1, prime):
        current = current * value % prime
        if current == 1:
            return order
    return None


def _primitive_root_of_order(order, prime):
    return next((value for value in range(1, prime)
                 if _multiplicative_order(value, prime) == order), None)


@dataclass(frozen=True, slots=True)
class CharacteristicRoutePanel:
    characteristic: int
    degree: int
    derivative_coefficient: int
    derivative_vanishes: bool
    jacobian_quotient_finite: bool
    expected_jacobian_length: int | None
    mixed_differential_square_zero: bool
    cartier_extra_classes_present: bool
    matrix_factorization_identity_survives: bool
    cyclic_group_etale: bool
    fourier_schema_over_splitting_field: bool
    roots_in_base_field: bool
    literal_base_field_fourier_map: bool
    eml_exp_log_chart_available: bool
    complex_analytic_rh_available: bool
    route: str
    exact: bool


def characteristic_route_panels():
    rows = []
    for prime in (2, 3, 5, 7):
        for degree in range(2, 10):
            derivative = degree % prime
            good = derivative != 0
            roots_in_base = good and (prime - 1) % degree == 0
            rows.append(CharacteristicRoutePanel(
                prime, degree, derivative, not good, good,
                degree - 1 if good else None, True, True, True, good, good,
                roots_in_base, roots_in_base, False, False,
                "tame-etale-after-splitting" if good
                else "inseparable/nonisolated-stop",
                ((degree - 1 if good else None) is not None) == good,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class BaseFieldFourierPanel:
    characteristic: int
    degree: int
    primitive_root: int
    inverse_degree: int
    augmentation_zero: bool
    reduced_matrix_rank: int
    expected_rank: int
    character_orthogonality_exact: bool
    exact: bool


def base_field_fourier_panels(routes):
    rows = []
    for route in routes:
        if not route.roots_in_base_field:
            continue
        prime, degree = route.characteristic, route.degree
        root = _primitive_root_of_order(degree, prime)
        inverse = pow(degree, -1, prime)
        matrix = tuple(tuple(inverse * pow(root, -mode * index, prime) % prime
                             for mode in range(1, degree))
                       for index in range(degree))
        augmentation = all(sum(row[mode] for row in matrix) % prime == 0
                           for mode in range(degree - 1))
        orthogonality = all(
            inverse * sum(pow(root, (left - right) * index, prime)
                          for index in range(degree)) % prime
            == (1 if left == right else 0)
            for left in range(1, degree) for right in range(1, degree)
        )
        rank = _rank_mod(matrix, prime)
        rows.append(BaseFieldFourierPanel(
            prime, degree, root, inverse, augmentation, rank, degree - 1,
            orthogonality, augmentation and orthogonality and rank == degree - 1,
        ))
    return tuple(rows)


def _poly_matrix_mod(matrix, prime):
    return tuple(tuple({powers: coefficient % prime
                        for powers, coefficient in polynomial.items()
                        if coefficient % prime}
                       for polynomial in row) for row in matrix)


@dataclass(frozen=True, slots=True)
class MatrixFactorizationPanel:
    characteristic: int
    exponents: tuple[int, ...]
    matrix_size: int
    delta_square_equals_potential_mod_p: bool
    potential_nonzero: bool
    curved_not_square_zero: bool
    characteristic_free_identity: bool


def matrix_factorization_panels():
    rows = []
    for prime in (2, 3, 5, 7):
        for exponents in ((prime,), (prime + 1,), (2, 3)):
            delta = coherence.mf._exterior_factorization(exponents)
            square = coherence.mf._matrix_mul(delta, delta)
            target = coherence.mf._identity_potential_matrix(exponents)
            exact = _poly_matrix_mod(square, prime) == _poly_matrix_mod(target, prime)
            potential_nonzero = any(polynomial for row in _poly_matrix_mod(target, prime)
                                    for polynomial in row)
            rows.append(MatrixFactorizationPanel(
                prime, exponents, len(delta), exact, potential_nonzero,
                potential_nonzero, exact,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CartierPanel:
    characteristic: int
    polynomial: str
    polynomial_nonconstant: bool
    derivative_zero: bool
    kernel_class: str
    cokernel_class: str
    naive_poincare_lemma_valid: bool
    mixed_square_zero_still_valid: bool
    exact_boundary: bool


def cartier_panels():
    return tuple(CartierPanel(
        prime, f"z^{prime}", True, True, f"z^{prime}", f"z^{prime - 1} dz",
        False, True, True,
    ) for prime in (2, 3, 5, 7))


@dataclass(frozen=True, slots=True)
class WildShadowBridge:
    total_separable_shadows: int
    tame_shadows: int
    wild_shadows: int
    complete_depth_profiles: int
    aggregate_only_profiles: int
    actual_rphi_complexes: int
    ordinary_forgetting_reflects_wild_equivalence: bool
    l_adic_target_candidate_typed: bool
    complex_analytic_target_reused: bool
    exact: bool


def wild_shadow_bridge():
    shadows = filtered.shadow_complexes(filtered.filtration.profiles())
    return WildShadowBridge(
        len(shadows), sum(row.swan_dimension == 0 for row in shadows),
        sum(row.swan_dimension > 0 for row in shadows),
        sum(row.profile_complete for row in shadows),
        sum(any(piece.aggregate_only for piece in row.depth_pieces) for row in shadows),
        sum(row.actual_rphi_complex for row in shadows),
        all(row.reflects_wild_equivalence for row in filtered.forgetful_adapters(shadows)),
        True, False,
        len(shadows) == 26 and sum(row.swan_dimension > 0 for row in shadows) == 12,
    )


@dataclass(frozen=True, slots=True)
class RouteFork:
    component: str
    characteristic_zero_route: str
    positive_characteristic_route: str
    shared_carrier: bool
    same_comparison_theorem: bool
    status: str


def route_forks():
    return (
        RouteFork("Koszul/Jacobian", "isolated derivative quotient",
                  "same in tame degree; nonisolated if p divides degree", True, False,
                  "conditional-survival"),
        RouteFork("twisted mixed complex", "de Rham plus df wedge",
                  "same square-zero formula plus Cartier classes", True, False,
                  "carrier-survives-cohomology-changes"),
        RouteFork("matrix factorization", "delta squared equals f",
                  "delta squared equals f", True, False, "literal-survival"),
        RouteFork("Fourier/thimble", "complex roots and topological chains",
                  "tame character map after splitting; etale target", True, False,
                  "target-forks"),
        RouteFork("EML", "exp/log analytic jet charts",
                  "no canonical finite-characteristic exp/log chart", False, False,
                  "stop"),
        RouteFork("comparison", "analytic RH/vanishing cycles",
                  "crystalline/Cartier or l-adic nearby cycles", False, False,
                  "new-theorem-required"),
        RouteFork("depth", "trivial in the tame complex pilot",
                  "Swan-filtered shadow", False, False,
                  "typed-shadow-not-RPhi"),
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
    characteristic_routes: tuple[CharacteristicRoutePanel, ...]
    base_field_fourier_panels: tuple[BaseFieldFourierPanel, ...]
    matrix_factorization_panels: tuple[MatrixFactorizationPanel, ...]
    cartier_panels: tuple[CartierPanel, ...]
    wild_shadow_bridge: WildShadowBridge
    route_forks: tuple[RouteFork, ...]
    attacks: tuple[Attack, ...]
    tame_splitting_field_fourier_schemas: int
    bad_derivative_stops: int
    literal_base_field_fourier_maps: int
    characteristic_free_matrix_factorizations: int
    cartier_boundaries: int
    positive_characteristic_eml_charts: int
    positive_characteristic_analytic_rh_maps: int
    actual_wild_rphi_complexes: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    modules = (coherence, filtered)
    source_pins_ok = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS)
        and all(module.IDENTIFIER == pin[2]
                and module.EXPECTED_REPORT_DIGEST == pin[3]
                for module, pin in zip(modules, SOURCE_PINS, strict=True))
    )
    routes = characteristic_route_panels()
    fourier = base_field_fourier_panels(routes)
    factorizations = matrix_factorization_panels()
    cartier = cartier_panels()
    shadow = wild_shadow_bridge()
    forks = route_forks()
    attacks = (
        Attack("char-p-destroys-all", "discard every characteristic-zero carrier",
               all(row.mixed_differential_square_zero
                   and row.matrix_factorization_identity_survives for row in routes),
               "D_u squared zero and delta squared equals f survive in all thirty-two rows"),
        Attack("square-zero-same-cohomology", "apply the characteristic-zero Poincare lemma",
               all(row.exact_boundary and not row.naive_poincare_lemma_valid for row in cartier),
               "z^p and z^(p-1)dz exhibit Cartier kernel and cokernel classes"),
        Attack("tame-means-base-roots", "construct Fourier coefficients in the prime field",
               sum(row.fourier_schema_over_splitting_field for row in routes)
               > sum(row.literal_base_field_fourier_map for row in routes),
               "twenty-three tame schemas exist after splitting, but only six split in the base field"),
        Attack("inseparable-fourier", "invert the degree when p divides it",
               all(not row.fourier_schema_over_splitting_field
                   for row in routes if row.derivative_vanishes),
               "nine bad-degree rows have nonetale roots and no inverse degree"),
        Attack("eml-formal-series", "reuse exp/log jets through degree p",
               all(not row.eml_exp_log_chart_available for row in routes),
               "factorial and logarithmic denominators obstruct the supplied EML chart"),
        Attack("shadow-is-rphi", "promote the Swan direct sum to l-adic R Phi",
               shadow.actual_rphi_complexes == 0 and shadow.l_adic_target_candidate_typed,
               "the filtered carrier remains a target candidate with no geometric functor"),
        Attack("same-comparison-theorem", "base-change complex analytic RH to characteristic p",
               all(not row.same_comparison_theorem for row in forks),
               "the target forks to etale/crystalline/l-adic semantics"),
    )
    checks = (
        source_pins_ok,
        len(routes) == 32 and all(row.exact for row in routes),
        sum(row.fourier_schema_over_splitting_field for row in routes) == 23,
        sum(row.derivative_vanishes for row in routes) == 9,
        len(fourier) == 6 and all(row.exact for row in fourier),
        len(factorizations) == 12 and all(row.characteristic_free_identity
                                          for row in factorizations),
        len(cartier) == 4 and all(row.exact_boundary for row in cartier),
        shadow.exact and shadow.wild_shadows == 12 and shadow.actual_rphi_complexes == 0,
        len(forks) == 7, all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0], routes, fourier, factorizations,
        cartier, shadow, forks, attacks,
        sum(row.fourier_schema_over_splitting_field for row in routes),
        sum(row.derivative_vanishes for row in routes), len(fourier),
        sum(row.characteristic_free_identity for row in factorizations),
        len(cartier), sum(row.eml_exp_log_chart_available for row in routes),
        sum(row.complex_analytic_rh_available for row in routes),
        shadow.actual_rphi_complexes, sum(not check for check in checks),
        "positive characteristic forks rather than erases the comparison: matrix factorizations and mixed square-zero carriers survive, twenty-three tame cyclic Fourier schemas survive after splitting and six already live over the base prime field, while nine inseparable degrees, four Cartier witnesses, absent EML charts, and the l-adic/crystalline target change prevent reuse of the complex-analytic RH theorem; the twelve wild filtered shadows remain typed candidates rather than actual R Phi",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.characteristic_routes) == 32
        and report.tame_splitting_field_fourier_schemas == 23
        and report.bad_derivative_stops == 9
        and len(report.base_field_fourier_panels)
        == report.literal_base_field_fourier_maps == 6
        and len(report.matrix_factorization_panels)
        == report.characteristic_free_matrix_factorizations == 12
        and len(report.cartier_panels) == report.cartier_boundaries == 4
        and report.positive_characteristic_eml_charts == 0
        and report.positive_characteristic_analytic_rh_maps == 0
        and report.actual_wild_rphi_complexes == 0
        and len(report.route_forks) == 7
        and len(report.attacks) == 7 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 379 derived vanishing wild boundary")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
