"""Portable integral spectral gluing with ambient discriminant correction.

Sage exact constructor; finite bounds are executable budgets, not theorem bounds.
No atlas mutation or automatic promotion. Run in the direct Sage host.
"""
import base64
import hashlib
import json
import zlib

from theory257_adjudication import ROOT, file_sha
from theory310_metric import lattice_split, native_receiver


BASELINE = 'c07f455c2de5c5134b34cfaa85930a87b0232fbb'
DESIGN_SHA = '29f7f35dde65333bd9eb8e7614776d62c968f9226ad9883ec61e1bd87b65d4fd'


def packed(value):
    """Preserve empty component dimensions as well as ordinary matrices."""
    raw = json.dumps([list(map(int, row)) for row in value.rows()], separators=(',', ':')).encode()
    return dict(encoding='zlib+base64 canonical JSON integer rows',
                rows=int(value.nrows()), columns=int(value.ncols()),
                sha256=hashlib.sha256(raw).hexdigest(),
                data=base64.b64encode(zlib.compress(raw, 9)).decode())


def integral_gluing(K, G, E):
    """Keep H=Lambda/M, Hperp=Lambda*/M and Hperp/H=D(Lambda).

The integral positive metric need not be unimodular. K is rational symmetric;
E must consist of integer dual loads. Primitive bases and all native maps are
retained. Coordinates of an integer dual load are Finv*Ginv*ell, NOT Finv*ell.
"""
    from sage.all import ZZ, QQ, matrix
    from theory307_integral import require_exact_rational_matrix
    for label, value in (('metric', G), ('loads', E)):
        require_exact_rational_matrix(value, label)
        if any(entry not in ZZ for entry in value.list()):
            raise ValueError('integral metric and integral dual loads required')
    data = lattice_split(K, G, E)
    F, C, G = data['F'], data['Finv'], data['G']
    n, r = F.nrows(), data['observed_rank']
    Q = data['Gsplit']
    Ginv = G.inverse()
    B = C * Ginv
    # Complete lattice bases, not just abstract discriminant orders.
    assert C.transpose() * Q * C == G
    assert C.transpose() * Q * B == matrix.identity(QQ, n)
    assert B.transpose() * Q * B == Ginv
    assert Q * B == F.transpose()
    assert B.inverse() == G * F
    ambient_D, ambient_U, ambient_V = matrix(ZZ, G).smith_form()
    assert ambient_U * G * ambient_V == ambient_D
    assert abs(ambient_U.det()) == abs(ambient_V.det()) == 1
    ambient_order = int(G.det())
    component_order = int(Q.det())
    h_order = data['index']
    assert component_order == h_order ** 2 * ambient_order
    data.update(ambient_dual_split_basis=B, ambient_smith_D=ambient_D,
                ambient_smith_U=ambient_U, ambient_smith_V=ambient_V,
                ambient_order=ambient_order,
                ambient_factors=[int(a) for a in ambient_D.diagonal() if a != 1],
                component_order=component_order,
                annihilator_order=h_order * ambient_order)
    return data


def hidden_rank(data, ports):
    """One exact joint Krylov query; dual ports are raised using the metric."""
    from sage.all import QQ, matrix
    n, r = data['F'].nrows(), data['observed_rank']
    h = n-r
    if not ports or not h:
        return 0
    loads = matrix(QQ, n, len(ports), lambda i, j: ports[j][i])
    coords = (data['ambient_dual_split_basis'] * loads)[r:, :]
    Gh, Kh = data['Gsplit'][r:, r:], data['Ksplit'][r:, r:]
    L = Gh.inverse() * Kh
    krylov, block = matrix(QQ, h, 0), coords
    for _ in range(h):
        krylov = krylov.augment(block)
        block = L * block
    return int(krylov.rank())


def dual_port(data, port):
    from sage.all import ZZ, QQ, vector
    n, r = data['F'].nrows(), data['observed_rank']
    if (type(port) is not list or len(port) != n
            or any(type(x) is not int or abs(x) > 8 for x in port)):
        raise ValueError('literal integer dual port in -8..8 of the receiver dimension required')
    ell = vector(QQ, port)
    dual = data['F'].transpose() * ell
    raised = data['G'].inverse() * ell
    coords = data['ambient_dual_split_basis'] * ell
    assert data['Gsplit'] * coords == dual
    assert data['F'] * coords == raised
    in_native = all(x in ZZ for x in raised)
    return dict(port=port, split_dual_load=list(map(str, dual)),
                metric_raised_native_state=list(map(str, raised)),
                metric_raised_split_state=list(map(str, coords)),
                observed_state_coordinates=list(map(str, coords[:r])),
                hidden_state_coordinates=list(map(str, coords[r:])),
                native_integral_state=in_native,
                ambient_discriminant_class_zero=in_native,
                native_gluing_label_applicable=in_native,
                hidden_dimensions_opened=hidden_rank(data, [port]))


def serialize_receiver(data):
    from sage.all import lcm

    def rational_packet(value):
        denominator = int(lcm(x.denominator() for x in value.list())) if value.list() else 1
        return dict(denominator=denominator, numerator=packed(denominator*value))

    r = data['observed_rank']
    hidden_operator = data['Gsplit'][r:, r:].inverse() * data['Ksplit'][r:, r:]
    integer_keys = ['F', 'observed', 'hidden', 'observed_integer_left_inverse',
                    'hidden_integer_left_inverse', 'smith_D', 'smith_U', 'smith_V',
                    'native_glue_lifts', 'ambient_smith_D', 'ambient_smith_U',
                    'ambient_smith_V']
    rational_keys = ['K', 'G', 'E', 'Finv', 'Gsplit', 'Ksplit', 'Esplit',
                     'projector', 'split_glue', 'ambient_dual_split_basis']
    return dict(
        dimension=data['F'].nrows(), observed_rank=r, hidden_rank=data['hidden_rank'],
        gluing_index=data['index'], gluing_exponent=data['exponent'],
        gluing_factors=data['invariant_factors'],
        ambient_discriminant_order=data['ambient_order'],
        ambient_discriminant_factors=data['ambient_factors'],
        component_discriminant_order=data['component_order'],
        observed_discriminant_order=str(data['Gsplit'][:r, :r].det()),
        hidden_discriminant_order=str(data['Gsplit'][r:, r:].det()),
        annihilator_order=data['annihilator_order'],
        hidden_characteristic_polynomial=str(hidden_operator.charpoly('z')),
        hidden_minimal_polynomial=str(hidden_operator.minimal_polynomial()),
        hidden_minimal_polynomial_degree=int(hidden_operator.minimal_polynomial().degree()),
        matrices={**{key: packed(data[key]) for key in integer_keys},
                  **{key: rational_packet(data[key]) for key in rational_keys}})


def receivers():
    from sage.all import ZZ, matrix, vector, block_diagonal_matrix
    K, G, E = native_receiver()
    mass = matrix(ZZ, G)
    mass[1, 1] = 2
    joined_K = block_diagonal_matrix(K, matrix(ZZ, [[3]]))
    c = vector(ZZ, [int(i == 1)-int(i == 21) for i in range(22)])
    joined_K += c.column() * c.row()
    joined_G = block_diagonal_matrix(2*G, matrix(ZZ, [[3]]))
    joined_E = block_diagonal_matrix(E, matrix(ZZ, [[1]]))
    return dict(native_scaled_metric=(K, 2*G, E),
                native_one_mass_changed=(K, mass, E),
                coupled_scaled_receiver=(joined_K, joined_G, joined_E))


def build():
    from sage.all import ZZ, QQ, matrix
    design_path = ROOT / 'theory311-metric-experiment-design.json'
    if file_sha(design_path) != DESIGN_SHA:
        raise ValueError('predeclared port design changed')
    design = json.loads(design_path.read_text())
    receiver_packets, experiments = {}, []
    for name, args in receivers().items():
        data = integral_gluing(*args)
        receiver_packets[name] = serialize_receiver(data)
        n, h = data['F'].nrows(), data['hidden_rank']
        for strategy in design['strategies']:
            prefix, profile = [], []
            for i in strategy['ordered_native_coordinate_indices']:
                prefix.append([int(j == i) for j in range(n)])
                profile.append(hidden_rank(data, prefix))
            experiments.append(dict(receiver=name, strategy=strategy['id'],
                                    exact_rank_queries=4, selected_ports=4,
                                    initial_hidden_dimension=h,
                                    hidden_rank_prefixes=profile,
                                    queries_to_full=next((i+1 for i, v in enumerate(profile) if v == h), None),
                                    final_hidden_deficit=h-profile[-1]))
    # Two-state coupled hostile: H=Z/3, D_o=Z/3, D_h=Z/6,
    # Hperp/H=Z/2. e0 is an integral dual port but a nonintegral state.
    hostile = integral_gluing(matrix(ZZ, [[6, 2], [2, 2]]),
                              matrix(ZZ, [[2, 0], [0, 1]]),
                              matrix(ZZ, [[2], [1]]))
    hostile_packet = serialize_receiver(hostile)
    hostile_packet['ports'] = [dual_port(hostile, [1, 0]), dual_port(hostile, [0, 1])]
    paths = ['theory173-k7-incidence-carrier.json', 'theory310-metric.json',
             'theory310-metric.md', 'apoly/theory310_metric.py',
             'apoly/theory307_integral.py', 'apoly/theory304_lattice.py',
             'atlas-deltas/theory310/atlas/manifest.json',
             'atlas-deltas/theory310/grammar-manifest.json',
             'theory311-metric-experiment-design.json']
    return dict(schema='Theory311PortableIntegralSpectralGluing-v1', baseline=BASELINE,
                sources=[dict(path=p, sha256=file_sha(ROOT/p)) for p in paths],
                producer=dict(path='apoly/theory311_metric.py', sha256=file_sha(ROOT/'apoly/theory311_metric.py')),
                receiver_packets=receiver_packets, hostile_nonunimodular=hostile_packet,
                port_experiment=dict(design_sha256=DESIGN_SHA, results=experiments,
                                     independent_receiver_lineages=1,
                                     independent_training_families=1,
                                     global_search_gain_claimed=False),
                theorem_guards=dict(integral_positive_metric=True, energy_symmetric_rational=True,
                                    dual_ports_integer=True, even_quadratic_refinement_claimed=False,
                                    full_discriminant_anti_isometry_requires_unimodularity=True,
                                    native_state_dimension_reduced=False,
                                    new_regular_CW_realization_claimed=False),
                automatic_promotions=0,
                authority='receiver-local proof and exact finite pilot; advisory pending independent review')


if __name__ == '__main__':
    print(json.dumps(build(), sort_keys=True, indent=2))
