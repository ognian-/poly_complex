"""Exact sparse homotopy transfer for finite based chain coalgebras.

Atoms are ``(degree, basis_name)`` pairs.  A coproduct callback returns a
sparse dictionary on tuples of atoms.  Matrices in an ``SDR`` act on column
vectors.  The binary and ternary formulas use the homological convention
``id-ip = dh+hd`` and retain the Koszul sign on a right internal edge.
"""
from __future__ import annotations

from collections import defaultdict


def add_term(store, key, coefficient):
    coefficient = int(coefficient)
    if coefficient:
        store[key] += coefficient
        if not store[key]:
            del store[key]


def matrix_image(matrix, column, degree, target_basis):
    return {(degree, target_basis[row]): int(matrix[row, column])
            for row in range(len(target_basis)) if matrix[row, column]}


def inclusion_image(sdr, atom):
    degree, name = atom
    column = sdr.small.bases[degree].index(name)
    return matrix_image(sdr.inclusion[degree], column, degree, sdr.rich.bases[degree])


def projection_image(sdr, atom):
    degree, name = atom
    column = sdr.rich.bases[degree].index(name)
    return matrix_image(sdr.projection[degree], column, degree, sdr.small.bases[degree])


def homotopy_image(sdr, atom):
    degree, name = atom
    if degree + 1 >= len(sdr.rich.bases):
        return {}
    column = sdr.rich.bases[degree].index(name)
    return matrix_image(sdr.homotopy[degree], column, degree + 1, sdr.rich.bases[degree + 1])


def differential_image(complex_, atom):
    degree, name = atom
    if degree <= 0:
        return {}
    column = complex_.bases[degree].index(name)
    return matrix_image(complex_.boundaries[degree], column, degree - 1, complex_.bases[degree - 1])


def _project_tensor(sdr, atoms, coefficient, out):
    choices = [projection_image(sdr, atom) for atom in atoms]
    if any(not choice for choice in choices):
        return

    def visit(index, built, scale):
        if index == len(choices):
            add_term(out, tuple(built), coefficient * scale); return
        for atom, value in choices[index].items():
            visit(index + 1, built + [atom], scale * value)
    visit(0, [], 1)


def transfer_delta2(sdr, coproduct, small_atom):
    out = defaultdict(int)
    for rich, ci in inclusion_image(sdr, small_atom).items():
        for pair, cd in coproduct(rich).items():
            _project_tensor(sdr, pair, ci * cd, out)
    return dict(out)


def transfer_delta3(sdr, coproduct, small_atom):
    """Two binary trees: (Delta h tensor 1)Delta - (1 tensor Delta h)Delta."""
    out = defaultdict(int)
    for rich, ci in inclusion_image(sdr, small_atom).items():
        for (left, right), cd in coproduct(rich).items():
            for hleft, ch in homotopy_image(sdr, left).items():
                for (a, b), cdelta in coproduct(hleft).items():
                    _project_tensor(sdr, (a, b, right), ci * cd * ch * cdelta, out)
            for hright, ch in homotopy_image(sdr, right).items():
                # The degree-one h crosses the left tensor factor.
                koszul = (-1) ** left[0]
                for (b, c), cdelta in coproduct(hright).items():
                    _project_tensor(sdr, (left, b, c), -ci * cd * koszul * ch * cdelta, out)
    return dict(out)


def tensor_differential(complex_, tensor_vector):
    out = defaultdict(int)
    for atoms, coefficient in tensor_vector.items():
        prefix_degree = 0
        for position, atom in enumerate(atoms):
            for target, value in differential_image(complex_, atom).items():
                changed = atoms[:position] + (target,) + atoms[position + 1:]
                add_term(out, changed, coefficient * ((-1) ** prefix_degree) * value)
            prefix_degree += atom[0]
    return dict(out)


def compose_delta2(sdr, coproduct, small_atom, factor):
    out = defaultdict(int)
    for pair, coefficient in transfer_delta2(sdr, coproduct, small_atom).items():
        for expanded, value in transfer_delta2(sdr, coproduct, pair[factor]).items():
            triple = expanded + (pair[1],) if factor == 0 else (pair[0],) + expanded
            add_term(out, triple, coefficient * value)
    return dict(out)


def chain_map_residual(sdr, coproduct, small_atom):
    left = tensor_differential(sdr.small, transfer_delta2(sdr, coproduct, small_atom))
    right = defaultdict(int)
    for target, coefficient in differential_image(sdr.small, small_atom).items():
        for pair, value in transfer_delta2(sdr, coproduct, target).items():
            add_term(right, pair, coefficient * value)
    return sparse_difference(left, right)


def stasheff_three_residual(sdr, coproduct, small_atom, boundary_sign=1):
    """Return Assoc(Delta2) + boundary_sign*(d Delta3 + Delta3 d)."""
    assoc = sparse_difference(
        compose_delta2(sdr, coproduct, small_atom, 0),
        compose_delta2(sdr, coproduct, small_atom, 1),
    )
    homotopy_boundary = defaultdict(int)
    for key, value in tensor_differential(sdr.small, transfer_delta3(sdr, coproduct, small_atom)).items():
        add_term(homotopy_boundary, key, value)
    for target, coefficient in differential_image(sdr.small, small_atom).items():
        for triple, value in transfer_delta3(sdr, coproduct, target).items():
            add_term(homotopy_boundary, triple, coefficient * value)
    out = defaultdict(int, assoc)
    for key, value in homotopy_boundary.items():
        add_term(out, key, boundary_sign * value)
    return dict(out)


def sparse_difference(left, right):
    out = defaultdict(int)
    for key, value in left.items(): add_term(out, key, value)
    for key, value in right.items(): add_term(out, key, -value)
    return dict(out)


def vector_l1(vector):
    return sum(abs(value) for value in vector.values())


__all__ = [
    "chain_map_residual", "compose_delta2", "differential_image",
    "inclusion_image", "projection_image", "homotopy_image",
    "sparse_difference", "stasheff_three_residual", "tensor_differential",
    "transfer_delta2", "transfer_delta3", "vector_l1",
]

