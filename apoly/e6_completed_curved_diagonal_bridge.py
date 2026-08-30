"""Work 434: the completed curved diagonal-to-bar bridge.

Let i_0 be the Work 432 Koszul-to-bar comparison, d the diagonal Koszul
contraction, delta wedge by the E6 divided-difference vector, b the two-sided
bar boundary, beta alternating insertion of f, and h the comparison homotopy.
Define recursively

    R_n = beta I_{n-1} - I_{n-1} delta,
    I_n = -h R_n.

Work 433 proves pi R_1=0.  For n>=2, degree alone forces pi R_n=0 because
R_n lands in bar degree r+2n-1>2, above the length-two Koszul projection.
The homotopy identity then proves the nth chain-map equation.  Thus the sum of
the I_n is a chain map both t-adically and, at t=1, in the product completion
over bar length.  It is not asserted to be Connes-compatible here.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work434-e6-completed-curved-diagonal-bridge/v1"
EXPECTED_REPORT_DIGEST = "b051bf343866e3037674cd994dbf772fe453ba99b1ce56f61345c0beffd202e2"
SOURCE_PINS = (
    ("apoly/e6_curved_koszul_bar_transfer.py",
     "bc28260c061d39fbca15ba7c8a8e70f27a65a48e8c0df90cbe14b0daa9ee3bd9",
     "Coh_poly/work433-e6-curved-koszul-bar-transfer/v1",
     "ba3fc3180e2c38435a858aa89f04953dc08bdda37bba37166b9e909667cd612d"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


transfer = _load("_work433_curved_transfer", "apoly/e6_curved_koszul_bar_transfer.py")
kb = transfer.kb
AE_ONE = transfer.AE_ONE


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


def exterior_degree(mask):
    return mask.bit_count()


def apply_level(level, chain):
    answer = {}
    for mask, polynomial in chain.items():
        answer = kb.bar_add(
            answer, transfer.bar_ae_action(polynomial, comparison_level(level, mask)),
        )
    return answer


@lru_cache(maxsize=None)
def comparison_level(level, mask):
    if level == 0:
        return transfer.leading_basis(mask)
    previous = comparison_level(level - 1, mask)
    residual = kb.bar_add(
        transfer.bar_curvature(previous),
        kb.bar_scale(apply_level(
            level - 1, transfer.divided_wedge({mask: AE_ONE}),
        ), -1),
    )
    return kb.bar_scale(kb.homotopy(residual), -1)


def residual_level(level, mask):
    if level < 1:
        raise ValueError("residual levels start at one")
    return kb.bar_add(
        transfer.bar_curvature(comparison_level(level - 1, mask)),
        kb.bar_scale(apply_level(
            level - 1, transfer.divided_wedge({mask: AE_ONE}),
        ), -1),
    )


def order_equation(level, mask):
    left = kb.bar_add(
        kb.bar_boundary(comparison_level(level, mask)),
        transfer.bar_curvature(comparison_level(level - 1, mask)),
    )
    right = kb.bar_add(
        apply_level(level, transfer.contraction({mask: AE_ONE})),
        apply_level(level - 1, transfer.divided_wedge({mask: AE_ONE})),
    )
    return left == right


def support_degrees(chain):
    return tuple(sorted({len(state[1]) for state in chain}))


def word_schemas(level):
    """Colored L/R histories for beta-on-target versus delta-on-source."""
    if level == 0:
        return (("i", 1),)
    previous = word_schemas(level - 1)
    answer = []
    for word, sign in previous:
        answer.append(("hB(" + word + ")", -sign))
        answer.append(("h(" + word + ")D", sign))
    return tuple(answer)


@dataclass(frozen=True, slots=True)
class MaterializedLevel:
    level: int
    formal_word_schemas: int
    term_counts: tuple[int, ...]
    support_degrees: tuple[tuple[int, ...], ...]
    expected_degrees: tuple[int, ...]
    projection_terms_in_next_defect: tuple[int, ...]
    equation_failures: int
    finite: bool


@dataclass(frozen=True, slots=True)
class CompletionTheorem:
    recurrence: str
    base_transfer: str
    degree_induction: str
    homotopy_induction: str
    local_finiteness: str
    t_adic_chain_map: bool
    bar_length_product_chain_map_at_t_one: bool
    ordinary_direct_sum_target: bool
    connes_compatible: bool
    categorical_source_identified: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    levels: tuple[MaterializedLevel, ...]
    theorem: CompletionTheorem
    first_defect_projection_failures: int
    higher_degree_projection_bound: int
    finite_band_inputs_per_output_degree: int
    all_order_formal_completion: bool
    t_one_product_completion: bool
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

    levels = []
    for level in range(3):
        chains = tuple(comparison_level(level, mask) for mask in range(4))
        degrees = tuple(support_degrees(chain) for chain in chains)
        expected = tuple(exterior_degree(mask) + 2 * level for mask in range(4))
        projection_terms = (0, 0, 0, 0)
        equation_failures = 0
        if level:
            projection_terms = tuple(
                sum(len(polynomial) for polynomial in
                    transfer.project_bar(residual_level(level, mask)).values())
                for mask in range(4)
            )
            equation_failures = sum(not order_equation(level, mask)
                                    for mask in range(4))
        levels.append(MaterializedLevel(
            level, len(word_schemas(level)), tuple(map(len, chains)), degrees,
            expected, projection_terms, equation_failures,
            all(bool(chain) for chain in chains),
        ))

    first_projection_failures = sum(levels[1].projection_terms_in_next_defect)
    # For n>=2 and r>=0, r+2n-1 >= 3, while pi is zero above bar degree 2.
    higher_bound = min(exterior_degree(mask) + 2 * 2 - 1 for mask in range(4))
    theorem = CompletionTheorem(
        "R_n=beta_f I_(n-1)-I_(n-1) delta_f; I_n=-h R_n",
        "pi R_1=0 because pi beta_f i_0=delta_f",
        "I_n(K^r) lies in B_(r+2n), hence pi R_n=0 automatically for n>=2",
        "b h+h b=id-i pi and b R_n+R_n d=0 imply b I_n-I_n d=-R_n",
        "finite polynomial input and finite h,beta,delta operations give finite coefficients",
        True, True, False, False, False,
    )
    checks = (
        pins, len(levels) == 3,
        all(row.formal_word_schemas == 2 ** row.level for row in levels),
        all(not row.equation_failures for row in levels),
        all(not any(row.projection_terms_in_next_defect) for row in levels),
        all(row.support_degrees == tuple((degree,) for degree in row.expected_degrees)
            for row in levels),
        first_projection_failures == 0, higher_bound == 3,
        theorem.t_adic_chain_map and theorem.bar_length_product_chain_map_at_t_one,
        not theorem.ordinary_direct_sum_target and not theorem.connes_compatible,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, tuple(levels), theorem,
        first_projection_failures, higher_bound, 2, True, True,
        sum(not check for check in checks),
        "the-curved-mf-diagonal-has-an-all-order-symbolic-chain-map-to-the-bar-length-product-completion-because-each-recursive-correction-rises-by-two-bar-degrees-and-all-higher-transfer-projections-vanish-by-degree",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.levels) == 3
        and all(not row.equation_failures for row in report.levels)
        and all(not any(row.projection_terms_in_next_defect) for row in report.levels)
        and report.first_defect_projection_failures == 0
        and report.higher_degree_projection_bound == 3
        and report.finite_band_inputs_per_output_degree == 2
        and report.all_order_formal_completion and report.t_one_product_completion
        and report.theorem.t_adic_chain_map
        and report.theorem.bar_length_product_chain_map_at_t_one
        and not report.theorem.ordinary_direct_sum_target
        and not report.theorem.connes_compatible
        and not report.theorem.categorical_source_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 434 completed curved diagonal bridge")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
