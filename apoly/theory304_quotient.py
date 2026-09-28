"""Exact residual-supported refinement of one finite rational homology degree.

The source mechanism is quotient-first forested graph computation. This
receiver requires actual chain matrices, not an arbitrary atlas graph. The
checker proves identities on supplied data; the general argument is written
in theory304-quotient.md. No metric or integral-homology claim is made.
"""
import sympy as s
import re
from theory301_metric import rational


def exact_q(value):
    if isinstance(value, str):
        if re.fullmatch(r'-?\d+(?:/[1-9]\d*)?', value) is None:
            raise ValueError('integer or signed-numerator/positive-denominator literal required')
        return s.Rational(value)
    return rational(value)


def matrix(rows, nrows, ncols):
    if (type(rows) is not list or len(rows) != nrows
            or any(type(row) is not list or len(row) != ncols for row in rows)):
        raise ValueError('matrix dimensions must match the supplied chain dimensions')
    return s.Matrix(nrows, ncols, [exact_q(v) for row in rows for v in row])


def indices(values, bound):
    if (type(values) is not list or any(type(v) is not int or not 0 <= v < bound for v in values)
            or values != sorted(set(values))):
        raise ValueError('sorted distinct in-range coordinate indices required')
    return values


def refine(down, up, core, lower_core, mode='kernel'):
    A, B = s.Matrix(down), s.Matrix(up)
    A, B = A.applyfunc(rational), B.applyfunc(rational)
    if A.cols != B.rows or A*B != s.zeros(A.rows, B.cols):
        raise ValueError('actual chain condition down*up=0 required')
    n = A.cols
    core = indices(core, n)
    lower_core = indices(lower_core, A.rows)
    other = [j for j in range(n) if j not in core]
    lower_other = [j for j in range(A.rows) if j not in lower_core]
    if A.extract(lower_other, core) != s.zeros(len(lower_other), len(core)):
        raise ValueError('the proposed core is not a subcomplex in these degrees')
    Q = A.extract(lower_other, other)
    quotient_cycles = Q.nullspace()
    support = sorted({other[j] for v in quotient_cycles for j in range(len(other)) if v[j]})
    columns = [s.eye(n)[:, j] for j in core]
    if mode == 'kernel':
        for v in quotient_cycles:
            lift = s.zeros(n, 1)
            for j, a in zip(other, v):
                lift[j] = a
            columns.append(lift)
    elif mode == 'support':
        columns += [s.eye(n)[:, j] for j in support]
    else:
        raise ValueError('mode must be kernel or support')
    E = s.Matrix.hstack(*columns) if columns else s.zeros(n, 0)
    assert E.rank() == E.cols
    # Support mode need not land inside lower_core: keep all target rows.
    selected_lower = lower_core if mode == 'kernel' else list(range(A.rows))
    F = s.eye(A.rows).extract(list(range(A.rows)), selected_lower)
    reduced_down = (A*E).extract(selected_lower, list(range(E.cols)))
    assert A*E == F*reduced_down
    if B.cols == 0:
        reduced_up = s.zeros(E.cols, 0)
    elif E.cols:
        reduced_up, parameters = E.gauss_jordan_solve(B)
        assert parameters.rows == 0
    else:
        assert B == s.zeros(n, B.cols)
        reduced_up = s.zeros(0, B.cols)
    assert E*reduced_up == B
    assert reduced_down*reduced_up == s.zeros(reduced_down.rows, reduced_up.cols)
    kernel_coordinates = []
    for v in A.nullspace():
        c, parameters = E.gauss_jordan_solve(v)
        assert parameters.rows == 0 and E*c == v
        kernel_coordinates.append(c)
    original_betti = n-A.rank()-B.rank()
    reduced_betti = E.cols-reduced_down.rank()-reduced_up.rank()
    assert original_betti == reduced_betti
    return {'quotient_down': Q, 'quotient_kernel_basis': quotient_cycles,
            'quotient_cycle_support': support, 'lift_matrix': E,
            'lower_embedding': F, 'reduced_down': reduced_down,
            'reduced_up': reduced_up, 'full_kernel_lift_coordinates': kernel_coordinates,
            'original_middle_dimension': n, 'reduced_middle_dimension': E.cols,
            'quotient_kernel_dimension': len(quotient_cycles),
            'original_homology_dimension': original_betti,
            'reduced_homology_dimension': reduced_betti,
            'matrix_entry_counts': {'original': A.rows*A.cols+B.rows*B.cols,
                                    'reduced': reduced_down.rows*reduced_down.cols+reduced_up.rows*reduced_up.cols},
            'preserved': 'rational cycles, supplied boundaries and homology in the named middle degree',
            'not_claimed': ['all-degree chain equivalence', 'integral torsion preservation',
                            'metric or spectral preservation', 'arbitrary atlas-graph compression',
                            'asymptotic or production-search speedup'],
            'mode': mode, 'automatic_promotions': 0}


def construct(value):
    if (type(value) is not dict or set(value) != {'dimensions', 'down', 'up', 'core', 'lower_core', 'mode'}):
        raise ValueError('literal dimensions/down/up/core/lower_core/mode required')
    dims = value['dimensions']
    if (type(dims) is not list or len(dims) != 3
            or any(type(n) is not int or not 0 <= n <= 64 for n in dims)):
        raise ValueError('three chain dimensions in 0..64 required')
    lo, middle, hi = dims
    from theory299_transport import serial
    result = refine(matrix(value['down'], lo, middle), matrix(value['up'], middle, hi),
                    value['core'], value['lower_core'], value['mode'])
    return {'schema': 'Theory304QuotientRefinement-v1', 'coefficient': 'Q',
            'input': value, 'result': serial(result), 'automatic_promotions': 0}


def examples():
    # Twelve contractible pairs; two core cycles, one bounded; one omitted cycle.
    A = s.zeros(12, 15)
    for i in range(12):
        A[i, i+2] = 1
    B = s.zeros(15, 1); B[0, 0] = 1
    first = refine(A, B, [0, 1], [], 'kernel')
    # Quotient cycle lifts with a nonzero boundary in the core, so a lift is
    # not by itself a genuine cycle. Retaining the correction is essential.
    A2 = s.Matrix([[1, 1, 0, 0], [0, 0, 1, -1]])
    B2 = s.Matrix([[-1], [1], [0], [0]])
    second = refine(A2, B2, [0], [0], 'kernel')
    return [('contractible-tail-plus-cycle', first), ('nonclosed-quotient-lift', second)]


def receipt():
    from theory299_transport import serial
    return {'schema': 'Theory304QuotientExperiments-v1',
            'examples': [{'id': key, **serial(value)} for key, value in examples()],
            'source': '2609.30872, special case of Out(F9), quotient-kernel support refinement',
            'source_algorithm_reimplemented': 'general finite rational matrix mechanism, not its billion-row corpus',
            'authority': 'written proof plus exact finite reconstruction', 'automatic_promotions': 0}


if __name__ == '__main__':
    from theory257_adjudication import install, json_data
    install('theory304-quotient.json', json_data(receipt()))
