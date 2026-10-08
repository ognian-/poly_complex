"""Native shared-factor approximation on the actual compact product.

The exact image criterion is proved in theory335-uniform.md. Finite observations
are companions to the displayed entire section formulas, not generic tests of
continuity, all-space surjectivity, or an arbitrary quotient denominator.
"""
from argparse import ArgumentParser
from copy import deepcopy
import json
from pathlib import Path
import theory329_completion as old
import theory330_completion as arithmetic
import theory334_uniform as inherited

BASELINE = '356588eb99e2352a48da994fb4ac23d5d40635b0'
SCHEMA = 'Theory335SupportApproximationInput-v1'


def fixture(mode='shared-factor-lift'):
    p = {'schema': SCHEMA, 'baseline': BASELINE, 'mode': mode,
         'receiver': 'ordinary-uniform-weak-comparison-image-with-actual-sections',
         'parameter': 'T=(omega+1)^omega;compact-profinite-metrizable',
         'coefficient': 'A=F_ell[[x]];D=direct-sum-inner-K/A',
         'site': 'complex-topological-C/(Z+iZ);same-point-0-skyscraper',
         'category': 'ordinary-abstract-A-section-modules',
         'topologies': 'D_u-global-discrete;D_w-coordinate-discrete;W_w-product-subspace',
         'degree_convention': 'Roos-cochain-degrees-zero-one',
         'formula_authority': 'entered-entire-native-formula;not-finite-sampling-of-unknown-rows',
         'ell': 3, 'principal_part': [[-2, 1], [-1, 2]]}
    if mode in ('shared-factor-lift', 'representative-change'):
        p.update(shared_coordinate=0,
                 product_point={'prefix': [3, 5], 'tail': {'kind': 'infinity'}},
                 outer_probes=[0, 1, 2, 3, 5])
        if mode == 'representative-change':
            p.update(diagonal_coordinate=1,
                     finite_weak_correction=[{'outer': 1, 'value': [{'copy_index': 2, 'terms': [[-1, 1]]}]}])
        return p
    if mode == 'independent-obstruction':
        return {**p, 'uniform_inner_bounds': {'prefix': [1, 4], 'tail_slope': 1, 'tail_shift': 2},
                'uniform_row_at_witness': [{'copy_index': 0, 'terms': [[-1, 1]]}],
                'diagonal_at_escape_point': [{'copy_index': 2, 'terms': [[-1, 1]]}],
                'weak_outer_support_bound': 3}
    raise ValueError('named shared-factor-lift, representative-change or independent-obstruction mode required')


def _guard(packet):
    if type(packet) is not dict or type(packet.get('mode')) is not str:
        raise ValueError('literal support approximation packet required')
    expected = fixture(packet['mode'])
    if set(packet) != set(expected):
        raise ValueError('exact receiver-local keys required')
    for key, value in expected.items():
        if type(value) is str and (type(packet[key]) is not str or packet[key] != value):
            raise ValueError('category, topology, axes, site and native formula guards required')
    return old.prime(packet['ell'])


def _principal(value, ell):
    rows = arithmetic._rows([{'copy_index': 0, 'terms': value}], ell, negative=True)
    if not rows:
        raise ValueError('nonzero principal part required')
    return rows[0]['terms']


def _probes(values):
    if type(values) is not list or not 1 <= len(values) <= 16:
        raise ValueError('bounded nonempty outer probes required')
    result = [old.integer(r, 0, 32) for r in values]
    if len(set(result)) != len(result):
        raise ValueError('distinct probes required')
    return result


def shared_values(d, n, r):
    """Values of actual entire formulas q,u,w at a point; generated indices unbounded."""
    if type(r) is not int or r < 0:
        raise ValueError('nonnegative outer coordinate required')
    if n == 'infinity' and type(n) is str:
        return [], [], []
    if type(n) is not int or n < 0:
        raise ValueError('finite nonnegative shared coordinate or infinity required')
    q = inherited.q_value(d, n+r)
    return q, deepcopy(q) if n <= r else [], deepcopy(q) if r < n else []


def _finite_correction(value, ell):
    if type(value) is not list or len(value) > 8:
        raise ValueError('bounded finite outer correction required')
    result = {}
    for row in value:
        if type(row) is not dict or set(row) != {'outer', 'value'}:
            raise ValueError('literal addressed weak correction required')
        r = old.integer(row['outer'], 0, 32)
        if r in result:
            raise ValueError('duplicate outer correction')
        result[r] = arithmetic._rows(row['value'], ell, negative=True)
    return result


def _lift(packet, ell, d):
    s = old.integer(packet['shared_coordinate'], 0, 8)
    point = inherited.read_point(packet['product_point'])
    n = inherited.point_coordinate(point, s)
    c, finite = [], {}
    if packet['mode'] == 'representative-change':
        z = old.integer(packet['diagonal_coordinate'], 0, 8)
        c = inherited.q_value(d, inherited.point_coordinate(point, z))
        finite = _finite_correction(packet['finite_weak_correction'], ell)
    rows = []
    for r in _probes(packet['outer_probes']):
        q, u, w = shared_values(d, n, r)
        qprime = arithmetic._add(arithmetic._add(q, finite.get(r, []), ell), c, ell)
        residue = arithmetic._add(w, finite.get(r, []), ell)
        rebuilt = arithmetic._add(arithmetic._add(u, residue, ell), c, ell)
        projected_c = [deepcopy(v) for v in c if v['copy_index'] <= r]
        absorbed_u = arithmetic._add(u, projected_c, ell)
        absorbed_w = arithmetic._add(residue, arithmetic._add(c, projected_c, ell, -1), ell)
        if (qprime != rebuilt or qprime != arithmetic._add(absorbed_u, absorbed_w, ell)
                or any(v['copy_index'] > 2*r for v in absorbed_u)):
            raise ArithmeticError('native lift decomposition or uniform support bound failed')
        rows.append({'outer': r, 'shared_parameter': n, 'uniform_inner_bound': 2*r,
                     'q': q, 'representative': qprime, 'u': u, 'weak_residual': residue,
                     'weak_diagonal': deepcopy(c), 'absorbed_uniform_lift': absorbed_u,
                     'absorbed_weak_residual': absorbed_w,
                     'uniform_lift_difference': projected_c, 'identity_verified': True})
    outer_bound = max(n-1 if type(n) is int else -1, max(finite, default=-1))
    absorbed_bound = max(outer_bound, max((v['copy_index']-1 for v in c), default=-1))
    return {'actual_common_factor': f'pi:T->omega+1, pi(t)=t_{s}',
            'entire_weak_rows': 'q_r(t)=e_(pi(t)+r)d for finite pi(t);0 at infinity',
            'entire_uniform_lift': 'u_r=q_r if pi(t)<=r;0 otherwise; u_r=P_(2r)q_r',
            'entire_weak_residual': 'w_r=q_r if r<pi(t)<infinity;0 otherwise',
            'u_r_global_discrete_continuity': 'finite clopen partition 0,...,r,tail; actual finite image',
            'w_pointwise_finite_outer_support': True, 'point_outer_support_bound': outer_bound,
            'absorbed_point_outer_support_bound': absorbed_bound,
            'point_checks': rows, 'uncountable_compact_parameter': True,
            'base_Hw_class_nonzero': True,
            'nonzero_class_witness': 'pi(t)=0; q_r=e_r*d is never eventually a fixed finite inner value',
            'representative_changed': packet['mode'] == 'representative-change',
            'native_image_producer': True, 'arbitrary_compact_comparison_onto': False,
            'criterion': 'exists finite b_r: at each t, support(q_r(t))<=b_r eventually in r',
            'diagonal_absorption': 'Delta(c)=S(c)+w_c; S(c)_r=P_r c in Xu; w_c,r=(1-P_r)c in Ww',
            'alternate_lift_difference_nonzero_in_Hu': packet['mode']=='representative-change',
            'alternate_difference_authority': 'full written nonuniform-c eventual-value kernel proof,not point probes',
            'criterion_authority': 'written all-compact image theorem; only named formulas executed',
            'finite_checks_establish_generic_continuity': False}


def _independent(packet, ell, d):
    bounds = inherited.read_bounds(packet['uniform_inner_bounds'])
    u = arithmetic._rows(packet['uniform_row_at_witness'], ell, negative=True)
    c = arithmetic._rows(packet['diagonal_at_escape_point'], ell, negative=True)
    B = old.integer(packet['weak_outer_support_bound'], 0, 64)
    J = max((v['copy_index'] for v in c), default=-1)
    r = max(B+1, J+1, len(bounds['prefix']))
    b = inherited.bound_at(bounds, r)
    t = inherited.escape_point_coordinate(bounds, r)
    j = t+r
    if any(v['copy_index'] > b for v in u):
        raise ValueError('entered uniform row exceeds supplied bound')
    q = inherited.q_value(d, j)
    residual = arithmetic._add(arithmetic._add(q, u, ell, -1), c, ell, -1)
    if not (j>b and j>J and r>B) or next(v['terms'] for v in residual if v['copy_index']==j) != d:
        raise ArithmeticError('independent-coordinate obstruction failed')
    return {'entire_independent_rows': 'q_r(t)=e_(t_r+r)d when finite;0 otherwise',
            'one_infinite_parameter_point': 't_r=1+max(b_r,r) for all r',
            'outer': r, 'inner': j, 'parameter_coordinate': t, 'uniform_bound': b,
            'diagonal_inner_bound': J, 'weak_outer_bound': B,
            'q': q, 'u': u, 'c': c, 'residual': residual,
            'native_image_producer': False, 'nonimage_authority': 'full compact support escape proof;not finite probe',
            'common_countable_factor_supplied': False,
            'finite_prefix_proves_nonimage': False}


def analyze(packet):
    ell = _guard(packet)
    d = _principal(packet['principal_part'], ell)
    result = _independent(packet, ell, d) if packet['mode'] == 'independent-obstruction' else _lift(packet, ell, d)
    return {'schema': 'Theory335SupportApproximationReceipt-v1', 'input': deepcopy(packet),
            'result': result, 'automatic_promotions': 0,
            'ordinary_A_module_only': True, 'solid_or_perfectoid_comparison_supplied': False}


def receive_packet(packet):
    return analyze(packet)


def certificate():
    return {'schema': 'Theory335SupportApproximationEvidence-v1',
            'families': {mode: analyze(fixture(mode)) for mode in
                         ('shared-factor-lift', 'representative-change', 'independent-obstruction')},
            'automatic_promotions': 0}


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--output')
    args = parser.parse_args()
    encoded = json.dumps(certificate(), indent=2, sort_keys=True) + '\n'
    if args.output:
        Path(args.output).write_text(encoded)
    else:
        print(encoded, end='')
