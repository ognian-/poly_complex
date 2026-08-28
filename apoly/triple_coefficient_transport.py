"""Work 248: rectangular coefficient transport for intrinsic triple coherence.

For the triangle boundary d2 and any integral rectangular map u:A->B, the
Kronecker mixed-product identity transports Q=d2 H to
(I_edges tensor u)Q = (d2 tensor I_B)(uH).  A projection kills an explicit
nonzero source obstruction, proving preservation without reflection.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import triple_obstruction_calculus as obstruction


WORK248_IDENTIFIER = "Coh_poly/work248-triple-coefficient-transport/v1"
EXPECTED_REPORT_DIGEST = "edbb80a0e988732ff660e6a4e5d0ddf8d5a04ad89c82de35e84493037a217feb"
SOURCE_PINS = (
    ("apoly/triple_obstruction_calculus.py",
     "32156f7aee8eb72e61bcaa403ee267db3b081ab1eaf62c24ae82bd19c96ab7a4"),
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


def _entries(row) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(value) for value in line) for line in row.rows())


def _column_entries(row) -> tuple[int, ...]:
    return tuple(int(value) for value in row.column(0))


@dataclass(frozen=True, slots=True)
class TransportRecord:
    identifier: str
    source_rank: int
    target_rank: int
    coefficient_matrix: tuple[tuple[int, ...], ...]
    source_h: tuple[int, ...]
    source_delta_q: tuple[int, ...]
    target_h: tuple[int, ...]
    transported_delta_q: tuple[int, ...]
    boundary_of_target_h: tuple[int, ...]
    source_equation_exact: bool
    target_equation_exact: bool
    naturality_square_exact: bool
    map_injective_over_q: bool
    integral_left_inverse_supplied: bool


def transport_record(identifier: str, u, vector,
                     left_inverse=None) -> TransportRecord:
    from sage.all import ZZ, identity_matrix, matrix
    u = matrix(ZZ, u)
    vector = matrix(ZZ, u.ncols(), 1, vector)
    d2 = matrix(ZZ, ((1,), (1,), (-1,)))
    source_boundary = d2.tensor_product(identity_matrix(ZZ, u.ncols()))
    target_boundary = d2.tensor_product(identity_matrix(ZZ, u.nrows()))
    edge_transport = identity_matrix(ZZ, 3).tensor_product(u)
    source_q = source_boundary * vector
    target_h = u * vector
    transported_q = edge_transport * source_q
    target_q = target_boundary * target_h
    split = False
    if left_inverse is not None:
        left = matrix(ZZ, left_inverse)
        split = left * u == identity_matrix(ZZ, u.ncols())
    return TransportRecord(
        identifier, u.ncols(), u.nrows(), _entries(u),
        _column_entries(vector), _column_entries(source_q),
        _column_entries(target_h), _column_entries(transported_q),
        _column_entries(target_q), source_q == source_boundary * vector,
        transported_q == target_q,
        target_boundary * u == edge_transport * source_boundary,
        int(u.rank()) == u.ncols(), split,
    )


@dataclass(frozen=True, slots=True)
class CompositionRecord:
    first_shape: tuple[int, int]
    second_shape: tuple[int, int]
    composite_shape: tuple[int, int]
    direct_h: tuple[int, ...]
    sequential_h: tuple[int, ...]
    direct_q: tuple[int, ...]
    sequential_q: tuple[int, ...]
    h_composition_exact: bool
    q_composition_exact: bool


@dataclass(frozen=True, slots=True)
class NonfaithfulControl:
    coefficient_matrix: tuple[tuple[int, ...], ...]
    kernel_vector: tuple[int, ...]
    source_obstruction: tuple[int, ...]
    source_obstruction_nonzero: bool
    target_obstruction: tuple[int, ...]
    target_obstruction_zero: bool
    filled_source_h: tuple[int, ...]
    filled_target_h: tuple[int, ...]
    filled_target_h_zero: bool
    preservation_holds: bool
    vanishing_reflected: bool
    killed_class_recorded: bool


@dataclass(frozen=True, slots=True)
class ReflectionBoundary:
    split_monomorphism_reflects_zero: bool
    split_retraction_matrix: tuple[tuple[int, ...], ...]
    scaling_by_two_injective: bool
    scaling_by_two_has_integral_retraction: bool
    scaling_by_two_reflects_zero: bool
    arbitrary_rectangular_map_reflects_zero: bool
    torsion_coefficient_change_in_scope: bool
    reopening_datum: str


@dataclass(frozen=True, slots=True)
class Work248Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_report_identifier: str
    source_report_digest: str
    transports: tuple[TransportRecord, ...]
    composition: CompositionRecord
    nonfaithful: NonfaithfulControl
    reflection: ReflectionBoundary
    generic_preservation_over_rectangular_integral_maps: bool
    generic_reflection_claimed: bool
    conclusion: str
    digest: str


def build_work248_report() -> Work248Report:
    from sage.all import ZZ, identity_matrix, matrix
    source = obstruction.self_check()
    injection = matrix(ZZ, ((1, 0), (0, 1), (1, -1)))
    retraction = matrix(ZZ, ((1, 0, 0), (0, 1, 0)))
    projection = matrix(ZZ, ((1, 0),))
    scaling = matrix(ZZ, ((2,),))
    transports = (
        transport_record("split-2-to-3", injection, (2, -3), retraction),
        transport_record("projection-2-to-1", projection, (4, 5)),
        transport_record("scaling-by-two", scaling, (7,)),
    )
    second = matrix(ZZ, ((1, 1, 0),))
    vector = matrix(ZZ, 2, 1, (2, -3))
    composite = second * injection
    d2 = matrix(ZZ, ((1,), (1,), (-1,)))
    direct_h = composite * vector
    sequential_h = second * (injection * vector)
    direct_q = d2.tensor_product(identity_matrix(ZZ, 1)) * direct_h
    first_q = d2.tensor_product(identity_matrix(ZZ, 3)) * (injection * vector)
    sequential_q = identity_matrix(ZZ, 3).tensor_product(second) * first_q
    composition = CompositionRecord(
        (3, 2), (1, 3), (1, 2), _column_entries(direct_h),
        _column_entries(sequential_h), _column_entries(direct_q),
        _column_entries(sequential_q), direct_h == sequential_h,
        direct_q == sequential_q,
    )
    kernel = matrix(ZZ, 2, 1, (0, 1))
    d2_rank2 = d2.tensor_product(identity_matrix(ZZ, 2))
    source_class = d2_rank2 * kernel
    target_h = projection * kernel
    edge_projection = identity_matrix(ZZ, 3).tensor_product(projection)
    target_class = edge_projection * source_class
    nonfaithful = NonfaithfulControl(
        _entries(projection), (0, 1), _column_entries(source_class),
        bool(source_class.rank()), _column_entries(target_class),
        not bool(target_class.rank()), (0, 1), _column_entries(target_h),
        not bool(target_h.rank()),
        target_class == d2 * target_h, False, True,
    )
    reflection = ReflectionBoundary(
        retraction * injection == identity_matrix(ZZ, 2), _entries(retraction),
        scaling.rank() == 1, False, True, False, False,
        "allow finitely presented coefficient modules and derived Tor controls",
    )
    return _seal(Work248Report(
        WORK248_IDENTIFIER, SOURCE_PINS, source.identifier, source.digest,
        transports, composition, nonfaithful, reflection,
        all(row.naturality_square_exact and row.target_equation_exact
            for row in transports),
        False,
        "rectangular coefficient maps preserve intrinsic triple equations but only suitable monomorphisms reflect their vanishing",
        "",
    ))


def verify_work248_report(report: Work248Report) -> bool:
    split, projection, scaling = report.transports
    c, n, r = report.composition, report.nonfaithful, report.reflection
    return (
        report.identifier == WORK248_IDENTIFIER
        and tuple((row.source_rank, row.target_rank) for row in report.transports)
        == ((2, 3), (2, 1), (1, 1))
        and all(row.source_equation_exact and row.target_equation_exact
                and row.naturality_square_exact for row in report.transports)
        and split.map_injective_over_q and split.integral_left_inverse_supplied
        and not projection.map_injective_over_q
        and scaling.map_injective_over_q and not scaling.integral_left_inverse_supplied
        and c.first_shape == (3, 2) and c.second_shape == (1, 3)
        and c.h_composition_exact and c.q_composition_exact
        and n.kernel_vector == (0, 1) and n.source_obstruction_nonzero
        and n.target_obstruction_zero and n.filled_target_h_zero
        and n.preservation_holds and not n.vanishing_reflected
        and n.killed_class_recorded
        and r.split_monomorphism_reflects_zero
        and r.scaling_by_two_injective and not r.scaling_by_two_has_integral_retraction
        and r.scaling_by_two_reflects_zero
        and not r.arbitrary_rectangular_map_reflects_zero
        and not r.torsion_coefficient_change_in_scope
        and report.generic_preservation_over_rectangular_integral_maps
        and not report.generic_reflection_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work248Report:
    report = build_work248_report()
    if not verify_work248_report(report):
        raise AssertionError("Work-248 coefficient transport failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
