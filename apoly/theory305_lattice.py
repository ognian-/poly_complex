"""Finite discriminant forms and explicit bounded overlattice witnesses.

No exhaustive two-torsion search or ambient algebraic realization follows.
Sage is used for integer bases, exact inverse, and an LLL basis change.
"""
import json
from collections import Counter
from itertools import combinations
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory304_lattice import unpack_matrix, pack_matrix


def integers(M):
    return [[int(v) for v in row] for row in M.rows()]


def even_overlattice(B, v):
    from sage.all import ZZ, QQ, matrix, vector
    B, v = matrix(ZZ, B), vector(ZZ, v)
    n = B.nrows()
    if B.ncols() != n or len(v) != n or B != B.transpose() or any(B[i,i] % 2 for i in range(n)) or B.det() == 0:
        raise ValueError('nondegenerate even symmetric integer Gram and matching vector required')
    if not any(x % 2 for x in v):
        raise ValueError('nonzero order-two coset required')
    if any(x % 2 for x in B*v):
        raise ValueError('half vector is not in the dual lattice')
    square = v*B*v
    if square % 8:
        raise ValueError('order-two coset is not quadratic-isotropic')
    generators = (2*matrix.identity(ZZ, n)).stack(matrix(ZZ, [v]))
    H = generators.hermite_form(include_zero_rows=False)
    Q = matrix(QQ, H)/2
    gram = Q*B*Q.transpose()
    assert all(x in ZZ for x in gram.list())
    gram = matrix(ZZ, gram)
    assert all(gram[i,i] % 2 == 0 for i in range(n))
    assert 4*abs(gram.det()) == abs(B.det()) and abs(Q.det()) == QQ(1)/2
    return {'basis_numerator_over_two': pack_matrix(integers(H)),
            'gram': pack_matrix(integers(gram)), 'index': 2,
            'discriminant': str(abs(gram.det())), 'half_vector_square': str(QQ(square)/4),
            'ambient_algebraic_realization': False}


def build():
    from sage.all import ZZ, QQ, GF, matrix, vector
    path = 'theory304-integral-lattice.json'
    old = json.loads((ROOT/path).read_text())
    B = matrix(ZZ, unpack_matrix(old['primitive_full_curve_lattice']['basis_gram']))
    assert B.nrows() == 175 and B == B.transpose() and all(B[i,i] % 2 == 0 for i in range(175))
    inverse = B.inverse()
    denominator = ZZ(1)
    for entry in inverse.list():
        denominator = denominator.lcm(entry.denominator())
    dual = matrix(ZZ, denominator*inverse)
    assert B*dual == denominator*matrix.identity(ZZ, 175)
    print('Exact discriminant bilinear/quadratic matrix, denominator', denominator, flush=True)
    U = (-B).LLL_gram()
    assert abs(U.det()) == 1
    reduced = U.transpose()*B*U
    kernel2 = matrix(GF(2), reduced).right_kernel().basis_matrix()
    V = matrix(ZZ, kernel2)
    assert V.nrows() == 123 and all(x % 2 == 0 for x in (reduced*V.transpose()).list())
    four_pair = V*reduced*V.transpose()
    diagonal = [str((QQ(four_pair[i,i])/4) % 2) for i in range(V.nrows())]
    # Prospective bounded search: basis and signed two-basis sums, not all2^123 classes.
    best = None
    seen_isotropic, short = set(), {}
    examined = 0
    combinations_to_test = [(i, None, 0) for i in range(V.nrows())]
    combinations_to_test += [(i, j, sign) for i,j in combinations(range(V.nrows()), 2) for sign in (-1,1)]
    for i,j,sign in combinations_to_test:
        v = V[i] if j is None else V[i]+sign*V[j]
        examined += 1
        norm_numerator = -(v*reduced*v)
        if norm_numerator % 8:
            continue
        coset = tuple(int(x % 2) for x in v)
        seen_isotropic.add(coset)
        if best is None or norm_numerator < best[0]:
            best = (norm_numerator, v, [i,j,sign])
        if norm_numerator <= 48:
            short[coset] = str(QQ(norm_numerator)/4)
    assert best is not None
    norm, v, address = best
    original_v = U*v
    assert original_v*B*original_v == -norm
    extension = even_overlattice(B, original_v)
    print('Bounded candidate test:', examined, 'lifts;', len(seen_isotropic), 'isotropic classes;', len(short), 'short-witness classes; best norm', QQ(norm)/4, flush=True)
    out = {'schema': 'Theory305OcticDiscriminant-v1', 'automatic_promotions': 0,
           'source': {'path': path, 'sha256': file_sha(ROOT/path)},
           'producer': {'path': 'apoly/theory305_lattice.py', 'sha256': file_sha(ROOT/'apoly/theory305_lattice.py')},
           'coefficient': 'Z', 'rank': 175,
           'discriminant_presentation': 'Z^175 / B Z^175; B is the pinned integral Gram, not a rational basis',
           'dual_form_denominator': int(denominator),
           'dual_form_numerator': pack_matrix(integers(dual)),
           'quadratic_value_rule': 'x^t dual_form_numerator x / denominator modulo2Z',
           'bilinear_value_rule': 'x^t dual_form_numerator y / denominator moduloZ',
           'LLL_integral_change_of_basis': pack_matrix(integers(U)),
           'reduced_gram': pack_matrix(integers(reduced)),
           'two_torsion_dimension': 123, 'two_torsion_half_vector_basis': pack_matrix(integers(V)),
           'four_times_half_vector_pairing': pack_matrix(integers(four_pair)),
           'quadratic_basis_values_mod_two': diagonal,
           'quadratic_basis_value_counts': dict(Counter(diagonal)),
           'bounded_search': {'basis_weight_at_most': 2, 'signed_lifts_examined': examined,
              'distinct_isotropic_classes_seen': len(seen_isotropic),
              'classes_with_explicit_norm_at_most12': len(short),
              'short_norm_distribution': dict(Counter(short.values())),
              'all_isotropic_classes_enumerated': False},
           'selected_extension': {'basis_address': address, 'twice_new_vector_original_coordinates': list(map(int, original_v)),
              'new_vector_norm': str(QQ(norm)/4), **extension},
           'scope': 'exact finite form and one realized abstract even overlattice; independent review pending',
           'eight_saturation_proved': False, 'integral_NS_generation_proved': False,
           'new_algebraic_cycle_constructed': False}
    install('theory305-integral.json', json_data(out))
    print('Wrote exact finite-form and explicit extension packet', flush=True)


if __name__ == '__main__':
    build()
