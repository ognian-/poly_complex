"""Exact bounded certificates for the Work-76 rank-two rescue.

The module deliberately keeps three comparisons separate.

``A``
    The Legendre period is checked against its ``2F1(1/2,1/2;1;lambda)``
    coefficients.  Picard--Lefschetz monodromy is stored in a declared
    integral basis and is simultaneously intertwined with the Work-65
    homology matrices.

``B``
    Four fixed Work-56/57 representatives are screened against the pinned
    rank-two data of Rowell--Stong--Wang.  Fibonacci and Yang--Lee are not
    linearly gauge equivalent in the fixed field; their actual relation is
    the named semilinear Galois automorphism already implemented by Work 56.
    No KZ, Etingof--Kazhdan, or Schechtman--Varchenko bridge is constructed.

``C``
    The Work-64 relative ``HH^2`` pieces are retained over
    ``QQ[q,q^-1]`` through the sole enlarged box ``0 <= m,n <= 7``.  Their
    zeroth Fitting generators control base change piece by piece.  The
    nonzero first-order ``HH^2`` class is kept distinct from its zero
    ``HH^3`` obstruction class.  Finally, the log-canonical bracket is
    compared with one abstract rank-two cluster X-torus chart through the
    explicit map ``U -> x, V -> x*y``.

All public certificate payloads are frozen and use exact arithmetic.  This
module does not identify Work-65 ``M_(0,4)`` with a surface local-system
cluster variety, and finite screens here prove no general quantization or
associator theorem.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from math import comb
from typing import Sequence

from sage.all import PolynomialRing, QQ

from apoly import deformation as D
from apoly import modular as M
from apoly import rank2_braiding as R2
from apoly import realization_monodromy as RM


Matrix2 = tuple[tuple[int, int], tuple[int, int]]
Exponent = tuple[int, int]


__all__ = [
    "Matrix2",
    "Exponent",
    "PicardFuchsCertificate",
    "LegendreMonodromyCertificate",
    "LegendreBridgeCertificate",
    "PrimarySourcePin",
    "FixedPackageComparison",
    "GaugeObstructionCertificate",
    "RejectedBridgeCertificate",
    "RelativeHH2PieceRecord",
    "RelativeHH2Certificate",
    "DeformationObstructionCertificate",
    "LogPoissonCertificate",
    "ClusterPoissonMapCertificate",
    "ModuliSeparationCertificate",
    "Rank2BridgeCertificate",
    "legendre_period_coefficient",
    "legendre_hypergeometric_coefficient",
    "picard_fuchs_coefficient_residual",
    "build_picard_fuchs_certificate",
    "build_legendre_monodromy_certificate",
    "build_legendre_bridge_certificate",
    "primary_source_manifest",
    "build_fixed_package_comparisons",
    "build_gauge_obstruction_certificate",
    "build_rejected_correspondence_certificate",
    "build_relative_hh2_certificate",
    "build_deformation_obstruction_certificate",
    "log_poisson_bracket",
    "build_log_poisson_certificate",
    "cluster_torus_map_certificate",
    "build_moduli_separation_certificate",
    "build_rank2_bridge_certificate",
    "theorem_scope",
]


# ---------------------------------------------------------------------------
# Strict exact helpers
# ---------------------------------------------------------------------------


def _exact_nonnegative_int(value: object, role: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{role} must be an exact Python integer")
    if value < 0:
        raise ValueError(f"{role} must be nonnegative")
    return value


def _exact_int(value: object, role: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{role} must be an exact Python integer")
    return value


def _exponent(value: Sequence[object], role: str = "exponent") -> Exponent:
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise TypeError(f"{role} must be a length-two tuple/list")
    return (_exact_int(value[0], f"{role} first coordinate"),
            _exact_int(value[1], f"{role} second coordinate"))


def _matrix2(value: Sequence[Sequence[object]], role: str = "matrix") -> Matrix2:
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise TypeError(f"{role} must have two rows")
    rows = []
    for row in value:
        if not isinstance(row, (tuple, list)) or len(row) != 2:
            raise TypeError(f"{role} must be 2 by 2")
        rows.append((_exact_int(row[0], f"{role} entry"),
                     _exact_int(row[1], f"{role} entry")))
    return (rows[0], rows[1])


def _matmul(left: Matrix2, right: Matrix2) -> Matrix2:
    return (
        (left[0][0] * right[0][0] + left[0][1] * right[1][0],
         left[0][0] * right[0][1] + left[0][1] * right[1][1]),
        (left[1][0] * right[0][0] + left[1][1] * right[1][0],
         left[1][0] * right[0][1] + left[1][1] * right[1][1]),
    )


def _determinant(value: Matrix2) -> int:
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def _inverse_unimodular(value: Matrix2) -> Matrix2:
    determinant = _determinant(value)
    if determinant not in (-1, 1):
        raise ValueError("integral basis changes must be unimodular")
    return (
        (value[1][1] // determinant, -value[0][1] // determinant),
        (-value[1][0] // determinant, value[0][0] // determinant),
    )


def _conjugate(change: Matrix2, value: Matrix2) -> Matrix2:
    return _matmul(_matmul(change, value), _inverse_unimodular(change))


def _trace(value: Matrix2) -> int:
    return value[0][0] + value[1][1]


def _freeze_sage_matrix(value: object) -> tuple[tuple[object, ...], ...]:
    return tuple(
        tuple(value[row, column] for column in range(value.ncols()))
        for row in range(value.nrows())
    )


def _orbit(key: str) -> R2.RibbonOrbit:
    matches = tuple(item for item in R2.ribbon_orbits() if item.key == key)
    if len(matches) != 1:
        raise ValueError(f"unknown fixed Work-56 orbit: {key!r}")
    return matches[0]


def _braid(orbit: R2.RibbonOrbit) -> R2.BraidingDatum:
    matches = tuple(
        item for item in R2.braidings(orbit.associator_key)
        if item.chirality == orbit.chirality
    )
    if len(matches) != 1:
        raise AssertionError("a fixed ribbon orbit did not select one braiding")
    return matches[0]


# ---------------------------------------------------------------------------
# A. Legendre Picard--Fuchs equation and integral monodromy
# ---------------------------------------------------------------------------


def legendre_period_coefficient(index: int):
    """Return ``binomial(2n,n)^2/16^n`` in ``QQ``."""

    n = _exact_nonnegative_int(index, "Legendre coefficient index")
    return QQ(comb(2 * n, n) ** 2) / QQ(16 ** n)


def legendre_hypergeometric_coefficient(index: int):
    """Return ``((1/2)_n/n!)^2`` without floating-point arithmetic."""

    n = _exact_nonnegative_int(index, "hypergeometric coefficient index")
    half_pochhammer_over_factorial = QQ.one()
    for k in range(n):
        half_pochhammer_over_factorial *= QQ(2 * k + 1) / QQ(2 * k + 2)
    return half_pochhammer_over_factorial**2


def picard_fuchs_coefficient_residual(index: int):
    """Coefficient of ``lambda^n`` in the Legendre Picard--Fuchs operator."""

    n = _exact_nonnegative_int(index, "Picard--Fuchs residual index")
    return (
        QQ((n + 1) ** 2) * legendre_period_coefficient(n + 1)
        - QQ(2 * n + 1) ** 2 / 4 * legendre_period_coefficient(n)
    )


@dataclass(frozen=True)
class PicardFuchsCertificate:
    family: str
    holomorphic_period: str
    hypergeometric_parameters: tuple[object, object, object]
    hypergeometric_operator: str
    operator_specialization_residuals: tuple[object, object, object]
    differential_equation: str
    coefficient_identity: str
    recurrence: str
    coefficient_bound: int
    period_coefficients: tuple[object, ...]
    hypergeometric_coefficients: tuple[object, ...]
    recurrence_residuals: tuple[object, ...]
    exact_symbolic_identity: bool
    disposition: str

    def verifies(self) -> bool:
        try:
            bound = _exact_nonnegative_int(
                self.coefficient_bound, "Picard--Fuchs coefficient bound"
            )
            return self == build_picard_fuchs_certificate(bound)
        except Exception:
            return False


@lru_cache(maxsize=None)
def build_picard_fuchs_certificate(
    coefficient_bound: int = 12,
) -> PicardFuchsCertificate:
    """Build the exact coefficient proof for the Legendre period equation.

    The recurrence is an identity for arbitrary ``n`` after cancellation of
    the displayed binomial quotient.  The retained coefficient panel is a
    deterministic replay, not the quantifier of the proof.
    """

    bound = _exact_nonnegative_int(
        coefficient_bound, "Picard--Fuchs coefficient bound"
    )
    coefficients = tuple(legendre_period_coefficient(n)
                         for n in range(bound + 2))
    hypergeometric = tuple(legendre_hypergeometric_coefficient(n)
                           for n in range(bound + 2))
    residuals = tuple(picard_fuchs_coefficient_residual(n)
                      for n in range(bound + 1))

    # Cancel adjacent factorials in C(2n,n) and adjacent Pochhammer
    # factors independently.  Both step ratios equal the recurrence ratio
    # as rational functions of an arbitrary n; c_0=1 then proves the two
    # coefficient formulas and the differential equation for every n>=0.
    ring = PolynomialRing(QQ, "n")
    fraction_field = ring.fraction_field()
    n = fraction_field(ring.gen())
    binomial_step = (
        ((2 * n + 2) * (2 * n + 1) / (n + 1) ** 2) ** 2 / 16
    )
    pochhammer_step = ((n + QQ(1) / 2) / (n + 1)) ** 2
    recurrence_step = (2 * n + 1) ** 2 / (4 * (n + 1) ** 2)
    symbolic = binomial_step == pochhammer_step == recurrence_step
    parameters = (QQ(1) / 2, QQ(1) / 2, QQ(1))
    a, b, c = parameters
    operator_residuals = (c - 1, a + b + 1 - 2, a * b - QQ(1) / 4)
    return PicardFuchsCertificate(
        family="E_lambda: y^2=x(x-1)(x-lambda), lambda in P1-{0,1,infinity}",
        holomorphic_period="pi*2F1(1/2,1/2;1;lambda) in the zero chart",
        hypergeometric_parameters=parameters,
        hypergeometric_operator=(
            "lambda*(1-lambda)*D^2+[c-(a+b+1)*lambda]*D-a*b"
        ),
        operator_specialization_residuals=operator_residuals,
        differential_equation=(
            "lambda*(1-lambda)*f''+(1-2*lambda)*f'-(1/4)*f=0"
        ),
        coefficient_identity=(
            "c_n=binomial(2n,n)^2/16^n=((1/2)_n/n!)^2"
        ),
        recurrence=(
            "4*(n+1)^2*c_(n+1)-(2n+1)^2*c_n=0 for every n>=0"
        ),
        coefficient_bound=bound,
        period_coefficients=coefficients,
        hypergeometric_coefficients=hypergeometric,
        recurrence_residuals=residuals,
        exact_symbolic_identity=bool(
            symbolic and coefficients == hypergeometric
            and all(value == 0 for value in operator_residuals)
            and all(value == 0 for value in residuals)
        ),
        disposition="computed",
    )


@dataclass(frozen=True)
class LegendreMonodromyCertificate:
    affine_chart: str
    basepoint: int
    based_loop_convention: str
    integral_basis: tuple[str, str]
    intersection_form: Matrix2
    local_system_rank: int
    vanishing_cycles: tuple[tuple[str, tuple[int, int]], ...]
    legendre_monodromy: tuple[tuple[str, Matrix2], ...]
    work65_monodromy: tuple[tuple[str, Matrix2], ...]
    product_order: tuple[str, str, str]
    legendre_product: Matrix2
    work65_product: Matrix2
    intertwiner: Matrix2
    intertwiner_direction: str
    conjugated_legendre: tuple[tuple[str, Matrix2], ...]
    conjugacy_invariants: tuple[tuple[str, int, int], ...]
    projectivizations: tuple[tuple[str, Matrix2, Matrix2], ...]
    projective_intertwining: bool
    realization: str
    disposition: str

    def verifies(self) -> bool:
        try:
            return self == build_legendre_monodromy_certificate()
        except Exception:
            return False


@lru_cache(maxsize=1)
def build_legendre_monodromy_certificate() -> LegendreMonodromyCertificate:
    """Simultaneously intertwine Legendre and Work-65 puncture monodromy."""

    identity: Matrix2 = ((1, 0), (0, 1))
    m_zero: Matrix2 = ((1, 2), (0, 1))
    m_one: Matrix2 = ((1, 0), (-2, 1))
    m_infinity = _inverse_unimodular(_matmul(m_zero, m_one))
    legendre = (
        ("gamma_0", m_zero),
        ("gamma_1", m_one),
        ("gamma_infinity", m_infinity),
    )

    loops = (RM.zero_loop(), RM.one_loop(), RM.infinity_loop())
    work65 = tuple(
        (name, RM.artin_homology_matrix(3, RM.lift_ordered_loop(loop).word))
        for (name, _), loop in zip(legendre, loops)
    )
    change: Matrix2 = ((1, 0), (-1, 1))
    conjugated = tuple((name, _conjugate(change, value))
                       for name, value in legendre)
    projective = tuple(
        (
            name,
            RM.PSL2Element(value).key,
            RM.PSL2Element(dict(work65)[name]).key,
        )
        for name, value in legendre
    )
    projective_intertwining = all(
        RM.PSL2Element(_conjugate(change, value)).key
        == RM.PSL2Element(dict(work65)[name]).key
        for name, value in legendre
    )
    chart = RM.framed_affine_chart()
    legendre_product = _matmul(_matmul(m_zero, m_one), m_infinity)
    work65_product = _matmul(
        _matmul(dict(work65)["gamma_0"], dict(work65)["gamma_1"]),
        dict(work65)["gamma_infinity"],
    )
    if conjugated != work65:
        raise AssertionError("the declared Legendre/Work-65 intertwiner failed")
    if legendre_product != identity or work65_product != identity:
        raise AssertionError("puncture monodromy violated gamma0*gamma1*gammaInf=1")
    return LegendreMonodromyCertificate(
        affine_chart="(infinity,0,1,lambda)",
        basepoint=int(chart.finite_base_coordinates[2]),
        based_loop_convention=(
            "counterclockwise puncture loops based at lambda=2, with outgoing "
            "whiskers in the upper half-plane and "
            "gamma_0*gamma_1*gamma_infinity=1"
        ),
        integral_basis=(
            "alpha: primitive zero vanishing cycle, transported to lambda=2 "
            "along the upper-half-plane whisker",
            "beta: primitive one vanishing cycle, transported to lambda=2 "
            "along the upper-half-plane whisker",
        ),
        intersection_form=((0, 1), (-1, 0)),
        local_system_rank=2,
        vanishing_cycles=(("gamma_0", (1, 0)), ("gamma_1", (0, 1))),
        legendre_monodromy=legendre,
        work65_monodromy=work65,
        product_order=("gamma_0", "gamma_1", "gamma_infinity"),
        legendre_product=legendre_product,
        work65_product=work65_product,
        intertwiner=change,
        intertwiner_direction=(
            "v_Work65=P*v_Legendre and P*M_Legendre*P^-1=M_Work65"
        ),
        conjugated_legendre=conjugated,
        conjugacy_invariants=tuple(
            (name, _trace(value), _determinant(value))
            for name, value in legendre
        ),
        projectivizations=projective,
        projective_intertwining=projective_intertwining,
        realization=(
            "exact rank-two integral Gauss--Manin/hypergeometric realization "
            "of the Work-65 projective homology local system"
        ),
        disposition="computed",
    )


@dataclass(frozen=True)
class LegendreBridgeCertificate:
    picard_fuchs: PicardFuchsCertificate
    monodromy: LegendreMonodromyCertificate
    explicit_intertwiner_supplied: bool
    promoted_name: str
    nonclaims: tuple[str, ...]
    disposition: str

    def verifies(self) -> bool:
        try:
            return bool(
                self == build_legendre_bridge_certificate(
                    self.picard_fuchs.coefficient_bound
                )
                and self.picard_fuchs.verifies()
                and self.monodromy.verifies()
            )
        except Exception:
            return False


@lru_cache(maxsize=None)
def build_legendre_bridge_certificate(
    coefficient_bound: int = 12,
) -> LegendreBridgeCertificate:
    pf = build_picard_fuchs_certificate(coefficient_bound)
    monodromy = build_legendre_monodromy_certificate()
    return LegendreBridgeCertificate(
        picard_fuchs=pf,
        monodromy=monodromy,
        explicit_intertwiner_supplied=True,
        promoted_name="Legendre Gauss--Manin/hypergeometric realization",
        nonclaims=(
            "no rank-one replacement of H1(E_lambda;ZZ)",
            "no equality of integral bases: the intertwiner P is nonidentity",
            "no faithfulness claim beyond the displayed local system",
        ),
        disposition="computed",
    )


# ---------------------------------------------------------------------------
# B. Four exact packages, primary data, and the failed gauge bridge
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PrimarySourcePin:
    key: str
    authors: tuple[str, ...]
    title: str
    identifier: str
    version_date: str
    locator: str
    imported_statement: str
    evidence_kind: str
    url: str

    def verifies(self) -> bool:
        return self in primary_source_manifest()


@lru_cache(maxsize=1)
def primary_source_manifest() -> tuple[PrimarySourcePin, ...]:
    common = dict(
        authors=("Eric Rowell", "Richard Stong", "Zhenghan Wang"),
        title="On Classification of Modular Tensor Categories",
        identifier="arXiv:0712.1377v4",
        version_date="2009-11-09",
        evidence_kind="imported primary-source datum",
        url="https://arxiv.org/abs/0712.1377v4",
    )
    return (
        PrimarySourcePin(
            key="rsw-rank2-classification",
            locator="Theorem 3.1",
            imported_statement=(
                "rank-two modular S-hat has form [[1,epsilon],[epsilon,-1]] "
                "with epsilon^2=1, or [[1,phi],[phi,-1]] with phi^2=1+phi"
            ),
            **common,
        ),
        PrimarySourcePin(
            key="rsw-semion",
            locator="Section 5.3.1",
            imported_statement=(
                "semion data d=(1,1), theta_s=i, R_ss^1=i, "
                "S-hat=[[1,1],[1,-1]], and F_s^{sss}=-1"
            ),
            **common,
        ),
        PrimarySourcePin(
            key="rsw-fibonacci",
            locator="Section 5.3.2",
            imported_statement=(
                "Fibonacci d_tau=phi, theta_tau=e^(4*pi*i/5), "
                "R_1=e^(-4*pi*i/5), R_tau=e^(3*pi*i/5), and the displayed F,S"
            ),
            **common,
        ),
        PrimarySourcePin(
            key="rsw-yang-lee-galois",
            locator="Introduction and Theorem 3.1",
            imported_statement=(
                "the nonunitary Yang--Lee theory is the Galois conjugate of "
                "Fibonacci and has the conjugate rank-two S-hat form"
            ),
            **common,
        ),
    )


@dataclass(frozen=True)
class FixedPackageComparison:
    associator_key: str
    representative_orbit: str
    fusion_rule: str
    source_pin: str
    f_block: tuple[tuple[object, ...], ...]
    r_eigenvalues: tuple[tuple[int, object], ...]
    monodromy_eigenvalues: tuple[object, ...]
    quantum_dimensions: tuple[object, object]
    twists: tuple[object, object]
    s_hat: tuple[tuple[object, object], tuple[object, object]]
    s_rank: int
    nondegenerate: bool
    pentagon_residuals: tuple[object, ...]
    pentagon_residual_count: int
    pentagon_residuals_zero: bool
    hexagon_residual_counts: tuple[int, int]
    hexagon_residuals_zero: bool
    hexagon_solution_complete: bool
    primary_compatible: bool
    comparison_kind: str
    disposition: str

    def verifies(self) -> bool:
        try:
            expected = {
                item.associator_key: item
                for item in build_fixed_package_comparisons()
            }
            return expected.get(self.associator_key) == self
        except Exception:
            return False


_PACKAGE_ORBITS = (
    ("z2_trivial", "z2_trivial.chi+1.p+1", "rsw-rank2-classification"),
    ("z2_cocycle", "z2_cocycle.chi+1.p+1", "rsw-semion"),
    ("fibonacci", "fibonacci.chi-1.p+1", "rsw-fibonacci"),
    ("yang_lee", "yang_lee.chi-1.p+1", "rsw-yang-lee-galois"),
)


def _package_comparison(
    associator_key: str, orbit_key: str, source_pin: str
) -> FixedPackageComparison:
    associator = R2.associator_by_key(associator_key)
    orbit = _orbit(orbit_key)
    braid = _braid(orbit)
    modular = M.modular_datum(orbit)
    _, _, f_matrix = associator.f_matrix(1, 1, 1, 1)
    positive = R2.hexagon_residuals(associator, braid, "positive")
    negative = R2.hexagon_residuals(associator, braid, "negative")
    pivot = tuple(
        item for item in R2.pivotal_structures(associator.key)
        if item.sign == orbit.pivotal_sign
    )[0]
    full_pentagon = R2.spherical_weighted_two_three_residuals(
        associator, pivot
    )
    if associator.rule == "pointed_z2":
        pentagon = (associator.pointed_lambda**2 - 1,)
    else:
        pentagon = (
            associator.a**2 + associator.a - 1,
            associator.b**2 - associator.a,
            *tuple(
                value
                for row in _freeze_sage_matrix(f_matrix**2 - 1)
                for value in row
            ),
        )

    exact = R2.rank2_exact_field()
    field = exact.field
    if associator_key == "z2_trivial":
        primary_compatible = False
        comparison_kind = (
            "exact degenerate control: rank(S-hat)=1, hence excluded from "
            "the modular rows of RSW Theorem 3.1"
        )
        disposition = "counterexample"
    elif associator_key == "z2_cocycle":
        primary_compatible = bool(
            braid.self_r(0) == exact.imaginary_unit
            and modular.twists == (field.one(), exact.imaginary_unit)
            and modular.dimensions == (field.one(), field.one())
            and _freeze_sage_matrix(modular.s_hat)
            == ((field.one(), field.one()), (field.one(), -field.one()))
        )
        comparison_kind = "exact match to the pinned semion row"
        disposition = "computed"
    elif associator_key == "fibonacci":
        zeta = exact.zeta5
        expected_f = (
            (associator.a, associator.b),
            (associator.b, -associator.a),
        )
        primary_compatible = bool(
            modular.dimensions == (field.one(), 1 / associator.a)
            and modular.twists == (field.one(), zeta**2)
            and braid.r_values == ((0, zeta**-2), (1, -zeta**-1))
            and _freeze_sage_matrix(f_matrix) == expected_f
            and _freeze_sage_matrix(modular.s_hat)
            == ((field.one(), 1 / associator.a),
                (1 / associator.a, -field.one()))
        )
        comparison_kind = "exact match to RSW Section 5.3.2"
        disposition = "computed"
    else:
        fibonacci = _package_comparison(*_PACKAGE_ORBITS[2])
        sigma = exact.galois_sigma
        primary_compatible = bool(
            tuple(sigma(value) for value in fibonacci.quantum_dimensions)
            == modular.dimensions
            and tuple(sigma(value) for value in fibonacci.twists)
            == modular.twists
            and tuple((channel, sigma(value))
                      for channel, value in fibonacci.r_eigenvalues)
            == braid.r_values
            and tuple(tuple(sigma(value) for value in row)
                      for row in fibonacci.f_block)
            == _freeze_sage_matrix(f_matrix)
            and tuple(tuple(sigma(value) for value in row)
                      for row in fibonacci.s_hat)
            == _freeze_sage_matrix(modular.s_hat)
        )
        comparison_kind = (
            "exact semilinear Galois image of the pinned Fibonacci row; "
            "not the unitary Section 5.3.2 row itself"
        )
        disposition = "computed"

    return FixedPackageComparison(
        associator_key=associator.key,
        representative_orbit=orbit.key,
        fusion_rule=associator.rule,
        source_pin=source_pin,
        f_block=_freeze_sage_matrix(f_matrix),
        r_eigenvalues=braid.r_values,
        monodromy_eigenvalues=R2.monodromy_eigenvalues(orbit),
        quantum_dimensions=modular.dimensions,
        twists=modular.twists,
        s_hat=_freeze_sage_matrix(modular.s_hat),
        s_rank=modular.rank,
        nondegenerate=modular.nondegenerate,
        pentagon_residuals=pentagon,
        pentagon_residual_count=len(full_pentagon),
        pentagon_residuals_zero=all(value == 0 for value in full_pentagon),
        hexagon_residual_counts=(len(positive), len(negative)),
        hexagon_residuals_zero=all(
            item.value == 0 for item in positive + negative
        ),
        hexagon_solution_complete=R2.hexagon_solution_complete(associator.key),
        primary_compatible=primary_compatible,
        comparison_kind=comparison_kind,
        disposition=disposition,
    )


@lru_cache(maxsize=1)
def build_fixed_package_comparisons() -> tuple[FixedPackageComparison, ...]:
    result = tuple(_package_comparison(*coordinates)
                   for coordinates in _PACKAGE_ORBITS)
    if tuple(item.associator_key for item in result) != tuple(
        item.key for item in R2.fixed_associators()
    ):
        raise AssertionError("the primary screen did not cover exactly four packages")
    return result


@dataclass(frozen=True)
class GaugeObstructionCertificate:
    source_orbit: str
    target_orbit: str
    gauge_model: str
    source_f_block: tuple[tuple[object, object], tuple[object, object]]
    target_f_block: tuple[tuple[object, object], tuple[object, object]]
    candidate_scale: object
    candidate_gauge_block: tuple[tuple[object, object], tuple[object, object]]
    diagonal_residual: object
    upper_right_residual: object
    lower_left_residual: object
    offdiagonal_product_residual: object
    r_symbols_gauge_invariant: bool
    r_symbol_residuals: tuple[object, ...]
    linear_gauge_equivalent: bool
    galois_operation: str
    galois_target: str
    semilinear: bool
    galois_exact: bool
    disposition: str

    def verifies(self) -> bool:
        try:
            return self == build_gauge_obstruction_certificate()
        except Exception:
            return False


@lru_cache(maxsize=1)
def build_gauge_obstruction_certificate() -> GaugeObstructionCertificate:
    fibonacci = R2.associator_by_key("fibonacci")
    yang_lee = R2.associator_by_key("yang_lee")
    source_orbit = _orbit("fibonacci.chi-1.p+1")
    target_orbit = _orbit("yang_lee.chi-1.p+1")
    source_braid = _braid(source_orbit)
    target_braid = _braid(target_orbit)
    source_block = (
        (fibonacci.a, fibonacci.b),
        (fibonacci.b, -fibonacci.a),
    )
    target_block = (
        (yang_lee.a, yang_lee.b),
        (yang_lee.b, -yang_lee.a),
    )
    scale = yang_lee.b / fibonacci.b
    gauged = _freeze_sage_matrix(
        R2.gauge_transform_f111("fibonacci", scale, 1)
    )
    diagonal_residual = gauged[0][0] - target_block[0][0]
    upper_residual = gauged[0][1] - target_block[0][1]
    lower_residual = gauged[1][0] - target_block[1][0]
    product_residual = (
        gauged[0][1] * gauged[1][0]
        - target_block[0][1] * target_block[1][0]
    )
    r_residuals = tuple(
        source_braid.self_r(channel) - target_braid.self_r(channel)
        for channel in (0, 1)
    )
    galois = R2.galois_ribbon_orbit(source_orbit)
    linear_equivalent = bool(
        diagonal_residual == 0
        and upper_residual == 0
        and lower_residual == 0
        and all(value == 0 for value in r_residuals)
    )
    if linear_equivalent or not galois.exact:
        raise AssertionError("the gauge/Galois separation was not retained")
    return GaugeObstructionCertificate(
        source_orbit=source_orbit.key,
        target_orbit=target_orbit.key,
        gauge_model=R2.gauge_model("fibonacci").effective_group,
        source_f_block=source_block,
        target_f_block=target_block,
        candidate_scale=scale,
        candidate_gauge_block=gauged,
        diagonal_residual=diagonal_residual,
        upper_right_residual=upper_residual,
        lower_left_residual=lower_residual,
        offdiagonal_product_residual=product_residual,
        r_symbols_gauge_invariant=R2.gauge_model(
            "fibonacci"
        ).r_is_gauge_invariant,
        r_symbol_residuals=r_residuals,
        linear_gauge_equivalent=False,
        galois_operation=galois.operation,
        galois_target=galois.target_key,
        semilinear=True,
        galois_exact=galois.exact,
        disposition="counterexample",
    )


@dataclass(frozen=True)
class RejectedBridgeCertificate:
    proposal: str
    source_object: str
    target_object: str
    required_constructions: tuple[str, ...]
    supplied_constructions: tuple[str, ...]
    missing_constructions: tuple[str, ...]
    numerical_screen_only: bool
    equivalence_or_functor_claimed: bool
    disposition: str

    def verifies(self) -> bool:
        return self == build_rejected_correspondence_certificate()


@lru_cache(maxsize=1)
def build_rejected_correspondence_certificate() -> RejectedBridgeCertificate:
    required = (
        "a flat KZ-type connection with fixed normalization",
        "an identified conformal-block space for each fixed package",
        "a monodromy tensor functor with an explicit intertwiner",
    )
    supplied: tuple[str, ...] = ()
    return RejectedBridgeCertificate(
        proposal="KZ / Etingof--Kazhdan / Schechtman--Varchenko bridge",
        source_object="four numerical Work-56/57 braided-ribbon packages",
        target_object="KZ conformal blocks and their monodromy category",
        required_constructions=required,
        supplied_constructions=supplied,
        missing_constructions=required,
        numerical_screen_only=True,
        equivalence_or_functor_claimed=False,
        disposition="rejected",
    )


# ---------------------------------------------------------------------------
# C. Relative HH2, zero HH3 obstruction, and one cluster-torus map
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RelativeHH2PieceRecord:
    target: Exponent
    shift: Exponent
    representative: str
    boundary_coefficients: tuple[tuple[str, object], ...]
    fitt0_generator: object
    support: str
    free_over_family: bool
    generic_dimension: int
    q_one_dimension: int
    q_minus_one_dimension: int

    def verifies(self) -> bool:
        try:
            m = _exact_nonnegative_int(self.target[0], "HH2 target x degree")
            n = _exact_nonnegative_int(self.target[1], "HH2 target y degree")
            return self == _relative_hh2_piece_record(m, n)
        except Exception:
            return False


def _relative_hh2_piece_record(m: int, n: int) -> RelativeHH2PieceRecord:
    piece = D.hh2_family_piece(m, n)
    generator = piece.annihilator
    support = (
        "Spec(QQ[q,q^-1])"
        if generator == 0
        else f"V({generator}) in Spec(QQ[q,q^-1])"
    )
    return RelativeHH2PieceRecord(
        target=(m, n),
        shift=piece.shift,
        representative=piece.representative,
        boundary_coefficients=piece.boundary_coefficients,
        fitt0_generator=generator,
        support=support,
        free_over_family=piece.free_over_family,
        generic_dimension=piece.generic_dimension,
        q_one_dimension=piece.fiber_dimension(QQ(1)),
        q_minus_one_dimension=piece.fiber_dimension(QQ(-1)),
    )


@dataclass(frozen=True)
class RelativeHH2Certificate:
    base_ring: str
    algebra_family: str
    grading: str
    prior_box_bound: int
    enlarged_box_bound: int
    enlargement_justification: str
    pieces: tuple[RelativeHH2PieceRecord, ...]
    fitt0_convention: str
    free_targets: tuple[Exponent, ...]
    torsion_piece_count: int
    distinct_torsion_generators: tuple[object, ...]
    base_change_dimensions: tuple[tuple[str, int], ...]
    generic_basis: tuple[Exponent, ...]
    evidence_kind: str
    disposition: str

    def verifies(self) -> bool:
        try:
            return bool(
                self == build_relative_hh2_certificate(
                    self.enlarged_box_bound
                )
                and all(piece.verifies() for piece in self.pieces)
            )
        except Exception:
            return False


@lru_cache(maxsize=None)
def build_relative_hh2_certificate(
    enlarged_box_bound: int = 7,
) -> RelativeHH2Certificate:
    bound = _exact_nonnegative_int(enlarged_box_bound, "relative HH2 box bound")
    if bound != 7:
        raise ValueError("Work 76 permits exactly the sole enlargement from 6 to 7")
    pieces = tuple(
        _relative_hh2_piece_record(m, n)
        for m in range(bound + 1)
        for n in range(bound + 1)
    )
    free_targets = tuple(piece.target for piece in pieces
                         if piece.free_over_family)
    generators = tuple(
        sorted(
            {piece.fitt0_generator for piece in pieces
             if piece.fitt0_generator != 0},
            key=str,
        )
    )
    dimensions = (
        ("Frac(QQ[q,q^-1])", sum(piece.generic_dimension for piece in pieces)),
        ("q=1", sum(piece.q_one_dimension for piece in pieces)),
        ("q=-1", sum(piece.q_minus_one_dimension for piece in pieces)),
    )
    generic_basis = tuple(piece.target for piece in D.hh2_generic_basis())
    return RelativeHH2Certificate(
        base_ring="R=QQ[q,q^-1]",
        algebra_family="A_R=R<x,y>/(y*x-q*x*y), regular bimodule",
        grading="internal ZZ^2 with deg(x)=(1,0), deg(y)=(0,1)",
        prior_box_bound=6,
        enlarged_box_bound=bound,
        enlargement_justification=(
            "Work 64 certified 0<=m,n<=6; Work 76 makes the sole enlargement "
            "by adding only the outer "
            "m=7 or n=7 layer, producing the capped 8-by-8 box"
        ),
        pieces=pieces,
        fitt0_convention=(
            "for the cyclic piece R/(g), Fitt_0=(g); g=0 denotes the free "
            "rank-one piece and support is read before base change"
        ),
        free_targets=free_targets,
        torsion_piece_count=sum(not piece.free_over_family for piece in pieces),
        distinct_torsion_generators=generators,
        base_change_dimensions=dimensions,
        generic_basis=generic_basis,
        evidence_kind="finite evidence in the exact box 0<=m,n<=7",
        disposition="finite evidence",
    )


@dataclass(frozen=True)
class DeformationObstructionCertificate:
    hh2_representative: str
    hh2_nonzero: bool
    first_order_relation_coefficients: tuple[object, object]
    first_order_relation: str
    gerstenhaber_square_sample: tuple[Exponent, Exponent, Exponent, object]
    square_cochain_nonzero: bool
    obstruction_coboundary: str
    obstruction_identity: bool
    hh3_obstruction_zero: bool
    distinction: str
    disposition: str

    def verifies(self) -> bool:
        try:
            return self == build_deformation_obstruction_certificate()
        except Exception:
            return False


@lru_cache(maxsize=1)
def build_deformation_obstruction_certificate(
) -> DeformationObstructionCertificate:
    formal = D.formal_obstruction_certificate(3)
    hh2 = D.hh2_family_piece(1, 1)
    return DeformationObstructionCertificate(
        hh2_representative=hh2.representative,
        hh2_nonzero=bool(hh2.free_over_family and hh2.generic_dimension == 1),
        first_order_relation_coefficients=formal.first_order_relation_coefficients,
        first_order_relation=(
            "mu1(y,x)-mu1(x,y)=1, the coefficient of x*y in {x,y}"
        ),
        gerstenhaber_square_sample=formal.nonzero_square_sample,
        square_cochain_nonzero=formal.nonzero_square_sample[-1] != 0,
        obstruction_coboundary="[mu1,mu1]/2=delta(mu2)",
        obstruction_identity=formal.obstruction_identity,
        hh3_obstruction_zero=bool(
            formal.obstruction_identity and formal.verified
            and "vanishes" in formal.obstruction_class
        ),
        distinction=(
            "the first-order HH2 class is nonzero and the square cochain is "
            "nonzero, while its cohomology class in HH3 is zero"
        ),
        disposition="computed",
    )


def log_poisson_bracket(
    left: Sequence[object], right: Sequence[object]
) -> tuple[int, Exponent]:
    """Bracket two Laurent monomials by the standard log symplectic form.

    The return value is ``(coefficient, exponent)`` for
    ``{x^a y^b,x^c y^d}=(a*d-b*c)x^(a+c)y^(b+d)``.
    """

    a, b = _exponent(left, "left Laurent exponent")
    c, d = _exponent(right, "right Laurent exponent")
    return (a * d - b * c, (a + c, b + d))


def _poisson_symbolic_identities() -> tuple[bool, bool, bool]:
    ring = PolynomialRing(QQ, names=("a", "b", "c", "d", "e", "f"))
    a, b, c, d, e, f = ring.gens()

    def omega(u, v):
        return u[0] * v[1] - u[1] * v[0]

    def add(u, v):
        return (u[0] + v[0], u[1] + v[1])

    left, middle, right = (a, b), (c, d), (e, f)
    antisymmetry = omega(left, middle) + omega(middle, left)
    leibniz = (
        omega(left, add(middle, right))
        - omega(left, middle) - omega(left, right)
    )
    jacobi = (
        omega(middle, right) * omega(left, add(middle, right))
        + omega(right, left) * omega(middle, add(right, left))
        + omega(left, middle) * omega(right, add(left, middle))
    )
    return (antisymmetry == 0, leibniz == 0, jacobi == 0)


@dataclass(frozen=True)
class LogPoissonCertificate:
    laurent_torus: str
    bracket_formula: str
    generator_bracket: tuple[int, Exponent]
    work64_orientation: str
    work64_mu1_values: tuple[object, object]
    symbolic_identities: tuple[bool, bool, bool]
    poisson: bool
    disposition: str

    def verifies(self) -> bool:
        try:
            return self == build_log_poisson_certificate()
        except Exception:
            return False


@lru_cache(maxsize=1)
def build_log_poisson_certificate() -> LogPoissonCertificate:
    x, y = (1, 0), (0, 1)
    mu1_values = (D.mu1_coefficient(y, x), D.mu1_coefficient(x, y))
    symbolic = _poisson_symbolic_identities()
    return LogPoissonCertificate(
        laurent_torus="Spec(QQ[x^+-1,y^+-1])",
        bracket_formula=(
            "{x^a*y^b,x^c*y^d}=(a*d-b*c)*x^(a+c)*y^(b+d)"
        ),
        generator_bracket=log_poisson_bracket(x, y),
        work64_orientation=(
            "{left,right}=mu1(right,left)-mu1(left,right) for q=exp(h)"
        ),
        work64_mu1_values=mu1_values,
        symbolic_identities=symbolic,
        poisson=bool(
            log_poisson_bracket(x, y) == (1, (1, 1))
            and mu1_values == (1, 0)
            and all(symbolic)
        ),
        disposition="computed",
    )


def _monomial_label(exponent: Exponent) -> str:
    parts = []
    for variable, power in zip(("x", "y"), exponent):
        if power == 0:
            continue
        parts.append(variable if power == 1 else f"{variable}^{power}")
    return "1" if not parts else "*".join(parts)


def _apply_exponent_matrix(value: Matrix2, exponent: Exponent) -> Exponent:
    return (
        value[0][0] * exponent[0] + value[0][1] * exponent[1],
        value[1][0] * exponent[0] + value[1][1] * exponent[1],
    )


@dataclass(frozen=True)
class ClusterPoissonMapCertificate:
    source_chart: str
    source_exchange_matrix: Matrix2
    target_torus: str
    pullback: tuple[tuple[str, str], tuple[str, str]]
    exponent_matrix: Matrix2
    determinant: int
    sample_bound: int
    sample_pair_count: int
    bracket_residuals_zero: bool
    poisson: bool
    anti_poisson: bool
    comparison_kind: str
    disposition: str

    def verifies(self) -> bool:
        try:
            expected = cluster_torus_map_certificate(
                self.exponent_matrix, self.sample_bound
            )
            return self == expected
        except Exception:
            return False


@lru_cache(maxsize=None)
def cluster_torus_map_certificate(
    exponent_matrix: Matrix2 = ((1, 1), (0, 1)),
    sample_bound: int = 2,
) -> ClusterPoissonMapCertificate:
    """Classify one unimodular monomial map as Poisson or anti-Poisson."""

    exponent_matrix = _matrix2(exponent_matrix, "cluster exponent matrix")
    bound = _exact_nonnegative_int(sample_bound, "cluster-map sample bound")
    determinant = _determinant(exponent_matrix)
    if determinant not in (-1, 1):
        raise ValueError("the selected cluster chart map must be unimodular")
    exponents = tuple(
        (a, b)
        for a in range(-bound, bound + 1)
        for b in range(-bound, bound + 1)
    )
    residuals_zero = True
    for left in exponents:
        for right in exponents:
            source_coefficient = log_poisson_bracket(left, right)[0]
            target_left = _apply_exponent_matrix(exponent_matrix, left)
            target_right = _apply_exponent_matrix(exponent_matrix, right)
            target_coefficient = log_poisson_bracket(
                target_left, target_right
            )[0]
            residuals_zero = residuals_zero and (
                target_coefficient == determinant * source_coefficient
            )
    u_image = (exponent_matrix[0][0], exponent_matrix[1][0])
    v_image = (exponent_matrix[0][1], exponent_matrix[1][1])
    poisson = determinant == 1 and residuals_zero
    anti = determinant == -1 and residuals_zero
    return ClusterPoissonMapCertificate(
        source_chart="one abstract rank-two cluster X-seed torus QQ[U^+-1,V^+-1]",
        source_exchange_matrix=((0, 1), (-1, 0)),
        target_torus="QQ[x^+-1,y^+-1] with {x,y}=x*y",
        pullback=(("U", _monomial_label(u_image)),
                  ("V", _monomial_label(v_image))),
        exponent_matrix=exponent_matrix,
        determinant=determinant,
        sample_bound=bound,
        sample_pair_count=len(exponents) ** 2,
        bracket_residuals_zero=residuals_zero,
        poisson=poisson,
        anti_poisson=anti,
        comparison_kind=(
            "Poisson monomial chart isomorphism"
            if poisson else "anti-Poisson monomial chart isomorphism"
        ),
        disposition="computed" if poisson else "counterexample",
    )


@dataclass(frozen=True)
class ModuliSeparationCertificate:
    work65_object: str
    work65_base_dimension: int
    work65_local_system_rank: int
    selected_cluster_object: str
    selected_cluster_dimension: int
    four_punctured_surface_x_chart_rank: int
    equality_claimed: bool
    reason: str
    disposition: str

    def verifies(self) -> bool:
        return self == build_moduli_separation_certificate()


@lru_cache(maxsize=1)
def build_moduli_separation_certificate() -> ModuliSeparationCertificate:
    chart = RM.framed_affine_chart()
    if chart.finite_base_coordinates != (0, 1, 2):
        raise AssertionError("the Work-65 affine chart convention changed")
    return ModuliSeparationCertificate(
        work65_object="M_(0,4)=P1-{0,1,infinity}, chart (infinity,0,1,lambda)",
        work65_base_dimension=1,
        work65_local_system_rank=2,
        selected_cluster_object="one abstract rank-two cluster X-seed torus",
        selected_cluster_dimension=2,
        four_punctured_surface_x_chart_rank=6,
        equality_claimed=False,
        reason=(
            "base dimension, local-system rank, and cluster-chart rank are "
            "different types; the explicit U->x,V->x*y map concerns only "
            "the selected abstract two-torus"
        ),
        disposition="rejected",
    )


# ---------------------------------------------------------------------------
# Combined immutable Work-76 artifact
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Rank2BridgeCertificate:
    legendre: LegendreBridgeCertificate
    primary_sources: tuple[PrimarySourcePin, ...]
    package_comparisons: tuple[FixedPackageComparison, ...]
    fibonacci_yang_lee_gauge: GaugeObstructionCertificate
    kz_ek_sv: RejectedBridgeCertificate
    relative_hh2: RelativeHH2Certificate
    deformation_obstruction: DeformationObstructionCertificate
    log_poisson: LogPoissonCertificate
    cluster_map: ClusterPoissonMapCertificate
    moduli_separation: ModuliSeparationCertificate
    subtrack_exits: tuple[tuple[str, str], ...]
    nonclaims: tuple[str, ...]

    def verifies(self) -> bool:
        try:
            expected = build_rank2_bridge_certificate(
                self.legendre.picard_fuchs.coefficient_bound
            )
            return bool(
                self == expected
                and self.legendre.verifies()
                and all(pin.verifies() for pin in self.primary_sources)
                and all(item.verifies() for item in self.package_comparisons)
                and self.fibonacci_yang_lee_gauge.verifies()
                and self.kz_ek_sv.verifies()
                and self.relative_hh2.verifies()
                and self.deformation_obstruction.verifies()
                and self.log_poisson.verifies()
                and self.cluster_map.verifies()
                and self.cluster_map.poisson
                and not self.cluster_map.anti_poisson
                and self.moduli_separation.verifies()
                and self.legendre.monodromy.local_system_rank == 2
                and self.deformation_obstruction.hh3_obstruction_zero
            )
        except Exception:
            return False


@lru_cache(maxsize=None)
def build_rank2_bridge_certificate(
    coefficient_bound: int = 12,
) -> Rank2BridgeCertificate:
    return Rank2BridgeCertificate(
        legendre=build_legendre_bridge_certificate(coefficient_bound),
        primary_sources=primary_source_manifest(),
        package_comparisons=build_fixed_package_comparisons(),
        fibonacci_yang_lee_gauge=build_gauge_obstruction_certificate(),
        kz_ek_sv=build_rejected_correspondence_certificate(),
        relative_hh2=build_relative_hh2_certificate(7),
        deformation_obstruction=build_deformation_obstruction_certificate(),
        log_poisson=build_log_poisson_certificate(),
        cluster_map=cluster_torus_map_certificate(((1, 1), (0, 1)), 2),
        moduli_separation=build_moduli_separation_certificate(),
        subtrack_exits=(
            ("A Legendre/hypergeometric", "computed"),
            ("B four-package primary screen", "computed"),
            ("B Fibonacci/Yang--Lee linear gauge", "counterexample"),
            ("B KZ/EK/SV bridge", "rejected"),
            ("C relative HH2 enlarged box", "finite evidence"),
            ("C log-Poisson cluster chart", "computed"),
            ("C Work-65/surface-cluster identification", "rejected"),
        ),
        nonclaims=(
            "no rank-one Legendre local system",
            "no linear gauge equivalence between Fibonacci and Yang--Lee",
            "no KZ, Etingof--Kazhdan, or Schechtman--Varchenko functor",
            "no nonzero HH3 obstruction",
            "no unbounded Hochschild-family theorem beyond Work 64",
            "no identification of Work-65 M_(0,4) with surface X-moduli",
            "no general quantization or arbitrary-rank associator theorem",
        ),
    )


def theorem_scope() -> dict[str, object]:
    """Return the exact Work-76 evidence boundary."""

    return {
        "A": (
            "computed Legendre Picard--Fuchs coefficient identity and exact "
            "simultaneous integral intertwiner to Work-65 monodromy"
        ),
        "B": (
            "screen of exactly four fixed Work-56/57 representatives against "
            "arXiv:0712.1377v4, with a failed linear gauge and an exact "
            "semilinear Galois map"
        ),
        "C": (
            "finite relative HH2/Fitting evidence for 0<=m,n<=7, exact zero "
            "HH3 obstruction, and one explicit rank-two torus Poisson map"
        ),
        "nonclaims": build_rank2_bridge_certificate().nonclaims,
    }
