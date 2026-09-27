"""Exact full24 logarithmic-lattice normalization, Theory291.

The input is the actual Theory290 Gauss--Manin producer, not fitted periods.
Column convention: nabla(b P)=b P*(P^-1 M P+P^-1 P').
"""
from functools import lru_cache
import json
from pathlib import Path
import sys

import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly.theory290_hodge_gm import BASIS, T, block_key, connection

X = T - 2


def cancel_matrix(matrix):
    return matrix.applyfunc(s.cancel)


def residue(matrix):
    regular = cancel_matrix(X * matrix)
    if any(s.denom(a).subs(T, 2) == 0 for a in regular):
        raise ValueError("matrix is not logarithmic at T=2")
    return regular.subs(T, 2)


def transform(matrix, gauge):
    return cancel_matrix(gauge.inv() * (matrix * gauge + gauge.diff(T)))


def generalized_eigenbasis(matrix):
    """Exact primary decomposition; does not assume diagonalizability."""
    columns = []
    values = []
    dimension = matrix.rows
    for value, multiplicity in sorted(matrix.eigenvals().items()):
        kernel = ((matrix - value * s.eye(dimension)) ** dimension).nullspace()
        assert len(kernel) == multiplicity
        columns.extend(kernel)
        values.extend([value] * multiplicity)
    gauge = s.Matrix.hstack(*columns)
    assert gauge.det() != 0
    return gauge, values


def normalize_block(matrix):
    """Raise negative primary exponents by one until they lie in [0,1)."""
    current = matrix
    gauge = s.eye(matrix.rows)
    history = []
    for step in range(8):
        before = residue(current)
        spectrum = before.eigenvals()
        if all(0 <= a < 1 for a in spectrum):
            assert cancel_matrix(transform(matrix, gauge) - current) == s.zeros(matrix.rows)
            return current, gauge, before, history
        if any(a >= 1 for a in spectrum):
            raise ValueError("this bounded normalizer expects only negative shifts")
        eigenbasis, values = generalized_eigenbasis(before)
        shifts = [int(bool(value < 0)) for value in values]
        elementary = eigenbasis * s.diag(*(X ** n for n in shifts))
        current = transform(current, elementary)
        after = residue(current)
        history.append({"residue_before": before, "primary_values": values,
                        "shifts": shifts, "elementary_gauge": elementary,
                        "residue_after": after})
        gauge = cancel_matrix(gauge * elementary)
    raise AssertionError("normalization exceeded frozen eight-step bound")


def jordan_data(matrix):
    data = []
    dimension = matrix.rows
    for value, multiplicity in sorted(matrix.eigenvals().items()):
        kernel = ((matrix - value * s.eye(dimension)) ** dimension).nullspace()
        embedding = s.Matrix.hstack(*kernel)
        induced = embedding.gauss_jordan_solve(matrix * embedding)[0]
        nilpotent = induced - value * s.eye(multiplicity)
        ranks = [(nilpotent ** k).rank() for k in range(dimension + 1)]
        blocks = {k: ranks[k - 1] - 2 * ranks[k] + ranks[k + 1]
                  for k in range(1, dimension) if ranks[k - 1] - 2 * ranks[k] + ranks[k + 1]}
        if ranks[dimension - 1]:
            blocks[dimension] = ranks[dimension - 1]
        data.append({"eigenvalue": value, "multiplicity": multiplicity,
                     "nilpotent_power_ranks": ranks, "Jordan_block_sizes": blocks})
    return data


@lru_cache(maxsize=1)
def normalized_blocks():
    actual = connection()
    blocks = {}
    for i, entry in enumerate(BASIS):
        blocks.setdefault(block_key(entry), []).append(i)
    result = []
    for key, indices in sorted(blocks.items()):
        original = actual.extract(indices, indices)
        normal, gauge, canonical, history = normalize_block(original)
        assert all(0 <= value < 1 for value in canonical.eigenvals())
        result.append({"character": key, "indices": indices,
                       "original_matrix": original,
                       "normalized_matrix": normal,
                       "rational_gauge": gauge,
                       "gauge_determinant": s.factor(gauge.det()),
                       "canonical_residue": canonical,
                       "jordan_data": jordan_data(canonical),
                       "history": history})
    return result


def serialize(value):
    if isinstance(value, s.MatrixBase):
        return [[str(a) for a in row] for row in value.tolist()]
    if isinstance(value, s.Basic):
        return str(value)
    if isinstance(value, dict):
        return {str(k): serialize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [serialize(v) for v in value]
    return value


def receipt():
    blocks = normalized_blocks()
    counts = {}
    jordan = {}
    for block in blocks:
        for item in block["jordan_data"]:
            key = str(item["eigenvalue"])
            counts[key] = counts.get(key, 0) + item["multiplicity"]
            for size, number in item["Jordan_block_sizes"].items():
                jordan[size] = jordan.get(size, 0) + number
    return serialize({"schema": "Theory291HodgeNormalization-v1",
        "baseline": "ea4475e799e78a4e906df8e032092e1474295438",
        "automatic_promotions": 0, "rank": 24,
        "convention": "nabla b_j=sum_i M_ij b_i; b_new=b_old P",
        "canonical_residue_strip": "0<=Re(lambda)<1",
        "canonical_residue_multiplicities": counts,
        "ramified_nilpotent_Jordan_blocks": jordan,
        "blocks": blocks,
        "analytic_guard": "regular singular; positive-order gauge homological operators invertible after strip normalization",
        "horizontal_monodromy": "conjugate to exp(-2*pi*i*C); after R8, exp(-16*pi*i*N)",
        "limiting_Hodge_filtration_computed": False,
        "actual_missing_period_values_computed": False,
        "W_algebraized": False})


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
