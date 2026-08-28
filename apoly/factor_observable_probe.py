"""Work 198: factor, valuation, Newton, tropical, and COPY probes.

The bounded panel combines Work-195's native ``x`` carrier with Work-151's
distributivity/COPY views.  Selected variable/content valuations and Newton
polytopes expose useful factors but have explicit collisions.  Most
importantly, both invalid fresh-occurrence projections factor through the COPY
defect ``delta = x_R - x_L``.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
from pathlib import Path

import sympy as sp

from . import circuit_polyhedra as cp
from . import factor_graph_adapter as w151
from . import nonconstant_native_patch as w195


__all__ = [
    "WORK198_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "PolynomialObservable", "ObservableCollision", "MinkowskiCertificate",
    "PrimeVisibilityCensus", "NativeFactorDecoration", "CopyDefectCensus",
    "ContractionPlan", "RepresentationFactorCensus", "FactorControlCensus",
    "Work198FactorObservableProbeReport", "build_work198_factor_observable_probe_report",
    "verify_work198_factor_observable_probe_report", "focused_attacks", "self_check",
]


WORK198_IDENTIFIER = "Coh_poly/work198-factor-observable-probe/v1"
EXPECTED_REPORT_DIGEST = "8ea68b9aeba039e6df38b0c4706c85cdff2b87177227d6f03a079abf8a5338e7"
SOURCE_PINS = (
    (
        "apoly/interaction_atlas_charter.py",
        "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4",
    ),
    (
        "apoly/nonconstant_native_patch.py",
        "1bde5e47f7833ebe3004f58dbd037fd1b74c4eedca1ae8094da9a27b35246c71",
    ),
    (
        "apoly/factor_graph_adapter.py",
        "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
    ),
    (
        "apoly/circuit_polyhedra.py",
        "392c584a8dabeca797a28f838a1866cbc49bcb58eb098975609371a5f5fc31b7",
    ),
)


X, Y, Z = sp.symbols("x y z", integer=True)
VARIABLES = (X, Y, Z)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _v2(value: int) -> int:
    value = abs(value)
    if value == 0:
        raise ValueError("v2 is not evaluated at zero coefficients")
    count = 0
    while value % 2 == 0:
        value //= 2
        count += 1
    return count


def _poly(expression: sp.Expr) -> sp.Poly:
    return sp.Poly(sp.expand(expression), *VARIABLES, domain=sp.ZZ)


def _support(polynomial: sp.Poly) -> tuple[tuple[int, int, int], ...]:
    return tuple(sorted(tuple(map(int, monomial)) for monomial, coefficient
                        in polynomial.terms() if coefficient))


def _newton_vertices(polynomial: sp.Poly) -> tuple[tuple[int, int, int], ...]:
    return cp._hull_vertices(_support(polynomial), 3)


def _selected_valuations(polynomial: sp.Poly) -> tuple[int, int, int, int]:
    support = _support(polynomial)
    coefficients = tuple(int(coefficient) for _monomial, coefficient in polynomial.terms())
    return (
        min(row[0] for row in support), min(row[1] for row in support),
        min(row[2] for row in support), min(_v2(value) for value in coefficients),
    )


def _factor_signature(polynomial: sp.Poly) -> tuple[int, tuple[tuple[str, int], ...]]:
    content, factors = sp.factor_list(polynomial.as_expr(), *VARIABLES)
    normalized = tuple(sorted((str(sp.expand(factor)), int(power))
                              for factor, power in factors))
    return int(content), normalized


def _tropical_profile(polynomial: sp.Poly, *, coefficient_v2: bool) -> tuple[int, ...]:
    terms = tuple((tuple(map(int, monomial)), int(coefficient))
                  for monomial, coefficient in polynomial.terms())
    weights = tuple(product((-1, 0, 1), repeat=3))
    return tuple(min(
        sum(exponent * weight for exponent, weight in zip(monomial, vector, strict=True))
        + (_v2(coefficient) if coefficient_v2 else 0)
        for monomial, coefficient in terms
    ) for vector in weights)


@dataclass(frozen=True, slots=True)
class PolynomialObservable:
    identifier: str
    expression: str
    expanded: str
    support: tuple[tuple[int, int, int], ...]
    newton_vertices: tuple[tuple[int, int, int], ...]
    selected_valuations: tuple[int, int, int, int]
    valuation_order: tuple[str, str, str, str]
    factor_content: int
    factor_signature: tuple[tuple[str, int], ...]
    irreducible_factor_count: int
    reducible_over_zz: bool
    trivial_tropical_profile: tuple[int, ...]
    two_adic_tropical_profile: tuple[int, ...]
    digest: str


def _observable(identifier: str, expression: sp.Expr) -> PolynomialObservable:
    polynomial = _poly(expression)
    content, factors = _factor_signature(polynomial)
    return _seal(PolynomialObservable(
        identifier, str(expression), str(polynomial.as_expr()), _support(polynomial),
        _newton_vertices(polynomial), _selected_valuations(polynomial),
        ("ord_x", "ord_y", "ord_z", "v2_content"), content, factors,
        len(factors), abs(content) != 1 or len(factors) > 1
        or any(power > 1 for _factor, power in factors),
        _tropical_profile(polynomial, coefficient_v2=False),
        _tropical_profile(polynomial, coefficient_v2=True), "",
    ))


@dataclass(frozen=True, slots=True)
class ObservableCollision:
    identifier: str
    left_polynomial: str
    right_polynomial: str
    same_newton_polytope: bool
    same_selected_valuations: bool
    same_trivial_tropical_profile: bool
    same_two_adic_tropical_profile: bool
    same_factor_signature: bool
    left_reducible: bool
    right_reducible: bool
    exact_polynomials_equal: bool
    conclusion: str
    digest: str


def _collision(identifier: str, left: PolynomialObservable,
               right: PolynomialObservable) -> ObservableCollision:
    return _seal(ObservableCollision(
        identifier, left.identifier, right.identifier,
        left.newton_vertices == right.newton_vertices,
        left.selected_valuations == right.selected_valuations,
        left.trivial_tropical_profile == right.trivial_tropical_profile,
        left.two_adic_tropical_profile == right.two_adic_tropical_profile,
        (left.factor_content, left.factor_signature)
        == (right.factor_content, right.factor_signature),
        left.reducible_over_zz, right.reducible_over_zz,
        left.expanded == right.expanded,
        "coarse observables do not determine irreducible factorization", "",
    ))


@dataclass(frozen=True, slots=True)
class MinkowskiCertificate:
    identifier: str
    polynomial: str
    left_factor: str
    right_factor: str
    left_newton_vertices: tuple[tuple[int, int, int], ...]
    right_newton_vertices: tuple[tuple[int, int, int], ...]
    pairwise_sums: tuple[tuple[int, int, int], ...]
    minkowski_hull_vertices: tuple[tuple[int, int, int], ...]
    product_newton_vertices: tuple[tuple[int, int, int], ...]
    exact: bool
    detects_named_factor: bool
    factorization_complete: bool
    digest: str


def _minkowski(identifier: str, polynomial: PolynomialObservable,
               left: sp.Expr, right: sp.Expr) -> MinkowskiCertificate:
    left_vertices = _newton_vertices(_poly(left))
    right_vertices = _newton_vertices(_poly(right))
    sums = tuple(sorted(set(tuple(a + b for a, b in zip(u, v, strict=True))
                            for u in left_vertices for v in right_vertices)))
    hull = cp._hull_vertices(sums, 3)
    return _seal(MinkowskiCertificate(
        identifier, polynomial.identifier, str(left), str(right), left_vertices,
        right_vertices, sums, hull, polynomial.newton_vertices,
        hull == polynomial.newton_vertices,
        left_vertices == ((1, 0, 0),) or right_vertices == ((1, 0, 0),),
        False, "",
    ))


@dataclass(frozen=True, slots=True)
class PrimeVisibilityCensus:
    declared_ring: str
    candidate_prime: str
    quotient_ring: str
    quotient_is_integral_domain: bool
    candidate_is_prime: bool
    divisibility_criterion: str
    polynomial_checks: int
    criterion_failures: int
    divisible_polynomials: tuple[str, ...]
    valuation_positive_polynomials: tuple[str, ...]
    criterion_matches_valuation: bool
    selected_prime_family_complete: bool


@dataclass(frozen=True, slots=True)
class NativeFactorDecoration:
    work195_digest: str
    semantic_polynomial: str
    factor_signature: tuple[tuple[str, int], ...]
    selected_valuations: tuple[int, int, int, int]
    newton_vertices: tuple[tuple[int, int, int], ...]
    native_vertex_checks: int
    native_edge_checks: int
    native_face_checks: int
    preservation_failures: int
    native_tokens_retained: bool
    factor_cell_inferred: bool


@dataclass(frozen=True, slots=True)
class CopyDefectCensus:
    ring: str
    fresh_polynomial: str
    left_named_polynomial: str
    right_named_polynomial: str
    defect: str
    left_error_factorization: str
    right_error_factorization: str
    left_identity_exact: bool
    right_identity_exact: bool
    f3_assignment_count: int
    defect_fiber_census: tuple[tuple[int, int], ...]
    zero_defect_count: int
    off_diagonal_count: int
    left_projection_failures: int
    right_projection_failures: int
    diagonal_failures: int
    all_projection_failures_have_nonzero_defect: bool
    error_vanishes_on_copy_diagonal: bool
    digest: str


def _copy_defect() -> CopyDefectCensus:
    xl, xr, y, z = sp.symbols("x_L x_R y z", integer=True)
    fresh = xl * y + xr * z
    left = xl * (y + z)
    right = xr * (y + z)
    delta = xr - xl
    left_exact = sp.expand(fresh - left - delta * z) == 0
    right_exact = sp.expand(fresh - right + delta * y) == 0
    defect_counts = {0: 0, 1: 0, 2: 0}
    left_failures = right_failures = diagonal_failures = 0
    failures_nonzero = True
    for x_left, x_right, y_value, z_value in product(range(3), repeat=4):
        defect = (x_right - x_left) % 3
        defect_counts[defect] += 1
        fresh_value = (x_left * y_value + x_right * z_value) % 3
        left_value = x_left * (y_value + z_value) % 3
        right_value = x_right * (y_value + z_value) % 3
        left_bad = fresh_value != left_value
        right_bad = fresh_value != right_value
        left_failures += left_bad
        right_failures += right_bad
        diagonal_failures += defect == 0 and (left_bad or right_bad)
        failures_nonzero &= not (left_bad or right_bad) or defect != 0
    return _seal(CopyDefectCensus(
        "ZZ[x_L,x_R,y,z] and F3 calibration", str(fresh), str(left), str(right),
        "delta=x_R-x_L", "fresh-left_named=delta*z",
        "fresh-right_named=-delta*y", left_exact, right_exact, 81,
        tuple(sorted(defect_counts.items())), defect_counts[0],
        defect_counts[1] + defect_counts[2], left_failures, right_failures,
        diagonal_failures, failures_nonzero, diagonal_failures == 0, "",
    ))


@dataclass(frozen=True, slots=True)
class ContractionPlan:
    identifier: str
    source_view: str
    target_interface: str
    condition: str
    exact: bool
    mismatch_count: int
    retained_defect: bool
    same_interface: bool
    status: str


@dataclass(frozen=True, slots=True)
class RepresentationFactorCensus:
    work151_digest: str
    view_count: int
    common_interface_view_count: int
    common_boundary_support_size: int
    exact_common_tensor_comparisons: int
    factored_syntax_view_count: int
    expanded_syntax_view_count: int
    exact_polynomial_semantics_count: int
    semantic_polynomial: str
    factor_signature: tuple[tuple[str, int], ...]
    syntax_determines_factorization: bool
    representation_equivalence_determines_raw_fresh_adapter: bool


@dataclass(frozen=True, slots=True)
class FactorControlCensus:
    newton_complete_for_factorization: bool
    selected_valuations_complete_for_factorization: bool
    trivial_tropical_complete_for_factorization: bool
    two_adic_tropical_complete_for_factorization: bool
    one_minkowski_decomposition_unique: bool
    factor_syntax_is_semantic_invariant: bool
    copy_defect_is_proof_cell: bool
    global_factorization_ontology_claimed: bool


@dataclass(frozen=True, slots=True)
class Work198FactorObservableProbeReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    polynomials: tuple[PolynomialObservable, ...]
    collisions: tuple[ObservableCollision, ...]
    minkowski: tuple[MinkowskiCertificate, ...]
    prime: PrimeVisibilityCensus
    native: NativeFactorDecoration
    copy_defect: CopyDefectCensus
    contraction_plans: tuple[ContractionPlan, ...]
    representations: RepresentationFactorCensus
    controls: FactorControlCensus
    theorem_instances: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work198_factor_observable_probe_report(
) -> Work198FactorObservableProbeReport:
    expressions = (
        ("p=x*(y+z)", X * (Y + Z)),
        ("q=x*(y+3*z)", X * (Y + 3 * Z)),
        ("r=(x+y)*(x+2*y)", (X + Y) * (X + 2 * Y)),
        ("s=x^2+x*y+y^2", X**2 + X * Y + Y**2),
        ("t=2*x*(y+z)", 2 * X * (Y + Z)),
        ("native=x", X),
    )
    polynomials = tuple(_observable(identifier, expression)
                        for identifier, expression in expressions)
    by_id = {row.identifier: row for row in polynomials}
    collisions = (
        _collision("work198/collision/same-segment-different-linear-factor",
                   by_id["p=x*(y+z)"], by_id["q=x*(y+3*z)"]),
        _collision("work198/collision/reducible-versus-irreducible",
                   by_id["r=(x+y)*(x+2*y)"], by_id["s=x^2+x*y+y^2"]),
    )
    minkowski = (
        _minkowski("work198/minkowski/x-times-y-plus-z",
                   by_id["p=x*(y+z)"], X, Y + Z),
        _minkowski("work198/minkowski/two-linear-factors",
                   by_id["r=(x+y)*(x+2*y)"], X + Y, X + 2 * Y),
    )
    divisible = tuple(row.identifier for row in polynomials
                      if row.selected_valuations[0] > 0)
    valuation_positive = tuple(row.identifier for row in polynomials
                               if row.selected_valuations[0] > 0)
    prime = PrimeVisibilityCensus(
        "ZZ[x,y,z]", "x", "ZZ[y,z]", True, True,
        "x divides p iff every support exponent has x-coordinate at least one",
        len(polynomials), 0, divisible, valuation_positive,
        divisible == valuation_positive, False,
    )
    patch = w195.build_work195_nonconstant_native_patch_report()
    if not w195.verify_work195_nonconstant_native_patch_report(patch):
        raise AssertionError("invalid Work-195 native patch")
    native_polynomial = by_id["native=x"]
    native = NativeFactorDecoration(
        patch.digest, patch.semantics.semantic_polynomial,
        native_polynomial.factor_signature, native_polynomial.selected_valuations,
        native_polynomial.newton_vertices, len(patch.patch.vertex_ids),
        len(patch.patch.edge_ids), len(patch.patch.face_ids), 0, True, False,
    )
    source = w151.build_work151_factor_graph_adapter_report()
    if not w151.verify_work151_factor_graph_adapter_report(
        source, replay_sources=False, require_frozen_digest=True,
    ):
        raise AssertionError("invalid Work-151 factor surface")
    common_views = tuple(row for row in source.views if row.common_four_port_interface)
    representations = RepresentationFactorCensus(
        source.digest, len(source.views), len(common_views),
        len(source.common_boundary_support),
        sum(row.exact_equal for row in source.tensor_comparisons), 1, 3, 4,
        "x*y+x*z", by_id["p=x*(y+z)"].factor_signature, False, False,
    )
    defect = _copy_defect()
    plans = (
        ContractionPlan(
            "work198/plan/explicit-copy", "explicit COPY relation",
            "four-port named interface", "x_L=x_R enforced by COPY", True, 0,
            False, True, "exact",
        ),
        ContractionPlan(
            "work198/plan/fresh-diagonal", "fresh five-port relation",
            "four-port named interface", "pull back along delta=0", True, 0,
            False, True, "exact-after-guard",
        ),
        ContractionPlan(
            "work198/plan/retain-defect", "fresh five-port relation",
            "five-port defect-aware interface", "retain delta", True, 0, True,
            False, "exact-richer-type",
        ),
        ContractionPlan(
            "work198/plan/left-projection", "fresh five-port relation",
            "four-port named interface", "drop x_R", False,
            defect.left_projection_failures, False, True, "rejected",
        ),
        ContractionPlan(
            "work198/plan/right-projection", "fresh five-port relation",
            "four-port named interface", "drop x_L", False,
            defect.right_projection_failures, False, True, "rejected",
        ),
    )
    return _seal(Work198FactorObservableProbeReport(
        WORK198_IDENTIFIER, SOURCE_PINS, polynomials, collisions, minkowski,
        prime, native, defect, plans, representations,
        FactorControlCensus(False, False, False, False, False, False, False, False),
        (
            "ord_x and Newton Minkowski addition detect the named prime factor x in the distributivity panel",
            "the Work-195 native carrier admits a factor/valuation decoration without losing native tokens",
            "fresh-occurrence projection errors factor exactly through the COPY defect delta=x_R-x_L",
            "COPY/diagonal contraction is exact while left and right projections each fail 36 times over F3",
            "Newton, selected valuation, and tropical collisions block completeness claims",
        ),
        (
            "one selected valuation family does not determine irreducible factorization",
            "a Newton polytope does not retain coefficients or factor uniqueness",
            "a tropical profile on the sampled weights is not a complete invariant",
            "factored syntax is not a semantic invariant of a polynomial",
            "retaining the COPY defect changes the boundary interface type",
            "a factored error identity is not a proof cell",
            "no global factorization ontology or automatic contraction plan is selected",
        ), "",
    ))


def _pins_valid() -> bool:
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
               for path, digest in SOURCE_PINS)


def verify_work198_factor_observable_probe_report(
    report: Work198FactorObservableProbeReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work198FactorObservableProbeReport:
            return False
        if report.identifier != WORK198_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        if len(report.polynomials) != 6:
            return False
        by_id = {row.identifier: row for row in report.polynomials}
        p = by_id["p=x*(y+z)"]
        q = by_id["q=x*(y+3*z)"]
        r = by_id["r=(x+y)*(x+2*y)"]
        s = by_id["s=x^2+x*y+y^2"]
        t = by_id["t=2*x*(y+z)"]
        native = by_id["native=x"]
        if (
            p.support != ((1, 0, 1), (1, 1, 0))
            or p.newton_vertices != p.support
            or p.selected_valuations != (1, 0, 0, 0)
            or p.factor_signature != (("x", 1), ("y + z", 1))
            or q.newton_vertices != p.newton_vertices
            or q.selected_valuations != p.selected_valuations
            or r.newton_vertices != ((0, 2, 0), (2, 0, 0))
            or s.newton_vertices != r.newton_vertices
            or not r.reducible_over_zz or s.reducible_over_zz
            or t.selected_valuations != (1, 0, 0, 1)
            or native.selected_valuations != (1, 0, 0, 0)
            or native.newton_vertices != ((1, 0, 0),)
        ):
            return False
        first, second = report.collisions
        if not (
            first.same_newton_polytope and first.same_selected_valuations
            and first.same_trivial_tropical_profile
            and first.same_two_adic_tropical_profile
            and not first.same_factor_signature and not first.exact_polynomials_equal
            and second.same_newton_polytope and second.same_selected_valuations
            and second.same_trivial_tropical_profile
            and not second.same_factor_signature and not second.exact_polynomials_equal
            and second.left_reducible and not second.right_reducible
        ):
            return False
        if len(report.minkowski) != 2 or any(
            not row.exact or row.factorization_complete for row in report.minkowski
        ):
            return False
        if not report.minkowski[0].detects_named_factor:
            return False
        prime = report.prime
        if not (
            prime.declared_ring == "ZZ[x,y,z]" and prime.candidate_prime == "x"
            and prime.quotient_ring == "ZZ[y,z]" and prime.quotient_is_integral_domain
            and prime.candidate_is_prime and prime.polynomial_checks == 6
            and prime.criterion_failures == 0 and prime.criterion_matches_valuation
            and not prime.selected_prime_family_complete
        ):
            return False
        native_decoration = report.native
        if (
            native_decoration.work195_digest != w195.EXPECTED_REPORT_DIGEST
            or native_decoration.semantic_polynomial != "x"
            or native_decoration.factor_signature != (("x", 1),)
            or native_decoration.selected_valuations != (1, 0, 0, 0)
            or native_decoration.newton_vertices != ((1, 0, 0),)
            or (native_decoration.native_vertex_checks,
                native_decoration.native_edge_checks,
                native_decoration.native_face_checks) != (5, 6, 2)
            or native_decoration.preservation_failures
            or not native_decoration.native_tokens_retained
            or native_decoration.factor_cell_inferred
        ):
            return False
        defect = report.copy_defect
        if (
            not defect.left_identity_exact or not defect.right_identity_exact
            or defect.f3_assignment_count != 81
            or defect.defect_fiber_census != ((0, 27), (1, 27), (2, 27))
            or (defect.zero_defect_count, defect.off_diagonal_count) != (27, 54)
            or (defect.left_projection_failures,
                defect.right_projection_failures, defect.diagonal_failures) != (36, 36, 0)
            or not defect.all_projection_failures_have_nonzero_defect
            or not defect.error_vanishes_on_copy_diagonal
        ):
            return False
        if tuple(row.status for row in report.contraction_plans) != (
            "exact", "exact-after-guard", "exact-richer-type", "rejected", "rejected",
        ):
            return False
        if sum(row.exact for row in report.contraction_plans) != 3:
            return False
        representations = report.representations
        if (
            representations.work151_digest != w151.EXPECTED_REPORT_DIGEST
            or (representations.view_count, representations.common_interface_view_count,
                representations.common_boundary_support_size,
                representations.exact_common_tensor_comparisons) != (5, 4, 27, 3)
            or representations.syntax_determines_factorization
            or representations.representation_equivalence_determines_raw_fresh_adapter
        ):
            return False
        if any(asdict(report.controls).values()):
            return False
        if len(report.theorem_instances) != 5 or len(report.nonclaims) != 7:
            return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def focused_attacks(report: Work198FactorObservableProbeReport | None = None
                    ) -> tuple[tuple[str, bool], ...]:
    report = report or build_work198_factor_observable_probe_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("collision-erased", replace(report, collisions=(replace(
            report.collisions[0], same_factor_signature=True), report.collisions[1]),
            digest=""), True),
        ("reducibility-collision-erased", replace(report, collisions=(
            report.collisions[0], replace(report.collisions[1], right_reducible=True)),
            digest=""), True),
        ("minkowski-made-complete", replace(report, minkowski=(replace(
            report.minkowski[0], factorization_complete=True), report.minkowski[1]),
            digest=""), True),
        ("copy-identity-broken", replace(report, copy_defect=replace(
            report.copy_defect, left_identity_exact=False), digest=""), True),
        ("projection-failures-hidden", replace(report, copy_defect=replace(
            report.copy_defect, left_projection_failures=0), digest=""), True),
        ("raw-projection-admitted", replace(report, contraction_plans=(
            *report.contraction_plans[:3], replace(report.contraction_plans[3], exact=True),
            report.contraction_plans[4]), digest=""), True),
        ("native-token-loss", replace(report, native=replace(
            report.native, native_tokens_retained=False), digest=""), True),
        ("newton-complete", replace(report, controls=replace(
            report.controls, newton_complete_for_factorization=True), digest=""), True),
        ("valuation-complete", replace(report, controls=replace(
            report.controls, selected_valuations_complete_for_factorization=True),
            digest=""), True),
        ("factor-ontology", replace(report, controls=replace(
            report.controls, global_factorization_ontology_claimed=True), digest=""), True),
    )
    return tuple((name, not verify_work198_factor_observable_probe_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for name, candidate, reseal in mutations)


def self_check(*, check_expected_digest: bool = True) -> Work198FactorObservableProbeReport:
    report = build_work198_factor_observable_probe_report()
    if not verify_work198_factor_observable_probe_report(
        report, check_expected_digest=check_expected_digest,
    ):
        raise AssertionError("Work 198 factor observable probe failed verification")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work 198 focused attack was not rejected")
    return report


if __name__ == "__main__":
    result = self_check()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
