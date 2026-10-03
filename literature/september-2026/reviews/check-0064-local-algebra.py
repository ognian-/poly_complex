"""Finite rational controls for two source mechanisms; no global theorem audit."""
from fractions import Fraction as F
import json

cyclic_coefficients = {str(t): 1 + 2 * t for t in (F(0), F(-1, 2), F(1))}
natural_coefficients = {str(t): 1 - t for t in (F(0), F(-1, 2), F(1))}
assert cyclic_coefficients['-1/2'] == 0
assert natural_coefficients['1'] == 0
assert natural_coefficients['-1/2'] != 0
gram_before = F(3, 5)
gram_after_one_sign_flip = -gram_before
assert gram_before != gram_after_one_sign_flip


def solve_bulk(q):
    v = (F(17) - 7 * q) / 5
    u = (F(13) - 3 * v) / 2
    return u, v


def residual(q):
    return q + 11 * solve_bulk(q)[0] - 19


schur = F(241, 10)
for q in (F(0), F(1), F(-2), F(3, 7)):
    assert residual(q) - residual(F(0)) == schur * q
# Printed uniform 3D stencil: six axis weights 2, twelve face-diagonal weights 1.
lap3_x2 = 2 * (2 + 4)
lap2_x2 = 2 * 2
assert lap3_x2 == 12 and lap2_x2 == 4
assert lap3_x2 != 2 and lap2_x2 != 2
# Printed one-sided stencil on x^5 at x=0, h=1 and outward derivative zero.
normal_x5 = F(6) - F(3, 2) * 2**5 + F(2, 9) * 3**5
assert normal_x5 == 12
print(json.dumps({
    'schema': 'SeptemberFiniteLocalControls-v1',
    'automatic_promotions': 0,
    'native_atlas_checker_count': 0,
    '2609.16457v1': {
        'heisenberg_cyclic_coefficients': {k: str(v) for k, v in cyclic_coefficients.items()},
        'heisenberg_natural_coefficients': {k: str(v) for k, v in natural_coefficients.items()},
        'equal_norm_weights': [[1, 0], ['3/5', '4/5']],
        'one_sign_flip_gram_before': '3/5',
        'one_sign_flip_gram_after': '-3/5',
        'result': 'Different complements realize the two identities; equal norms alone do not permit every signed weight permutation.'},
    '2609.16478v1': {
        'consistent_algebraic_schur': '241/10',
        'affine_residual_test': 'PASS for four rational q values',
        'printed_3D_L_x_squared': 12,
        'printed_2D_L_x_squared': 4,
        'actual_Delta_x_squared': 2,
        'printed_normal_stencil_x_fifth': '12 h^3',
        'result': 'Generic Schur action survives with consistent signs; displayed stencils need normalization/order reconstruction.'},
    'non_claims': ['No independent classification of cyclic nilmanifolds',
                   'No global PDE convergence or complexity proof',
                   'No numerical experiments reproduced',
                   'No atlas constructor instantiated']}, sort_keys=True, indent=2))
