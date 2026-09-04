"""Exact integral cancellation and order-homotopy helpers for Work 1115.

SageMath is required.  The cancellation routine returns the full projection,
inclusion, and composite homotopy, rather than only the reduced differential.
"""
from __future__ import annotations

from dataclasses import dataclass

from sage.all import ZZ, identity_matrix, matrix, zero_matrix


@dataclass(frozen=True)
class BasedZZComplex:
    bases: tuple[tuple[object, ...], ...]
    boundaries: tuple[object, ...]

    @property
    def dimensions(self):
        return tuple(len(basis) for basis in self.bases)

    def verifies(self) -> bool:
        if len(self.boundaries) != len(self.bases):
            return False
        for degree, boundary in enumerate(self.boundaries):
            expected = (0 if degree == 0 else len(self.bases[degree - 1]),
                        len(self.bases[degree]))
            if boundary.dimensions() != expected or boundary.base_ring() != ZZ:
                return False
        return all(self.boundaries[degree - 1] * self.boundaries[degree]
                   == zero_matrix(ZZ, len(self.bases[degree - 2]), len(self.bases[degree]))
                   for degree in range(2, len(self.bases)))


@dataclass(frozen=True)
class SDR:
    rich: BasedZZComplex
    small: BasedZZComplex
    projection: tuple[object, ...]
    inclusion: tuple[object, ...]
    homotopy: tuple[object, ...]

    def verifies(self) -> bool:
        rich = self.rich; small = self.small
        if not rich.verifies() or not small.verifies():
            return False
        degrees = len(rich.bases)
        if not (len(small.bases) == len(self.projection) == len(self.inclusion)
                == len(self.homotopy) == degrees):
            return False
        for degree in range(degrees):
            if self.projection[degree].dimensions() != (len(small.bases[degree]), len(rich.bases[degree])):
                return False
            if self.inclusion[degree].dimensions() != (len(rich.bases[degree]), len(small.bases[degree])):
                return False
            upper = len(rich.bases[degree + 1]) if degree + 1 < degrees else 0
            if self.homotopy[degree].dimensions() != (upper, len(rich.bases[degree])):
                return False
            if self.projection[degree] * self.inclusion[degree] != identity_matrix(ZZ, len(small.bases[degree])):
                return False
            dh = (rich.boundaries[degree + 1] * self.homotopy[degree]
                  if degree + 1 < degrees else zero_matrix(ZZ, len(rich.bases[degree]), len(rich.bases[degree])))
            hd = (self.homotopy[degree - 1] * rich.boundaries[degree]
                  if degree > 0 else zero_matrix(ZZ, len(rich.bases[degree]), len(rich.bases[degree])))
            if identity_matrix(ZZ, len(rich.bases[degree])) - self.inclusion[degree] * self.projection[degree] != dh + hd:
                return False
            if degree > 0 and small.boundaries[degree] * self.projection[degree] != self.projection[degree - 1] * rich.boundaries[degree]:
                return False
            if degree > 0 and rich.boundaries[degree] * self.inclusion[degree] != self.inclusion[degree - 1] * small.boundaries[degree]:
                return False
        return True

    def side_conditions(self) -> bool:
        degrees = len(self.rich.bases)
        for degree in range(degrees):
            if degree + 1 < degrees:
                if self.projection[degree + 1] * self.homotopy[degree] != zero_matrix(ZZ, len(self.small.bases[degree + 1]), len(self.rich.bases[degree])):
                    return False
                if self.homotopy[degree] * self.inclusion[degree] != zero_matrix(ZZ, len(self.rich.bases[degree + 1]), len(self.small.bases[degree])):
                    return False
            if degree + 2 < degrees and self.homotopy[degree + 1] * self.homotopy[degree] != zero_matrix(ZZ, len(self.rich.bases[degree + 2]), len(self.rich.bases[degree])):
                return False
        return True


def cancel_pair(complex_: BasedZZComplex, degree: int, source_name, target_name):
    """Cancel a unit entry C_degree -> C_(degree-1)."""
    if degree <= 0:
        raise ValueError("a cancellable source must have positive degree")
    source_index = complex_.bases[degree].index(source_name)
    target_index = complex_.bases[degree - 1].index(target_name)
    boundary = complex_.boundaries[degree]
    unit = ZZ(boundary[target_index, source_index])
    if abs(unit) != 1:
        raise ValueError("selected coefficient is not a unit")
    old_dims = complex_.dimensions
    source_rest = [i for i in range(old_dims[degree]) if i != source_index]
    target_rest = [i for i in range(old_dims[degree - 1]) if i != target_index]
    new_bases = list(complex_.bases)
    new_bases[degree] = tuple(complex_.bases[degree][i] for i in source_rest)
    new_bases[degree - 1] = tuple(complex_.bases[degree - 1][i] for i in target_rest)
    new_dims = tuple(len(basis) for basis in new_bases)

    projection = [identity_matrix(ZZ, old_dims[k]) for k in range(len(old_dims))]
    inclusion = [identity_matrix(ZZ, old_dims[k]) for k in range(len(old_dims))]
    projection[degree] = zero_matrix(ZZ, len(source_rest), old_dims[degree])
    inclusion[degree] = matrix(ZZ, old_dims[degree], len(source_rest))
    for new, old in enumerate(source_rest):
        projection[degree][new, old] = 1
        inclusion[degree][old, new] = 1
        inclusion[degree][source_index, new] = -boundary[target_index, old] / unit

    projection[degree - 1] = matrix(ZZ, len(target_rest), old_dims[degree - 1])
    inclusion[degree - 1] = matrix(ZZ, old_dims[degree - 1], len(target_rest))
    for new, old in enumerate(target_rest):
        projection[degree - 1][new, old] = 1
        projection[degree - 1][new, target_index] = -boundary[old, source_index] / unit
        inclusion[degree - 1][old, new] = 1

    homotopy = tuple(zero_matrix(ZZ, old_dims[k + 1] if k + 1 < len(old_dims) else 0, old_dims[k])
                     for k in range(len(old_dims)))
    homotopy = list(homotopy)
    homotopy[degree - 1][source_index, target_index] = 1 / unit

    new_boundaries = [zero_matrix(ZZ, 0, new_dims[0])]
    for k in range(1, len(old_dims)):
        new_boundaries.append(projection[k - 1] * complex_.boundaries[k] * inclusion[k])
    small = BasedZZComplex(tuple(new_bases), tuple(new_boundaries))
    step = SDR(complex_, small, tuple(projection), tuple(inclusion), tuple(homotopy))
    if not step.verifies() or not step.side_conditions():
        raise AssertionError(f"local unit cancellation failed: verifies={step.verifies()} side={step.side_conditions()}")
    return step


def cancel_named_pairs(complex_: BasedZZComplex, pairs):
    """Cancel an acyclic named matching and return its composite SDR."""
    rich = complex_; current = complex_
    degrees = len(rich.bases)
    projection = tuple(identity_matrix(ZZ, len(basis)) for basis in rich.bases)
    inclusion = tuple(identity_matrix(ZZ, len(basis)) for basis in rich.bases)
    homotopy = tuple(zero_matrix(ZZ, len(rich.bases[k + 1]) if k + 1 < degrees else 0, len(rich.bases[k]))
                     for k in range(degrees))
    pending = list(pairs); cancellations = 0
    while pending:
        progressed = False
        for index, (degree, source_name, target_name) in enumerate(pending):
            if source_name not in current.bases[degree] or target_name not in current.bases[degree - 1]:
                raise AssertionError("matching names disappeared inconsistently")
            row = current.bases[degree - 1].index(target_name)
            column = current.bases[degree].index(source_name)
            if abs(current.boundaries[degree][row, column]) != 1:
                continue
            step = cancel_pair(current, degree, source_name, target_name)
            new_h = []
            for k in range(degrees):
                correction = (inclusion[k + 1] * step.homotopy[k] * projection[k]
                              if k + 1 < degrees else zero_matrix(ZZ, 0, len(rich.bases[k])))
                new_h.append(homotopy[k] + correction)
            projection = tuple(step.projection[k] * projection[k] for k in range(degrees))
            inclusion = tuple(inclusion[k] * step.inclusion[k] for k in range(degrees))
            homotopy = tuple(new_h)
            current = step.small
            pending.pop(index); cancellations += 1; progressed = True
            break
        if not progressed:
            raise AssertionError("acyclic matching has no remaining unit pivot")
    answer = SDR(rich, current, projection, inclusion, homotopy)
    if not answer.verifies() or not answer.side_conditions():
        raise AssertionError("composite cancellation failed its SDR identities")
    return answer, cancellations


__all__ = ["BasedZZComplex", "SDR", "cancel_named_pairs", "cancel_pair"]
