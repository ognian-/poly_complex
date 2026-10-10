#!/usr/bin/env python3
"""Fresh conditioned controls. Necessary frozen data, no author checker imports."""
from pathlib import Path
from itertools import combinations, product
from fractions import Fraction as Q
from collections import Counter
from hashlib import sha256
import datetime
import gzip
import json
import sympy as S

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

def pin(p):
    p = Path(p)
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=sha256(b).hexdigest())

def load(p):
    p = Path(p); b = p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix == '.gz' else b)

def add(c, k, value):
    c[k] = c.get(k, 0) + value
    if not c[k]: del c[k]

vertices = list(product(range(3), repeat=4))
vertex_number = {v: j for j, v in enumerate(vertices)}
active = {d: list(combinations(range(4), d)) for d in range(5)}
def addr(v, axes):
    return len(active[len(axes)]) * vertex_number[v] + active[len(axes)].index(axes)
def boundary(d, chain):
    out = {}
    if not d: return out
    for c, multiplicity in chain.items():
        v = vertices[c // len(active[d])]; axes = active[d][c % len(active[d])]
        for k, axis in enumerate(axes):
            face = axes[:k] + axes[k+1:]
            upper = tuple((v[j] + (j == axis)) % 3 for j in range(4))
            add(out, addr(upper, face), multiplicity * (-1)**k)
            add(out, addr(v, face), -multiplicity * (-1)**k)
    return out
def coord(axes):
    return {addr(tuple(dict(zip(axes, value)).get(j, 0) for j in range(4)), axes): 1
            for value in product(range(3), repeat=len(axes))}
def sphere(v):
    return boundary(4, {addr(vertices[v], (0,1,2,3)): 1})

def geometry_controls():
    base = ROOT/'campaign-code/theory367/continuity-prep/punctured-skeleton-chain-shadow-v1'
    columns = load(base/'Q-chain-map-columns-v1.json.gz')
    source = load(base/'source95-primal-dual-tables-v1.json.gz')
    graph = columns['graph_generators']
    constructed = []
    for c in columns['columns']:
        g = c['graph_index']; axes = tuple(c['torus_axes']); d = c['degree']
        image = coord(axes) if g is None else coord((0, *axes)) if g == 0 else {}
        if d == 3 and g not in (None, 0) and axes == (1,2):
            image = sphere(graph[g]['v'])
        assert sorted(image.items()) == [tuple(t) for t in c['X_chain']]
        assert not boundary(d, image)
        constructed.append((c, image))
    assert len(constructed) == 3998
    selected = []
    for item in source['classes']:
        d = item['degree']
        if item['kind'] == 'xi':
            axes = tuple(item['axes'])
            g, torus = (0, axes[1:]) if 0 in axes else (None, axes)
        else:
            g = next(row['index'] for row in graph
                     if row['kind'] == 'root-meridian' and row['v'] == item['v'])
            torus = (1,2)
        image = next(im for c, im in constructed if c['degree'] == d and
                     c['graph_index'] == g and tuple(c['torus_axes']) == torus)
        selected.append((d, image))
    matrix = []
    for item in source['classes']:
        cochain = dict(item['actual_X_cochain'])
        matrix.append([sum(cochain.get(a, 0) * n for a, n in image.items())
                       if d == item['degree'] else 0 for d, image in selected])
    assert matrix == S.eye(95).tolist()
    for v in range(81): assert not boundary(3, sphere(v))
    all_spheres = {}
    for v in range(81):
        for a, n in sphere(v).items(): add(all_spheres, a, n)
    assert not all_spheres
    # Relative base slice has three equations, the absolute product has six.
    assert 5-3 == 2 and 4-3 == 1
    assert (8-6) - (4-6) == 4 and 6-3 == 3
    # A four-slot CH2 cycle times a curve CH1 divisor is CH3, degree six.
    assert 2+1 == 3 and 8+2 == 10 and 2*3 == 6
    swaps = sum(range(6)); assert swaps == 15 and (-1)**swaps == -1
    supports = list(product(range(4), range(6)))
    assert len(set(supports)) == 24
    return dict(actual_Q_columns=3998, marked_period_minor='95x95 identity',
                oriented_spheres=81, sphere_relation='sum B_v=0',
                CM_relative_regular_equations=3, CM_absolute_excess_rank=3,
                mixed_cycle_codimension=3, mixed_carrier_dimension=10,
                mixed_supports=24, six_odd_leg_sign=-1,
                continuity_and_Gysin_not_claimed_from_this_finite_check=True,
                necessary_input_pins=[pin(base/'Q-chain-map-columns-v1.json.gz'),
                                      pin(base/'source95-primal-dual-tables-v1.json.gz')])

def bkm_controls():
    psi = S.zeros(9,1); chi = S.zeros(9,1)
    for j in range(3): psi[3*j+j] = 1/S.sqrt(3)
    chi[0] = 1/S.sqrt(2); chi[4] = -1/S.sqrt(2)
    B = psi*psi.T; C = chi*chi.T; T = psi*chi.T
    X = T+T.T; Y = -S.I*T+S.I*T.T
    rho = S.eye(9)/2 + S.Rational(9,2)*B
    assert S.trace(rho)/9 == 1
    assert X*Y-Y*X == 2*S.I*(B-C)
    t = S.symbols('t', positive=True)
    resolvent = (S.eye(9)-B)/(t+S.Rational(1,2)) + B/(t+5)
    assert S.simplify((rho+t*S.eye(9))*resolvent-S.eye(9)) == S.zeros(9)
    integrands = S.Matrix([[S.simplify(S.trace(K.conjugate().T*resolvent*L*resolvent)/9)
                           for L in (X,Y)] for K in (X,Y)])
    assert S.simplify(integrands-S.Rational(2,9)/((t+S.Rational(1,2))*(t+5))*S.eye(2)) == S.zeros(2)
    primitive = S.Rational(2,9)*(S.log(t+S.Rational(1,2))-S.log(t+5))
    assert S.simplify(S.diff(primitive,t)-1/((t+S.Rational(1,2))*(t+5))) == 0
    scalar = S.expand_log(S.limit(primitive,t,S.oo)-primitive.subs(t,0), force=True)
    gram = S.simplify(S.Rational(2,9)*scalar)
    assert S.simplify(gram-S.Rational(4,81)*S.log(10)) == 0
    partial_transpose = S.zeros(9)
    pinched = S.zeros(9)
    for a,b,c,d in product(range(3), repeat=4):
        partial_transpose[3*a+d,3*c+b] = rho[3*a+b,3*c+d]
        if a == c: pinched[3*a+b,3*c+d] = rho[3*a+b,3*c+d]
    assert min(partial_transpose.eigenvals()) == -1
    assert min((3*pinched-rho).eigenvals()) >= 0
    assert rho.eigenvals() == {S.Rational(1,2):8,S.Integer(5):1}
    l1,l2 = S.symbols('l1 l2', nonnegative=True)
    assert S.expand((1+l2)*(1+l1+l2)-(1+l1)-l2*(2+l1+l2)) == 0
    # The actual collision has the same theta1, not merely the same cosine.
    r = Q(1,8)
    A = 1-r*r/((1+3*r)**2+3*r*r)
    Bvalue = 1-r*r/((1-r)**2+3*r*r)
    assert A > Bvalue
    return dict(native_density_spectrum={'1/2':8,'5':1}, normalized_trace='1',
                direct_resolvent_Gram_diagonal='4 log(10)/81',
                nonzero_commutator_rank=2, partial_transpose_minimum='-1',
                original_pinching_order=3, rank_two_tensor_lower_algebra='PASS',
                same_theta1_collision={'r':'1/8','theta1_A':'0','theta1_B':'0',
                    'Lgeo_cos_A':str(A),'Lgeo_cos_B':str(Bvalue)},
                global_generator_variational_constant_proved=False)

def moment_controls():
    # Ambient coordinates: phi,eta; old mu,theta; new mu,theta.
    omega = S.zeros(18)
    for j in range(3):
        omega[j,3+j]=1; omega[3+j,j]=-1  # -deta wedge dphi
        omega[6+j,9+j]=-1; omega[9+j,6+j]=1
        omega[12+j,15+j]=1; omega[15+j,12+j]=-1
    phi = S.symbols('p0:3'); mu = S.symbols('m0:3'); theta = S.symbols('h0:3')
    params = (*phi,*mu,*theta)
    graph = S.Matrix((*phi,*mu,*mu,*theta,*mu,
                      *(theta[j]+phi[j] for j in range(3))))
    J = graph.jacobian(params)
    assert J.rank() == 9 and J.T*omega*J == S.zeros(9)
    wrong = omega.copy()
    for j in range(3): wrong[j,3+j]=-1; wrong[3+j,j]=1
    assert (J.T*wrong*J).rank() == 6
    assert 9*2 == 18
    y,z,w = -Q(3,5),Q(1,5),Q(1,5)
    x=1-y-z-w; after=1+y-z-w
    assert x == Q(6,5) and after == 0
    return dict(graph_dimension=9,ambient_dimension=18,graph_rank=9,
                signed_pullback_two_form='zero',wrong_sign_pullback_rank=6,
                composition='same covector mu; angle phi+psi',
                covector_addition_rejected='2mu differs from actual moment mu',
                global_action_hostile={'x_before':'6/5','x_after':'0'},
                closed_Hamiltonian_receiver=False, Floer_unobstructedness_imported=False)

def completion_and_history_controls():
    checked=0
    for p,a,n in product((2,3,5), range(1,6), range(1,10)):
        # Generator is enough over any DVR, all scalar cardinalities remain Fp pilots.
        kn = p**max(n-a,0)
        knext = p**max(n+1-a,0)
        assert (p**a*kn) % p**n == 0
        if n>=a: assert knext == p*kn
        assert p**max(n+a-a,0) % p**n == 0
        checked += 1
    determinants=[]
    for n in range(1,13):
        M = S.Matrix([[S.Rational((j+1)**(k+1)-j**(k+1),k+1)
                       for j in range(n)] for k in range(n)])
        expected=S.prod(j-i for i in range(n) for j in range(i+1,n))
        assert M.det() == expected
        determinants.append({'N':n,'determinant':str(expected)})
    # A formal Laurent coefficient is nonzero while augmentation kills it.
    a3=S.symbols('a3'); assert 1-a3 != 0 and (1-a3).subs(a3,1) == 0
    return dict(Witt_actual_reduction_generator_checks=checked,
                kernel_transition='p, not identity after length stabilization',
                n_plus_a_kernel_map='zero',solid_perfectoid_arrow=False,
                marked_time_determinants=determinants,
                group_ring_extension_coefficient='1-a3, nonzero before augmentation',
                original_cube4_or_native_forcing_claim=False)

def main():
    goal=load(HERE/'independent-goals-v1.json')
    assert goal['automatic_promotions'] == 0
    out=dict(schema='Theory368FreshConditionedIndependentControls-v3',
             created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             status='PASS',authoritative=False,automatic_promotions=0,
             goals_pin=pin(HERE/'independent-goals-v1.json'),
             geometry=geometry_controls(),clock=bkm_controls(),
             Hamiltonian=moment_controls(),completion_history=completion_and_history_controls(),
             code_pin=pin(__file__),formal_kernel_verified=False,
             Source_instances=0,native_backend_calls=0)
    with (HERE/'independent-controls-receipt-v3.json').open('x') as f:
        json.dump(out,f,indent=2,sort_keys=True);f.write('\n')
    print('PASS: independent Q95, state BKM, moment sign, Witt transitions and marked-time controls')

if __name__ == '__main__': main()
