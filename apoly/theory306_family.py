"""Exact Chern/excess intersection certificates for the native quartic wall.

No smoothness of the component cycles is assumed.  The accompanying proof
establishes the regular embeddings and the excess bundle on their common
surface before these Chern computations are used.
"""
from fractions import Fraction


def chern_ratio(numerator, denominator, bound):
    if (type(bound) is not int or bound < 0 or
            any(type(d) is not int or d <= 0 for d in (*numerator, *denominator))):
        raise ValueError('positive literal degrees and a nonnegative bound required')
    out = [1] + [0] * bound
    for degree in numerator:
        for k in range(bound, 0, -1):
            out[k] += degree * out[k - 1]
    for degree in denominator:
        for k in range(1, bound + 1):
            out[k] -= degree * out[k - 1]
    return out


def determinant(rows):
    n = len(rows)
    if any(len(row) != n for row in rows):
        raise ValueError('square matrix required')
    a = [[Fraction(v) for v in row] for row in rows]
    out = Fraction(1)
    for j in range(n):
        p = next((k for k in range(j, n) if a[k][j]), None)
        if p is None:
            return Fraction(0)
        if p != j:
            a[j], a[p] = a[p], a[j]
            out = -out
        pivot = a[j][j]
        out *= pivot
        for k in range(j + 1, n):
            ratio = a[k][j] / pivot
            for c in range(j + 1, n):
                a[k][c] -= ratio * a[j][c]
    return out


def gram(count, ambient=False):
    if type(count) is not int or count not in range(1, 9) or type(ambient) is not bool:
        raise ValueError('between one and eight addressed components required')
    rows = [[-1984 if i == j else 320 for j in range(count)] for i in range(count)]
    return ([[8] + [16] * count] + [[16] + row for row in rows]) if ambient else rows


def checks():
    from theory257_adjudication import ROOT, file_sha
    normal = chern_ratio((2, 2, 4, 1), (8,), 3)
    excess = chern_ratio((2, 2, 4), (8,), 2)
    family = chern_ratio((2, 2, 4, 4), (8,), 3)
    assert normal == [1, 1, 20, -124]
    assert excess == [1, 0, 20]
    assert 16 * normal[3] == -1984 and 16 * excess[2] == 320
    assert 64 * family[3] == -4096
    four = gram(4)
    assert sum(map(sum, four)) == -4096
    eight = gram(8)
    assert sum(map(sum, eight)) == 16 ** 2 * 8
    assert all(sum(row) == 256 for row in eight)
    assert determinant(eight) == 256 * (-2304) ** 7
    assert abs(determinant(gram(7, True))) == 2304 ** 7
    assert determinant(gram(8, True)) == 0
    assert abs(determinant(gram(4, True))) == 2 ** 34 * 3 ** 8
    primitive_seven = [[value - 32 for value in row] for row in gram(7)]
    assert abs(determinant(primitive_seven)) == 288 * 2304 ** 6
    assert 8 * abs(determinant(primitive_seven)) == abs(determinant(gram(7, True)))
    # z_j has the same pairings with h^3 and C as C/4, but a NONZERO
    # orthogonal residual. Equal degrees or these two pairings are not equality.
    component_family = -1984 + 3 * 320
    residual_square = Fraction(-1984) - component_family / Fraction(2) - Fraction(4096, 16)
    assert residual_square == -1728
    return {
        'schema': 'Theory306NativeComponentIntersection-v1',
        'baseline': '7167b0488ef73250facf822c724368dd04055ffe',
        'sources': [{'path': path, 'sha256': file_sha(ROOT / path)}
                    for path in ('theory305-family.md', 'theory305-family.json', 'theory303-geometry.md')],
        'producer': {'path': 'apoly/theory306_family.py', 'sha256': file_sha(ROOT / 'apoly/theory306_family.py')},
        'authority': 'receiver-local regular-embedding and excess proof with exact rational Chern checks',
        'automatic_promotions': 0,
        'receiver': 'smooth complex Fermat octic sixfold X in P7',
        'coefficient_field': 'C with fixed a^4=2 and eta=exp(pi*i/8)',
        'component_equations': ['q1', 'q2', 'Q1-i*Q2', 'x_(1,3)-lambda*x_(2,3)'],
        'original_four_roots': 'lambda^4=-i',
        'native_eight_roots': 'lambda^8=-1',
        'component_degree': 16,
        'common_surface_degree': 16,
        'normal_chern_coefficients_through_degree3': normal,
        'excess_chern_coefficients_through_degree2': excess,
        'self_intersection': -1984,
        'distinct_intersection': 320,
        'four_component_gram': four,
        'family_self_intersection': -4096,
        'component_pairing_with_family': component_family,
        'component_minus_quarter_family_square': str(residual_square),
        'ambient_and_original_four_rank': 5,
        'ambient_and_original_four_discriminant_absolute': str(2 ** 34 * 3 ** 8),
        'eight_component_gram': eight,
        'eight_component_rank': 8,
        'eight_component_signature': [1, 7],
        'integral_Chow_relation': 'sum_(lambda^8=-1) [Z_lambda] = 16*h^3',
        'component_span_index_after_adding_h3': 16,
        'h3_and_seven_components_discriminant_absolute': str(2304 ** 7),
        'primitive_component_gram_rule': '-2304*I_8+288*J_8 for Z_lambda-2*h^3',
        'primitive_rank': 7,
        'primitive_basis_gram': primitive_seven,
        'primitive_discriminant_absolute': str(288 * 2304 ** 6),
        'primitive_lattice_identification': 'negative 2304 times the standard A7 dual weight-lattice form',
        'ambient_plus_primitive_orthogonal_direct_sum': True,
        'quarter_family_equality_disproved': True,
        'component_in_Q_span_of_h3_and_family': False,
        'full_preexisting_sixfold_lattice_membership_decided': False,
        'ambient_integral_saturation_proved': False,
        'surface_NS_lattice_enlargement_claimed': False,
        'hostile_controls': {
            'component_smoothness_used': False,
            'proper_intersection_assumed': False,
            'equal_degree_implies_equal_class': False,
            'pairing_with_two_old_classes_implies_equal_class': False,
            'eight_components_plus_h3_independent': False,
        },
    }


if __name__ == '__main__':
    import json
    print(json.dumps(checks(), sort_keys=True, indent=2))
