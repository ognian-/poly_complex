"""Exact addressed R_B diagram descent; proof in theory341-uniform.md.

Gaussian elimination selects individual gauges, not an R_B-linear section.
"""
from copy import deepcopy
from theory329_completion import integer
from theory340_uniform import add, neg, mul, matrix

BASELINE = '949c1e310c211fb4120f48e9f986957bacd9cf43'
FOUNDATION = '09ab15092bd5e9c9113a065f8a4c69dc8ab4f84f'
BLIND = '76e2661fdcc6c31b07c3353d58eb8da7eac00d851e0cb423ab41934da4b52f81'
MODES = ('simultaneous-descent', 'cycle-obstruction', 'nonunit-obstruction')


def fixture(mode='simultaneous-descent'):
    if type(mode) is not str or mode not in MODES:
        raise ValueError('literal diagram mode')
    one, x = [1, 0], [0, 1]
    nodes = ['v0', 'v1', 'v2']
    edges = [dict(id='e01', source='v0', target='v1', beta=one, alpha=one, h=one),
             dict(id='e12', source='v1', target='v2', beta=one, alpha=one, h=x),
             dict(id='e20', source='v2', target='v0', beta=one, alpha=one,
                  h=[2, 2] if mode == 'simultaneous-descent' else [2, 0])]
    if mode == 'nonunit-obstruction':
        nodes = ['v0', 'v1']
        edges = [dict(id='e01', source='v0', target='v1', beta=x, alpha=x, h=one)]
    return deepcopy(dict(schema='Theory341PrincipalPartDiagramInput-v1',
        input_sort='PrincipalPartDiagramInput', baseline=BASELINE, foundation=FOUNDATION,
        blind_sha256=BLIND, mode=mode, ell=3, B=2, nodes=nodes, edges=edges,
        category='ordinary-A-modules-with-chosen-sections',
        coefficient='A=F_ell[[x]];R_B=A/(x^B);End_A-only',
        realization='named-D_B-restrictions;infinite-tail-not-inferred',
        occurrence_rule='addressed-loops-and-parallel-edges-retained',
        chain_rule='C0-node-gauges-to-C1-edge-defects;no-unsupplied-C2',
        choice_rule='RREF-individual-gauge-not-module-linear-selector',
        authority='written ordinary-module theorem + exact finite native companion',
        automatic_promotions=0))


def field_prime(ell):
    integer(ell, 2, 31)
    if any(ell % d == 0 for d in range(2, int(ell ** .5) + 1)):
        raise ValueError('prime coefficient required')
    return ell


def mv(a, v, ell):
    return [sum(x*y for x, y in zip(row, v)) % ell for row in a]


def product(a, b, ell):
    if not a:
        return []
    if not b:
        return [[] for _ in a]
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) % ell
             for j in range(len(b[0]))] for i in range(len(a))]


def solve(a, h, ell, ncols):
    """Solve A u=-h with retained row transformations and exact witnesses."""
    rows = len(a)
    r = deepcopy(a)
    t = [[int(i == j) for j in range(rows)] for i in range(rows)]
    pivots, pos = [], 0
    for col in range(ncols):
        hit = next((i for i in range(pos, rows) if r[i][col] % ell), None)
        if hit is None:
            continue
        r[pos], r[hit] = r[hit], r[pos]
        t[pos], t[hit] = t[hit], t[pos]
        inv = pow(r[pos][col], -1, ell)
        r[pos] = [(x*inv) % ell for x in r[pos]]
        t[pos] = [(x*inv) % ell for x in t[pos]]
        for i in range(rows):
            if i != pos:
                c = r[i][col]
                r[i] = [(x-c*y) % ell for x, y in zip(r[i], r[pos])]
                t[i] = [(x-c*y) % ell for x, y in zip(t[i], t[pos])]
        pivots.append(col)
        pos += 1
        if pos == rows:
            break
    obstruction = mv(t[pos:], h, ell)
    free = [j for j in range(ncols) if j not in pivots]
    basis = []
    for j in free:
        v = [0]*ncols
        v[j] = 1
        for i, p in enumerate(pivots):
            v[p] = -r[i][j] % ell
        if any(mv(a, v, ell)):
            raise ArithmeticError('kernel vector')
        basis.append(v)
    consistent = not any(obstruction)
    chosen = None
    witness = None
    if consistent:
        rhs = mv(t, neg(h, ell), ell)
        chosen = [0]*ncols
        for i, p in enumerate(pivots):
            chosen[p] = rhs[i]
        if add(mv(a, chosen, ell), h, ell) != [0]*rows:
            raise ArithmeticError('simultaneous polynomial gauge')
    else:
        j = next(i for i, value in enumerate(obstruction) if value)
        lam = t[pos+j]
        if any(sum(lam[i]*a[i][k] for i in range(rows)) % ell for k in range(ncols)):
            raise ArithmeticError('left-null witness')
        witness = dict(lambda_coefficients=lam, pairing_with_h=obstruction[j],
                       lambda_D_zero=True)
    if product(t, a, ell) != r:
        raise ArithmeticError('row equivalence')
    return dict(rank=pos, kernel_dimension=ncols-pos, cokernel_dimension=rows-pos,
                row_reduced_operator=r, row_transform=t, cokernel_coordinates=obstruction,
                simultaneous_gauge_exists=consistent, chosen_vector=chosen,
                kernel_basis=basis, solution_count=ell**len(free) if consistent else 0,
                obstruction_witness=witness)


def build_operator(nodes, edges, B, ell):
    ncols = len(nodes)*B
    a = []
    for e in edges:
        beta, alpha = matrix(e['beta'], ell), matrix(e['alpha'], ell)
        src, dst = nodes.index(e['source']), nodes.index(e['target'])
        for k in range(B):
            row = [0]*ncols
            for j in range(B):
                row[src*B+j] = (row[src*B+j]+beta[k][j]) % ell
                row[dst*B+j] = (row[dst*B+j]-alpha[k][j]) % ell
            a.append(row)
    return a


def nilpotent_blocks(count, B):
    return [[int(i//B == j//B and i % B == j % B + 1)
             for j in range(count*B)] for i in range(count*B)]


def hidden_tail_control(B=2, ell=3):
    """A finite Laurent witness for the separate full-module theorem."""
    integer(B, 1, 4)
    field_prime(ell)
    return dict(truncated_cycle=[0]*B, full_cycle_polynomial=[[B, 1]],
                probe_laurent_exponent=-B-1, output_laurent_exponent=-1,
                full_cycle_nonzero_on_named_principal_part=True,
                all_ordinary_gauges_obstructed='written identity-action cycle proof',
                actual_Baer_retraction_or_section_executed=False)


def receive_packet(p):
    if type(p) is not dict:
        raise ValueError('literal principal-part diagram')
    expected = fixture(p.get('mode'))
    variable = {'ell', 'B', 'nodes', 'edges'}
    if set(p) != set(expected) or any(type(p[k]) is not type(v) or p[k] != v
                                      for k, v in expected.items() if k not in variable):
        raise ValueError('changed coefficient, choice, topology, rank or authority guard')
    ell, B = field_prime(p['ell']), integer(p['B'], 1, 4)
    nodes, edges = deepcopy(p['nodes']), deepcopy(p['edges'])
    if type(nodes) is not list or not 1 <= len(nodes) <= 5:
        raise ValueError('bounded nodes')
    if any(type(x) is not str or not x or len(x) > 64 for x in nodes) or len(set(nodes)) != len(nodes):
        raise ValueError('distinct literal node addresses')
    if type(edges) is not list or len(edges) > 8:
        raise ValueError('bounded addressed occurrences')
    ids = []
    for e in edges:
        if type(e) is not dict or set(e) != {'id', 'source', 'target', 'beta', 'alpha', 'h'}:
            raise ValueError('exact edge fields')
        if type(e['id']) is not str or not e['id'] or len(e['id']) > 64:
            raise ValueError('literal edge address')
        if any(type(e[k]) is not str or e[k] not in nodes for k in ('source', 'target')):
            raise ValueError('declared incidence endpoints')
        ids.append(e['id'])
        for k in ('alpha', 'beta', 'h'):
            if type(e[k]) is not list or len(e[k]) != B:
                raise ValueError('exact polynomial coefficients')
            for value in e[k]:
                integer(value, 0, ell-1)
    if len(set(ids)) != len(ids):
        raise ValueError('distinct occurrence addresses')
    a = build_operator(nodes, edges, B, ell)
    h = [x for e in edges for x in e['h']]
    result = solve(a, h, ell, len(nodes)*B)
    xd, xc = nilpotent_blocks(len(nodes), B), nilpotent_blocks(len(edges), B)
    if product(a, xd, ell) != product(xc, a, ell):
        raise ArithmeticError('operator is not module-linear')
    locals_ = []
    for e in edges:
        ae = build_operator(nodes, [e], B, ell)
        locals_.append(dict(edge=e['id'], soluble=solve(ae, e['h'], ell, len(nodes)*B)['simultaneous_gauge_exists']))
    result.update(operator=a, defect=h, nodes=nodes, edge_ids=ids,
                  all_individual_edges_soluble=all(x['soluble'] for x in locals_),
                  edge_solubility=locals_, x_commutation_verified=True,
                  coefficient_actions_are_units=all(e[k][0] != 0 for e in edges for k in ('alpha', 'beta')),
                  identity_actions=all(e[k] == [1]+[0]*(B-1) for e in edges for k in ('alpha', 'beta')),
                  chosen_gauges=(None if result['chosen_vector'] is None else
                                 [result['chosen_vector'][i*B:(i+1)*B] for i in range(len(nodes))]),
                  module_linear_selector_claim=False, infinite_descent_inferred=False,
                  full_ordinary_hidden_tail_control=hidden_tail_control(B, ell),
                  output_sort='NativePrincipalPartDiagramDescent')
    return dict(accepted=True, analysis=dict(input=deepcopy(p), result=result), automatic_promotions=0)


execute = analyze = receive_packet


def certificate():
    return dict(schema='Theory341PrincipalPartDiagramEvidence-v1',
                cases={m: receive_packet(fixture(m)) for m in MODES},
                authority='exact finite native diagrams + separate written full-module theorem',
                automatic_promotions=0)
