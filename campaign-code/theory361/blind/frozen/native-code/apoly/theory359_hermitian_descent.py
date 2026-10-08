"""Literal coefficient-Galois norm on a retained actual Hermitian plane basis.

This standalone construction has no atlas promotion or standing-client cast.
The class-coordinate interpretation retains the written middle-Betti comparison.
"""
from itertools import product
from math import prod
from theory359_field_measure import mul, rank

INPUT_SORT = 'ActualHermitianGaloisNormInput359'
OUTPUT_SORT = 'ActualHermitianGaloisNormConstruction359'
FIELD = 'F2[a]/(a^2+a+1)'
RECEIVER = 'sum Z_i^3=0 in P5 over F4'
GALOIS = 'coefficient a->a^2'

def _rows(M):
    return [[int(z) for z in r] for r in M.rows()]

def _qvec(v):
    return [[int(z.numerator()), int(z.denominator())] for z in v]

def hermitian_galois_norm(p):
    """Check supplied frames and construct integral sigma, norm and defects."""
    expected = {'schema', 'automatic_promotions', 'field', 'receiver',
                'coefficient_galois', 'planes', 'class_coordinates'}
    if (type(p) is not dict or set(p) != expected or
        p['schema'] != INPUT_SORT or p['field'] != FIELD or
        p['receiver'] != RECEIVER or p['coefficient_galois'] != GALOIS or
        type(p['automatic_promotions']) is not int or p['automatic_promotions'] != 0):
        raise ValueError('literal fixed receiver and coefficient Galois operands required')
    planes = p['planes']
    if type(planes) is not list or len(planes) != 23:
        raise ValueError('23 supplied retained plane frames required')
    for B in planes:
        if (type(B) is not list or len(B) != 3 or
            any(type(r) is not list or len(r) != 6 or
                any(type(a) is not int or not 0 <= a < 4 for a in r) for r in B)):
            raise ValueError('literal F4 rank3 frame required')
        if rank(B) != 3:
            raise ValueError('actual rank3 plane required')
        for u, v in product(B, repeat=2):
            h = 0
            for a, b in zip(u, v):
                h ^= mul(a, mul(b, b))
            if h:
                raise ValueError('full geometric Hermitian polynomial containment required')
    z = p['class_coordinates']
    if (type(z) is not list or len(z) != 23 or
        any(type(c) is not int or abs(c) > 10**6 for c in z)):
        raise ValueError('23 bounded literal signed cycle coordinates required')
    conjugates = [[[mul(a, a) for a in r] for r in B] for B in planes]
    def ip(B, C):
        return (1-(-2)**(6-rank(B+C)))//3
    from sage.all import matrix, vector, identity_matrix, ZZ, QQ
    G = matrix(ZZ, [[ip(B, C) for C in planes] for B in planes])
    H = matrix(ZZ, [[ip(B, C) for C in conjugates] for B in planes])
    if G.rank() != 23:
        raise ValueError('23 independent actual cycle classes required')
    Aq = G.change_ring(QQ).solve_right(H)
    if any(c.denominator() != 1 for c in Aq.list()):
        raise ValueError('supplied basis lattice is not integrally Galois stable')
    A = Aq.change_ring(ZZ)
    I = identity_matrix(ZZ, 23)
    if A*A != I or A.transpose()*G*A != G:
        raise ArithmeticError('coefficient Galois involution/isometry reconstruction failed')
    if any(sum(A.column(j)) != 1 for j in range(23)):
        raise ArithmeticError('actual plane degree must be preserved')
    N, T = I+A, I-A
    P = (A-I).right_kernel().basis_matrix().transpose()
    Q = (A+I).right_kernel().basis_matrix().transpose()
    if (any(abs(c) != 1 for c in P.elementary_divisors()[:P.ncols()]) or
        any(abs(c) != 1 for c in Q.elementary_divisors()[:Q.ncols()])):
        raise ArithmeticError('fixed and anti kernels must be primitive')
    PN = P.change_ring(QQ).solve_right(N).change_ring(ZZ)
    QT = Q.change_ring(QQ).solve_right(T).change_ring(ZZ)
    norm_smith = [abs(int(c)) for c in PN.elementary_divisors()]
    difference_smith = [abs(int(c)) for c in QT.elementary_divisors()]
    zv = vector(ZZ, z)
    sigmaz, normz, differencez = A*zv, N*zv, T*zv
    half_witness = None
    for j in range(23):
        hp = N.column(j)/2
        if any(c.denominator() != 1 for c in hp):
            pair = G*hp
            k = next((i for i, c in enumerate(pair) if c.denominator() != 1), None)
            half_witness = dict(basis_position=j, half_norm_coordinates=_qvec(hp),
                                nonintegral_pairing_basis_position=k,
                                nonintegral_pairing=None if k is None else _qvec([pair[k]])[0],
                                excluded_from_every_integral_overlattice_containing_basis=k is not None)
            break
    # The supplied frames are retained; conjugate frames are actual producers.
    traces = [dict(coefficient=c, plane=planes[j], conjugate_plane=conjugates[j])
              for j, c in enumerate(z) if c]
    return dict(accepted=True, output_sort=OUTPUT_SORT, automatic_promotions=0,
                receiver=RECEIVER, coefficient_galois=GALOIS,
                retained_basis_planes=planes, conjugate_basis_planes=conjugates,
                integral_intersection_gram=_rows(G), basis_gram_determinant=int(G.det()),
                coefficient_galois_operator=_rows(A), involution_checked=True,
                integral_isometry_checked=True, input_class_coordinates=z,
                conjugate_class_coordinates=list(map(int, sigmaz)),
                norm_class_coordinates=list(map(int, normz)),
                difference_class_coordinates=list(map(int, differencez)),
                actual_cycle_trace_terms=traces,
                fixed_rank=int(P.ncols()), anti_rank=int(Q.ncols()),
                primitive_fixed_basis_columns=_rows(P), primitive_anti_basis_columns=_rows(Q),
                fixed_mod_norm_smith=norm_smith, fixed_mod_norm_order=prod(norm_smith),
                anti_mod_difference_smith=difference_smith,
                anti_mod_difference_order=prod(difference_smith),
                fixed_anti_direct_sum_index=abs(int(P.augment(Q).det())),
                input_class_degree=sum(z), norm_class_degree=int(sum(normz)),
                actual_base_field_trace='For p:X_F4->X_F2 finite etale degree2, p^*p_*[P]=[P]+[sigma P]; a fixed plane has pushforward2[P_F2].',
                hostile_half_split=half_witness,
                source_betti_upper=23,
                source_betti_authority='written smooth-hypersurface middle Betti comparison premise',
                full_numerical_saturation_claimed=False,
                all_invariant_classes_F2_realization_claimed=False,
                characteristic_zero_hodge_comparison=False,
                absolute_frobenius_multiplicity_claimed=False,
                native_benchmark_output=False,
                authority='exact retained plane-lattice involution and cycle trace; written finite-etale and middle-Betti premises',
                guards=['supplied basis choices retained, no quotient by marks',
                        'norm output is actual signed cycle trace, invariant-class descent requires separate orbit-generator proof',
                        'basis lattice may be smaller than the full plane or numerical lattice',
                        'finite characteristic and coefficient Galois retained',
                        'no integral half-norm projector or standing-client output cast'])
