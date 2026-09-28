"""Integer row extensions realizing the Theory307 K7 spring energy.

The matrices certify chains and integral homology, not CW realization by
themselves. The separate pinch-map proof is in theory308-metric.md. No atlas
or grammar mutation, implicit promotion, or receipt writing occurs here.
"""
import hashlib
import json
from pathlib import Path

import sympy as s
from sympy.matrices.normalforms import smith_normal_form

from theory305_metric import q
from theory307_metric import literal_matrix
from theory299_transport import serial


ROOT = Path(__file__).resolve().parent.parent
BASELINE = 'bb98b7ce939f06e44336e30786961497075bd31a'
CARRIER_SHA256 = '3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011'


def integer_matrix(value):
    result = literal_matrix(value)
    if any(v.q != 1 for v in result):
        raise ValueError('integer attaching degrees required')
    return result


def row_extension(lower, down, R, S):
    """Build d'=[d,0], A'=[[A,0],[R,S]] with checked integer d'A'=0.

This is a chain constructor, not a CW realization oracle. S may have no
columns; use an explicitly shaped SymPy matrix for an empty dimension.
"""
    d, A, R, S = map(integer_matrix, (lower, down, R, S))
    if d.cols != A.rows or R.cols != A.cols or S.rows != R.rows:
        raise ValueError('compatible adjacent-chain and extension dimensions required')
    if d*A != s.zeros(d.rows, A.cols):
        raise ValueError('old adjacent boundaries must compose to zero')
    D = A.row_join(s.zeros(A.rows, S.cols)).col_join(R.row_join(S))
    lower_new = d.row_join(s.zeros(d.rows, R.rows))
    assert lower_new*D == s.zeros(d.rows, D.cols)
    return {'lower': lower_new, 'down': D, 'R': R, 'S': S,
            'automatic_promotions': 0}


def smith_invariants(matrix):
    normal = smith_normal_form(integer_matrix(matrix), domain=s.ZZ)
    diagonal = [abs(int(normal[i, i])) for i in range(min(normal.shape)) if normal[i, i]]
    return {'rank': len(diagonal), 'nonzero_diagonal': diagonal,
            'torsion': [v for v in diagonal if v != 1]}


def load_native():
    path = ROOT/'theory173-k7-incidence-carrier.json'
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != CARRIER_SHA256:
        raise ValueError('the addressed native carrier changed; reopen the pinned receipt')
    carrier = json.loads(raw)
    matrices = {int(k): s.SparseMatrix(v['rows'], v['columns'],
                       {(i, j): x for i, j, x in v['entries']})
                for k, v in carrier['boundary_matrices'].items()}
    assert matrices[4].shape == (120, 20)
    assert matrices[5] == s.ones(20, 1)
    return matrices, {'path': path.name, 'sha256': digest}


def k7_extension(port=None, incidence_degree=1, sphere_weights=(1, 1, 1)):
    """Two scalar-degree-one spheres and one weighted spring sphere.

port is an integer 1x20 row. The final attaching row is m*[port,-1].
Positive rational weights change the metric, never the attaching degrees.
The degree m must be nonzero; signs are orientation choices.
"""
    matrices, source = load_native()
    A, B, d3 = matrices[4], matrices[5], matrices[3]
    port = s.eye(20)[:1, :] if port is None else integer_matrix(port)
    m = q(incidence_degree)
    if m.q != 1 or m == 0 or port.shape != (1, 20):
        raise ValueError('nonzero integer degree and a 1x20 integer port required')
    if type(sphere_weights) not in (tuple, list) or len(sphere_weights) != 3:
        raise ValueError('exactly three positive rational sphere weights required')
    weights = tuple(q(w) for w in sphere_weights)
    if any(w <= 0 for w in weights):
        raise ValueError('positive sphere metrics required')
    R = s.zeros(2, 20).col_join(m*port)
    S = s.Matrix([1, 1, -m])
    extension = row_extension(d3, A, R, S)
    D = extension['down']
    G3 = s.diag(s.eye(120), *weights)
    K = D.T*G3*D
    v = port.T.col_join(s.Matrix([-1]))
    expected = s.diag(A.T*A, s.Matrix([[weights[0]+weights[1]]]))
    expected += weights[2]*m*m*v*v.T
    assert K == expected
    lifted_B = B.col_join(s.zeros(1, 1))
    residual = D*lifted_B
    invariants = smith_invariants(D)
    # d3 has rank101; this is reconstructed in receipt() and the tests.
    H3 = {'free_rank': D.rows-101-invariants['rank'], 'torsion': invariants['torsion']}
    H4 = {'free_rank': D.cols-invariants['rank'], 'torsion': []}
    return {**extension, 'native': matrices, 'source': source, 'port': port,
            'incidence_degree': int(m), 'sphere_weights': weights,
            'metric_C3': G3, 'metric_C4': s.eye(21), 'energy': K,
            'lifted_B': lifted_B, 'B_boundary': residual,
            'top_cycle_survives': residual == s.zeros(D.rows, 1),
            'smith': invariants, 'H3': H3, 'H4': H4}


def homology_summary(packet):
    return {'shape_d4': list(packet['down'].shape),
            'shape_d3': list(packet['lower'].shape),
            'incidence_degree': packet['incidence_degree'],
            'sphere_weights': [str(w) for w in packet['sphere_weights']],
            'port': serial(packet['port']), 'smith_d4': packet['smith'],
            'H3_unfilled': packet['H3'], 'H4_unfilled': packet['H4'],
            'B_boundary_new_sphere_coordinates': serial(packet['B_boundary'][-3:, :]),
            'top_cycle_survives': packet['top_cycle_survives'],
            'd3_d4_zero': True, 'automatic_promotions': 0}


def receipt():
    unit = k7_extension()
    matrices = unit['native']
    assert all(matrices[k]*matrices[k+1] == s.zeros(matrices[k].rows, matrices[k+1].cols)
               for k in range(1, 5))
    smith3 = smith_invariants(matrices[3])
    smith4 = smith_invariants(matrices[4])
    assert smith3['rank'] == 101 and smith4['rank'] == 19
    assert smith3['torsion'] == smith4['torsion'] == []
    assert unit['H3'] == {'free_rank': 1, 'torsion': []}
    assert unit['H4'] == {'free_rank': 0, 'torsion': []}
    # Unit Smith data for A and d3 imply ker(d3)=im(A) over Z, not just Q.
    assert 120-smith3['rank'] == smith4['rank']
    previous = json.loads((ROOT/'theory307-metric.json').read_text())['native_k7']
    z = s.Symbol('z')
    full_char = str(unit['energy'].charpoly(z).as_expr())
    assert full_char == previous['full_characteristic_polynomial']
    E = s.diag(matrices[5], s.ones(1, 1))
    probes = []
    for old in previous['probes']:
        parameter = q(old['z'])
        pencil = unit['energy']+parameter*s.eye(21)
        response = E.T*pencil.inv()*E
        assert serial(response) == old['external_transfer']
        probes.append({'z': str(parameter), 'external_transfer': serial(response),
                       'equals_theory307': True, 'full_determinant': str(pencil.det())})
    weighted = k7_extension(sphere_weights=(1, 1, 4))
    degree_two = k7_extension(incidence_degree=2)
    assert weighted['energy'] == degree_two['energy']
    assert weighted['H3'] == {'free_rank': 1, 'torsion': []}
    assert degree_two['H3'] == {'free_rank': 1, 'torsion': [2]}
    balanced = k7_extension(port=s.eye(20)[:1, :]-s.eye(20)[1:2, :])
    assert balanced['top_cycle_survives']
    assert balanced['H3'] == {'free_rank': 2, 'torsion': []}
    assert balanced['H4'] == {'free_rank': 1, 'torsion': []}
    pins = ['theory173-k7-incidence-carrier.json', 'theory173-k7-smith-panel.json',
            'theory307-metric.md', 'theory307-metric.json', 'apoly/theory307_metric.py',
            'atlas-deltas/theory307/atlas/manifest.json',
            'atlas-deltas/theory307/grammar-manifest.json']
    return {'schema': 'Theory308IntegerCWMetricRowExtension-v1', 'baseline': BASELINE,
            'source_pins': [{'path': p, 'sha256': hashlib.sha256((ROOT/p).read_bytes()).hexdigest()}
                            for p in pins],
            'native_source': unit['source'],
            'native_checks': {'all_original_boundary_squares_zero': True,
                              'rank_d3': smith3['rank'], 'rank_d4': smith4['rank'],
                              'd3_and_d4_smith_torsion': [], 'ker_d3_equals_image_d4_over_Z': True},
            'unit_extension': {**homology_summary(unit),
                               'all_extended_boundary_squares_zero': True,
                               'd5_must_be_zero': True,
                               'old_B_has_no_lift_with_any_scalar_coordinate': True,
                               'CW_realization': 'explicit pinch-map construction in companion proof',
                               'CW_homotopy_type': 'S^3; derived from 2-connectedness and integral homology',
                               'regular_polyhedral_realization_claimed': False,
                               'native_K7_homology_preserved': False},
            'spectrum_comparison': {'energy_equals_theory307': True,
                                    'full_characteristic_polynomial': full_char,
                                    'determinant_energy': str(unit['energy'].det()),
                                    'degree4_harmonic_dimension': 0,
                                    'old_hidden_factor_retained': previous['old_hidden_characteristic_polynomial'],
                                    'observed_dimensions': previous['dimensions'], 'probes': probes},
            'same_energy_different_torsion': {'weighted_unit_incidence': homology_summary(weighted),
                                            'unweighted_degree_two': homology_summary(degree_two),
                                            'exact_same_energy': True,
                                            'integral_homotopy_equivalence_impossible': True},
            'balanced_port_control': {**homology_summary(balanced),
                                     'lifted_d5_d4_zero': True,
                                     'CW_top_attaching_map_exists': 'relative Hurewicz proof in companion document',
                                     'filled_H4': {'free_rank': 0, 'torsion': []},
                                     'filled_H3': balanced['H3']},
            'guards': ['integer attaching degrees', 'positive rational cell metrics',
                       'unfilled original K7; original 5-cell cannot be retained for e0 spring',
                       'CW not regular polyhedral', 'Gram equality is not chain or homotopy equivalence',
                       'negative or zero spring weight not a positive cell metric'],
            'authority': 'exact integer computations plus written CW proof, advisory for main-agent adjudication',
            'formal_verification': False, 'automatic_promotions': 0}


if __name__ == '__main__':
    print(json.dumps(receipt(), sort_keys=True, indent=2))
