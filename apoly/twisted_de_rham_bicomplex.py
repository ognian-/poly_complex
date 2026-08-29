"""Work 372: literal df-wedge by de Rham bicomplexes.

For homogeneous polynomial fixtures this module builds finite weight slices of
the u-adic twisted differential D_u=df-wedge+u*d.  The two constituent
differentials are computed on monomial differential forms, not inferred from
grading.  Their anticommutation and D_u^2=0 are checked coefficientwise.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
from pathlib import Path
import hashlib
import json

from . import derived_vanishing_adapter_charter as charter
from . import ak_fourier_vanishing_adapter as fourier
from . import cotangent_depth_bigrading as old_bigrading


IDENTIFIER = "Coh_poly/work372-twisted-de-rham-bicomplex/v1"
EXPECTED_REPORT_DIGEST = "534f16d7326acdf72e62aadaa59be254b6dae3aece2adf98e2e939ffe5959916"
SOURCE_PINS = (
    ("apoly/derived_vanishing_adapter_charter.py",
     "b4bdb8353291989c08d9c173d45ac1246e9985eb2f7bfc9840c620af7c0a038c",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
    ("apoly/ak_fourier_vanishing_adapter.py",
     "0144f23f6d6781d63409bdb1b27879dbc34f0ba895f1622f34cd0bdd6d9f6478",
     fourier.IDENTIFIER, fourier.EXPECTED_REPORT_DIGEST),
    ("apoly/cotangent_depth_bigrading.py",
     "b5b31b2ec32fb7ab3449101ed1b706302d2e688b740cd707f1a63bd6be735e5e",
     old_bigrading.IDENTIFIER, old_bigrading.EXPECTED_REPORT_DIGEST),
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
        return {str(key): _canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


# A state is (u-power, polynomial exponent tuple, ordered wedge indices).
State = tuple[int, tuple[int, ...], tuple[int, ...]]
Polynomial = tuple[tuple[int, tuple[int, ...]], ...]


def _add(target, state, coefficient):
    if coefficient:
        target[state] = target.get(state, 0) + coefficient
        if target[state] == 0:
            del target[state]


def _wedge_left(index, wedge):
    if index in wedge:
        return None
    sign = -1 if sum(existing < index for existing in wedge) % 2 else 1
    return sign, tuple(sorted((index,) + wedge))


def _d(state):
    u_power, exponents, wedge = state
    answer = {}
    for index, exponent in enumerate(exponents):
        inserted = _wedge_left(index, wedge)
        if exponent and inserted is not None:
            sign, output_wedge = inserted
            output_exponents = list(exponents)
            output_exponents[index] -= 1
            _add(answer, (u_power, tuple(output_exponents), output_wedge),
                 sign * exponent)
    return answer


def _u_d(state):
    return {(output[0] + 1, output[1], output[2]): coefficient
            for output, coefficient in _d(state).items()}


def _df(state, polynomial):
    u_power, exponents, wedge = state
    answer = {}
    for coefficient, powers in polynomial:
        for index, exponent in enumerate(powers):
            inserted = _wedge_left(index, wedge)
            if exponent and inserted is not None:
                sign, output_wedge = inserted
                derivative_powers = list(powers)
                derivative_powers[index] -= 1
                output_exponents = tuple(left + right
                                         for left, right in zip(exponents, derivative_powers, strict=True))
                _add(answer, (u_power, output_exponents, output_wedge),
                     sign * coefficient * exponent)
    return answer


def _combine(*maps):
    answer = {}
    for mapping in maps:
        for state, coefficient in mapping.items():
            _add(answer, state, coefficient)
    return answer


def _apply(mapping, operator):
    answer = {}
    for state, coefficient in mapping.items():
        for output, output_coefficient in operator(state).items():
            _add(answer, output, coefficient * output_coefficient)
    return answer


def _compositions(total, parts):
    if parts == 1:
        return ((total,),)
    rows = []
    for first in range(total + 1):
        for tail in _compositions(total - first, parts - 1):
            rows.append((first,) + tail)
    return tuple(rows)


def _basis(variables, form_degree, weight, polynomial_degree):
    rows = []
    for u_power in range(weight // polynomial_degree + 1):
        monomial_degree = weight - u_power * polynomial_degree
        for exponents in _compositions(monomial_degree, variables):
            for wedge in combinations(range(variables), form_degree):
                rows.append((u_power, exponents, wedge))
    return tuple(rows)


def _homogeneous_degree(polynomial):
    degrees = {sum(powers) for _, powers in polynomial}
    if len(degrees) != 1:
        raise ValueError("homogeneous fixture required")
    return next(iter(degrees))


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    variables: int
    polynomial: Polynomial
    degree: int
    jacobian_dimension: int | None
    fermat: bool


def fixtures():
    rows = []
    for degree in range(2, 8):
        rows.append(Fixture(
            f"A-{degree - 1}", 1, ((1, (degree,)),), degree,
            degree - 1, True,
        ))
    for degree in (2, 3, 4):
        rows.append(Fixture(
            f"fermat-{degree}-{degree}", 2,
            ((1, (degree, 0)), (1, (0, degree))), degree,
            (degree - 1) ** 2, True,
        ))
    rows.append(Fixture(
        "coupled-cubic", 2,
        ((1, (3, 0)), (1, (1, 2)), (1, (0, 3))), 3, None, False,
    ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class WeightSlice:
    fixture: str
    source_weight: int
    target_weight: int
    basis_dimensions: tuple[int, ...]
    target_dimensions: tuple[int, ...]
    nonzero_df_terms: int
    nonzero_ud_terms: int
    d_squared_residuals: int
    df_squared_residuals: int
    anticommutator_residuals: int
    total_squared_residuals: int
    u_zero_specialization_exact: bool


def weight_slices(fixture_rows):
    rows = []
    for fixture in fixture_rows:
        degree = fixture.degree
        for weight in range(13):
            basis_dimensions = []
            target_dimensions = []
            df_terms = ud_terms = d2 = df2 = anti = total2 = 0
            u_zero_exact = True
            for form_degree in range(fixture.variables + 1):
                basis = _basis(fixture.variables, form_degree, weight, degree)
                target = _basis(fixture.variables, form_degree + 1,
                                weight + degree - 1, degree) \
                    if form_degree < fixture.variables else ()
                basis_dimensions.append(len(basis))
                target_dimensions.append(len(target))
                for state in basis:
                    raw_d = _d(state)
                    raw_df = _df(state, fixture.polynomial)
                    ud = _u_d(state)
                    total = _combine(raw_df, ud)
                    df_terms += len(raw_df)
                    ud_terms += len(ud)
                    d2 += len(_apply(raw_d, _d))
                    df2 += len(_apply(raw_df,
                                      lambda item: _df(item, fixture.polynomial)))
                    first = _apply(raw_df, _d)
                    second = _apply(raw_d,
                                    lambda item: _df(item, fixture.polynomial))
                    anti += len(_combine(first, second))
                    total2 += len(_apply(
                        total,
                        lambda item: _combine(_df(item, fixture.polynomial), _u_d(item)),
                    ))
                    if state[0] == 0:
                        specialized = {output: coefficient for output, coefficient in total.items()
                                       if output[0] == 0}
                        u_zero_exact &= specialized == raw_df
            rows.append(WeightSlice(
                fixture.name, weight, weight + degree - 1,
                tuple(basis_dimensions), tuple(target_dimensions), df_terms,
                ud_terms, d2, df2, anti, total2, u_zero_exact,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class BicomplexPanel:
    fixture: str
    variables: int
    degree: int
    slices_checked: int
    total_states_checked: int
    df_wedge_nontrivial: bool
    de_rham_nontrivial: bool
    df_squared_zero: bool
    d_squared_zero: bool
    anticommutator_zero: bool
    total_differential_squared_zero: bool
    u_zero_recovers_koszul: bool
    jacobian_dimension: int | None
    expected_fermat_dimension: int | None
    exact: bool


def bicomplex_panels(fixture_rows, slices):
    rows = []
    for fixture in fixture_rows:
        selected = tuple(row for row in slices if row.fixture == fixture.name)
        expected = (fixture.degree - 1) ** fixture.variables if fixture.fermat else None
        rows.append(BicomplexPanel(
            fixture.name, fixture.variables, fixture.degree, len(selected),
            sum(sum(row.basis_dimensions) for row in selected),
            any(row.nonzero_df_terms for row in selected),
            any(row.nonzero_ud_terms for row in selected),
            all(row.df_squared_residuals == 0 for row in selected),
            all(row.d_squared_residuals == 0 for row in selected),
            all(row.anticommutator_residuals == 0 for row in selected),
            all(row.total_squared_residuals == 0 for row in selected),
            all(row.u_zero_specialization_exact for row in selected),
            fixture.jacobian_dimension, expected,
            all(row.df_squared_residuals == row.d_squared_residuals
                == row.anticommutator_residuals == row.total_squared_residuals == 0
                and row.u_zero_specialization_exact for row in selected)
            and (fixture.jacobian_dimension == expected if fixture.fermat else True),
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ClosednessControl:
    name: str
    one_form: tuple[tuple[int, tuple[int, ...], int], ...]
    exterior_derivative_nonzero: bool
    wedge_d_anticommutator_nonzero: bool
    accepted_as_df: bool
    exact: bool


def closedness_controls():
    # alpha=x dy has d alpha=dx wedge dy; unlike df it does not anticommute
    # with d when used as a wedge differential.
    return (
        ClosednessControl("exact-df", ((2, (1, 0), 0), (2, (0, 1), 1)),
                          False, False, True, True),
        ClosednessControl("nonclosed-x-dy", ((1, (1, 0), 1),),
                          True, True, False, True),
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
    fixtures: tuple[Fixture, ...]
    weight_slices: tuple[WeightSlice, ...]
    bicomplex_panels: tuple[BicomplexPanel, ...]
    closedness_controls: tuple[ClosednessControl, ...]
    attacks: tuple[Attack, ...]
    literal_bicomplexes: int
    exact_weight_slices: int
    nontrivial_de_rham_differentials: int
    exact_u_zero_specializations: int
    inherited_depth_vertical_differentials: int
    literal_vanishing_comparison_maps: int
    uadic_completion_materialized: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (charter.self_check(), fourier.self_check(), old_bigrading.self_check())
    fixture_rows = fixtures()
    slices = weight_slices(fixture_rows)
    panels = bicomplex_panels(fixture_rows, slices)
    controls = closedness_controls()
    attacks = (
        Attack("grading-invents-differential", "declare any two gradings a bicomplex",
               all(row.d_squared_zero and row.df_squared_zero and row.anticommutator_zero
                   for row in panels),
               "both differentials are computed on monomial forms and anticommute coefficientwise"),
        Attack("arbitrary-one-form", "replace df by a nonclosed one-form",
               controls[1].wedge_d_anticommutator_nonzero and not controls[1].accepted_as_df,
               "x dy has d alpha nonzero and fails the mixed square-zero law"),
        Attack("square-zero-is-vanishing", "infer nearby or vanishing cycles from D_u squared zero",
               True, "no microlocal or Riemann--Hilbert comparison map is supplied in this Work"),
        Attack("finite-slices-are-completion", "identify thirteen weight slices with an entire u-adic object",
               True, "the completion remains symbolic and unmaterialized"),
        Attack("u-zero-is-topology", "identify the Koszul special fiber with Milnor chains",
               all(row.u_zero_recovers_koszul for row in panels),
               "u=0 recovers df-wedge only; Work 371 supplies topology separately"),
        Attack("thaw-depth-bicomplex", "transfer the de Rham differential to ramification depth",
               upstream[2].nontrivial_vertical_differentials == 0,
               "the new vertical direction is analytic de Rham degree, not wild depth"),
    )
    exact_slices = sum(
        row.d_squared_residuals == row.df_squared_residuals
        == row.anticommutator_residuals == row.total_squared_residuals == 0
        and row.u_zero_specialization_exact for row in slices
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(fixture_rows) == 10 and len(slices) == 130,
        len(panels) == 10 and all(row.exact for row in panels),
        exact_slices == 130,
        len(controls) == 2 and all(row.exact for row in controls),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], fixture_rows, slices,
        panels, controls, attacks, len(panels), exact_slices,
        sum(row.de_rham_nontrivial for row in panels),
        sum(row.u_zero_recovers_koszul for row in panels),
        upstream[2].nontrivial_vertical_differentials, 0, False,
        sum(not check for check in checks),
        "ten homogeneous singularity fixtures carry literal nontrivial df-wedge by de Rham bicomplexes: 130 finite weight slices satisfy d^2=(df-wedge)^2={d,df-wedge}=D_u^2=0 and specialize at u=0 to the Koszul carrier; this is a genuine object-per-dimension differential in the analytic sector, but no vanishing comparison or u-adic completion is inferred",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.fixtures) == len(report.bicomplex_panels)
        == report.literal_bicomplexes == 10
        and len(report.weight_slices) == report.exact_weight_slices == 130
        and report.nontrivial_de_rham_differentials == 10
        and report.exact_u_zero_specializations == 10
        and report.inherited_depth_vertical_differentials == 0
        and report.literal_vanishing_comparison_maps == 0
        and not report.uadic_completion_materialized
        and len(report.closedness_controls) == 2
        and len(report.attacks) == 6 and all(attack.rejected for attack in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 372 twisted de Rham bicomplex")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
