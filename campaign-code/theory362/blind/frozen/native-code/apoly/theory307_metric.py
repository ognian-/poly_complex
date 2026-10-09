"""Exact port-complete composition of positive-metric symmetric pencils.

Ports are dual loads: coupling adds P J P^t to the energy.  Local hidden
blocks and newly hidden post-coupling blocks are spectral sidecars, not
nonexistent modes.  This module neither promotes claims nor mutates records.
"""
import hashlib
from pathlib import Path

import sympy as s

from theory305_metric import q
from theory305_refinement import load_k7
from theory306_refinement import minimal_observed, transfer
from theory299_transport import serial


BASELINE = '0babea95b68e7fe89f9d30822aa42ebd320e68b2'
ROOT = Path(__file__).resolve().parent.parent


def literal_matrix(value):
    """Validate entries BEFORE SymPy conversion can parse an expression."""
    if isinstance(value, s.MatrixBase):
        return s.Matrix(value.rows, value.cols, [q(v) for v in value])
    if type(value) is not list or not value or any(type(row) is not list for row in value):
        raise ValueError('matrix or nonempty rectangular list of literal rows required')
    columns = len(value[0])
    if any(len(row) != columns for row in value):
        raise ValueError('rectangular literal matrix required')
    return s.Matrix(len(value), columns, [q(v) for row in value for v in row])


def _minimal(K, G, C):
    if K.rows:
        # Empty external-port lists still have a well-defined zero transfer.
        result = minimal_observed(K, G, C if C.cols else s.zeros(K.rows, 1))
        result['C'], result['Co'] = C, result['U'].T*C
        return result
    return {'K': K, 'G': G, 'C': C, 'Ko': K, 'Go': G, 'Co': C,
            'Kh': K, 'Gh': G, 'U': s.zeros(0), 'V': s.zeros(0), 'F': s.zeros(0),
            'state_dimension': 0, 'minimal_observed_dimension': 0,
            'hidden_dimension': 0, 'hankel_rank': 0,
            'full_characteristic_polynomial': s.Integer(1),
            'observed_characteristic_polynomial': s.Integer(1),
            'hidden_characteristic_polynomial': s.Integer(1)}


def component(K, G, external, ports):
    return dict(K=K, G=G, external=external, ports=ports)


def compose_ports(components, coupling, probes=(1, 3)):
    """Port-complete local reduction, symmetric coupling, then final reduction.

One to four components, at most 24 total states, at most four declared
ports per component (external plus internal), and one to four aggregate
external ports. K and J need only be symmetric; G must be positive definite.
The executable probes require nonsingular FULL pencils. The final transfer
may separately be evaluated at a removable full-spectrum singularity.
"""
    if type(components) is not list or not 1 <= len(components) <= 4:
        raise ValueError('one to four component records required')
    inputs, local = [], []
    for row in components:
        if type(row) is not dict or set(row) != {'K', 'G', 'external', 'ports'}:
            raise ValueError('exact K/G/external/ports component record required')
        K, G, E, P = (literal_matrix(row[key]) for key in ('K', 'G', 'external', 'ports'))
        n = K.rows
        if (not 1 <= n <= 24 or K.shape != (n, n) or G.shape != (n, n)
                or E.rows != n or P.rows != n or not 1 <= E.cols+P.cols <= 4):
            raise ValueError('compatible state dimensions and one to four component ports required')
        packet = _minimal(K, G, E.row_join(P))
        inputs.append(component(K, G, E, P))
        local.append(packet)
    n = sum(row['K'].rows for row in inputs)
    e = sum(row['external'].cols for row in inputs)
    p = sum(row['ports'].cols for row in inputs)
    if n > 24 or not 1 <= e <= 4:
        raise ValueError('at most 24 total states and one to four aggregate external ports required')
    J = literal_matrix(coupling)
    if J.shape != (p, p) or J != J.T:
        raise ValueError('symmetric coupling with exact aggregate internal-port dimensions required')
    if type(probes) not in (list, tuple) or len(probes) > 8:
        raise ValueError('at most eight literal spectral probes required')
    parameters = [q(z) for z in probes]
    K = s.diag(*(row['K'] for row in inputs))
    G = s.diag(*(row['G'] for row in inputs))
    E = s.diag(*(row['external'] for row in inputs))
    P = s.diag(*(row['ports'] for row in inputs))
    U = s.diag(*(row['U'] for row in local))
    V = s.diag(*(row['V'] for row in local))
    F = U.row_join(V)
    Kg = K+P*J*P.T
    Go, Eo, Po = U.T*G*U, U.T*E, U.T*P
    Ko = s.diag(*(row['Ko'] for row in local))+Po*J*Po.T
    Gh, Kh = V.T*G*V, V.T*K*V
    assert F.det() != 0 and U.T*G*V == s.zeros(U.cols, V.cols)
    assert V.T*P == s.zeros(V.cols, P.cols) and V.T*E == s.zeros(V.cols, E.cols)
    assert U.T*Kg*U == Ko and V.T*Kg*V == Kh
    assert U.T*Kg*V == s.zeros(U.cols, V.cols)
    final = _minimal(Ko, Go, Eo)
    z = s.Symbol('z')
    full_char = (G.inv()*Kg).charpoly(z).as_expr()
    old_hidden_char = (Gh.inv()*Kh).charpoly(z).as_expr()
    prefinal_char = (Go.inv()*Ko).charpoly(z).as_expr()
    assert s.expand(full_char-prefinal_char*old_hidden_char) == 0
    assert s.expand(full_char-final['observed_characteristic_polynomial']
                    *final['hidden_characteristic_polynomial']*old_hidden_char) == 0
    rows = []
    for parameter in parameters:
        full = Kg+parameter*G
        if full.det() == 0:
            raise ValueError('composition probe requires a nonsingular full pencil')
        exact = E.T*full.inv()*E
        assert transfer(final, parameter) == exact
        assert full.det()*F.det()**2 == (Ko+parameter*Go).det()*(Kh+parameter*Gh).det()
        rows.append({'z': str(parameter), 'external_transfer': serial(exact),
                     'full_equals_composed_then_minimized': True,
                     'determinant_with_basis_volume_checked': True})
    return {'K': Kg, 'uncoupled_K': K, 'G': G, 'external': E, 'ports': P, 'coupling': J,
            'U': U, 'V': V, 'F': F, 'Ko': Ko, 'Go': Go, 'Eo': Eo, 'Po': Po,
            'Kh': Kh, 'Gh': Gh, 'local': local, 'final': final,
            'dimensions': {'full': n, 'port_complete_before_gluing': U.cols,
                           'external_minimal_after_gluing': final['minimal_observed_dimension'],
                           'old_hidden': V.cols, 'new_hidden_after_gluing': final['hidden_dimension']},
            'full_characteristic_polynomial': full_char,
            'before_final_characteristic_polynomial': prefinal_char,
            'old_hidden_characteristic_polynomial': old_hidden_char,
            'new_hidden_characteristic_polynomial': final['hidden_characteristic_polynomial'],
            'external_characteristic_polynomial': final['observed_characteristic_polynomial'],
            'metric_determinant': G.det(), 'basis_determinant': F.det(),
            'probes': rows, 'automatic_promotions': 0}


def feedback_transfer(packet, z):
    """Equivalent finite-probe port formula; no inverse of J is required."""
    z = q(z)
    P, E, J = packet['ports'], packet['external'], packet['coupling']
    original = packet['uncoupled_K']+z*packet['G']
    if original.det() == 0:
        raise ValueError('feedback formula requires a nonsingular uncoupled pencil')
    R = original.inv()
    correction = s.eye(P.cols)+J*(P.T*R*P)
    if correction.det() == 0:
        raise ValueError('feedback formula requires a nonsingular coupled pencil')
    result = E.T*R*E-E.T*R*P*correction.inv()*J*P.T*R*E
    assert (packet['K']+z*packet['G']).det() == original.det()*correction.det()
    return result


def external_only_naive(components, coupling, z):
    """Deliberately unsafe hostile: discard modes before declaring their ports."""
    reduced = []
    for row in components:
        K, G, E, P = (literal_matrix(row[key]) for key in ('K', 'G', 'external', 'ports'))
        packet = _minimal(K, G, E)
        U = packet['U']
        reduced.append((packet['Ko'], packet['Go'], U.T*E, U.T*P))
    K, G, E, P = (s.diag(*(row[i] for row in reduced)) for i in range(4))
    pencil = K+P*literal_matrix(coupling)*P.T+q(z)*G
    if pencil.det() == 0:
        raise ValueError('singular naive comparison pencil')
    return E.T*pencil.inv()*E


def small_hostile():
    components = [component(s.diag(1, 2, 7), s.eye(3), s.Matrix([1, 0, 0]), s.Matrix([1, 1, 0])),
                  component([[3]], [[1]], [[1]], [[1]])]
    coupling = [[1, -1], [-1, 1]]
    packet = compose_ports(components, coupling)
    wrong = external_only_naive(components, coupling, 1)
    assert wrong != transfer(packet['final'], 1)
    return packet, wrong


def retired_port_example():
    components = [component(s.diag(1, 2, 7), s.eye(3), s.Matrix([1, 0, 0]), s.Matrix([0, 1, 0])),
                  component([[3]], [[1]], s.zeros(1, 0), [[1]])]
    return compose_ports(components, [[1, -1], [-1, 1]])


def k7_coupled():
    A, B, source = load_k7()
    components = [component(A.T*A, s.eye(20), B, s.eye(20)[:, :1]),
                  component([[2]], [[1]], [[1]], [[1]])]
    coupling = [[1, -1], [-1, 1]]
    packet = compose_ports(components, coupling)
    wrong = external_only_naive(components, coupling, 1)
    assert wrong != transfer(packet['final'], 1)
    return packet, wrong, source


def summary(packet):
    return {'dimensions': packet['dimensions'],
            'local_port_complete_dimensions': [p['minimal_observed_dimension'] for p in packet['local']],
            'local_hidden_dimensions': [p['hidden_dimension'] for p in packet['local']],
            **{key: str(packet[key]) for key in
               ('full_characteristic_polynomial', 'before_final_characteristic_polynomial',
                'old_hidden_characteristic_polynomial', 'new_hidden_characteristic_polynomial',
                'external_characteristic_polynomial', 'metric_determinant', 'basis_determinant')},
            'probes': packet['probes'], 'hidden_sidecars_retained': True,
            'automatic_promotions': 0}


def receipt():
    small, wrong = small_hostile()
    native, native_wrong, source = k7_coupled()
    retired = retired_port_example()
    pins = ['theory306-refinement.md', 'apoly/theory306_refinement.py',
            'apoly/theory305_refinement.py', 'apoly/theory305_metric.py',
            'atlas-deltas/theory306/atlas/manifest.json', 'atlas-deltas/theory306/grammar-manifest.json']
    return {'schema': 'Theory307PortCompleteMetricComposition-v1', 'baseline': BASELINE,
            'source_pins': [{'path': p, 'sha256': hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in pins],
            'small_hostile': {**summary(small), 'external_only_naive_at_one': serial(wrong),
                              'lost_mode_activated_after_gluing': True},
            'retired_port_example': summary(retired),
            'native_k7': {'source': source, **summary(native),
                          'external_only_naive_at_one': serial(native_wrong),
                          'external_only_minimal_before_gluing_dimensions': [1, 1],
                          'lost_modes_activated_after_gluing': True},
            'authority': 'exact rational receiver computations; written proof requires main-agent adjudication',
            'formal_verification': False, 'automatic_promotions': 0}
