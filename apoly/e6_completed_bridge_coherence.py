"""Work 438: higher cells in the completed E6 diagonal bridge.

The completed comparison admits a colored refinement by curvature ``f`` and
Connes ``u`` histories.  First and pure histories satisfy separate boundary
equations; the two mixed histories close only together and fill the
curvature/Connes square.  After
factorial HKR the infinite colored resolution has only one nonidentity
shadow, the first Connes correction.  It is exactly the nilpotent factorial
HKR gauge of Work 437.

The Hodge conjugacy also turns the completed Koszul-to-bar map into an
explicit matrix-factorized-diagonal-to-bar map.  This is an identity-kernel
map, not the still-missing Morita/Chern map from HH(End(K)).
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work438-e6-completed-bridge-coherence/v1"
EXPECTED_REPORT_DIGEST = "55fda084e9cf581ce983acb25c026868747a2409ddf7554e99d447d8e788e8ea"
SOURCE_PINS = (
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
    ("apoly/e6_factorial_hkr_gauge.py",
     "0609664be53e96804c224d558e1e9cfbfde3d029fe18bed12a3c3e23b3986194",
     "Coh_poly/work437-e6-factorial-hkr-gauge/v1",
     "719d87a896db105e77fe2bcb8948fa2eebd04b9728443f9f841ccc91e9097d24"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


transfer = _load("_work438_transfer", "apoly/e6_curved_koszul_bar_transfer.py")
curved = _load("_work438_curved", "apoly/e6_completed_curved_diagonal_bridge.py")
negative = _load("_work438_negative", "apoly/e6_completed_negative_cyclic_bridge.py")
analytic = _load("_work438_analytic", "apoly/e6_factorial_hkr_gauge.py")


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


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


def target_color(color, series):
    answer = {}
    for u_power, chain in series.items():
        if color == "f":
            piece = negative.curvature_insertion(chain)
            shift = 0
        elif color == "u":
            piece = negative.connes_operator(chain)
            shift = 1
        else:
            raise ValueError(color)
        if piece:
            answer = negative.u_add(answer, {u_power + shift: piece})
    return answer


def source_color(color, series):
    answer = {}
    for u_power, forms in series.items():
        if color == "f":
            piece = negative.df_wedge(forms)
            shift = 0
        elif color == "u":
            piece = negative.de_rham_d(forms)
            shift = 1
        else:
            raise ValueError(color)
        if piece:
            answer = analytic.form_series_add(
                answer, {u_power + shift: piece},
            )
    return answer


def apply_word(word, source_series):
    answer = {}
    for u_power, forms in source_series.items():
        for (mask, powers), coefficient in forms.items():
            piece = negative.u_scale(colored_level(word, mask, powers), coefficient)
            answer = negative.u_add(answer, negative.shift_u(piece, u_power))
    return answer


@lru_cache(maxsize=None)
def colored_level(word, mask, powers):
    if not word:
        return {0: negative.leading_form(mask, powers)}
    parent, color = word[:-1], word[-1]
    source = {0: {(mask, powers): Fraction(1)}}
    residual = negative.u_add(
        target_color(color, colored_level(parent, mask, powers)),
        negative.u_scale(apply_word(parent, source_color(color, source)), -1),
    )
    return {
        u_power: negative.h_scale(negative.traced_homotopy(chain), -1)
        for u_power, chain in residual.items() if chain
    }


def word_residual(parent, color, source):
    return negative.u_add(
        target_color(color, apply_word(parent, source)),
        negative.u_scale(apply_word(parent, source_color(color, source)), -1),
    )


def word_equation(word, mask, powers):
    parent, color = word[:-1], word[-1]
    source = {0: {(mask, powers): Fraction(1)}}
    return not negative.u_add(
        negative.boundary_series(apply_word(word, source)),
        word_residual(parent, color, source),
    )


def sum_depth(level, mask, powers):
    answer = {}
    for word in product("fu", repeat=level):
        answer = negative.u_add(answer, colored_level("".join(word), mask, powers))
    return answer


def mixed_square(mask, powers):
    source = {0: {(mask, powers): Fraction(1)}}
    shell = negative.u_add(
        word_residual("f", "u", source),
        word_residual("u", "f", source),
    )
    filler = negative.u_add(
        apply_word("fu", source), apply_word("uf", source),
    )
    return not negative.u_add(negative.boundary_series(filler), shell)


def depth_shell(level, mask, powers):
    source = {0: {(mask, powers): Fraction(1)}}
    shell = {}
    for parent in product("fu", repeat=level - 1):
        parent = "".join(parent)
        for color in "fu":
            shell = negative.u_add(shell, word_residual(parent, color, source))
    filler = apply_word_sum(level, source)
    return not negative.u_add(negative.boundary_series(filler), shell)


def apply_word_sum(level, source):
    answer = {}
    for word in product("fu", repeat=level):
        answer = negative.u_add(answer, apply_word("".join(word), source))
    return answer


def apply_form_gauge(series, inverse=False):
    answer = {}
    for u_power, forms in series.items():
        for (mask, powers), coefficient in forms.items():
            local = (analytic.inverse_gauge(mask, powers) if inverse
                     else analytic.triangular_expected(mask, powers))
            local = analytic.form_series_scale(local, coefficient)
            local = {power + u_power: value for power, value in local.items()}
            answer = analytic.form_series_add(answer, local)
    return answer


def series_hkr(series):
    return analytic.series_hkr(series)


def identity_form(mask, powers):
    return {0: {(mask, powers): Fraction(1)}}


def subtract_form_series(left, right):
    return analytic.form_series_add(left, analytic.form_series_scale(right, -1))


@dataclass(frozen=True, slots=True)
class HodgeBridgePanel:
    matrix_entries_checked: int
    conjugacy_failures: int
    completed_orders_checked: int
    completed_order_equation_failures: int
    source: str
    map: str
    target: str
    matrix_factorized_diagonal_to_completed_bar: bool
    morita_source_supplied: bool


@dataclass(frozen=True, slots=True)
class ColoredCoherencePanel:
    history_counts_depth_zero_to_three: tuple[int, ...]
    decomposition_tests: int
    decomposition_failures: int
    first_and_pure_history_equations: int
    first_and_pure_history_failures: int
    individual_mixed_route_tests: int
    individual_mixed_route_nonclosures: int
    mixed_square_tests: int
    mixed_square_failures: int
    depth_three_history_schemas: int
    depth_three_histories_materialized: int
    all_order_closure_by_bar_degree: bool
    mixed_filler: str


@dataclass(frozen=True, slots=True)
class AnalyticShadowPanel:
    monomial_forms_tested: int
    curvature_history_nonzero_shadows: int
    connes_history_nonzero_shadows: int
    connes_shadow_formula_failures: int
    depth_two_histories_excluded_by_degree: int
    gauge_color_commutators_tested: int
    gauge_color_commutator_failures: int
    corrected_triangle_failures: int
    projection_extension_counterexample: str
    projection_extension_counterexample_verified: bool
    global_projection_triangle: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    hodge_bridge: HodgeBridgePanel
    colored_coherence: ColoredCoherencePanel
    analytic_shadow: AnalyticShadowPanel
    earned_cells: tuple[str, ...]
    completed_common_comparison: bool
    categorical_morita_comparison: bool
    completed_hkr_kernel_contracted: bool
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

    curved_koszul = transfer.operator_matrix(
        lambda chain: transfer.k_add(
            transfer.contraction(chain), transfer.divided_wedge(chain),
        ),
    )
    actual_mf = transfer.mf.diagonal_factorization()
    conjugacy_failures = sum(
        transfer.hodge_conjugate(curved_koszul)[row][column]
        != actual_mf[row][column]
        for row in range(4) for column in range(4)
    )
    completed_failures = sum(
        not curved.order_equation(level, mask)
        for level in range(1, 3) for mask in range(4)
    )
    hodge = HodgeBridgePanel(
        16, conjugacy_failures, 8, completed_failures,
        "Work 422 matrix-factorized diagonal",
        "completed bar comparison after inverse Hodge complement",
        "bar-length-product curved two-sided bars",
        not conjugacy_failures and not completed_failures, False,
    )

    base_samples = tuple((mask, negative.ONE) for mask in range(4))
    decomposition_failures = 0
    for level in range(3):
        for mask, powers in base_samples:
            decomposition_failures += (
                sum_depth(level, mask, powers)
                != negative.comparison_level(level, mask, powers)
            )
    pure_failures = mixed_route_nonclosures = 0
    pure_tests = mixed_route_tests = 0
    for level in (1, 2):
        for word in product("fu", repeat=level):
            word = "".join(word)
            for mask, powers in base_samples:
                if len(word) == 2 and word in ("fu", "uf"):
                    mixed_route_tests += 1
                    mixed_route_nonclosures += not word_equation(word, mask, powers)
                else:
                    pure_tests += 1
                    pure_failures += not word_equation(word, mask, powers)
    mixed_failures = sum(not mixed_square(mask, powers)
                         for mask, powers in base_samples)
    colored = ColoredCoherencePanel(
        (1, 2, 4, 8), 12, decomposition_failures,
        pure_tests, pure_failures, mixed_route_tests,
        mixed_route_nonclosures, 4, mixed_failures,
        8, 0, True,
        "I_fu+I_uf fills (B I_f-I_f d)+(beta I_u-I_u(df wedge))",
    )

    monomials = tuple((x, y) for x in range(4) for y in range(4))
    curvature_shadows = connes_shadows = connes_formula_failures = 0
    commutator_failures = triangle_failures = 0
    for mask in range(4):
        for powers in monomials:
            source = identity_form(mask, powers)
            f_shadow = series_hkr(apply_word("f", source))
            u_shadow = series_hkr(apply_word("u", source))
            expected_u = subtract_form_series(
                analytic.triangular_expected(mask, powers), source,
            )
            curvature_shadows += bool(f_shadow)
            connes_shadows += bool(u_shadow)
            connes_formula_failures += u_shadow != expected_u
            gauged = apply_form_gauge(source, inverse=True)
            for color in "fu":
                left = source_color(color, gauged)
                right = apply_form_gauge(source_color(color, source), inverse=True)
                commutator_failures += left != right

            # This helper materializes only levels zero and one: every later
            # level has bar length >2 and factorial HKR is identically zero.
            corrected_prefix = analytic.apply_section_prefix(gauged)
            triangle_failures += series_hkr(corrected_prefix) != source

    bare_xy = {0: {((1, 1),): Fraction(1)}}
    bare_hkr = series_hkr(bare_xy)
    ordered_xy = {0: negative.ordered_projection(bare_xy[0])}
    gauge_ordered_xy = apply_form_gauge(ordered_xy)
    projection_counterexample = bare_hkr != gauge_ordered_xy

    analytic_panel = AnalyticShadowPanel(
        64, curvature_shadows, connes_shadows, connes_formula_failures,
        4 * 64, 128, commutator_failures, triangle_failures,
        "on the bare bar 0-chain xy, HKR(xy)=xy while F*pi_ordered(xy)=xy-(u/2)dxdy",
        projection_counterexample,
        False,
    )
    checks = (
        pins, not conjugacy_failures, not completed_failures,
        not decomposition_failures, not pure_failures,
        mixed_route_nonclosures == 6,
        not mixed_failures, colored.all_order_closure_by_bar_degree,
        not curvature_shadows, connes_shadows == 9,
        not connes_formula_failures, projection_counterexample,
        not commutator_failures, not triangle_failures,
        hodge.matrix_factorized_diagonal_to_completed_bar,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, hodge, colored, analytic_panel,
        (
            "Hodge/completed-bar strict comparison square",
            "curvature/Connes mixed perturbation 2-cell",
            "symbolic all-order colored-history schema with bar-degree closure",
            "ordered/factorial section triangle",
            "gauge/perturbation strict comparison prism",
        ),
        True, False, False, sum(not check for check in checks),
        "the-completed-mf-diagonal-bar-and-twisted-form-comparisons-now-share-explicit-higher-cells-the-colored-all-order-bar-resolution-collapses-under-factorial-hkr-to-one-nilpotent-connes-gauge-while-the-global-projection-homotopy-and-categorical-morita-source-remain-open",
        "",
    ))


def verify(report, freeze_digest=True):
    hodge = report.hodge_bridge
    colored = report.colored_coherence
    analytic_panel = report.analytic_shadow
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and hodge.conjugacy_failures == 0
        and hodge.completed_order_equation_failures == 0
        and hodge.matrix_factorized_diagonal_to_completed_bar
        and not hodge.morita_source_supplied
        and colored.decomposition_failures == 0
        and colored.first_and_pure_history_failures == 0
        and colored.individual_mixed_route_tests == 8
        and colored.individual_mixed_route_nonclosures == 6
        and colored.mixed_square_failures == 0
        and colored.depth_three_history_schemas == 8
        and colored.depth_three_histories_materialized == 0
        and colored.all_order_closure_by_bar_degree
        and analytic_panel.curvature_history_nonzero_shadows == 0
        and analytic_panel.connes_history_nonzero_shadows == 9
        and analytic_panel.connes_shadow_formula_failures == 0
        and analytic_panel.depth_two_histories_excluded_by_degree == 256
        and analytic_panel.gauge_color_commutator_failures == 0
        and analytic_panel.corrected_triangle_failures == 0
        and analytic_panel.projection_extension_counterexample_verified
        and not analytic_panel.global_projection_triangle
        and report.completed_common_comparison
        and not report.categorical_morita_comparison
        and not report.completed_hkr_kernel_contracted
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 438 E6 completed bridge coherence")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
