"""Exact curved Atiyah prerequisites, not a global E11 semiregularity map."""
from theory130_chain_models import (NVAR, add, scale, mul, one, variable,
    normalize, linear, cofactor, binary_fermat, tensor_factorization,
    matrix_add as plus, matrix_mul as times, matrix_scale, zero_matrix)


def derivative(p, j):
    if not 0 <= j < 6:
        raise ValueError('differentiate geometric variables only; roots are constants')
    out = {}
    for e, c in p.items():
        if e[j]:
            f = list(e); f[j] -= 1
            out[tuple(f)] = c * e[j]
    return normalize(out)


def dm(d, j):
    return [[derivative(p, j) for p in row] for row in d]


def diagonal(p, n):
    return [[p if i == j else {} for j in range(n)] for i in range(n)]


def nonzero(a):
    return sum(bool(p) for row in a for p in row)


def certify(d, potential, variables):
    n = len(d)
    assert times(d, d) == diagonal(potential, n)
    equations = []
    for j in variables:
        a = dm(d, j)
        curvature = plus(times(d, a), times(a, d))
        assert curvature == diagonal(derivative(potential, j), n)
        equations.append({'variable': j, 'At_entries': nonzero(a),
                          'curvature_entries': nonzero(curvature)})
    return equations


def twisted_rank_one():
    """Actual local triangular MF over a Laurent chart; NOT global E11."""
    lr, qr = linear(0, 0), cofactor(0, 0)
    ls, qs = linear(0, 1), cofactor(0, 1)
    dr, ds = [[{}, qr], [lr, {}]], [[{}, qs], [ls, {}]]
    phi = [[{}, qs], [scale(lr, -1), {}]]
    e = [0] * NVAR; e[2] = e[3] = -5
    c = {tuple(e): 1}
    q = [[mul(c, p) for p in row] for row in phi]
    d = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(2):
        for j in range(2):
            d[i][j], d[i][j+2], d[i+2][j+2] = ds[i][j], q[i][j], dr[i][j]
    return d, binary_fermat(0), c


def compute():
    d, old = tensor_factorization()
    f = add(*(binary_fermat(i) for i in range(3)))
    tensor = certify(d, f, range(6))
    e, w, c = twisted_rank_one()
    tri = certify(e, w, range(4))
    # Changing a connection by an even matrix adds -delta(B), hence no
    # change of cohomology class after passage to Omega of the hypersurface.
    b = zero_matrix(4, 4); b[0][0] = variable(2)
    change = plus(times(b, e), matrix_scale(times(e, b), -1))
    assert not nonzero(plus(times(e, change), times(change, e)))
    # Dropping dq for the local gluing parameter destroys the displayed
    # connection representative even though F is constant in u,v.
    dq_u = dm(e, 2)
    assert nonzero(dq_u) == 2
    return {'schema':'Theory262CurvedAtiyah-v1', 'authority':'main exact identities and mathematical quotient argument',
      'potential_degree':7, 'not_octic':True, 'tensor_rank':8,
      'tensor_derivatives':tensor, 'triangular_rank':4, 'triangular_derivatives':tri,
      'connection_change_closed':True, 'nonzero_dq_u_entries':nonzero(dq_u),
      'ambient_derivatives_are_cocycles':False,
      'hypersurface_form_relation':'sum_j partial_j(F) dx_j = 0 in Omega_(S/(F))',
      'same_object_E11_global_map_constructed':False,
      'missing':['projective grading and sheaf realization', 'Cech connection-transition corrections',
                 '564 actual cocycles', 'global supertrace and fixed period projection'],
      'automatic_promotions':0}


if __name__ == '__main__':
    from theory257_adjudication import install, json_data
    install('theory262-atiyah.json', json_data(compute()))
