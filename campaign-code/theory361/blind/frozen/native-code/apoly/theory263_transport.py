"""Filtered HPL/Roos interchange, with nonzero target differential.

Exact input guards live in Q[t,z]. Computations live in Q[t,z]/t^A;
z is the actual stationary countable shift, never a finite tower prefix.
The all-precision theorem is in theory263-transport.md, not inferred from jets.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from theory258_constructors import Matrix, Q, identity, zero, matrix, require, GuardError
from theory262_completed_roos import PolyMatrix, constant, block, zshift, check_degree


class Jet(PolyMatrix):
    """Exact finite t-jet with untruncated polynomial shift variable."""
    def __init__(self, a, precision):
        self.precision = precision
        super().__init__(a.rows, a.cols, {k: v for k, v in a.c.items() if k[0] < precision})

    def __add__(self, b):
        require(isinstance(b, Jet) and self.precision == b.precision, 'jet precision mismatch')
        return Jet(super().__add__(b), self.precision)

    def __neg__(self):
        return Jet(super().__neg__(), self.precision)

    def __sub__(self, b):
        return self + -b

    def __mul__(self, b):
        require(isinstance(b, Jet) and self.precision == b.precision, 'jet precision mismatch')
        # Filter before multiplying: no discarded coefficient is materialized.
        require(self.cols == b.rows, 'jet product shape')
        out = {}
        for (t, z), a in self.c.items():
            for (u, w), v in b.c.items():
                if t + u < self.precision:
                    k = (t + u, z + w)
                    out[k] = out.get(k, zero(self.rows, b.cols)) + a * v
        return Jet(PolyMatrix(self.rows, b.cols, out), self.precision)


def ident(n, A):
    return Jet(constant(identity(n)), A)


def blank(n, m, A):
    return Jet(PolyMatrix(n, m), A)


def blocks(a, b, c, d):
    return Jet(block(a, b, c, d), a.precision)


def neumann(a, mode):
    """Inverse of 1+a; distinguish t-gain from column nilpotence."""
    require(a.rows == a.cols, 'square resolvent')
    one = ident(a.rows, a.precision)
    if mode == 't-gain':
        require(all(t >= 1 for t, z in a.c), 'uniform positive t-gain required')
        bound = a.precision
    elif mode == 'two-column':
        require(not (a * a).c, 'two-column square-zero return required')
        bound = 2
    else:
        raise GuardError('explicit convergence mechanism required')
    result, power = one, one
    for _ in range(1, bound):
        power = -a * power
        result = result + power
    require((one + a) * result == one and result * (one + a) == one,
            'exact resolvent residual')
    return result


def check_sdr(d, e, i, p, h):
    A = d.precision
    checks = {
        'source_square': not (d * d).c,
        'target_square': not (e * e).c,
        'inclusion_chain': d * i == i * e,
        'projection_chain': p * d == e * p,
        'retraction': p * i == ident(e.rows, A),
        'homotopy': d * h + h * d == ident(d.rows, A) - i * p,
        'hi_zero': not (h * i).c,
        'ph_zero': not (p * h).c,
        'h_square': not (h * h).c,
    }
    require(all(checks.values()), 'normalized SDR identity failure: ' + str(checks))
    return checks


def perturb(base, delta, mode):
    d, e, i, p, h = (base[k] for k in ('d', 'e', 'i', 'p', 'h'))
    check_sdr(d, e, i, p, h)
    D = d + delta
    require(not (D * D).c, 'perturbed square is nonzero')
    U = neumann(h * delta, mode)
    V = neumann(delta * h, mode)
    I, P, K = U * i, p * V, U * h
    E = e + p * delta * I
    checks = check_sdr(D, E, I, P, K)
    require(K == h * V, 'left/right homotopy resolvent disagreement')
    return {'d': D, 'e': E, 'i': I, 'p': P, 'h': K, 'checks': checks}


def diagonal(base):
    d, e, i, p, h = (base[k] for k in ('d', 'e', 'i', 'p', 'h'))
    n, m, A = d.rows, e.rows, d.precision
    zz, hh = blank(n, n, A), blank(m, m, A)
    im, pm = blank(n, m, A), blank(m, n, A)
    return {'d': blocks(d, zz, zz, -d), 'e': blocks(e, hh, hh, -e),
            'i': blocks(i, im, im, i), 'p': blocks(p, pm, pm, p),
            'h': blocks(h, zz, zz, -h)}


def roos(base, F):
    d, e, i, p, h = (base[k] for k in ('d', 'e', 'i', 'p', 'h'))
    n, m, A = d.rows, e.rows, d.precision
    require(d * F == F * d, 'Roos bond must be a chain map')
    zz, hh = blank(n, n, A), blank(m, m, A)
    im, pm = blank(n, m, A), blank(m, n, A)
    result = {
        'd': blocks(d, zz, ident(n, A) - F, -d),
        'e': blocks(e, hh, ident(m, A) - p * F * i, -e),
        'i': blocks(i, im, -h * F * i, i),
        'p': blocks(p, pm, p * F * h, p),
        'h': blocks(h, zz, -h * F * h, -h),
    }
    result['checks'] = check_sdr(*(result[k] for k in ('d', 'e', 'i', 'p', 'h')))
    direct = perturb(diagonal(base), blocks(zz, zz, ident(n, A) - F, zz), 'two-column')
    require(all(result[k] == direct[k] for k in ('d', 'e', 'i', 'p', 'h')),
            'explicit Roos versus column HPL disagreement')
    return result


FIELDS = {'coefficient', 'topology', 'degrees', 'H_degrees', 'd', 'e', 'i', 'p', 'h',
          'delta', 'bond0', 'bond', 'comparison_bond', 'bond_homotopy', 'precision'}


def exact_input(packet):
    """Validate all-degree polynomial identities BEFORE reducing modulo t^A."""
    require(type(packet) is dict and set(packet) == FIELDS, 'exact transport fields required')
    require(packet['coefficient'] == 'Q[[t]]', 'formal rational series coefficient required')
    require(packet['topology'] == 'uniform-t-adic-product', 'uniform t-adic product required')
    A = packet['precision']
    require(type(A) is int and 1 <= A <= 6, 'receiver precision budget 1..6')
    q, r = packet['degrees'], packet['H_degrees']
    require(type(q) is list and type(r) is list and all(type(k) is int for k in q + r),
            'integer cochain degrees required')
    n, m = len(q), len(r)
    require(1 <= n <= 12 and 1 <= m <= 12, 'receiver rank budget 1..12')
    raw = {}
    for key, rows, cols, src, tgt, degree in (
        ('d', n, n, q, q, 1), ('e', m, m, r, r, 1), ('i', n, m, r, q, 0),
        ('p', m, n, q, r, 0), ('h', n, n, q, q, -1)):
        a = matrix(packet[key], rows, cols)
        check_degree(a, src, tgt, degree)
        raw[key] = constant(a)
    for key, degree in (('delta', 1), ('bond0', 0), ('bond', 0),
                        ('comparison_bond', 0), ('bond_homotopy', -1)):
        values = packet[key]
        require(type(values) is list and 1 <= len(values) <= 10, 'polynomial degree budget 0..9')
        coefficients = {}
        for k, val in enumerate(values):
            a = matrix(val, n, n)
            check_degree(a, q, q, degree)
            coefficients[(k, 0)] = a
        raw[key] = PolyMatrix(n, n, coefficients)
    d, e, i, p, h = (raw[k] for k in ('d', 'e', 'i', 'p', 'h'))
    # No finite jet is allowed to authenticate the universal hypotheses.
    require(not (d * d).c and not (e * e).c and d * i == i * e and p * d == e * p,
            'exact base chain identities')
    require(p * i == constant(identity(m)) and d * h + h * d == constant(identity(n)) - i * p,
            'exact base contraction identities')
    require(not (h * h).c and not (h * i).c and not (p * h).c, 'exact normalized side conditions')
    D = d + raw['delta']
    require(not (D * D).c, 'exact all-degree perturbed square is nonzero')
    require(all(t >= 1 for t, z in raw['delta'].c), 'delta must have uniform positive t-gain')
    require(all(t >= 1 for t, z in (raw['bond'] - raw['bond0']).c),
            'bond change must have uniform positive t-gain')
    require(d * raw['bond0'] == raw['bond0'] * d, 'exact base bond is not a chain map')
    require(D * raw['bond'] == raw['bond'] * D, 'exact perturbed bond is not a chain map')
    S = raw['bond_homotopy']
    require(raw['comparison_bond'] - raw['bond'] == D * S + S * D,
            'exact supplied bond-homotopy equality failed')
    require(D * raw['comparison_bond'] == raw['comparison_bond'] * D,
            'exact comparison bond is not a chain map')
    raw['D'] = D
    return raw


def transport(packet):
    raw = exact_input(packet)
    A = packet['precision']
    jet = {k: Jet(v, A) for k, v in raw.items()}
    base = {k: jet[k] for k in ('d', 'e', 'i', 'p', 'h')}
    stage = perturb(base, jet['delta'], 't-gain')
    F0, F = Jet(zshift(raw['bond0']), A), Jet(zshift(raw['bond']), A)
    route_a = roos(stage, F)
    initial_roos = roos(base, F0)
    n = jet['d'].rows
    zz = blank(n, n, A)
    total_delta = blocks(jet['delta'], zz, F0 - F, -jet['delta'])
    route_b = perturb(initial_roos, total_delta, 't-gain')
    equality = {k: route_a[k] == route_b[k] for k in ('d', 'e', 'i', 'p', 'h')}
    require(all(equality.values()), 'HPL/Roos interchange is not strict')

    # Supplied stage homotopy S_n becomes z*S on the countable product.
    S = Jet(zshift(raw['bond_homotopy']), A)
    D, Qh, I, P, K = (stage[k] for k in ('d', 'e', 'i', 'p', 'h'))
    G = Jet(zshift(raw['comparison_bond']), A)
    route_g = roos(stage, G)
    m = Qh.rows
    hh = blank(m, m, A)
    L = blocks(ident(n, A), zz, -S, ident(n, A))
    small_L = blocks(ident(m, A), hh, -P * S * I, ident(m, A))
    im = blank(n, m, A)
    T = blocks(im, im, K * S * I, im)
    inclusion_residual = L * route_a['i'] - route_g['i'] * small_L
    bond_checks = {
        'large_shear_chain': route_g['d'] * L == L * route_a['d'],
        'small_shear_chain': route_g['e'] * small_L == small_L * route_a['e'],
        'projection_compression': route_g['p'] * L * route_a['i'] == small_L,
        'inclusion_square_homotopy': inclusion_residual == route_g['d'] * T + T * route_a['e'],
    }
    require(all(bond_checks.values()), 'specified bond-homotopy comparison failed')
    wrong_K = diagonal(stage)['h']
    omitted = route_a['d'] * wrong_K + wrong_K * route_a['d'] - (ident(2*n, A) - route_a['i'] * route_a['p'])
    # This tempting sign error already breaks D^2 when the H differential is nonzero.
    wrong_sign = blocks(Qh, hh, ident(m, A) - P * F * I, Qh)
    independent = independent_stage_inverse(base, jet['delta'], stage)
    encode = lambda r: {k: v.encoded() if isinstance(v, PolyMatrix) else v for k, v in r.items()}
    return {
        'schema': 'Theory263-filtered-Roos-transport-v1', 'precision': A,
        'input_sha256': digest(packet), 'input': packet,
        'exact_all_degree_input_guards': True,
        'stage': encode(stage), 'stage_then_roos': encode(route_a),
        'roos_then_filtered_transfer': encode(route_b), 'strict_interchange': equality,
        'bond_homotopy': {'checks': bond_checks, 'large_shear': L.encoded(),
            'small_shear': small_L.encoded(), 'inclusion_homotopy': T.encoded(),
            'inclusion_square_residual': inclusion_residual.encoded(),
            'nonzero_stage_homotopy': bool(S.c), 'nonzero_compressed_homotopy': bool((P*S*I).c),
            'nonzero_inclusion_homotopy': bool(T.c)},
        'hostile_residuals': {'omitted_Roos_correction': omitted.encoded(),
            'wrong_second_column_sign_square': (wrong_sign * wrong_sign).encoded()},
        'nonzero_base_H_differential': bool(jet['e'].c),
        'nonzero_transferred_H_differential': bool(Qh.c),
        'transferred_H_differential_changed': Qh != jet['e'],
        'nonzero_Roos_degree_minus_two': bool((K * F * K).c),
        'higher_t_homotopy_coefficients': sorted({t for t, z in K.c if t >= 2}),
        'independent_gauss_jordan_stage_comparison': independent,
        'shift_is_not_prefix_truncation': True,
        'formal_series_authority': 'companion theorem; finite jets do not infer infinite equality',
        'automatic_promotions': 0, 'solid_realization_verified': False,
        'ordinary_limit_equivalence': False, 'lean_verified': False,
    }


def independent_stage_inverse(base, delta, stage):
    """A rational linear solve independent of the geometric-series evaluator."""
    from theory262_filtered import polynomial_lift, inverse, eye, add, mul
    A = delta.precision
    def lift(a):
        require(all(z == 0 for t, z in a.c), 'stage inverse comparator has no shifts')
        coeff = [[list(row) for row in a.c.get((k,0), zero(a.rows,a.cols)).data]
                 for k in range(A)]
        return polynomial_lift(coeff, A)
    h, dd = lift(base['h']), lift(delta)
    left = inverse(add(eye(len(h)), mul(h, dd)))
    right = inverse(add(eye(len(h)), mul(dd, h)))
    checks = {'inclusion': mul(left,lift(base['i'])) == lift(stage['i']),
              'projection': mul(lift(base['p']),right) == lift(stage['p']),
              'homotopy': mul(left,h) == lift(stage['h'])}
    require(all(checks.values()), 'independent rational inverse comparison failed')
    return checks


def coefficients(a):
    require(all(z == 0 for t, z in a.c), 'stage polynomial cannot contain shift')
    top = max((t for t, z in a.c), default=0)
    return [a.c.get((t, 0), zero(a.rows, a.cols)).encoded() for t in range(top + 1)]


def fixture(precision=4):
    n, m = 8, 4
    def mat(rows, cols, entries):
        out = [[0]*cols for _ in range(rows)]
        for row, col, value in entries:
            out[row][col] = value
        return matrix(out, rows, cols)
    # C=(u,a; v,w,b,c; z,e), H=(u,v,w,z).
    i = mat(n, m, [(0,0,1),(2,1,1),(3,2,1),(6,3,1)])
    p = Matrix(m, n, tuple(zip(*i.data)))
    e = mat(m,m,[(1,0,1),(2,0,1),(3,1,1),(3,2,-1)])
    dc = mat(n,n,[(4,1,1),(7,5,1)])
    h = mat(n,n,[(1,4,1),(5,7,1)])
    d = dc + i*e*p
    N = mat(n,n,[(1,0,1),(4,2,1),(5,3,1),(7,6,1)])
    require(N*N == zero(n,n), 'fixture gauge nilpotence')
    G = PolyMatrix(n,n,{(0,0):identity(n),(1,0):N})
    Gi = PolyMatrix(n,n,{(0,0):identity(n),(1,0):-N})
    E = PolyMatrix(n,n,{(0,0):d,(1,0):dc + (i*e*p) + (i*e*p)})
    D = G*E*Gi
    L = constant(mat(n,n,[(4,7,3),(0,2,2)]))
    bond_ref = constant(identity(n)) + E*L + L*E
    bond = G*bond_ref*Gi
    bond0 = PolyMatrix(n,n,{(0,0):bond.c[(0,0)]})
    S = PolyMatrix(n,n,{(1,0):mat(n,n,[(4,6,1),(0,2,1)])})
    return {'coefficient':'Q[[t]]', 'topology':'uniform-t-adic-product',
        'degrees':[0,0,1,1,1,1,2,2], 'H_degrees':[0,1,1,2],
        'd':d.encoded(), 'e':e.encoded(), 'i':i.encoded(), 'p':p.encoded(), 'h':h.encoded(),
        'delta':coefficients(D-constant(d)), 'bond0':coefficients(bond0),
        'bond':coefficients(bond), 'comparison_bond':coefficients(bond+D*S+S*D),
        'bond_homotopy':coefficients(S), 'precision':precision}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def evidence():
    root = Path(__file__).resolve().parents[1]
    paths = ('apoly/theory263_transport.py', 'tests/test_theory263_transport.py',
             'theory263-transport.md', 'apoly/theory262_filtered.py',
             'apoly/theory262_completed_roos.py', 'theory262-filtered.md',
             'theory262-completed-roos.md')
    return compact({'schema':'Theory263-transport-evidence-v1',
        'baseline_commit':'c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9',
        'pins':{p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths},
        'fixture':transport(fixture(4)), 'automatic_promotions':0,
        'scope':'stationary polynomial guard receiver plus uniform complete-module theorem',
        'independent_authority':'main-agent adjudication required; no atlas mutation by this module'})


def compact(value):
    """Losslessly encode coefficient matrices sparsely in the evidence artifact."""
    if isinstance(value, dict):
        if set(value) == {'shape', 'coefficients'}:
            return {'shape': value['shape'], 'coefficient_encoding': 'sparse-row-col-exact-value',
                    'coefficients': [{'t': c['t'], 'shift': c['shift'],
                        'nonzero_entries': [[i,j,v] for i,row in enumerate(c['matrix'])
                                            for j,v in enumerate(row) if Q(v)]}
                        for c in value['coefficients']]}
        return {k:compact(v) for k,v in value.items()}
    if isinstance(value, list):
        return [compact(v) for v in value]
    return value


if __name__ == '__main__':
    result = evidence()
    print(json.dumps(result, indent=2, sort_keys=True))
