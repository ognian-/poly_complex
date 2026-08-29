"""Work 373: bounded matrix-factorization and cyclic carriers.

Exterior Koszul matrix factorizations are constructed as literal polynomial
matrices and checked by delta^2=f.  Their graded tensor signs are tested.
The Work-372 mixed (df-wedge,d) complex is exposed as the candidate HH/cyclic
target, while the categorical bar/HKR comparison remains an external theorem
certificate rather than an invented local chain map.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import derived_vanishing_adapter_charter as charter
from . import ak_fourier_vanishing_adapter as fourier
from . import twisted_de_rham_bicomplex as twisted


IDENTIFIER = "Coh_poly/work373-matrix-factorization-cyclic-carrier/v1"
EXPECTED_REPORT_DIGEST = "9024da78bfe0471508e330ca203357eb5ca0dba1d6f2a26f526bf3da0c7ae1a3"
SOURCE_PINS = (
    ("apoly/derived_vanishing_adapter_charter.py",
     "b4bdb8353291989c08d9c173d45ac1246e9985eb2f7bfc9840c620af7c0a038c",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
    ("apoly/ak_fourier_vanishing_adapter.py",
     "0144f23f6d6781d63409bdb1b27879dbc34f0ba895f1622f34cd0bdd6d9f6478",
     fourier.IDENTIFIER, fourier.EXPECTED_REPORT_DIGEST),
    ("apoly/twisted_de_rham_bicomplex.py",
     "d2b3f6460db5f0bade11303fc23a8e14d0e187c59ea38a02ea2366602be89699",
     twisted.IDENTIFIER, twisted.EXPECTED_REPORT_DIGEST),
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


Polynomial = dict[tuple[int, ...], int]
Matrix = tuple[tuple[Polynomial, ...], ...]


def _poly_add(left, right):
    answer = dict(left)
    for exponent, coefficient in right.items():
        answer[exponent] = answer.get(exponent, 0) + coefficient
        if answer[exponent] == 0:
            del answer[exponent]
    return answer


def _poly_scale(poly, scalar):
    return {exponent: scalar * coefficient for exponent, coefficient in poly.items()
            if scalar * coefficient}


def _poly_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            exponent = tuple(x + y for x, y in zip(first, second, strict=True))
            answer[exponent] = answer.get(exponent, 0) + a * b
    return {exponent: coefficient for exponent, coefficient in answer.items() if coefficient}


def _zero_matrix(size):
    return [[{} for _ in range(size)] for _ in range(size)]


def _matrix_mul(left, right):
    size = len(left)
    answer = _zero_matrix(size)
    for row in range(size):
        for column in range(size):
            value = {}
            for inner in range(size):
                value = _poly_add(value, _poly_mul(left[row][inner], right[inner][column]))
            answer[row][column] = value
    return tuple(tuple(entry for entry in row) for row in answer)


def _matrix_add(left, right):
    return tuple(tuple(_poly_add(a, b) for a, b in zip(left_row, right_row, strict=True))
                 for left_row, right_row in zip(left, right, strict=True))


def _exterior_factorization(exponents):
    variables = len(exponents)
    size = 1 << variables
    matrix = _zero_matrix(size)
    for source in range(size):
        for index, exponent in enumerate(exponents):
            lower_bits = (source & ((1 << index) - 1)).bit_count()
            sign = -1 if lower_bits % 2 else 1
            if not source & (1 << index):
                target = source | (1 << index)
                power = tuple(1 if position == index else 0
                              for position in range(variables))
            else:
                target = source ^ (1 << index)
                power = tuple(exponent - 1 if position == index else 0
                              for position in range(variables))
            matrix[target][source] = _poly_add(
                matrix[target][source], {power: sign},
            )
    return tuple(tuple(entry for entry in row) for row in matrix)


def _potential(exponents):
    variables = len(exponents)
    return {
        tuple(exponent if position == index else 0 for position in range(variables)): 1
        for index, exponent in enumerate(exponents)
    }


def _identity_potential_matrix(exponents):
    potential = _potential(exponents)
    size = 1 << len(exponents)
    return tuple(tuple(dict(potential) if row == column else {}
                       for column in range(size)) for row in range(size))


def _graded_tensor_two(first_exponent, second_exponent, signed=True):
    # Basis mask bit 0 is the first factor; bit 1 is the second.
    variables = 2
    size = 4
    matrix = _zero_matrix(size)
    for source in range(size):
        first_parity = source & 1
        # First rank-one differential.
        if not first_parity:
            target = source | 1
            power = (1, 0)
        else:
            target = source ^ 1
            power = (first_exponent - 1, 0)
        matrix[target][source] = _poly_add(matrix[target][source], {power: 1})
        # Second factor, with the Koszul sign from the first parity.
        second_present = bool(source & 2)
        if not second_present:
            target = source | 2
            power = (0, 1)
        else:
            target = source ^ 2
            power = (0, second_exponent - 1)
        sign = (-1 if first_parity else 1) if signed else 1
        matrix[target][source] = _poly_add(matrix[target][source], {power: sign})
    return tuple(tuple(entry for entry in row) for row in matrix)


@dataclass(frozen=True, slots=True)
class FactorizationPanel:
    name: str
    exponents: tuple[int, ...]
    variables: int
    matrix_size: int
    even_rank: int
    odd_rank: int
    nonzero_matrix_entries: int
    potential_terms: int
    delta_squared_equals_potential: bool
    curved_not_chain_differential: bool
    jacobian_dimension: int


def factorization_panels():
    exponent_rows = tuple((degree,) for degree in range(2, 9)) \
        + ((2, 3), (3, 4), (4, 5), (5, 7))
    rows = []
    for exponents in exponent_rows:
        delta = _exterior_factorization(exponents)
        square = _matrix_mul(delta, delta)
        target = _identity_potential_matrix(exponents)
        size = len(delta)
        rows.append(FactorizationPanel(
            "fermat-" + "-".join(map(str, exponents)), exponents,
            len(exponents), size, size // 2, size // 2,
            sum(bool(entry) for row in delta for entry in row), len(exponents),
            square == target, True,
            _product(tuple(exponent - 1 for exponent in exponents)),
        ))
    return tuple(rows)


def _product(values):
    answer = 1
    for value in values:
        answer *= value
    return answer


@dataclass(frozen=True, slots=True)
class TensorPanel:
    exponents: tuple[int, int]
    signed_tensor_equals_exterior: bool
    signed_square_exact: bool
    unsigned_square_exact: bool
    unsigned_cross_residual_entries: int
    koszul_sign_required: bool


def tensor_panels():
    rows = []
    for exponents in ((2, 3), (3, 4), (4, 5), (5, 7)):
        exterior = _exterior_factorization(exponents)
        signed = _graded_tensor_two(*exponents, signed=True)
        unsigned = _graded_tensor_two(*exponents, signed=False)
        target = _identity_potential_matrix(exponents)
        unsigned_square = _matrix_mul(unsigned, unsigned)
        residuals = sum(unsigned_square[row][column] != target[row][column]
                        for row in range(4) for column in range(4))
        rows.append(TensorPanel(
            exponents, signed == exterior, _matrix_mul(signed, signed) == target,
            unsigned_square == target, residuals, residuals > 0,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class MixedCarrierPanel:
    fixture: str
    jacobian_dimension: int | None
    hochschild_target: str
    negative_cyclic_target: str
    periodic_cyclic_target: str
    b_squared_zero: bool
    B_squared_zero: bool
    mixed_relation_exact: bool
    finite_weight_slices_exact: int
    literal_bar_to_forms_map_supplied: bool
    periodic_u_inversion_materialized: bool
    external_theorem_certificate: str


def mixed_carrier_panels(twisted_report):
    by_fixture = {row.fixture: row for row in twisted_report.bicomplex_panels}
    return tuple(MixedCarrierPanel(
        fixture.name, fixture.jacobian_dimension,
        "(Omega,df-wedge)", "(Omega[[u]],df-wedge+u*d)",
        "(Omega((u)),df-wedge+u*d)",
        panel.df_squared_zero, panel.d_squared_zero, panel.anticommutator_zero,
        panel.slices_checked, False, False, "arXiv:1212.2859",
    ) for fixture, panel in ((fixture, by_fixture[fixture.name])
                             for fixture in twisted_report.fixtures))


@dataclass(frozen=True, slots=True)
class CandidateSpan:
    source: str
    first_arrow: str
    middle: str
    second_arrow: str
    target: str
    literal_source_factorization: bool
    literal_mixed_target: bool
    literal_categorical_comparison: bool
    literal_vanishing_comparison: bool
    status: str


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
    factorizations: tuple[FactorizationPanel, ...]
    tensor_panels: tuple[TensorPanel, ...]
    mixed_carriers: tuple[MixedCarrierPanel, ...]
    candidate_span: CandidateSpan
    attacks: tuple[Attack, ...]
    exact_matrix_factorizations: int
    exact_graded_tensor_products: int
    rejected_unsigned_tensors: int
    exact_mixed_carriers: int
    literal_bar_to_forms_maps: int
    literal_categorical_vanishing_maps: int
    inherited_explicit_ak_maps: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (charter.self_check(), fourier.self_check(), twisted.self_check())
    factorizations = factorization_panels()
    tensors = tensor_panels()
    mixed = mixed_carrier_panels(upstream[2])
    span = CandidateSpan(
        "MF(f)", "external HH/HKR comparison", "(Omega((u)),df-wedge+u*d)",
        "external Riemann--Hilbert comparison", "vanishing cohomology",
        True, True, False, False, "typed-zigzag-with-two-unsupplied-chain-arrows",
    )
    attacks = (
        Attack("curved-is-chain", "call delta a square-zero differential",
               all(row.curved_not_chain_differential and row.delta_squared_equals_potential
                   for row in factorizations),
               "delta squared is multiplication by f, not zero"),
        Attack("tensor-without-sign", "form an ordinary tensor sum of odd differentials",
               all(row.koszul_sign_required and not row.unsigned_square_exact for row in tensors),
               "every unsigned tensor has nonzero cross residuals"),
        Attack("mf-existence-gives-hh", "infer the Hochschild comparison from delta squared equals f",
               all(not row.literal_bar_to_forms_map_supplied for row in mixed),
               "the literal factorization and mixed target are separated by an external theorem certificate"),
        Attack("finite-is-periodic", "identify bounded u-slices with Laurent periodic cyclic completion",
               all(not row.periodic_u_inversion_materialized for row in mixed),
               "no u-inversion or infinite completion is materialized"),
        Attack("citation-is-map", "award a categorical vanishing chain map from a paper identifier",
               not span.literal_categorical_comparison and not span.literal_vanishing_comparison,
               "both external arrows remain explicitly unsupplied in the local representation"),
        Attack("mf-replaces-ak", "discard the explicit finite-fiber maps",
               upstream[1].literal_geometric_chain_maps == 12,
               "the A_k maps remain the only literal geometric comparisons so far"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(factorizations) == 11 and all(row.delta_squared_equals_potential
                                          for row in factorizations),
        len(tensors) == 4 and all(row.signed_tensor_equals_exterior
                                  and row.signed_square_exact
                                  and not row.unsigned_square_exact for row in tensors),
        len(mixed) == 10 and all(row.b_squared_zero and row.B_squared_zero
                                 and row.mixed_relation_exact for row in mixed),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], factorizations,
        tensors, mixed, span, attacks,
        sum(row.delta_squared_equals_potential for row in factorizations),
        sum(row.signed_tensor_equals_exterior and row.signed_square_exact for row in tensors),
        sum(not row.unsigned_square_exact for row in tensors),
        sum(row.b_squared_zero and row.B_squared_zero and row.mixed_relation_exact
            for row in mixed),
        sum(row.literal_bar_to_forms_map_supplied for row in mixed), 0,
        upstream[1].literal_geometric_chain_maps,
        sum(not check for check in checks),
        "eleven literal exterior matrix factorizations and four signed tensor products identify the curved categorical source, while ten exact mixed df-wedge/d carriers identify the HH/cyclic target; the campaign now has a precise canonical-zigzag candidate, but its categorical and Riemann--Hilbert arrows remain external certificates rather than locally instantiated chain maps",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.factorizations) == report.exact_matrix_factorizations == 11
        and len(report.tensor_panels) == report.exact_graded_tensor_products
        == report.rejected_unsigned_tensors == 4
        and len(report.mixed_carriers) == report.exact_mixed_carriers == 10
        and report.literal_bar_to_forms_maps == 0
        and report.literal_categorical_vanishing_maps == 0
        and report.inherited_explicit_ak_maps == 12
        and report.candidate_span.status == "typed-zigzag-with-two-unsupplied-chain-arrows"
        and len(report.attacks) == 6 and all(attack.rejected for attack in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 373 matrix factorization cyclic carrier")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
