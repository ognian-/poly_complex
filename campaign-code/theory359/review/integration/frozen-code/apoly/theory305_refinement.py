"""Metric-complete refinement on the addressed Work2 K7 chain receiver.

Rational homology alone is not isospectrality. Keep the pulled-back metric
and the entire eliminated pencil; all statements concern the supplied chain.
"""
import json
import sympy as s
from theory257_adjudication import ROOT, file_sha
from theory304_quotient import refine
from theory299_transport import serial
from theory305_metric import q


def positive_definite(G):
    return G.rows == G.cols and G == G.T and all(G[:i, :i].det() > 0 for i in range(1, G.rows+1))


def metric_refine(A, B, G, L, H, core, lower_core):
    A, B, G, L, H = map(s.Matrix, (A, B, G, L, H))
    if (G.shape != (A.cols, A.cols) or L.shape != (A.rows, A.rows)
            or H.shape != (B.cols, B.cols)):
        raise ValueError('chain metrics must have the exact chain dimensions')
    if not all(positive_definite(M) for M in (G, L, H)):
        raise ValueError('positive definite rational metrics required')
    for M in (A, B, G, L, H):
        if any(v.is_Rational is not True for v in M):
            raise ValueError('exact rational matrices required')
    reduction = refine(A, B, core, lower_core)
    E = reduction['lift_matrix']
    transverse = (E.T*G).nullspace()
    T = s.Matrix.hstack(*transverse) if transverse else s.zeros(A.cols, 0)
    F = E.row_join(T)
    assert F.det() != 0 and E.T*G*T == s.zeros(E.cols, T.cols)
    Ge, Gt = E.T*G*E, T.T*G*T
    K = A.T*L*A + G*B*H.inv()*B.T*G
    Kee, Ket, Ktt = E.T*K*E, E.T*K*T, T.T*K*T
    if T.cols:
        assert positive_definite(Ktt)
    Ar, Br = reduction['reduced_down'], reduction['reduced_up']
    Fr = reduction['lower_embedding']
    assert Kee == Ar.T*(Fr.T*L*Fr)*Ar + Ge*Br*H.inv()*Br.T*Ge
    return {'E': E, 'T': T, 'F': F, 'G': G, 'K': K, 'Ge': Ge, 'Gt': Gt,
            'Kee': Kee, 'Ket': Ket, 'Ktt': Ktt, 'reduction': reduction}


def schur(packet, z):
    z = q(z)
    if z < 0:
        raise ValueError('resolvent probe z must be nonnegative; negative poles need separate guards')
    A = packet['Kee'] + z*packet['Ge']
    D = packet['Ktt'] + z*packet['Gt']
    C = packet['Ket']
    return A-C*D.inv()*C.T, D


def load_k7():
    path = ROOT/'theory173-k7-incidence-carrier.json'
    carrier = json.loads(path.read_text())
    matrices = []
    for degree in ('4', '5'):
        item = carrier['boundary_matrices'][degree]
        M = s.zeros(item['rows'], item['columns'])
        for i, j, value in item['entries']:
            M[i, j] = value
        matrices.append(M)
    A, B = matrices
    assert A.shape == (120, 20) and B.shape == (20, 1) and A*B == s.zeros(120, 1)
    assert all(v == 1 for v in B)
    return A, B, {'path': path.name, 'sha256': file_sha(path)}


def k7_client(filled=True, weighted=False, retain_facet=False):
    if any(type(v) is not bool for v in (filled, weighted, retain_facet)):
        raise ValueError('three literal boolean client switches required')
    A, full_B, source = load_k7()
    B = full_B if filled else s.zeros(20, 0)
    G = s.diag(*range(1, 21)) if weighted else s.eye(20)
    core = [0] if retain_facet else []
    lower = [i for i in range(A.rows) if A[i, 0]] if retain_facet else []
    packet = metric_refine(A, B, G, s.eye(120), s.eye(B.cols), core, lower)
    E, T, K = packet['E'], packet['T'], packet['K']
    probe_rows = []
    for z in (0, 1, 3):
        effective, D = schur(packet, z)
        det_residual = s.cancel((K+z*G).det()*packet['F'].det()**2 - D.det()*effective.det())
        assert det_residual == 0
        if z:
            block_inverse = packet['F'].inv()*(K+z*G).inv()*packet['F'].T.inv()
            assert block_inverse[:E.cols, :E.cols] == effective.inv()
            load = s.ones(E.cols, 1)
            xe = effective.inv()*load
            xt = -D.inv()*packet['Ket'].T*xe
            lhs = (K+z*G)*(E*xe+T*xt)
            rhs = packet['F'].T.inv()*load.col_join(s.zeros(T.cols, 1))
            assert lhs == rhs
        probe_rows.append({'z': int(z), 'effective': serial(effective),
                           'eliminated_determinant': str(D.det()), 'determinant_identity': True})
    harmonic = K.nullspace()
    assert len(harmonic) == (0 if filled else 1)
    for v in harmonic:
        coordinates, parameters = E.gauss_jordan_solve(v)
        assert parameters.rows == 0
        assert (v.T*G*v)[0] == (coordinates.T*packet['Ge']*coordinates)[0]
    result = {'schema': 'Theory305Work2MetricRefinement-v1', 'source': source,
              'filled': filled, 'weighted': weighted, 'retained_facet': retain_facet,
              'dimensions': {'middle': 20, 'retained': E.cols, 'eliminated': T.cols, 'lower': 120},
              'Betti4': len(harmonic), 'E': serial(E), 'T': serial(T),
              'pulled_back_metric': serial(packet['Ge']),
              'retained_energy': serial(packet['Kee']),
              'coupling_rank': packet['Ket'].rank(), 'probes': probe_rows,
              'retained_generalized_trace': str((packet['Ge'].inv()*packet['Kee']).trace()),
              'original_generalized_trace': str((G.inv()*K).trace()),
              'dense_entry_counts': {'original_middle_pencil': 2*20**2,
                  'retained_middle_pencil_only': 2*E.cols**2,
                  'full_residual_middle_pencil': 2*(E.cols**2+T.cols**2)+E.cols*T.cols,
                  'reconstruction_maps': 20*(E.cols+T.cols)},
              'full_spectrum_preserved_by_small_constant_matrix': False,
              'full_response_preserved_with_eliminated_pencil': True,
              'production_search_speedup_measured': False, 'automatic_promotions': 0}
    if not weighted:
        x = s.Symbol('x')
        result['original_characteristic_polynomial'] = str(K.charpoly(x).as_expr().factor())
    return result


def receipt():
    examples = [k7_client(filled=f, weighted=w, retain_facet=r)
                for f, w, r in ((False, False, False), (True, False, False),
                                (True, True, False), (False, False, True))]
    assert examples[0]['pulled_back_metric'] == [['20']]
    assert examples[1]['retained_generalized_trace'] == '20'
    assert examples[2]['retained_generalized_trace'] == '210'
    assert examples[3]['coupling_rank'] > 0
    return {'schema': 'Theory305Work2RefinementChecks-v1', 'examples': examples,
            'authority': 'actual addressed K7 chain calculations and written rational theorem; independent review pending',
            'automatic_promotions': 0}


if __name__ == '__main__':
    from theory257_adjudication import install, json_data
    install('theory305-refinement.json', json_data(receipt()))
