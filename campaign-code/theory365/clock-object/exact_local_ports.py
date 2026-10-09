"""Bounded exact ports. Written analytic proofs remain separate authority.

Each call requires a literal independent expected goal; a SourceCard, unknown
guard or changed receiver cannot act as an input. No probability identity,
Mellin continuation, entropy theorem or native original-poly cast is executed.
"""
from fractions import Fraction as Q
import json
import re

CLOCK = 'Psi(s)=1/2 integral_0^infinity exp(-x) log(1+3s/(4x^2)) dx'


def rational(x):
    if isinstance(x, bool) or not isinstance(x, (int, str)):
        raise ValueError('exact rational scalar required; no bool/float')
    if isinstance(x, str) and not re.fullmatch(r'-?\d+(?:/[1-9]\d*)?', x):
        raise ValueError('literal integer/fraction syntax required')
    return Q(x)


def integer(x, *, lower=0, upper=None):
    if type(x) is not int or x < lower or (upper is not None and x > upper):
        raise ValueError('literal integer guard')
    return x


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def inverse_det(a):
    n = len(a)
    b = [list(row)+identity(n)[i] for i, row in enumerate(a)]
    det = Q(1)
    for j in range(n):
        k = next((k for k in range(j, n) if b[k][j]), None)
        if k is None:
            raise ValueError('singular metric')
        if k != j:
            b[j], b[k] = b[k], b[j]
            det = -det
        pivot = b[j][j]
        det *= pivot
        b[j] = [x/pivot for x in b[j]]
        for i in range(n):
            if i != j:
                factor = b[i][j]
                b[i] = [x-factor*y for x, y in zip(b[i], b[j])]
    return [row[n:] for row in b], det


def serialize(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, list):
        return [serialize(x) for x in value]
    if isinstance(value, dict):
        return {k: serialize(x) for k, x in value.items()}
    return value


def checked(output, goal):
    if not isinstance(goal, dict) or goal != serialize(output):
        raise ValueError('literal independently declared expected goal mismatch')
    return {'status': 'constructed', 'arithmetic': serialize(output),
            'authority': 'exact finite arithmetic only', 'automatic_promotions': 0,
            'analytic_proofs_executed': False, 'original_poly_cast': False}


def common(packet, kind, fields):
    required = {'kind', 'coefficient', 'clock', 'source_card_cast'} | set(fields)
    if not isinstance(packet, dict) or set(packet) != required or packet.get('kind') != kind:
        raise ValueError('literal input receiver required')
    if packet.get('coefficient') != 'Q' or packet.get('clock') != CLOCK:
        raise ValueError('actual clock/coefficient guard')
    if packet.get('source_card_cast') is not False:
        raise ValueError('source card is not literal input')


def marked_sampling(packet, goal):
    common(packet, 'positive-marked-GEM-map', ['alpha', 'g', 'v', 'x', 'state', 'orientation', 'variance'])
    if packet.get('state') != 'independent Gamma(alpha,1); Beta(1,alpha) sticks; Exp(1) marks':
        raise ValueError('literal product-state declaration required')
    if packet.get('orientation') != 'positive' or packet.get('variance') != 'coordinate pushforward':
        raise ValueError('orientation/variance guard')
    alpha = rational(packet['alpha'])
    g = rational(packet['g'])
    if type(packet['v']) is not list or type(packet['x']) is not list:
        raise ValueError('literal retained mark lists required')
    v = [rational(x) for x in packet['v']]
    x = [rational(x) for x in packet['x']]
    if not 1 <= len(v) <= 64 or len(v) != len(x) or alpha <= 0 or g <= 0:
        raise ValueError('positive marked arity/shape guard')
    if any(not 0 < t < 1 for t in v) or any(t <= 0 for t in x):
        raise ValueError('positive stick/mark chart guard')
    n = len(v)
    tail = Q(1)
    p = []
    for t in v:
        p.append(t*tail)
        tail *= 1-t
    terms = [Q(3, 4)*p[i]/x[i]**2 for i in range(n)]
    m = sum(terms, Q(0))
    dv = [terms[j]/v[j]-sum(terms[j+1:], Q(0))/(1-v[j]) for j in range(n)]
    dx = [-2*terms[j]/x[j] for j in range(n)]
    d = dv+dx
    jac = identity(2*n+1)
    jac[0] = [m]+[g*t for t in d]
    metric = multiply(transpose(jac), jac)
    inv, det = inverse_det(metric)
    if det != m*m or multiply(metric, inv) != identity(2*n+1):
        raise AssertionError('internal exact metric identity')
    output = dict(output_sort='MarkedGEMMapMetricArithmetic365', alpha=alpha,
                  dimension=2*n+1, marks=v+x, scale=m, z=g*m,
                  residual_stick_mass=tail, gradient=d, jacobian=jac,
                  jacobian_determinant=m, metric=metric, inverse_metric=inv,
                  metric_determinant=det)
    return checked(output, goal)


def graph_metric(packet, goal):
    common(packet, 'original-graph-local-metric',
           ['epsilon_cubed', 'phase', 'phase_convention', 'theta_lift', 'cover_sheet'])
    if packet.get('phase_convention') != 'exp(6*pi*i*theta); Arg in (-pi,pi]':
        raise ValueError('literal angular branch convention')
    r = rational(packet['epsilon_cubed'])
    if type(packet['phase']) is not list or any(type(pair) is not list for pair in packet['phase']):
        raise ValueError('literal exact phase pair lists required')
    phase = [[rational(x) for x in pair] for pair in packet['phase']]
    if len(phase) != 3 or any(len(t) != 2 or t[0]**2+t[1]**2 != 1 for t in phase):
        raise ValueError('three exact unit-circle phases required')
    branches = packet['theta_lift']
    if type(branches) is not list or len(branches) != 3:
        raise ValueError('three retained angular lifts')
    for b in branches:
        integer(b, upper=2)
    sheet = integer(packet['cover_sheet'], upper=2)
    if not 0 < 3*r < 1:
        raise ValueError('full actual graph domain 0<3epsilon^3<1')
    h = [1+r*sum(t[0] for t in phase), r*sum(t[1] for t in phase)]
    hn = h[0]**2+h[1]**2
    c = [[r*(t[0]*h[0]+t[1]*h[1])/hn,
          r*(t[1]*h[0]-t[0]*h[1])/hn] for t in phase]
    H = [[Q(i == j)+c[i][0]*c[j][0]+c[i][1]*c[j][1]
          for j in range(3)] for i in range(3)]
    inv, det = inverse_det(H)
    output = dict(output_sort='OriginalGraphLocalMetricArithmetic365',
                  epsilon_cubed=r, phase=phase, theta_lift=branches,
                  cover_sheet=sheet, h=h, c=c, H=H, inverse_H=inv,
                  metric_factor='4*pi^2', positive_volume_squared=det,
                  normalized_global_volume='requires actual integral Z')
    return checked(output, goal)


def variational_arguments(packet, goal):
    common(packet, 'original-clock-smooth-variational-ceiling',
           ['epsilon_cubed', 'q', 'rate_convention', 'deck_marking'])
    if packet['deck_marking'] != 'affine z1,z2,z3,z4 independent phase rotations':
        raise ValueError('literal original affine four-generator deck walk required')
    if packet.get('rate_convention') != 'I_Psi>=c*D_E; decay exp(-c*u)':
        raise ValueError('literal entropy rate convention')
    r, q = rational(packet['epsilon_cubed']), rational(packet['q'])
    if not 0 < 3*r < 1 or q <= 0:
        raise ValueError('actual metric/joint-deck positive domain')
    C2 = 3*r*r/(1-3*r)**2
    D = 1+C2/2
    output = dict(output_sort='OriginalClockVariationalArguments365',
                  epsilon_cubed=r, q=q, C_squared=C2, volume_upper=D,
                  deck_marking=packet['deck_marking'],
                  clock_arguments=[1+3*q, 9*D], entropy_prefactor=2,
                  trial_functions=['cos(2*pi*theta1)',
                                   'cos(6*pi*theta1)-actual_dm_mean'],
                  interpretation='written proof needed; no optimal/eigenpair claim')
    return checked(output, goal)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['sampling', 'metric', 'variational'])
    parser.add_argument('--input', required=True)
    parser.add_argument('--goal', required=True)
    args = parser.parse_args()
    packet = json.load(open(args.input))
    goal = json.load(open(args.goal))
    call = {'sampling': marked_sampling, 'metric': graph_metric,
            'variational': variational_arguments}[args.mode]
    print(json.dumps(call(packet, goal), indent=2))
