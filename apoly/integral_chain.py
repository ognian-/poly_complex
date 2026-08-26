"""Small exact integral-chain certificates used by operation-fold geometry.

The routines keep every lattice step visible.  Given integer cellular
boundaries they compute a saturated integral kernel basis, express the next
boundary in that basis, and retain Smith transformations.  Torsion witnesses
therefore include literal chains ``z,y`` with ``d y = n z`` rather than only a
homology label.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Iterable

from . import operation_fold as of


__all__ = [
    "SparseVector", "DegreeHomology", "TorsionWitness",
    "IntegralChainCertificate", "matrix_product", "matrix_zero",
    "build_integral_chain_certificate", "integral_chain_certificate_valid",
]


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


Matrix = tuple[tuple[int, ...], ...]


@dataclass(frozen=True, slots=True)
class SparseVector:
    length: int
    entries: tuple[tuple[int, int], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class DegreeHomology:
    degree: int
    chain_rank: int
    kernel_rank: int
    image_rank: int
    free_rank: int
    torsion: tuple[int, ...]
    kernel_basis_rows: Matrix
    image_coordinates: Matrix
    smith_diagonal: tuple[int, ...]
    smith_left: Matrix
    smith_right: Matrix
    digest: str


@dataclass(frozen=True, slots=True)
class TorsionWitness:
    degree: int
    order: int
    diagonal_index: int
    cycle: SparseVector
    filler: SparseVector
    cycle_coordinates: SparseVector
    smith_coordinates: SparseVector
    cycle_is_closed: bool
    multiple_is_boundary: bool
    cycle_is_not_boundary: bool
    digest: str


@dataclass(frozen=True, slots=True)
class IntegralChainCertificate:
    identifier: str
    chain_ranks: tuple[int, ...]
    boundaries: tuple[Matrix, ...]
    boundary_ranks: tuple[int, ...]
    square_zero: bool
    homology: tuple[DegreeHomology, ...]
    torsion_witnesses: tuple[TorsionWitness, ...]
    digest: str


def _matrix_shape(matrix: Matrix, columns_if_empty: int | None = None) -> tuple[int, int]:
    if type(matrix) is not tuple or any(type(row) is not tuple for row in matrix):
        raise TypeError("matrix must be a tuple of tuple rows")
    if not matrix:
        if columns_if_empty is None:
            raise ValueError("empty matrix needs a declared column count")
        return 0, columns_if_empty
    columns = len(matrix[0])
    if any(len(row) != columns or any(type(value) is not int for value in row)
           for row in matrix):
        raise ValueError("ragged or nonintegral matrix")
    return len(matrix), columns


def matrix_product(left: Matrix, right: Matrix) -> Matrix:
    left_rows = len(left)
    left_columns = len(left[0]) if left else len(right)
    right_rows = len(right)
    right_columns = len(right[0]) if right else 0
    if left_columns != right_rows:
        raise ValueError("matrix dimensions do not compose")
    return tuple(tuple(
        sum(left[row][middle] * right[middle][column]
            for middle in range(left_columns))
        for column in range(right_columns)
    ) for row in range(left_rows))


def matrix_zero(matrix: Matrix) -> bool:
    return all(value == 0 for row in matrix for value in row)


def _tuple_matrix(matrix) -> Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


def _sparse(values: Iterable[int]) -> SparseVector:
    vector = tuple(int(value) for value in values)
    return of._seal(SparseVector(
        len(vector), tuple((index, value) for index, value in enumerate(vector)
                           if value), "",
    ))


def _dense(vector: SparseVector) -> tuple[int, ...]:
    result = [0] * vector.length
    for index, value in vector.entries:
        result[index] = value
    return tuple(result)


def _sage_matrix(entries: Matrix, rows: int, columns: int):
    from sage.all import ZZ, matrix

    if rows == 0:
        return matrix(ZZ, 0, columns)
    return matrix(ZZ, entries)


def _assemble_certificate(
    identifier: str, chain_ranks: tuple[int, ...], boundaries: tuple[Matrix, ...],
) -> IntegralChainCertificate:
    from sage.all import ZZ, identity_matrix, matrix, vector

    if not identifier or not chain_ranks or any(type(rank) is not int or rank < 0
                                                 for rank in chain_ranks):
        raise ValueError("invalid chain ranks")
    if len(boundaries) != len(chain_ranks) - 1:
        raise ValueError("one boundary is required in every positive degree")
    sage_boundaries = []
    for degree, entries in enumerate(boundaries, start=1):
        expected = (chain_ranks[degree - 1], chain_ranks[degree])
        if expected[0] == 0:
            measured = _matrix_shape(entries, expected[1])
        else:
            measured = _matrix_shape(entries)
        if measured != expected:
            raise ValueError(f"boundary d{degree} has shape {measured}, expected {expected}")
        sage_boundaries.append(_sage_matrix(entries, *expected))
    square_zero = all(
        sage_boundaries[degree - 1] * sage_boundaries[degree] == 0
        for degree in range(1, len(sage_boundaries))
    )
    homology = []
    witnesses = []
    for degree, group_rank in enumerate(chain_ranks):
        boundary = (sage_boundaries[degree - 1] if degree > 0
                    else matrix(ZZ, 0, group_rank))
        next_boundary = (sage_boundaries[degree]
                         if degree < len(sage_boundaries)
                         else matrix(ZZ, group_rank, 0))
        kernel = (identity_matrix(ZZ, group_rank)
                  if boundary.nrows() == 0 else boundary.right_kernel_matrix())
        kernel_rank = kernel.nrows()
        if kernel_rank == 0 or next_boundary.ncols() == 0:
            coordinates = matrix(ZZ, kernel_rank, next_boundary.ncols())
        else:
            rational = kernel.transpose().solve_right(next_boundary)
            coordinates = matrix(ZZ, rational)
            if kernel.transpose() * coordinates != next_boundary:
                raise AssertionError("image coordinates do not replay integrally")
        image_rank = int(coordinates.rank())
        if coordinates.nrows() and coordinates.ncols():
            diagonal, left, right = coordinates.smith_form()
        else:
            diagonal = matrix(ZZ, coordinates.nrows(), coordinates.ncols())
            left = identity_matrix(ZZ, coordinates.nrows())
            right = identity_matrix(ZZ, coordinates.ncols())
        smith_diagonal = tuple(
            abs(int(diagonal[index, index]))
            for index in range(min(diagonal.nrows(), diagonal.ncols()))
            if diagonal[index, index]
        )
        torsion = tuple(value for value in smith_diagonal if value > 1)
        degree_row = of._seal(DegreeHomology(
            degree, group_rank, kernel_rank, image_rank,
            kernel_rank - image_rank, torsion,
            _tuple_matrix(kernel), _tuple_matrix(coordinates), smith_diagonal,
            _tuple_matrix(left), _tuple_matrix(right), "",
        ))
        homology.append(degree_row)
        for diagonal_index in range(min(diagonal.nrows(), diagonal.ncols())):
            order = abs(int(diagonal[diagonal_index, diagonal_index]))
            if order <= 1:
                continue
            smith_unit = vector(ZZ, diagonal.nrows(), {
                diagonal_index: 1,
            })
            cycle_coordinates = left.inverse() * smith_unit
            cycle = kernel.transpose() * cycle_coordinates
            filler_unit = vector(ZZ, diagonal.ncols(), {
                diagonal_index: 1,
            })
            filler = right * filler_unit
            witnesses.append(of._seal(TorsionWitness(
                degree, order, diagonal_index, _sparse(cycle), _sparse(filler),
                _sparse(cycle_coordinates), _sparse(left * cycle_coordinates),
                boundary * cycle == 0,
                next_boundary * filler == order * cycle,
                bool((left * cycle_coordinates)[diagonal_index] % order), "",
            )))
    return of._seal(IntegralChainCertificate(
        identifier, chain_ranks, boundaries,
        tuple(int(matrix_.rank()) for matrix_ in sage_boundaries),
        bool(square_zero), tuple(homology), tuple(witnesses), "",
    ))


def build_integral_chain_certificate(
    identifier: str, chain_ranks: Iterable[int], boundaries: Iterable[Matrix],
) -> IntegralChainCertificate:
    result = _assemble_certificate(identifier, tuple(chain_ranks), tuple(boundaries))
    if not integral_chain_certificate_valid(result):
        raise AssertionError("constructed integral chain certificate is invalid")
    return result


def integral_chain_certificate_valid(certificate: object) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(certificate, IntegralChainCertificate)
            and type(certificate.identifier) is str and bool(certificate.identifier)
            and type(certificate.chain_ranks) is tuple and bool(certificate.chain_ranks)
            and type(certificate.boundaries) is tuple
            and type(certificate.square_zero) is bool
            and all(of._seal_valid(row, DegreeHomology)
                    for row in certificate.homology)
            and all(of._seal_valid(row, TorsionWitness)
                    for row in certificate.torsion_witnesses)
        ):
            return False
        rebuilt = _assemble_certificate(
            certificate.identifier, certificate.chain_ranks, certificate.boundaries,
        )
        return certificate == rebuilt and certificate.square_zero
    return _fails_closed(check)
