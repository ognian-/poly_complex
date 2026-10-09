"""Exact finite cochain metric transport; no geometric realization is inferred."""
from copy import deepcopy
from fractions import Fraction as F
from theory316_services import literal

INPUT_SORT = SCHEMA = 'Theory346FiniteMetricInput-v1'
OUTPUT_SORT = 'NativeFiniteMetricTransport'


def transpose(a): return [list(x) for x in zip(*a)]
def eye(n): return [[F(i == j) for j in range(n)] for i in range(n)]
def zero(m, n): return [[F(0) for _ in range(n)] for _ in range(m)]
def add(a, b): return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]
def scale(c, a): return [[c*x for x in r] for r in a]
def mul(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(r, s)) for s in bt] for r in a]
def trace(a): return sum(a[i][i] for i in range(len(a)))
def strings(a): return [[str(x) for x in r] for r in a]


def rref(a):
    a = deepcopy(a); pivots = []; r = 0
    for j in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][j]), None)
        if p is None: continue
        a[r], a[p] = a[p], a[r]
        c = a[r][j]; a[r] = [x/c for x in a[r]]
        for i in range(len(a)):
            if i != r:
                c = a[i][j]; a[i] = [x-c*y for x, y in zip(a[i], a[r])]
        pivots.append(j); r += 1
        if r == len(a): break
    return a, pivots


def inverse(a):
    n = len(a); rr, pivots = rref([r+s for r, s in zip(a, eye(n))])
    if pivots[:n] != list(range(n)): raise ValueError('invertible matrix required')
    return [r[n:] for r in rr]


def positive(a, strict=False):
    """Exact Schur-complement PSD test, with a separate SPD requirement."""
    if a != transpose(a): return False
    a = deepcopy(a)
    while a:
        if any(a[i][i] < 0 for i in range(len(a))): return False
        p = next((i for i in range(len(a)) if a[i][i] > 0), None)
        if p is None: return not strict and all(x == 0 for r in a for x in r)
        if strict and any(a[i][i] == 0 for i in range(len(a))): return False
        ids = [i for i in range(len(a)) if i != p]; v = a[p][p]
        a = [[a[i][j]-a[i][p]*a[p][j]/v for j in ids] for i in ids]
    return True


def nullspace(a):
    rr, pivots = rref(a); n = len(a[0]); free = [j for j in range(n) if j not in pivots]
    columns = []
    for j in free:
        v = [F(0)]*n; v[j] = F(1)
        for i, p in enumerate(pivots): v[p] = -rr[i][j]
        columns.append(v)
    return transpose(columns) if columns else [[] for _ in range(n)]


def characteristic(a):
    """Coefficients of det(z I + a), highest degree first, by exact Newton identities."""
    n = len(a); power = eye(n); moments = []
    for _ in range(n):
        power = mul(power, a); moments.append(trace(power))
    coeff = [F(1)]
    for k in range(1, n+1):
        coeff.append(sum((-1)**(i-1)*coeff[k-i]*moments[i-1] for i in range(1, k+1))/k)
    return coeff


def hodge(d, grams):
    dims = [len(g) for g in grams]
    adjoints = [mul(mul(inverse(grams[k]), transpose(v)), grams[k+1]) for k, v in enumerate(d)]
    ranks = [len(rref(v)[1]) for v in d]; lap = []; results = []
    for k, n in enumerate(dims):
        l = zero(n, n)
        if k: l = add(l, mul(d[k-1], adjoints[k-1]))
        if k < len(d): l = add(l, mul(adjoints[k], d[k]))
        if mul(grams[k], l) != transpose(mul(grams[k], l)): raise ArithmeticError('metric adjoint identity')
        b = n-(ranks[k-1] if k else 0)-(ranks[k] if k < len(d) else 0)
        h = nullspace(l)
        p = mul(mul(mul(h, inverse(mul(mul(transpose(h), grams[k]), h))), transpose(h)), grams[k]) if b else zero(n, n)
        if trace(p) != b or mul(p, p) != p or any(x for row in mul(l, p) for x in row):
            raise ArithmeticError('exact harmonic projection')
        coeff = characteristic(l); rank = n-b
        if any(coeff[n-j] for j in range(b)): raise ArithmeticError('harmonic characteristic factor')
        gap = coeff[rank]/coeff[rank-1] if rank else None
        if rank and gap <= 0: raise ArithmeticError('positive complement gap')
        results.append(dict(degree=k, dimension=n, betti=b, ordinary_trace_dimension=n,
            laplacian=strings(l), harmonic_projector=strings(p),
            det_z_plus_l_coefficients=[str(x) for x in coeff],
            gap_lower=str(gap) if gap is not None else None,
            gap_authority='1/Tr(L inverse on kernel complement); exact conservative bound',
            heat_upper=f'{b}+{rank}*exp(-t*{gap})' if rank else str(b)))
        lap.append(l)
    return dict(ranks=ranks, betti=[r['betti'] for r in results],
                adjoints=[strings(a) for a in adjoints], degrees=results)


def rat(x):
    if type(x) is not str or len(x) > 64: raise ValueError('bounded literal rational string')
    try: v = F(x)
    except (ValueError, ZeroDivisionError): raise ValueError('rational coefficient required') from None
    if abs(v.numerator) > 10**12 or v.denominator > 10**12: raise ValueError('bounded coefficient')
    return v


def matrix(a, m, n):
    if type(a) is not list or len(a) != m or any(type(r) is not list or len(r) != n for r in a):
        raise ValueError('exact declared matrix dimensions')
    return [[rat(x) for x in r] for r in a]


def fixture():
    return dict(schema=SCHEMA, dimensions=[2,2,1],
        differentials=[[['1','0'],['0','0']], [['0','1']]],
        baseline_grams=[[['1','0'],['0','1']], [['1','0'],['0','1']], [['1']]],
        grams=[[['1','0'],['0','1']], [['1','1/2'],['1/2','1']], [['1']]],
        metric_lower='1/2', metric_upper='3/2',
        realization='supplied-finite-cochain-complex;geometric-producer-separate',
        trace='ordinary-finite-dimensional', automatic_promotions=0)


def receive_packet(p):
    literal(p)
    if type(p) is not dict or set(p) != set(fixture()): raise ValueError('finite metric packet fields')
    if p['schema'] != SCHEMA or p['realization'] != fixture()['realization'] or p['trace'] != fixture()['trace']:
        raise ValueError('finite receiver and ordinary trace boundary')
    if type(p['automatic_promotions']) is not int or p['automatic_promotions'] != 0:
        raise ValueError('automatic promotions forbidden')
    dims = p['dimensions']
    if type(dims) is not list or not 2 <= len(dims) <= 8 or any(type(n) is not int or not 1 <= n <= 24 for n in dims):
        raise ValueError('bounded nonzero cochain dimensions')
    if any(type(p[k]) is not list or len(p[k]) != count for k, count in
           (('differentials',len(dims)-1),('grams',len(dims)),('baseline_grams',len(dims)))):
        raise ValueError('complete complex and metrics required')
    d = [matrix(a, dims[k+1], dims[k]) for k, a in enumerate(p['differentials'])]
    if any(x for k in range(len(d)-1) for row in mul(d[k+1],d[k]) for x in row):
        raise ValueError('differential square-zero required')
    g0 = [matrix(a,n,n) for a,n in zip(p['baseline_grams'],dims)]
    g = [matrix(a,n,n) for a,n in zip(p['grams'],dims)]
    m,M = rat(p['metric_lower']),rat(p['metric_upper'])
    if not 0 < m <= M or any(not positive(a, True) for a in g0+g): raise ValueError('positive definite metrics')
    if any(not positive(add(a,scale(-m,b))) or not positive(add(scale(M,b),scale(-1,a))) for a,b in zip(g,g0)):
        raise ValueError('supplied uniform metric box failed exact check')
    base,actual = hodge(d,g0),hodge(d,g)
    result = dict(output_sort=OUTPUT_SORT, baseline=base, actual=actual,
        positive_spectrum_comparison=[str(m/M),str(M/m)],
        harmonic_dimension_unchanged=base['betti']==actual['betti'],
        ordinary_trace=True, Hilbert_transport='G_q^(1/2); moving frame terms required for derivatives',
        positive_perturbation_concavity_claimed=False, geometric_flow_or_full_spectrum_produced=False,
        authority='exact rational instances plus separate universal written finite-metric proof',automatic_promotions=0)
    return dict(accepted=True,analysis=dict(input=deepcopy(p),result=result),automatic_promotions=0)


def certificate(): return receive_packet(fixture())['analysis']['result']
