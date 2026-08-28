"""Work 260 graded Q/H/K differential and coefficient calculus.

The Hom-complex differential is exercised on the full tetrahedral chain
complex, whose source differential is nonzero.  This forces the alternating
signs rather than hiding them in a degree-zero source.  Rectangular integral
coefficient maps commute with every component and differential; a projection
still kills a nonzero H2 obstruction.  The doubled attachment is also reduced
modulo 2 and 3 to expose a bounded Tor-sensitive control.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


WORK260_IDENTIFIER = "Coh_poly/work260-graded-qhk-coefficient-calculus/v1"
EXPECTED_REPORT_DIGEST = "5144b9f80b3f60eed7f6a011115802b1d760c3a6cae91ee38d909d07e8ae1045"
PREDECESSOR_PIN = (
    "apoly/quadruple_overlap_obstruction.py",
    "f0a8b5cc8665c82eac0abc3a92ec1c219ed6ac0afecf890cea08c1934d4421df",
    "Coh_poly/work259-quadruple-overlap-obstruction/v1",
    "ba72b7ded5bfc14e58de32131d0487501d81ce34759e17aa6597e033c8232d7b",
)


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _base_complex(ring=None):
    from sage.all import ZZ, matrix
    ring = ZZ if ring is None else ring
    ranks = (4, 6, 4, 1)
    boundaries = (
        matrix(ring, ((-1, -1, -1, 0, 0, 0),
                      (1, 0, 0, -1, -1, 0),
                      (0, 1, 0, 1, 0, -1),
                      (0, 0, 1, 0, 1, 1))),
        matrix(ring, ((1, 1, 0, 0), (-1, 0, 1, 0),
                      (0, -1, -1, 0), (1, 0, 0, 1),
                      (0, 1, 0, -1), (0, 0, 1, 1))),
        matrix(ring, ((-1,), (1,), (-1,), (1,))),
    )
    return ranks, boundaries


def _delta(maps, degree, ranks, boundaries, wrong_second_sign=False):
    from sage.all import matrix
    ring = boundaries[0].base_ring()
    result = {}
    parity = (-1) ** degree
    for source_degree in range(len(ranks)):
        target_degree = source_degree + degree - 1
        if not 0 <= target_degree < len(ranks):
            continue
        value = matrix.zero(ring, ranks[target_degree], ranks[source_degree])
        if source_degree in maps and source_degree + degree < len(ranks):
            value += boundaries[source_degree + degree - 1] * maps[source_degree]
        if source_degree and source_degree - 1 in maps:
            coefficient = -parity
            if wrong_second_sign:
                coefficient = -coefficient
            value += coefficient * maps[source_degree - 1] * boundaries[source_degree - 1]
        result[source_degree] = value
    return result


def _equal_maps(left, right):
    return set(left) == set(right) and all(left[key] == right[key] for key in left)


def _zero_maps(maps):
    return all(not value.rank() for value in maps.values())


def _lift_boundaries(boundaries, coefficient_rank):
    from sage.all import ZZ, identity_matrix
    identity = identity_matrix(ZZ, coefficient_rank)
    return tuple(value.tensor_product(identity) for value in boundaries)


def _lift_maps(maps, coefficient_rank):
    from sage.all import ZZ, identity_matrix
    identity = identity_matrix(ZZ, coefficient_rank)
    return {degree: value.tensor_product(identity) for degree, value in maps.items()}


@dataclass(frozen=True, slots=True)
class GradedDatum:
    name: str
    degree: int
    formula: str
    component_shapes: tuple[tuple[int, int, int], ...]
    component_ranks: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class GradedCalculus:
    base_ranks: tuple[int, int, int, int]
    boundary_squared_zero: bool
    q_formula: str
    h_formula: str
    k_formula: str
    data: tuple[GradedDatum, ...]
    delta2_on_h_zero: bool
    delta2_on_k_zero: bool
    total_delta_squared_checks: int
    total_delta_squared_failures: int
    wrong_h_parity_residual_ranks: tuple[int, ...]
    wrong_h_parity_rejected: bool
    wrong_k_parity_residual_ranks: tuple[int, ...]
    wrong_k_parity_rejected: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CoefficientCalculus:
    rectangular_shapes: tuple[tuple[int, int], ...]
    component_naturality_checks: int
    component_naturality_failures: int
    delta_lift_checks: int
    delta_lift_failures: int
    sequential_composition_checks: int
    sequential_composition_failures: int
    projection_kernel_vector: tuple[int, int]
    source_h2_obstruction_nonzero: bool
    projected_h2_obstruction_zero: bool
    arbitrary_reflection: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TorsionPanel:
    integer_attachment: int
    integer_h2_group: str
    mod2_d3_rank: int
    mod2_h2_rank: int
    mod2_h3_rank: int
    mod3_d3_rank: int
    mod3_h2_rank: int
    mod3_h3_rank: int
    mod2_tor_signal: bool
    odd_characteristic_kills_class: bool
    generic_derived_base_change_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    source_differential_zeroed: bool
    parity_inferred_from_degree_zero_fixture: bool
    wrong_h_sign_accepted: bool
    wrong_k_sign_accepted: bool
    preservation_called_reflection: bool
    projection_called_faithful: bool
    mod2_rank_called_generic_tor_theorem: bool
    coefficient_transport_called_equivalence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work260Report:
    identifier: str
    predecessor_pin: tuple[str, str, str, str]
    graded: GradedCalculus
    coefficients: CoefficientCalculus
    torsion: TorsionPanel
    controls: Controls
    conclusion: str
    digest: str


def _graded():
    from sage.all import ZZ, matrix
    ranks, boundaries = _base_complex()
    k0 = matrix(ZZ, ((1, -1, 2, 0),))
    k = {0: k0}
    delta_k = _delta(k, 3, ranks, boundaries)
    delta2_k = _delta(delta_k, 2, ranks, boundaries)

    h0 = matrix.zero(ZZ, 4, 4); h0[0, 0] = 1
    h1 = matrix.zero(ZZ, 1, 6); h1[0, 0] = 1
    h = {0: h0, 1: h1}
    delta_h = _delta(h, 2, ranks, boundaries)
    delta2_h = _delta(delta_h, 1, ranks, boundaries)

    q0 = matrix.zero(ZZ, 6, 4); q0[0, 0] = 1
    q1 = matrix.zero(ZZ, 4, 6); q1[0, 0] = -1
    q2 = matrix.zero(ZZ, 1, 4); q2[0, 0] = 2
    q = {0: q0, 1: q1, 2: q2}

    wrong_h = _delta(h, 2, ranks, boundaries, True)
    wrong_h_boundary = _delta(wrong_h, 1, ranks, boundaries)
    wrong_k = _delta(k, 3, ranks, boundaries, True)
    wrong_k_boundary = _delta(wrong_k, 2, ranks, boundaries)

    def datum(name, degree, formula, maps):
        return _seal(GradedDatum(
            name, degree, formula,
            tuple((n, value.nrows(), value.ncols()) for n, value in maps.items()),
            tuple(int(value.rank()) for value in maps.values()), "",
        ))
    checks = (_zero_maps(delta2_k), _zero_maps(delta2_h))
    return _seal(GradedCalculus(
        ranks, boundaries[0] * boundaries[1] == 0
        and boundaries[1] * boundaries[2] == 0,
        "delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd",
        (datum("Q-probe", 1, "dQ+Qd", q),
         datum("H-probe", 2, "dH-Hd", h),
         datum("K-probe", 3, "dK+Kd", k),
         datum("delta-K", 2, "dK+Kd", delta_k)),
        checks[1], checks[0], len(checks), sum(not row for row in checks),
        tuple(int(value.rank()) for value in wrong_h_boundary.values()),
        not _zero_maps(wrong_h_boundary),
        tuple(int(value.rank()) for value in wrong_k_boundary.values()),
        not _zero_maps(wrong_k_boundary), "",
    )), (q, h, k, delta_k)


def _coefficients(data):
    from sage.all import ZZ, identity_matrix, matrix
    ranks, boundaries = _base_complex()
    maps_u = (
        matrix(ZZ, ((1, 0), (0, 1), (1, -1))),
        matrix(ZZ, ((1, 0),)),
        matrix(ZZ, ((2,),)),
    )
    naturality = []
    lift_checks = []
    for u in maps_u:
        source_rank, target_rank = u.ncols(), u.nrows()
        for degree, maps in zip((1, 2, 3, 2), data, strict=True):
            for n, value in maps.items():
                target_degree = n + degree
                left = identity_matrix(ZZ, ranks[target_degree]).tensor_product(u) \
                    * value.tensor_product(identity_matrix(ZZ, source_rank))
                right = value.tensor_product(identity_matrix(ZZ, target_rank)) \
                    * identity_matrix(ZZ, ranks[n]).tensor_product(u)
                naturality.append(left == right)
            lifted = _lift_maps(maps, source_rank)
            lifted_ranks = tuple(rank * source_rank for rank in ranks)
            lifted_delta = _delta(lifted, degree, lifted_ranks,
                                  _lift_boundaries(boundaries, source_rank))
            expected = _lift_maps(_delta(maps, degree, ranks, boundaries), source_rank)
            lift_checks.append(_equal_maps(lifted_delta, expected))

    u = maps_u[0]
    v = matrix(ZZ, ((2, -1, 1),))
    composition = []
    for degree, maps in zip((1, 2, 3, 2), data, strict=True):
        for n, value in maps.items():
            target_degree = n + degree
            sequential = identity_matrix(ZZ, ranks[target_degree]).tensor_product(v) \
                * (identity_matrix(ZZ, ranks[target_degree]).tensor_product(u)
                   * value.tensor_product(identity_matrix(ZZ, 2)))
            direct = identity_matrix(ZZ, ranks[target_degree]).tensor_product(v * u) \
                * value.tensor_product(identity_matrix(ZZ, 2))
            composition.append(sequential == direct)

    shell = matrix(ZZ, ((-1,), (1,), (-1,), (1,)))
    kernel = matrix(ZZ, ((0,), (1,)))
    projection = maps_u[1]
    source_obstruction = shell.tensor_product(kernel)
    target_obstruction = identity_matrix(ZZ, 4).tensor_product(projection) \
        * source_obstruction
    return _seal(CoefficientCalculus(
        tuple((u.nrows(), u.ncols()) for u in maps_u),
        len(naturality), sum(not row for row in naturality),
        len(lift_checks), sum(not row for row in lift_checks),
        len(composition), sum(not row for row in composition), (0, 1),
        bool(source_obstruction.rank()), not bool(target_obstruction.rank()), False, "",
    ))


def _torsion():
    from sage.all import GF, matrix
    values = {}
    for characteristic in (2, 3):
        field = GF(characteristic)
        ranks, boundaries = _base_complex(field)
        d2 = boundaries[1]
        shell = boundaries[2]
        d3 = 2 * shell
        h2 = ranks[2] - int(d2.rank()) - int(d3.rank())
        h3 = ranks[3] - int(d3.rank())
        values[characteristic] = (int(d3.rank()), h2, h3)
    return _seal(TorsionPanel(
        2, "Z/2", *values[2], *values[3],
        values[2] == (0, 1, 1), values[3] == (1, 0, 0), False, "",
    ))


def build_work260_report() -> Work260Report:
    graded, data = _graded()
    return _seal(Work260Report(
        WORK260_IDENTIFIER, PREDECESSOR_PIN, graded, _coefficients(data), _torsion(),
        _seal(Controls(False, False, False, False, False, False, False, False, "")),
        "the full nonzero-differential Hom complex forces alternating Q/H/K signs; rectangular coefficients preserve the tower while nonfaithful and characteristic-sensitive controls expose lost information",
        "",
    ))


def verify_work260_report(report: Work260Report) -> bool:
    g, c, t = report.graded, report.coefficients, report.torsion
    return (
        report.identifier == WORK260_IDENTIFIER and report.predecessor_pin == PREDECESSOR_PIN
        and g.base_ranks == (4, 6, 4, 1) and g.boundary_squared_zero
        and (g.q_formula, g.h_formula, g.k_formula)
        == ("delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd")
        and tuple(row.degree for row in g.data) == (1, 2, 3, 2)
        and g.delta2_on_h_zero and g.delta2_on_k_zero
        and g.total_delta_squared_checks == 2 and g.total_delta_squared_failures == 0
        and g.wrong_h_parity_rejected and any(g.wrong_h_parity_residual_ranks)
        and g.wrong_k_parity_rejected and any(g.wrong_k_parity_residual_ranks)
        and c.rectangular_shapes == ((3, 2), (1, 2), (1, 1))
        and c.component_naturality_checks > 20 and c.component_naturality_failures == 0
        and c.delta_lift_checks == 12 and c.delta_lift_failures == 0
        and c.sequential_composition_checks > 5
        and c.sequential_composition_failures == 0
        and c.projection_kernel_vector == (0, 1)
        and c.source_h2_obstruction_nonzero and c.projected_h2_obstruction_zero
        and not c.arbitrary_reflection
        and (t.mod2_d3_rank, t.mod2_h2_rank, t.mod2_h3_rank) == (0, 1, 1)
        and (t.mod3_d3_rank, t.mod3_h2_rank, t.mod3_h3_rank) == (1, 0, 0)
        and t.mod2_tor_signal and t.odd_characteristic_kills_class
        and not t.generic_derived_base_change_claimed
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work260Report:
    report = build_work260_report()
    if not verify_work260_report(report):
        raise AssertionError("Work-260 graded Q/H/K coefficient calculus failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
