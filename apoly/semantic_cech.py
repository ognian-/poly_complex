"""Symbolic normalized chains for a finite constant semantic Cech nerve.

For a finite set ``X`` mapping to one semantic value, the Cech nerve has
``q``-simplices ``X^(q+1)``.  Its normalized basis consists of tuples with no
equal adjacent entries.  Prepending a selected root gives the standard extra
degeneracy and a contraction of the augmented complex.

The implementation never materializes the millions of simplices occurring
for the Work-44 fifty-point fiber.  Counts and ranks remain symbolic, while
individual sparse chains and comparison maps are replayed literally.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from typing import Callable, Iterable

from . import operation_fold as of


__all__ = [
    "Simplex", "SparseCechChain", "CechDegree", "SemanticCechCertificate",
    "normalize_simplex", "sparse_chain", "chain_boundary", "root_cone",
    "add_chains", "scale_chain", "semantic_cech_certificate",
    "sparse_cech_chain_valid", "semantic_cech_certificate_valid",
]


Simplex = tuple[int, ...]


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


@dataclass(frozen=True, slots=True)
class SparseCechChain:
    degree: int
    point_count: int
    entries: tuple[tuple[Simplex, int], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CechDegree:
    degree: int
    unnormalized_simplex_count: int
    normalized_simplex_count: int
    boundary_rank: int
    next_boundary_rank: int
    homology_free_rank: int
    homology_torsion: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class SemanticCechCertificate:
    identifier: str
    point_count: int
    semantic_value: str
    root: int
    constant_semantic_map_required: bool
    degrees: tuple[CechDegree, ...]
    augmented_contraction_formula: str
    finite_contraction_controls: tuple[tuple[int, int, int], ...]
    full_contractibility_formally_deferred: bool
    selected_formal_three_simplex: Simplex
    selected_boundary_faces: tuple[Simplex, ...]
    digest: str


def normalize_simplex(simplex: Iterable[int], point_count: int) -> Simplex | None:
    simplex = tuple(simplex)
    if (
        type(point_count) is not int or point_count < 1 or not simplex
        or any(type(point) is not int or not 0 <= point < point_count
               for point in simplex)
    ):
        raise ValueError("invalid finite Cech simplex")
    if any(left == right for left, right in zip(simplex, simplex[1:])):
        return None
    return simplex


def sparse_chain(
    degree: int, point_count: int,
    terms: Iterable[tuple[Simplex, int]],
) -> SparseCechChain:
    if (
        type(degree) is not int or degree < 0
        or type(point_count) is not int or point_count < 1
    ):
        raise ValueError("chain degree and point count must be nonnegative/positive")
    coefficients: dict[Simplex, int] = {}
    for simplex, coefficient in terms:
        if type(coefficient) is not int:
            raise TypeError("Cech coefficients must be integers")
        normalized = normalize_simplex(simplex, point_count)
        if normalized is None:
            continue
        if len(normalized) != degree + 1:
            raise ValueError("simplex has the wrong chain degree")
        coefficients[normalized] = coefficients.get(normalized, 0) + coefficient
    return of._seal(SparseCechChain(
        degree, point_count,
        tuple((simplex, coefficient)
              for simplex, coefficient in sorted(coefficients.items())
              if coefficient), "",
    ))


def sparse_cech_chain_valid(chain: object) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(chain, SparseCechChain)
            and type(chain.degree) is int and chain.degree >= 0
            and type(chain.point_count) is int and chain.point_count >= 1
            and type(chain.entries) is tuple
            and all(
                type(row) is tuple and len(row) == 2
                and type(row[0]) is tuple and len(row[0]) == chain.degree + 1
                and type(row[1]) is int and row[1] != 0
                and normalize_simplex(row[0], chain.point_count) == row[0]
                for row in chain.entries
            )
        ):
            return False
        return chain == sparse_chain(
            chain.degree, chain.point_count, chain.entries,
        )
    return _fails_closed(check)


def add_chains(*chains: SparseCechChain) -> SparseCechChain:
    if not chains or any(not sparse_cech_chain_valid(chain) for chain in chains):
        raise ValueError("at least one chain is required")
    degree, point_count = chains[0].degree, chains[0].point_count
    if any(chain.degree != degree or chain.point_count != point_count
           for chain in chains):
        raise ValueError("Cech chain types differ")
    return sparse_chain(
        degree, point_count,
        (term for chain in chains for term in chain.entries),
    )


def scale_chain(coefficient: int, chain: SparseCechChain) -> SparseCechChain:
    if type(coefficient) is not int or not sparse_cech_chain_valid(chain):
        raise TypeError("scale must be integral")
    return sparse_chain(
        chain.degree, chain.point_count,
        ((simplex, coefficient * value) for simplex, value in chain.entries),
    )


def chain_boundary(chain: SparseCechChain) -> SparseCechChain:
    if not sparse_cech_chain_valid(chain):
        raise ValueError("invalid sealed Cech chain")
    if chain.degree == 0:
        raise ValueError("the unaugmented degree-zero boundary is not stored")
    return sparse_chain(
        chain.degree - 1, chain.point_count,
        (
            (simplex[:index] + simplex[index + 1:],
             coefficient * (-1 if index % 2 else 1))
            for simplex, coefficient in chain.entries
            for index in range(len(simplex))
        ),
    )


def root_cone(chain: SparseCechChain, root: int) -> SparseCechChain:
    if (
        not sparse_cech_chain_valid(chain)
        or type(root) is not int or not 0 <= root < chain.point_count
    ):
        raise ValueError("root is outside the Cech point set")
    return sparse_chain(
        chain.degree + 1, chain.point_count,
        (((root,) + simplex, coefficient) for simplex, coefficient in chain.entries),
    )


def _degree(point_count: int, degree: int) -> CechDegree:
    normalized = point_count * (point_count - 1) ** degree
    boundary_rank = 0 if degree == 0 else (point_count - 1) ** degree
    next_rank = (point_count - 1) ** (degree + 1)
    homology = normalized - boundary_rank - next_rank
    return of._seal(CechDegree(
        degree, point_count ** (degree + 1), normalized, boundary_rank,
        next_rank, homology, (), "",
    ))


def _contraction_control(point_count: int, maximum_degree: int) -> tuple[int, int, int]:
    checked = 0
    root = 0
    for degree in range(1, maximum_degree + 1):
        for simplex in product(range(point_count), repeat=degree + 1):
            if normalize_simplex(simplex, point_count) is None:
                continue
            chain = sparse_chain(degree, point_count, ((simplex, 1),))
            left = chain_boundary(root_cone(chain, root))
            right = root_cone(chain_boundary(chain), root)
            if add_chains(left, right) != chain:
                raise AssertionError("extra-degeneracy contraction identity failed")
            checked += 1
    return point_count, maximum_degree, checked


@lru_cache(maxsize=8)
def _assemble(
    identifier: str, point_count: int, semantic_value: str, root: int,
) -> SemanticCechCertificate:
    if (
        type(identifier) is not str or not identifier
        or type(point_count) is not int or point_count < 4
        or type(semantic_value) is not str or not semantic_value
        or type(root) is not int or not 0 <= root < point_count
    ):
        raise ValueError("invalid semantic Cech fixture")
    selected = ((0, 1, 2, 3) if point_count >= 4
                else tuple(index % point_count for index in range(4)))
    if normalize_simplex(selected, point_count) is None:
        selected = tuple((root + index + 1) % point_count for index in range(4))
    faces = tuple(selected[:index] + selected[index + 1:]
                  for index in range(4))
    return of._seal(SemanticCechCertificate(
        identifier, point_count, semantic_value, root, True,
        tuple(_degree(point_count, degree) for degree in range(4)),
        "for q>0, boundary(prepend_root(c)) + prepend_root(boundary(c)) = c",
        tuple(_contraction_control(size, 3) for size in range(1, 5)),
        True, selected, faces, "",
    ))


def semantic_cech_certificate(
    identifier: str, point_count: int, semantic_value: str, root: int,
) -> SemanticCechCertificate:
    result = _assemble(identifier, point_count, semantic_value, root)
    if not semantic_cech_certificate_valid(result):
        raise AssertionError("invalid semantic Cech certificate")
    return result


def semantic_cech_certificate_valid(certificate: object) -> bool:
    def check() -> bool:
        return (
            of._seal_valid(certificate, SemanticCechCertificate)
            and type(certificate.identifier) is str and bool(certificate.identifier)
            and type(certificate.semantic_value) is str
            and bool(certificate.semantic_value)
            and certificate == _assemble(
                certificate.identifier, certificate.point_count,
                certificate.semantic_value, certificate.root,
            )
            and type(certificate.constant_semantic_map_required) is bool
            and certificate.constant_semantic_map_required
            and all(of._seal_valid(row, CechDegree)
                    and row.homology_free_rank == (1 if row.degree == 0 else 0)
                    and row.homology_torsion == ()
                    for row in certificate.degrees)
            and certificate.finite_contraction_controls
                == ((1, 3, 0), (2, 3, 6), (3, 3, 42), (4, 3, 156))
            and type(certificate.full_contractibility_formally_deferred) is bool
            and certificate.full_contractibility_formally_deferred
            and len(certificate.selected_formal_three_simplex) == 4
            and len(certificate.selected_boundary_faces) == 4
        )
    return _fails_closed(check)
