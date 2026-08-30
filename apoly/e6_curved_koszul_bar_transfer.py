"""Work 433: transfer E6 curvature across the Koszul--bar bridge.

Alternating insertion of f in the normalized two-sided bar resolution is a
curved differential: its anticommutator with the bar boundary is left-minus-
right multiplication by f.  Ordered divided differences transfer this
operator to wedge by the divided-difference vector on the diagonal Koszul
complex.  The resulting odd Koszul operator is Hodge-conjugate to the Work
422 matrix-factorized diagonal.

The first correction of the comparison map is constructed from the explicit
Work 432 homotopy and satisfies the order-one perturbed chain equation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work433-e6-curved-koszul-bar-transfer/v1"
EXPECTED_REPORT_DIGEST = "ba3fc3180e2c38435a858aa89f04953dc08bdda37bba37166b9e909667cd612d"
SOURCE_PINS = (
    ("apoly/e6_koszul_bar_comparison.py",
     "69a50c6b44e6ec249a812e75f602b0b8511035df7346f8e5346fb14bfdbb44f3",
     "Coh_poly/work432-e6-koszul-bar-comparison/v1",
     "ac6da49371362043d37b89c4dcc661bd6e857a707dc29bce6b97b768c5f620d4"),
    ("apoly/e6_matrix_factorized_diagonal.py",
     "365b16c2eedbcc0a0fc8e529964003a3e009ab0f7b2a9786c9f1d4f2ee97b08f",
     "Coh_poly/work422-e6-matrix-factorized-diagonal/v1",
     "20aecc6dbea793a0f3ea6dba43263479c4cacccd00a636e9ab5de67f49df15fb"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


kb = _load("_work432_koszul_bar", "apoly/e6_koszul_bar_comparison.py")
mf = _load("_work422_mf_diagonal", "apoly/e6_matrix_factorized_diagonal.py")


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


POTENTIAL = ((3, 0), (0, 4))
AE_ONE = kb.ae_monomial()
GX = kb.divided_difference((3, 0))[0]
GY = kb.divided_difference((0, 4))[1]
KChain = dict[int, kb.AePolynomial]


def bar_curvature(chain):
    answer = {}
    for (left, bars, right), coefficient in chain.items():
        for potential in POTENTIAL:
            for position in range(len(bars) + 1):
                output = bars[:position] + (potential,) + bars[position:]
                kb._add_term(answer, (left, output, right),
                             (-1) ** position * coefficient)
    return answer


def bar_potential_action(chain):
    answer = {}
    for potential in POTENTIAL:
        answer = kb.bar_add(
            answer, kb.bar_action(potential, kb.ONE, chain),
            kb.bar_scale(kb.bar_action(kb.ONE, potential, chain), -1),
        )
    return answer


def k_add(*chains: KChain) -> KChain:
    answer = {}
    for chain in chains:
        for mask, polynomial in chain.items():
            answer[mask] = kb.ae_add(answer.get(mask, {}), polynomial)
            if not answer[mask]:
                del answer[mask]
    return answer


def k_scale(chain: KChain, scalar) -> KChain:
    return {mask: kb.ae_scale(polynomial, scalar)
            for mask, polynomial in chain.items()
            if kb.ae_scale(polynomial, scalar)}


def k_action(polynomial, chain: KChain) -> KChain:
    return {mask: kb.ae_mul(polynomial, coefficient)
            for mask, coefficient in chain.items()
            if kb.ae_mul(polynomial, coefficient)}


def contraction(chain: KChain) -> KChain:
    answer = {}
    for mask, coefficient in chain.items():
        if mask & 1:
            sign = 1
            target = mask ^ 1
            answer = k_add(answer, {target: kb.ae_scale(
                kb.ae_mul(coefficient, kb.DX), sign,
            )})
        if mask & 2:
            sign = -1 if mask & 1 else 1
            target = mask ^ 2
            answer = k_add(answer, {target: kb.ae_scale(
                kb.ae_mul(coefficient, kb.DY), sign,
            )})
    return answer


def divided_wedge(chain: KChain) -> KChain:
    answer = {}
    for mask, coefficient in chain.items():
        if not mask & 1:
            answer = k_add(answer, {mask | 1: kb.ae_mul(coefficient, GX)})
        if not mask & 2:
            sign = -1 if mask & 1 else 1
            answer = k_add(answer, {mask | 2: kb.ae_scale(
                kb.ae_mul(coefficient, GY), sign,
            )})
    return answer


def k_potential_action(chain: KChain) -> KChain:
    potential = kb.ae_add(
        kb.ae_monomial((3, 0, 0, 0)),
        kb.ae_monomial((0, 4, 0, 0)),
        kb.ae_monomial((0, 0, 3, 0), -1),
        kb.ae_monomial((0, 0, 0, 4), -1),
    )
    return k_action(potential, chain)


def leading_basis(mask):
    if mask == 0:
        return kb.inclusion(0, AE_ONE)
    if mask == 1:
        return kb.inclusion_one((AE_ONE, {}))
    if mask == 2:
        return kb.inclusion_one(({}, AE_ONE))
    if mask == 3:
        return kb.inclusion(2, AE_ONE)
    raise ValueError(mask)


def bar_ae_action(polynomial, chain):
    answer = {}
    for (lx, ly, rx, ry), coefficient in polynomial.items():
        acted = kb.bar_action((lx, ly), (rx, ry), chain)
        answer = kb.bar_add(answer, kb.bar_scale(acted, coefficient))
    return answer


def leading(chain: KChain):
    answer = {}
    for mask, polynomial in chain.items():
        answer = kb.bar_add(answer, bar_ae_action(polynomial, leading_basis(mask)))
    return answer


def project_bar(chain) -> KChain:
    if not chain:
        return {}
    degrees = {len(state[1]) for state in chain}
    if len(degrees) != 1:
        raise ValueError("bar chain is not homogeneous")
    degree = next(iter(degrees))
    if degree == 0:
        coefficient = kb.project_zero(chain)
        return {0: coefficient} if coefficient else {}
    if degree == 1:
        x_part, y_part = kb.project_one(chain)
        return k_add({1: x_part} if x_part else {},
                     {2: y_part} if y_part else {})
    if degree == 2:
        coefficient = kb.project_two(chain)
        return {3: coefficient} if coefficient else {}
    return {}


def first_defect_basis(mask):
    return kb.bar_add(
        bar_curvature(leading_basis(mask)),
        kb.bar_scale(leading(divided_wedge({mask: AE_ONE})), -1),
    )


def first_correction_basis(mask):
    return kb.bar_scale(kb.homotopy(first_defect_basis(mask)), -1)


def first_correction(chain: KChain):
    answer = {}
    for mask, polynomial in chain.items():
        answer = kb.bar_add(
            answer, bar_ae_action(polynomial, first_correction_basis(mask)),
        )
    return answer


def operator_matrix(operator):
    matrix = [[{} for _ in range(4)] for _ in range(4)]
    for source in range(4):
        for target, polynomial in operator({source: AE_ONE}).items():
            matrix[target][source] = polynomial
    return tuple(tuple(entry for entry in row) for row in matrix)


def hodge_conjugate(matrix):
    # S: 1->e_xy, e_x->e_y, e_y->-e_x, e_xy->-1.
    permutation = (3, 2, 1, 0)
    signs = (1, 1, -1, -1)
    answer = [[{} for _ in range(4)] for _ in range(4)]
    for row in range(4):
        for column in range(4):
            answer[permutation[row]][permutation[column]] = kb.ae_scale(
                matrix[row][column], signs[row] * signs[column],
            )
    return tuple(tuple(entry for entry in row) for row in answer)


@dataclass(frozen=True, slots=True)
class CurvedIdentityPanel:
    bar_generators_tested: int
    bar_b_squared_failures: int
    bar_curvature_squared_failures: int
    bar_curvature_identity_failures: int
    koszul_generators_tested: int
    koszul_contraction_squared_failures: int
    koszul_wedge_squared_failures: int
    koszul_curvature_identity_failures: int


@dataclass(frozen=True, slots=True)
class TransferPanel:
    transferred_generators: int
    transferred_wedge_failures: int
    first_defect_terms: tuple[int, ...]
    first_correction_terms: tuple[int, ...]
    first_perturbed_equation_failures: int
    matrix_factorization_conjugacy_failures: int
    hodge_signs: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    curved_identities: CurvedIdentityPanel
    transfer: TransferPanel
    bar_square: str
    koszul_square: str
    work422_relation: str
    completed_comparison: bool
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

    window = (kb.X, kb.Y, (2, 0), (1, 1), (0, 2))
    b2_failures = beta2_failures = curved_failures = tested = 0
    for degree in range(4):
        for bars in product(window[:3], repeat=degree):
            chain = {(kb.ONE, tuple(bars), kb.ONE): Fraction(1)}
            tested += 1
            b2_failures += bool(kb.bar_boundary(kb.bar_boundary(chain)))
            beta2_failures += bool(bar_curvature(bar_curvature(chain)))
            lhs = kb.bar_add(
                kb.bar_boundary(bar_curvature(chain)),
                bar_curvature(kb.bar_boundary(chain)),
            )
            curved_failures += lhs != bar_potential_action(chain)

    contraction_failures = wedge_failures = kcurved_failures = 0
    transfer_failures = perturbed_failures = 0
    defects = []
    corrections = []
    for mask in range(4):
        generator = {mask: AE_ONE}
        contraction_failures += bool(contraction(contraction(generator)))
        wedge_failures += bool(divided_wedge(divided_wedge(generator)))
        lhs = k_add(
            contraction(divided_wedge(generator)),
            divided_wedge(contraction(generator)),
        )
        kcurved_failures += lhs != k_potential_action(generator)

        transfer_failures += (
            project_bar(bar_curvature(leading_basis(mask)))
            != divided_wedge(generator)
        )
        defect = first_defect_basis(mask)
        correction = first_correction_basis(mask)
        defects.append(len(defect))
        corrections.append(len(correction))
        order_one_left = kb.bar_add(
            kb.bar_boundary(correction), bar_curvature(leading_basis(mask)),
        )
        order_one_right = kb.bar_add(
            leading(divided_wedge(generator)),
            first_correction(contraction(generator)),
        )
        perturbed_failures += order_one_left != order_one_right

    curved_koszul = operator_matrix(
        lambda chain: k_add(contraction(chain), divided_wedge(chain)),
    )
    actual_mf = mf.diagonal_factorization()
    conjugacy_failures = sum(
        hodge_conjugate(curved_koszul)[row][column] != actual_mf[row][column]
        for row in range(4) for column in range(4)
    )

    identities = CurvedIdentityPanel(
        tested, b2_failures, beta2_failures, curved_failures, 4,
        contraction_failures, wedge_failures, kcurved_failures,
    )
    transfer = TransferPanel(
        4, transfer_failures, tuple(defects), tuple(corrections),
        perturbed_failures, conjugacy_failures, (1, 1, -1, -1),
    )
    checks = (
        pins, not b2_failures, not beta2_failures, not curved_failures,
        not contraction_failures, not wedge_failures, not kcurved_failures,
        not transfer_failures, not perturbed_failures, not conjugacy_failures,
        all(defects), all(corrections),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, identities, transfer,
        "(b+beta_f)^2=f_left-f_right",
        "(iota_difference+wedge_divided_f)^2=f_left-f_right",
        "Hodge conjugate by complement masks with signs (1,1,-1,-1)",
        False, sum(not check for check in checks),
        "alternating-bar-curvature-transfers-exactly-to-divided-difference-wedge-on-the-diagonal-koszul-resolution-and-the-first-corrected-comparison-is-hodge-dual-to-the-work422-matrix-factorization",
        "",
    ))


def verify(report, freeze_digest=True):
    identities = report.curved_identities
    transfer = report.transfer
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and identities.bar_b_squared_failures == 0
        and identities.bar_curvature_squared_failures == 0
        and identities.bar_curvature_identity_failures == 0
        and identities.koszul_contraction_squared_failures == 0
        and identities.koszul_wedge_squared_failures == 0
        and identities.koszul_curvature_identity_failures == 0
        and transfer.transferred_generators == 4
        and transfer.transferred_wedge_failures == 0
        and transfer.first_perturbed_equation_failures == 0
        and transfer.matrix_factorization_conjugacy_failures == 0
        and not report.completed_comparison and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 433 E6 curved Koszul-bar transfer")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
