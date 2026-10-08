"""Minimal observed symmetric pencils and composable chain refinement memory.

Minimality concerns a declared resolvent observer, never full-spectrum
compression. The discarded invariant block remains an exact spectral sidecar.
"""
import sympy as s
from theory305_metric import q
from theory305_refinement import positive_definite, metric_refine, load_k7
from theory299_transport import serial


def rational_matrix(value):
    M = s.Matrix(value)
    return M.applyfunc(q)


def zero(rows, columns):
    return s.zeros(rows, columns)


def minimal_observed(K, G, C):
    K, G, C = map(rational_matrix, (K, G, C))
    n = K.rows
    if (not 1 <= n <= 24 or K.shape != (n, n) or G.shape != (n, n)
            or C.rows != n or not 1 <= C.cols <= 4):
        raise ValueError('one to 24 states and one to four observer columns required')
    if K != K.T or not positive_definite(G):
        raise ValueError('symmetric energy and positive definite rational metric required')
    L = G.inv()*K
    B = G.inv()*C
    blocks, current = [], B
    for _ in range(n):
        blocks.append(current)
        current = L*current
    krylov = s.Matrix.hstack(*blocks)
    columns = krylov.columnspace()
    U = s.Matrix.hstack(*columns) if columns else zero(n, 0)
    transverse = (U.T*G).nullspace()
    V = s.Matrix.hstack(*transverse) if transverse else zero(n, 0)
    F = U.row_join(V)
    assert F.det() != 0 and U.T*G*V == zero(U.cols, V.cols)
    assert U.T*K*V == zero(U.cols, V.cols) and V.T*C == zero(V.cols, C.cols)
    Go, Ko, Co = U.T*G*U, U.T*K*U, U.T*C
    Gh, Kh = V.T*G*V, V.T*K*V
    # H_ij = B^t G L^(i+j) B is a positive Gram factorization.
    # rank(Krylov^t G Krylov)=rank(Krylov)=dim U, without huge Hankel elimination.
    assert positive_definite(Go) and positive_definite(Gh)
    z = s.Symbol('z')
    full_char = (G.inv()*K).charpoly(z).as_expr()
    obs_char = (Go.inv()*Ko).charpoly(z).as_expr()
    hidden_char = (Gh.inv()*Kh).charpoly(z).as_expr()
    assert s.expand(full_char-obs_char*hidden_char) == 0
    return {'U': U, 'V': V, 'F': F, 'K': K, 'G': G, 'C': C,
            'Ko': Ko, 'Go': Go, 'Co': Co, 'Kh': Kh, 'Gh': Gh,
            'state_dimension': n, 'minimal_observed_dimension': U.cols,
            'hidden_dimension': V.cols, 'hankel_rank': U.cols,
            'full_characteristic_polynomial': full_char,
            'observed_characteristic_polynomial': obs_char,
            'hidden_characteristic_polynomial': hidden_char}


def transfer(packet, z):
    z = q(z)
    observed = packet['Ko']+z*packet['Go']
    if observed.det() == 0:
        raise ValueError('singular observed spectral parameter')
    return packet['Co'].T*observed.inv()*packet['Co']


def compose_refinements(A, B, G, L, H, first_core, first_lower, second_core, second_lower, probes=(1, 3)):
    """Two actual named-degree chain reductions; retain dynamic sidecars."""
    first = metric_refine(A, B, G, L, H, first_core, first_lower)
    r1 = first['reduction']
    lower1 = r1['lower_embedding']
    second = metric_refine(r1['reduced_down'], r1['reduced_up'], first['Ge'],
                           lower1.T*s.Matrix(L)*lower1, H, second_core, second_lower)
    E1, T1, E2, T2 = first['E'], first['T'], second['E'], second['T']
    E, U, V = E1*E2, E1*T2, T1
    F = E.row_join(U).row_join(V)
    G, K = first['G'], first['K']
    r2 = second['reduction']
    lower = lower1*r2['lower_embedding']
    assert s.Matrix(A)*E == lower*r2['reduced_down']
    assert E*r2['reduced_up'] == s.Matrix(B)
    assert E.T*G*E == second['Ge'] and E.T*K*E == second['Kee']
    assert E.T*G*U == zero(E.cols, U.cols) and E.T*G*V == zero(E.cols, V.cols)
    n, r, u, v = G.rows, E.cols, U.cols, V.cols
    probes_out = []
    for parameter in probes:
        z = q(parameter)
        if z <= 0:
            raise ValueError('strictly positive exact composition probes required')
        P = F.T*(K+z*G)*F
        P00, P01, P02 = P[:r, :r], P[:r, r:r+u], P[:r, r+u:]
        P11, P12, P22 = P[r:r+u, r:r+u], P[r:r+u, r+u:], P[r+u:, r+u:]
        # Eliminate V, but carry its entire frequency-dependent correction
        # into the SECOND step, including corrections to its discarded block.
        Q00 = P00-P02*P22.inv()*P02.T
        Q01 = P01-P02*P22.inv()*P12.T
        Q11 = P11-P12*P22.inv()*P12.T
        staged = Q00-Q01*Q11.inv()*Q01.T
        discarded = P[r:, r:]
        coupling = P[:r, r:]
        joint = P00-coupling*discarded.inv()*coupling.T
        assert staged == joint
        assert P.det() == P22.det()*Q11.det()*staged.det()
        assert (K+z*G).det()*F.det()**2 == P.det()
        load = s.ones(r, 1)
        x0 = staged.inv()*load
        x1 = -Q11.inv()*Q01.T*x0
        x2 = -P22.inv()*(P02.T*x0+P12.T*x1)
        x = E*x0+U*x1+V*x2
        assert (K+z*G)*x == F.T.inv()*load.col_join(zero(u+v, 1))
        naive = second['Kee']+z*second['Ge']
        naive -= second['Ket']*(second['Ktt']+z*second['Gt']).inv()*second['Ket'].T
        probes_out.append({'z': str(z), 'effective': serial(staged), 'staged_equals_joint': True,
                           'determinant_and_reconstruction_checked': True,
                           'discard_first_sidecar_changes_observer': naive != staged})
    return {'schema': 'Theory306ComposedMetricRefinement-v1',
            'dimensions': [n, E1.cols, E.cols], 'E': E, 'intermediate_discarded': U,
            'first_discarded': V, 'pullback_metric': E.T*G*E,
            'lower_embedding': lower, 'reduced_down': r2['reduced_down'],
            'reduced_up': r2['reduced_up'], 'probes': probes_out,
            'exact_chain_lifts_checked': True, 'all_degree_equivalence_claimed': False,
            'automatic_promotions': 0}


def artificial_pole_control():
    A = s.Matrix([[1, 1, 0], [0, 1, 1]])
    B = s.Matrix([1, -1, 1])
    G = s.Matrix([[2, 1, 0], [1, 3, 0], [0, 0, 4]])
    packet = metric_refine(A, B, G, s.diag(2, 3), s.Matrix([[5]]), [0], [0])
    C = packet['F'].T.inv()[:, :packet['E'].cols]
    minimal = minimal_observed(packet['K'], G, C)
    pole = -s.Rational(539, 260)
    assert (packet['Ktt']+pole*packet['Gt']).det() == 0
    assert (packet['K']+pole*G).det() == s.Rational(3920, 2197)
    exact = transfer(minimal, pole)
    assert exact == C.T*(packet['K']+pole*G).inv()*C
    return {'artificial_schur_pole': str(pole), 'full_determinant_there': '3920/2197',
            'minimal_observed_dimension': minimal['minimal_observed_dimension'],
            'regular_observed_transfer_there': serial(exact),
            'cancelled_pole_is_not_a_spectral_mode': True}


def k7_observed(filled=False, facet=False):
    A, B, provenance = load_k7()
    G = s.eye(20)
    K = A.T*A+(B*B.T if filled else zero(20, 20))
    C = s.eye(20)[:, :1] if facet else B
    packet = minimal_observed(K, G, C)
    for z in (1, 3):
        assert transfer(packet, z) == C.T*(K+z*G).inv()*C
    return {'source': provenance, 'filled': filled, 'facet_observer': facet,
            **{key: str(packet[key]) if 'polynomial' in key else packet[key]
               for key in ('state_dimension', 'minimal_observed_dimension', 'hidden_dimension',
                           'hankel_rank', 'full_characteristic_polynomial',
                           'observed_characteristic_polynomial', 'hidden_characteristic_polynomial')},
            'observed_transfer_at_one': serial(transfer(packet, 1)),
            'full_spectrum_requires_hidden_sidecar': packet['hidden_dimension'] > 0,
            'automatic_promotions': 0}


def k7_composed():
    A, _, provenance = load_k7()
    B = zero(20, 0)
    first_lower = [i for i in range(A.rows) if A[i, 0] or A[i, 1]]
    first = metric_refine(A, B, s.eye(20), s.eye(120), s.eye(0), [0, 1], first_lower)
    Ar = first['reduction']['reduced_down']
    second_lower = [i for i in range(Ar.rows) if Ar[i, 0]]
    result = compose_refinements(A, B, s.eye(20), s.eye(120), s.eye(0),
                                [0, 1], first_lower, [0], second_lower)
    assert result['dimensions'] == [20, 3, 2]
    assert all(row['discard_first_sidecar_changes_observer'] for row in result['probes'])
    return {'source': provenance, **serial(result)}


def receipt():
    return {'schema': 'Theory306ObservedPencilChecks-v1',
            'baseline': '7167b0488ef73250facf822c724368dd04055ffe',
            'k7_observers': [k7_observed(False, False), k7_observed(True, False), k7_observed(False, True)],
            'artificial_pole': artificial_pole_control(), 'composed_k7': k7_composed(),
            'authority': 'exact native chain clients and written minimality/composition proofs',
            'automatic_promotions': 0}
