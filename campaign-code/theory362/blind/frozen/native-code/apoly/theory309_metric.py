"""Unimodular spring normal forms with metric and response sidecars.

The chain contraction is integral, not an orthogonal spectral truncation.
CW realization remains the separately constructed Theory308 space; basis
changes and cancellations here do not assert regular-cell collapses.
"""
import hashlib
import json
from functools import lru_cache

import sympy as s

from theory299_transport import serial
from theory305_metric import q
from theory306_refinement import minimal_observed
from theory307_metric import literal_matrix
from theory308_metric import ROOT, integer_matrix, k7_extension


BASELINE = 'fd7af636cec781b0cde058b4a7b7681dde48c351'


def incidence_normal_form(matrix, root=0):
    """Construct W A F=[I_(n-1);0] with an additional zero last column.

Rows must be signed incidence vectors of edges of a connected graph.
F=[e_i for i != root, ones] and W are explicitly integral unimodular.
Parallel edges are allowed; loops/zero rows are not in this contract.
"""
    A = integer_matrix(matrix)
    r, n = A.shape
    if n < 2 or type(root) is not int or not 0 <= root < n:
        raise ValueError('at least two vertices and an in-range integer root required')
    parent, tree = list(range(n)), []

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for i in range(r):
        entries = [(j, A[i, j]) for j in range(n) if A[i, j]]
        if len(entries) != 2 or sorted(v for _, v in entries) != [-1, 1]:
            raise ValueError('each row must be one signed graph edge')
        a, b = (find(j) for j, _ in entries)
        if a != b:
            parent[a] = b
            tree.append(i)
    if len(tree) != n-1:
        raise ValueError('connected incidence graph required')
    vertices = [j for j in range(n) if j != root]
    rest = [i for i in range(r) if i not in tree]
    order = tree+rest
    F = s.eye(n)[:, vertices].row_join(s.ones(n, 1))
    permutation = s.eye(r)[order, :]
    AF = permutation*A*F
    T, N = AF[:n-1, :n-1], AF[n-1:, :n-1]
    Ti = T.inv()
    if any(v.q != 1 for v in Ti):
        raise ValueError('tree minor unexpectedly non-unimodular')
    left = s.diag(Ti, s.eye(r-n+1))
    left[n-1:, :n-1] = -N*Ti
    W = left*permutation
    # Explicit inverse avoids a large generic integer-matrix inversion.
    inverse = s.diag(T, s.eye(r-n+1))
    inverse[n-1:, :n-1] = N
    Q = permutation.T*inverse
    expected = s.zeros(r, n)
    expected[:n-1, :n-1] = s.eye(n-1)
    assert W*A*F == expected and W*Q == s.eye(r)
    assert abs(F.det()) == abs(T.det()) == 1
    return {'domain_basis': F, 'codomain_basis': Q, 'codomain_inverse': W,
            'normal': expected, 'tree_rows': tree, 'root': root,
            'nonroot_vertices': vertices, 'tree_minor_det': int(T.det())}


def spring_normal_form(packet, root=0):
    """Reduce the actual integral extension to I_(n) plus m*sum(port).

Return both unimodular witnesses, the original/transformed metrics, and
an explicit contraction of only the n unit pairs. No metric is discarded.
"""
    A = packet['native'][4]
    n, r = A.cols, A.rows
    graph = incidence_normal_form(A, root)
    vertices, tree = graph['nonroot_vertices'], graph['tree_rows']
    m, port = packet['incidence_degree'], packet['port']
    sigma = int(sum(port))
    # Coordinates: old nonroot facets, scalar y, old fundamental cycle B.
    P = s.zeros(n+1)
    for j, v in enumerate(vertices):
        P[v, j] = 1
    P[n, n-1] = 1
    P[:n, n] = s.ones(n, 1)
    W0 = s.diag(graph['codomain_inverse'], s.eye(3))
    Q0 = s.diag(graph['codomain_basis'], s.eye(3))
    elementary = s.eye(r+3)
    elementary[r+1, r] = -1
    elementary[r+2, r] = m
    for j, v in enumerate(vertices):
        elementary[r+2, j] = -m*port[v]
    # Distinct elementary target rows; inverse is obtained by negation.
    elementary_inverse = 2*s.eye(r+3)-elementary
    order = list(range(n-1))+[r, r+2, r+1]+list(range(n-1, r))
    permutation = s.eye(r+3)[order, :]
    W = permutation*elementary*W0
    Q = Q0*elementary_inverse*permutation.T
    D = W*packet['down']*P
    expected = s.zeros(r+3, n+1)
    expected[:n, :n] = s.eye(n)
    expected[n, n] = m*sigma
    assert D == expected and W*Q == s.eye(r+3)
    lower = packet['lower']*Q
    assert lower[:, :n+2] == s.zeros(lower.rows, n+2)
    assert lower[:, n+2:].rank() == r-n+1
    G = P.T*packet['metric_C4']*P
    H = Q.T*packet['metric_C3']*Q
    K = D.T*H*D
    assert K == P.T*packet['energy']*P
    assert abs(P.det()) == 1 and G.det() == packet['metric_C4'].det()
    # In normal coordinates, h sends each cancelled C3 unit generator to
    # its corresponding C4 unit generator. i*p=I on all uncancelled cells.
    h = s.zeros(n+1, r+3)
    h[:n, :n] = s.eye(n)
    projection4 = s.diag(s.zeros(n), s.ones(1))
    projection3 = s.diag(s.zeros(n), s.eye(r+3-n))
    assert s.eye(n+1)-projection4 == h*D
    assert s.eye(r+3)-projection3 == D*h
    assert lower*D == s.zeros(lower.rows, n+1)
    return {'source_packet': packet, 'graph': graph, 'domain_basis': P,
            'codomain_basis': Q, 'codomain_inverse': W, 'down': D,
            'lower': lower, 'state_metric': G, 'lower_metric': H, 'energy': K,
            'core_degree': m*sigma, 'port_sum': sigma, 'cancelled_pairs': n,
            'homotopy_normal_coordinates': h,
            'projection4': projection4, 'projection3': projection3,
            'automatic_promotions': 0}


def schur_response(K, G, E, retained, parameter):
    """Exact dynamic elimination at a guarded rational parameter.

The eliminated determinant is NOT an invariant hidden-spectrum factor.
The direct term and parameter-dependent effective loads are indispensable.
"""
    K, G, E = map(literal_matrix, (K, G, E))
    if (K.rows != K.cols or G.shape != K.shape or E.rows != K.rows
            or K != K.T or G != G.T or G.is_positive_definite is not True):
        raise ValueError('symmetric energy, positive state metric and compatible loads required')
    if (type(retained) is not list or not retained or len(set(retained)) != len(retained)
            or any(type(i) is not int or not 0 <= i < K.rows for i in retained)):
        raise ValueError('nonempty distinct in-range retained indices required')
    z = q(parameter)
    eliminated = [i for i in range(K.rows) if i not in retained]
    pencil = K+z*G
    C = pencil[eliminated, eliminated]
    if pencil.det() == 0 or C.det() == 0:
        raise ValueError('full and eliminated pencils must both be nonsingular')
    B = pencil[eliminated, retained]
    A = pencil[retained, retained]
    Ec, Eb = E[eliminated, :], E[retained, :]
    inverse = C.inv()
    S = A-B.T*inverse*B
    F = Eb-B.T*inverse*Ec
    direct = Ec.T*inverse*Ec
    answer = direct+F.T*S.inv()*F
    assert answer == E.T*pencil.inv()*E
    assert pencil.det() == C.det()*S.det()
    return {'parameter': z, 'schur': S, 'effective_load': F,
            'direct_response': direct, 'response': answer,
            'eliminated_determinant': C.det(), 'full_determinant': pencil.det()}


def filled_upper_energy(normal, top_weight=1):
    """Correct upper Hodge energy after a unimodular change of C4 basis."""
    w = q(top_weight)
    if w <= 0 or normal['core_degree'] != 0:
        raise ValueError('positive C5 metric and balanced port required')
    n = normal['down'].cols
    b = s.eye(n)[:, -1:]
    G = normal['state_metric']
    upper = G*b*b.T*G/w
    assert normal['down']*b == s.zeros(normal['down'].rows, 1)
    return {'top_boundary': b, 'top_metric': w, 'upper_energy': upper,
            'filled_energy': normal['energy']+upper}


def integral_observed_split(K, G, E):
    """Decide whether the exact observed/hidden orthogonal split is integral.

For a rational subspace W, the G-orthogonal projector is integral iff
Z^n=(W intersect Z^n) direct_sum (W^perp_G intersect Z^n). This concerns
the fixed invariant split, not other nonorthogonal chain reductions.
"""
    K, G, E = map(literal_matrix, (K, G, E))
    packet = minimal_observed(K, G, E)
    U = packet['U']
    projection = U*packet['Go'].inv()*U.T*G
    L = G.inv()*K
    assert projection*projection == projection
    assert projection.T*G == G*projection
    assert projection*L == L*projection
    assert projection*G.inv()*E == G.inv()*E
    witness = next(([i, j, str(projection[i, j])]
                    for i in range(K.rows) for j in range(K.rows)
                    if projection[i, j].q != 1), None)
    return {'projector': projection, 'unimodular_adapted_basis_exists': witness is None,
            'fractional_entry_witness': witness,
            'observed_dimension': packet['minimal_observed_dimension'],
            'hidden_dimension': packet['hidden_dimension']}


def reduce_k7_integer_port(port, incidence_degree=1):
    """Bounded literal-input service; the output is not a spectral truncation.

Accept a 1x20 integer port with entries of absolute value at most 64,
and nonzero integer degree of absolute value at most 64. These are API
budgets, not restrictions on the integral normal-form theorem.
"""
    ell, m = integer_matrix(port), q(incidence_degree)
    if (ell.shape != (1, 20) or any(abs(v) > 64 for v in ell)
            or m.q != 1 or not 1 <= abs(m) <= 64):
        raise ValueError('1x20 integer port and nonzero integer degree, absolute values <=64, required')
    normal = spring_normal_form(k7_extension(port=ell, incidence_degree=m))
    return {'schema': 'Theory309BoundedIntegerPortReduction-v1',
            'port': serial(ell), 'incidence_degree': int(m),
            'port_sum': normal['port_sum'], 'core_degree': normal['core_degree'],
            'core_down': [[str(normal['core_degree'])], ['0']],
            'cancelled_unit_pairs': normal['cancelled_pairs'],
            'H3': normal['source_packet']['H3'], 'H4': normal['source_packet']['H4'],
            'tree_rows': normal['graph']['tree_rows'],
            'unimodular_witness_reconstructed': True,
            'chain_contraction_checked': True,
            'ordinary_spectral_truncation_claimed': False,
            'regular_cell_collapse_claimed': False,
            'guards': ['unit cell metrics in source; dense transformed metrics remain required',
                       'integer core only; full attaching maps remain in pinned source packet',
                       'full determinant, response loads and hidden spectrum are not deleted'],
            'automatic_promotions': 0}


def integer_port_certificate(value):
    """Root-facing closed-schema integer-port service, intentionally small."""
    if (type(value) is not dict
            or set(value) != {'coefficient', 'receiver', 'degree', 'port'}
            or value['coefficient'] != 'Z'
            or value['receiver'] != 'addressed-K7-integral-core'
            or type(value['degree']) is not int or not 1 <= value['degree'] <= 8
            or type(value['port']) is not list or len(value['port']) != 20
            or any(type(v) is not int or abs(v) > 8 for v in value['port'])):
        raise ValueError('exact coefficient/receiver/degree/port fields; Z, addressed-K7-integral-core, degree 1..8 and twenty integers in -8..8 required')
    result = reduce_k7_integer_port([value['port']], value['degree'])
    return {**result, 'schema': 'Theory309IntegerPortCertificate-v1',
            'coefficient': 'Z', 'receiver': value['receiver'],
            'degree': value['degree'], 'port': list(value['port']),
            'source': {'path': 'theory173-k7-incidence-carrier.json',
                       'sha256': '3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011'}}


def _char(K, G):
    return (G.inv()*K).charpoly(s.Symbol('z')).as_expr()


def _summary(normal):
    return {'port_sum': normal['port_sum'], 'core_degree': normal['core_degree'],
            'cancelled_unit_pairs': normal['cancelled_pairs'],
            'domain_basis': serial(normal['domain_basis']),
            'domain_basis_determinant': str(normal['domain_basis'].det()),
            'tree_rows': normal['graph']['tree_rows'],
            'tree_minor_determinant': normal['graph']['tree_minor_det'],
            'normal_nonzero_entries': [[i, j, str(normal['down'][i, j])]
                                      for i in range(normal['down'].rows)
                                      for j in range(normal['down'].cols) if normal['down'][i, j]],
            'state_metric': serial(normal['state_metric']),
            'state_metric_determinant': str(normal['state_metric'].det()),
            'full_chain_contraction_checked': True,
            'metric_congruence_checked': True,
            'C3_basis_sha256': hashlib.sha256(json.dumps(serial(normal['codomain_basis']),
                                                       separators=(',', ':')).encode()).hexdigest(),
            'C3_inverse_sha256': hashlib.sha256(json.dumps(serial(normal['codomain_inverse']),
                                                         separators=(',', ':')).encode()).hexdigest(),
            'homology': {'H3': normal['source_packet']['H3'],
                         'H4': normal['source_packet']['H4']}}


@lru_cache(maxsize=1)
def receipt():
    unit = k7_extension()
    normal = spring_normal_form(unit)
    B = unit['native'][5]
    E = s.diag(B, s.ones(1))
    split = integral_observed_split(unit['energy'], s.eye(21), E)
    assert split['fractional_entry_witness'] == [1, 1, '19/48']
    Eb = normal['domain_basis'].T*E
    z = s.Symbol('z')
    eliminated = normal['energy'][:20, :20]
    eliminated_poly = s.expand(eliminated.charpoly(z).as_expr().subs(z, -z))
    full_poly = s.expand(-_char(normal['energy'], normal['state_metric']).subs(z, -z))
    previous = json.loads((ROOT/'theory307-metric.json').read_text())['native_k7']
    assert str(_char(normal['energy'], normal['state_metric'])) == previous['full_characteristic_polynomial']
    dynamic_schur = s.cancel(full_poly/eliminated_poly)
    numerator, denominator = s.fraction(dynamic_schur)
    common = s.gcd(full_poly, eliminated_poly)
    hidden = s.sympify(previous['old_hidden_characteristic_polynomial']).subs(z, -z)
    assert s.expand(common-hidden) == 0
    probes = []
    for parameter in (1, 3):
        probe = schur_response(normal['energy'], normal['state_metric'], Eb, [20], parameter)
        probes.append({k: serial(v) if isinstance(v, s.MatrixBase) else str(v)
                       for k, v in probe.items()})
    balanced_packet = k7_extension(port=s.eye(20)[:1, :]-s.eye(20)[1:2, :])
    balanced = spring_normal_form(balanced_packet)
    filled = filled_upper_energy(balanced)
    full_b = B.col_join(s.zeros(1, 1))
    filled_original = balanced_packet['energy']+full_b*full_b.T
    assert filled['filled_energy'] == balanced['domain_basis'].T*filled_original*balanced['domain_basis']
    unfilled_char = _char(balanced['energy'], balanced['state_metric'])
    filled_char = _char(filled['filled_energy'], balanced['state_metric'])
    assert s.expand(z*filled_char-(z-20)*unfilled_char) == 0
    unfilled_observer = minimal_observed(balanced_packet['energy'], s.eye(21), E)
    filled_observer = minimal_observed(filled_original, s.eye(21), E)
    assert unfilled_observer['hidden_characteristic_polynomial'] == filled_observer['hidden_characteristic_polynomial']
    balance_probes = []
    for parameter in (1, 3):
        response = E.T*(filled_original+parameter*s.eye(21)).inv()*E
        assert response[0, 0] == s.Rational(20, parameter+20)
        assert response[0, 1] == response[1, 0] == 0
        balance_probes.append({'z': str(parameter), 'filled_response': serial(response)})
    degree2 = spring_normal_form(k7_extension(incidence_degree=2))
    weighted = spring_normal_form(k7_extension(sphere_weights=(1, 1, 4)))
    assert degree2['energy'] == weighted['energy']
    assert degree2['core_degree'] == 2 and weighted['core_degree'] == 1
    pins = ['theory173-k7-incidence-carrier.json', 'theory307-metric.json',
            'theory308-metric.md', 'theory308-metric.json', 'apoly/theory308_metric.py',
            'atlas-deltas/theory308/atlas/manifest.json',
            'atlas-deltas/theory308/grammar-manifest.json']
    return {'schema': 'Theory309UnimodularMetricChainReduction-v1', 'baseline': BASELINE,
            'source_pins': [{'path': p, 'sha256': hashlib.sha256((ROOT/p).read_bytes()).hexdigest()}
                            for p in pins],
            'unit_receiver': _summary(normal),
            'full_spectral_response_bundle': {
                'full_generalized_characteristic_polynomial': str(_char(normal['energy'], normal['state_metric'])),
                'inherited_invariant_hidden_polynomial': previous['old_hidden_characteristic_polynomial'],
                'inherited_ordinary_external_minimum': 11,
                'one_core_coordinate_is_not_an_ordinary_one_state_realization': True,
                'eliminated_block_determinant': str(eliminated_poly),
                'dynamic_schur_scalar': str(dynamic_schur),
                'schur_numerator_degree': int(s.degree(numerator, z)),
                'schur_denominator_degree': int(s.degree(denominator, z)),
                'common_full_eliminated_factor': str(common),
                'common_factor_equals_inherited_hidden_determinant': True,
                'eliminated_determinant_is_not_hidden_factor': True,
                'exact_probes': probes},
            'integral_spectral_split_obstruction': {
                'observed_dimension': split['observed_dimension'],
                'hidden_dimension': split['hidden_dimension'],
                'unimodular_adapted_basis_exists': split['unimodular_adapted_basis_exists'],
                'fractional_projector_entry_zero_based': split['fractional_entry_witness'],
                'projector_denominator_lcm': int(s.ilcm(*(v.q for v in split['projector']))),
                'projector_sha256': hashlib.sha256(json.dumps(serial(split['projector']),
                                                           separators=(',', ':')).encode()).hexdigest(),
                'criterion': 'A rational G-orthogonal splitting is integral-unimodular iff its projector is integral'},
            'balanced_filled': {**_summary(balanced),
                'unfilled_characteristic_polynomial': str(unfilled_char),
                'filled_characteristic_polynomial': str(filled_char),
                'rank_one_eigenvalue_replacement': {'old': 0, 'new': 20},
                'unfilled_observed_dimension': unfilled_observer['minimal_observed_dimension'],
                'filled_observed_dimension': filled_observer['minimal_observed_dimension'],
                'unchanged_hidden_polynomial': str(filled_observer['hidden_characteristic_polynomial']),
                'filled_H3': {'free_rank': 2, 'torsion': []},
                'filled_H4': {'free_rank': 0, 'torsion': []},
                'correct_upper_covariance_checked': True,
                'orthogonal_unimodular_cycle_split_impossible': True,
                'cycle_squared_norm': 20, 'probes': balance_probes},
            'same_gram_distinct_integral_core': {
                'degree_two_core': degree2['core_degree'], 'weighted_unit_core': weighted['core_degree'],
                'identical_transformed_energy_and_state_metric': True,
                'degree_two_H3': degree2['source_packet']['H3'],
                'weighted_unit_H3': weighted['source_packet']['H3']},
            'guards': ['integral chain reduction is not cellular or simple-homotopy collapse',
                       'retain full transformed metrics and original attaching maps',
                       'nonregular CW model; no regular/polyhedral realization inferred',
                       'Schur block must be invertible even if full pencil is regular',
                       'full determinant and invariant hidden factors remain required',
                       'no homotopy inference from matrices or Gram equality'],
            'authority': 'explicit integral reconstruction, written proofs, and exact checks; advisory',
            'formal_verification': False, 'automatic_promotions': 0}


if __name__ == '__main__':
    print(json.dumps(receipt(), sort_keys=True, indent=2))
