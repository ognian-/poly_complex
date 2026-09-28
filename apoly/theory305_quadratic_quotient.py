"""Independent exact F2 reduction of an integer-valued two-torsion form.

Only isotropy is classified. No lattice short-vector enumeration, geometric
realization, or primitive saturation is supplied by this module.
"""
from collections import Counter
import json

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory304_lattice import unpack_matrix


def rref_binary(rows, columns):
    """Return bit-row RREF and pivot columns using only integer arithmetic."""
    work = list(rows)
    if any(type(row) is not int or row < 0 or row >> columns for row in work):
        raise ValueError('binary rows must fit the declared column count')
    pivots = []
    for column in range(columns):
        target = next((i for i in range(len(pivots), len(work))
                       if (work[i] >> column) & 1), None)
        if target is None:
            continue
        position = len(pivots)
        work[position], work[target] = work[target], work[position]
        for i in range(len(work)):
            if i != position and ((work[i] >> column) & 1):
                work[i] ^= work[position]
        pivots.append(column)
    return work[:len(pivots)], pivots


def kernel_binary(rows, columns):
    reduced, pivots = rref_binary(rows, columns)
    basis = []
    for free in range(columns):
        if free in pivots:
            continue
        vector = 1 << free
        for row, pivot in zip(reduced, pivots):
            if (row >> free) & 1:
                vector |= 1 << pivot
        basis.append(vector)
    assert all((row & vector).bit_count() % 2 == 0
               for row in rows for vector in basis)
    return basis, pivots


def quadratic_data(W):
    """W is four times the half-vector pairing, with integer-valued q."""
    if type(W) is not list or not W or any(type(row) is not list for row in W):
        raise ValueError('nonempty square literal integer matrix required')
    n = len(W)
    if any(len(row) != n for row in W) or any(type(x) is not int for row in W for x in row):
        raise ValueError('square literal integer matrix required')
    if any(W[i][j] != W[j][i] or W[i][j] % 2
           for i in range(n) for j in range(n)):
        raise ValueError('symmetric even-entry pairing numerator required')
    if any(W[i][i] % 4 for i in range(n)):
        raise ValueError('only integer-valued two-torsion quadratic forms are supported')
    diagonal = [(W[i][i] // 4) % 2 for i in range(n)]
    polar = [sum(((W[i][j] // 2) % 2) << j for j in range(n)) for i in range(n)]

    def q(bits):
        if type(bits) is not int or bits < 0 or bits >> n:
            raise ValueError('binary vector must fit the form dimension')
        result = 0
        for i in range(n):
            if (bits >> i) & 1:
                result ^= diagonal[i]
                result ^= ((polar[i] & bits) >> (i + 1)).bit_count() % 2
        return result

    return q, polar


def analyze(W, max_quotient_dimension=20):
    """Count all zeros algebraically, enumerating only a nonsingular quotient.

    If q is nonzero on the polar radical, translation by such a radical
    vector pairs zeros with ones. Otherwise q descends, and we enumerate its
    checked complement (bounded by max_quotient_dimension).
    """
    q, polar = quadratic_data(W)
    n = len(W)
    radical, pivots = kernel_binary(polar, n)
    rank = len(pivots)
    radical_values = [q(v) for v in radical]
    quotient_polar = [sum(((polar[i] >> j) & 1) << k for k, j in enumerate(pivots))
                      for i in pivots]
    assert len(rref_binary(quotient_polar, rank)[1]) == rank
    assert rank % 2 == 0
    out = {'dimension': n, 'polar_rank': rank, 'radical_dimension': len(radical),
           'radical_basis_bitsets_hex': [hex(v) for v in radical],
           'radical_basis_quadratic_values': radical_values,
           'q_vanishes_on_radical': not any(radical_values),
           'complement_coordinate_indices': pivots,
           'complement_polar_bitsets_hex': [hex(row) for row in quotient_polar],
           'all_order_two_elements_enumerated': False,
           'short_vector_search_performed': False}
    if any(radical_values):
        out.update({'total_zero_count_including_zero': 2 ** (n - 1),
                    'nonzero_isotropic_count': 2 ** (n - 1) - 1,
                    'count_reason': 'translation by a q=1 radical vector',
                    'quotient_quadratic_form_descends': False,
                    'quotient_elements_enumerated': 0, 'Arf_invariant': None})
        return out
    if rank > max_quotient_dimension:
        raise ValueError('nonsingular quotient exceeds explicit enumeration budget')
    counts = Counter()
    for word in range(1 << rank):
        lifted = sum(((word >> k) & 1) << index for k, index in enumerate(pivots))
        counts[q(lifted)] += 1
    gauss_sum = counts[0] - counts[1]
    assert abs(gauss_sum) == 2 ** (rank // 2)
    zero_count = counts[0] * 2 ** len(radical)
    out.update({'quotient_quadratic_form_descends': True,
                'quotient_elements_enumerated': 2 ** rank,
                'quotient_zero_count': counts[0], 'quotient_one_count': counts[1],
                'quotient_gauss_sum': gauss_sum,
                'Arf_invariant': int(gauss_sum < 0),
                'total_zero_count_including_zero': zero_count,
                'nonzero_isotropic_count': zero_count - 1,
                'count_reason': 'quotient zero count times radical cardinality'})
    return out


def transpose(M):
    return [list(row) for row in zip(*M)]


def multiply(A, B):
    if len(A[0]) != len(B):
        raise ValueError('matrix dimensions do not compose')
    columns = transpose(B)
    return [[sum(a * b for a, b in zip(row, column)) for column in columns] for row in A]


def reconstruct():
    source_path = 'theory305-integral.json'
    old_path = 'theory304-integral-lattice.json'
    source = json.loads((ROOT / source_path).read_text())
    old = json.loads((ROOT / old_path).read_text())
    assert source['source']['sha256'] == file_sha(ROOT / old_path)
    B = unpack_matrix(old['primitive_full_curve_lattice']['basis_gram'])
    U = unpack_matrix(source['LLL_integral_change_of_basis'])
    R = unpack_matrix(source['reduced_gram'])
    V = unpack_matrix(source['two_torsion_half_vector_basis'])
    W = unpack_matrix(source['four_times_half_vector_pairing'])
    # Reconstruct the pairing in ordinary Python, independently of Sage's
    # finite-field and matrix arithmetic used to produce the source packet.
    assert multiply(transpose(U), multiply(B, U)) == R
    RV = multiply(R, transpose(V))
    assert all(x % 2 == 0 for row in RV for x in row)
    assert multiply(V, RV) == W
    rank_R_mod_two = len(rref_binary([sum((x % 2) << j for j, x in enumerate(row))
                                     for row in R], len(R))[1])
    rank_V_mod_two = len(rref_binary([sum((x % 2) << j for j, x in enumerate(row))
                                     for row in V], len(R))[1])
    assert rank_V_mod_two == len(V) == len(R) - rank_R_mod_two == 123
    result = analyze(W)
    assert result['polar_rank'] == 12 and result['radical_dimension'] == 111
    assert result['q_vanishes_on_radical'] and result['Arf_invariant'] == 0
    assert result['quotient_zero_count'] == 2080 and result['quotient_one_count'] == 2016
    assert result['nonzero_isotropic_count'] == 2 ** 122 + 2 ** 116 - 1
    return {'schema': 'Theory305QuadraticQuotient-v1',
            'sources': [{'path': name, 'sha256': file_sha(ROOT / name)}
                        for name in (old_path, source_path)],
            'producer': {'path': 'apoly/theory305_quadratic_quotient.py',
                         'sha256': file_sha(ROOT / 'apoly/theory305_quadratic_quotient.py')},
            'pairing_numerator_sha256': source['four_times_half_vector_pairing']['sha256'],
            'independent_reconstruction': {'integer_pairing': True,
                                          'two_torsion_basis_complete': True,
                                          'binary_elimination_backend': 'literal Python integer bit rows'},
            'quadratic_quotient': result,
            'count_closed_form': '2^122+2^116-1 nonzero isotropic order-two classes',
            'authority': 'exact independent reconstruction; advisory pending main adjudication',
            'native_automorphisms_claimed': False,
            'eight_saturation_proved': False, 'integral_NS_generation_proved': False,
            'automatic_promotions': 0}


if __name__ == '__main__':
    value = reconstruct()
    install('theory305-quadratic-quotient.json', json_data(value))
    print(json.dumps(value['quadratic_quotient'], sort_keys=True, indent=2))
