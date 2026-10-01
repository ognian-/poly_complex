"""Named geometric constructors, not numerical proxies for arbitrary geometry.

The source-scoped theorems are recorded separately in theory345-geometric.md.
This executable slice constructs a Veronese conic, actual A1 bundle maps,
constant P1xP1 DVR families/cycles, a degree-two finite-flat map, and product
Fubini--Study forms. No caller-supplied Hodge lift or geometric assertion binds.
"""
from copy import deepcopy
from fractions import Fraction
from itertools import combinations

from theory316_services import literal

BASELINE = '098a568df5635a33613ebea6368ca7bc76ac10b4'
SCHEMA = 'Theory345NamedGeometricInput-v1'
INPUT_SORT = 'NamedGeometricConstructionInput'
OUTPUT_SORT = 'NativeNamedGeometricConstruction'
MODES = ('cox-conic', 'rank-minors', 'chow-specialization',
         'degree-two-transfer', 'kahler-cone')
SOURCE_PINS = {
    'cox': dict(arxiv='2609.39309v1', archive_sha256=
                '0758c379b55d1a799c2b28ce571a80e50313c1b1618953f98016de288c0c8fa8',
                resolution_sha256='3654a19d234e6c5300f24127023bc90967b16fa96fffd7d45f359a4b7e02b4c0',
                minors_sha256='469f30b53d38d856302e4628573abc8969186b33d565acbbb603f5b489eb41ba'),
    'chow': dict(arxiv='2609.38801v1', archive_sha256=
                 '1a1bb0b373c39ac533e4c61ef7a9eb5e3391c30d63b326010e2cddc7c7a60428',
                 tex_sha256='0006aa05519d8d31ac01d454f5716303491296d3d872e959371a1418bf561229'),
    'kahler': dict(arxiv='2609.40238v1', archive_sha256=
                   'de10bf3915f95fea544feff3a14f04c3d6b8d35e6b0d307bd68e8f784b0f3a9e',
                   tex_sha256='7d3605f99cc3001f786b2e5b7ad315cb1b2edc534bc20b9da88b0b2095837763'),
}


def characteristic(p):
    """Small exact arithmetic bound, not a restriction in the written proof."""
    if type(p) is not int or p < 0 or p > 101 or p == 1:
        raise ValueError('characteristic must be zero or a prime at most101')
    if p and any(p % d == 0 for d in range(2, int(p**0.5)+1)):
        raise ValueError('prime characteristic')
    return p


def rational(x):
    if type(x) is int:
        q = Fraction(x)
    elif type(x) is str and len(x) <= 160:
        try:
            q = Fraction(x)
        except (ValueError, ZeroDivisionError):
            raise ValueError('canonical exact rational') from None
        if str(q) != x:
            raise ValueError('canonical exact rational')
    else:
        raise ValueError('exact rational integer/string, no float or boolean')
    if max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 256:
        raise ValueError('rational arithmetic bound256bits')
    return q


def scalar(x, p):
    if p:
        if type(x) is not int or abs(x).bit_length() > 256:
            raise ValueError('prime-field integer coefficient')
        return x % p
    return rational(x)


def normal(x, p):
    return x % p if p else Fraction(x)


def inverse(x, p):
    if not x:
        raise ValueError('nonzero scalar required')
    return pow(int(x), -1, p) if p else 1/Fraction(x)


def wire(x, p=0):
    if isinstance(x, list):
        return [wire(v, p) for v in x]
    return int(x) % p if p else str(Fraction(x))


def padd(a, b, p=0):
    # For homogeneous conic polynomials lengths retain their specified degree;
    # for affine A1 polynomials an explicit trim is used below.
    if len(a) != len(b):
        raise ValueError('polynomial homogeneous degree/affine padding mismatch')
    return [normal(x+y, p) for x, y in zip(a, b)]


def pscale(c, a, p=0):
    return [normal(c*x, p) for x in a]


def pmul(a, b, p=0):
    c = [normal(0, p)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = normal(c[i+j]+x*y, p)
    return c


def transform_polys(G, polys, p):
    return [[normal(sum(G[i][j]*polys[j][k] for j in range(len(polys))), p)
             for k in range(len(polys[0]))] for i in range(len(G))]


def matrix_inverse(A, p):
    n = len(A)
    R = [list(row)+[normal(int(i == j), p) for j in range(n)]
         for i, row in enumerate(A)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if R[i][j]), None)
        if pivot is None:
            raise ValueError('actual projective image transform must be invertible')
        R[j], R[pivot] = R[pivot], R[j]
        R[j] = [normal(inverse(R[j][j], p)*x, p) for x in R[j]]
        for i in range(n):
            if i != j:
                c = R[i][j]
                R[i] = [normal(x-c*y, p) for x, y in zip(R[i], R[j])]
    return [row[n:] for row in R]


def conic_constructor(p=0, image_transform=None, map_kind='veronese'):
    """Actual map G[s^2:st:t^2], Euler cone, differential and normal map."""
    p = characteristic(p)
    if map_kind == 'frobenius-veronese':
        if not p:
            raise ValueError('Frobenius is only a positive-characteristic map')
        # The honest degree2p map [s^(2p):s^p t^p:t^(2p)] has all partials0.
        exponents = [(2*p, 0), (p, p), (0, 2*p)]
        if any(a % p or b % p for a, b in exponents):
            raise ArithmeticError('Frobenius derivative reconstruction')
        raise ValueError('unramified guard: Frobenius differential is zero')
    if map_kind != 'veronese':
        raise ValueError('named actual Veronese map only')
    if image_transform is None:
        image_transform = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    if (type(image_transform) is not list or len(image_transform) != 3 or
            any(type(r) is not list or len(r) != 3 for r in image_transform)):
        raise ValueError('actual3x3 projective image transform')
    G = [[scalar(x, p) for x in row] for row in image_transform]
    Gi = matrix_inverse(G, p)
    f = transform_polys(G, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], p)
    Ds = [[normal(2*a, p), b] for a, b, c in f]
    Dt = [[b, normal(2*c, p)] for a, b, c in f]
    euler = [padd(pscale(2, row, p),
                  pscale(-1, padd(pmul([1, 0], ds, p),
                                  pmul([0, 1], dt, p), p), p), p)
             for row, ds, dt in zip(f, Ds, Dt)]
    if any(x for row in euler for x in row):
        raise ArithmeticError('actual homogeneous Euler mapping-cone relation')
    if p == 2:
        H = transform_polys(G, [[0], [1], [0]], p)
        if any(Ds[i] != pmul([0, 1], H[i], p) or
               Dt[i] != pscale(-1, pmul([1, 0], H[i], p), p)
               for i in range(3)):
            raise ArithmeticError('descended characteristic-two Jacobian')
        columns, source_degrees = [f, H], [0, 2]
        base_minors = [[1, 0, 0], [0, 0, 0], [0, 0, -1]]
    else:
        columns, source_degrees = [Ds, Dt], [1, 1]
        base_minors = [[2, 0, 0], [0, 4, 0], [0, 0, 2]]
    pairs = list(combinations(range(3), 2))
    minors = [padd(pmul(columns[0][i], columns[1][j], p),
                   pscale(-1, pmul(columns[0][j], columns[1][i], p), p), p)
              for i, j in pairs]
    W = [[normal(G[i][a]*G[j][b]-G[i][b]*G[j][a], p)
          for a, b in pairs] for i, j in pairs]
    Wi = matrix_inverse(W, p)
    if minors != transform_polys(W, base_minors, p):
        raise ArithmeticError('actual wedge-square image-change minors')
    recovered = transform_polys(Wi, minors, p)
    if recovered != [[normal(x, p) for x in row] for row in base_minors]:
        raise ArithmeticError('lossless minor ideal recovery')
    # Pullback of the conic equation's gradient, changed by G inverse.
    q0 = [[0, 0, 1], [0, -2, 0], [1, 0, 0]]
    q = [[normal(sum(q0[i][k]*Gi[i][j] for i in range(3)), p)
          for k in range(3)] for j in range(3)]
    for col in columns:
        products = [pmul(a, b, p) for a, b in zip(q, col)]
        if any(normal(sum(row[k] for row in products), p)
               for k in range(len(products[0]))):
            raise ArithmeticError('explicit normal-surjection composition')
    psi = [[columns[j][i] for j in range(2)] for i in range(3)]
    return dict(model='G*Veronese:P1->P2', characteristic=p,
                geometric_field='algebraic closure of Q' if not p else f'algebraic closure of F{p}',
                homogeneous_order='s^d,s^(d-1)t,...,t^d', image_transform=wire(G, p),
                image_transform_inverse=wire(Gi, p), map_polynomials=wire(f, p),
                differential_s=wire(Ds, p), differential_t=wire(Dt, p),
                cone_first_map=[wire(normal(2,p),p),'-s','-t'], euler_relation_zero=True,
                beta_bar=wire(normal(2, p),p), E_line_degrees=source_degrees,
                F_line_degrees=[2, 2, 2], psi=wire(psi, p),
                maximal_minors=wire(minors, p), wedge_basis_inverse=wire(Wi, p),
                recovered_base_minors=wire(recovered, p),
                basepoint_free_minor_generators=['s^2', 't^2'],
                unramified_everywhere=True,
                inverse_image_chart_differentials=([['1','0'],['0','1']] if p==2
                                                   else [['1','2u'],['2v','1']]),
                normal_surjection=wire(q, p), normal_line_degree=4,
                normal_bundle='O_P1(4)',
                proof_routes=['Euler cone and basepoint-free maximal minors',
                              'smooth conic Cartier divisor:O_P2(2)|P1'],
                arbitrary_toric_family_constructed=False,
                formal_verification=False, automatic_promotions=0)


def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def poly_divide(a, b, p):
    a, b = trim(a), trim(b)
    if not any(b):
        raise ValueError('polynomial division by zero')
    q = [normal(0, p)]*max(1, len(a)-len(b)+1)
    while any(a) and len(a) >= len(b):
        d, c = len(a)-len(b), normal(a[-1]*inverse(b[-1], p), p)
        q[d] = c
        for i, x in enumerate(b):
            a[d+i] = normal(a[d+i]-c*x, p)
        a = trim(a)
    return trim(q), a


def poly_gcd(a, b, p):
    a, b = trim(a), trim(b)
    while any(b):
        a, b = b, poly_divide(a, b, p)[1]
    return pscale(inverse(a[-1], p), a, p) if any(a) else [normal(0, p)]


def affine_add(a,b,p):
    width=max(len(a),len(b))
    return trim(padd(a+[normal(0,p)]*(width-len(a)),
                     b+[normal(0,p)]*(width-len(b)),p))


def bezout_gcd(a,b,p):
    """Monic gcd with actual polynomial combination, including zero minors."""
    r,s,t = trim(a),[normal(1,p)],[normal(0,p)]
    rp,sp,tp = trim(b),[normal(0,p)],[normal(1,p)]
    while any(rp):
        q,remainder=poly_divide(r,rp,p)
        r,rp=rp,remainder
        s,sp=sp,affine_add(s,pscale(-1,pmul(q,sp,p),p),p)
        t,tp=tp,affine_add(t,pscale(-1,pmul(q,tp,p),p),p)
    if not any(r):
        return r,s,t
    u=inverse(r[-1],p)
    return pscale(u,r,p),pscale(u,s,p),pscale(u,t,p)


def matrix_rank(A, p):
    R = deepcopy(A)
    r = 0
    for j in range(len(R[0])):
        i = next((i for i in range(r, len(R)) if R[i][j]), None)
        if i is None:
            continue
        R[r], R[i] = R[i], R[r]
        R[r] = [normal(inverse(R[r][j], p)*x, p) for x in R[r]]
        for i in range(r+1, len(R)):
            c = R[i][j]
            R[i] = [normal(x-c*y, p) for x, y in zip(R[i], R[r])]
        r += 1
        if r == len(R):
            break
    return r


def rank_minor_constructor(matrix, point, p=0):
    """Actual O_A1^2 -> O_A1^m, m=2 or3; retain scheme multiplicities."""
    p = characteristic(p)
    if (type(matrix) is not list or len(matrix) not in (2, 3) or
            any(type(row) is not list or len(row) != 2 for row in matrix)):
        raise ValueError('actual2-column matrix on A1 with2or3 target rows')
    A = []
    for row in matrix:
        entries = []
        for a in row:
            if type(a) is not list or not 1 <= len(a) <= 3:
                raise ValueError('literal affine polynomial coefficients degree<=2')
            entries.append(trim([scalar(x, p) for x in a]))
        A.append(entries)
    pairs = list(combinations(range(len(A)), 2))
    minors = []
    for i, j in pairs:
        a, b = pmul(A[i][0], A[j][1], p), pmul(A[j][0], A[i][1], p)
        width = max(len(a), len(b))
        minors.append(trim(padd(a+[normal(0,p)]*(width-len(a)),
                               pscale(-1,b+[normal(0,p)]*(width-len(b)),p),p)))
    if not any(any(a) for a in minors):
        raise ValueError('generic rank2 is required; different generic-rank stratum')
    g,coefficients = [normal(0,p)],[]
    for a in minors:
        g,left,right = bezout_gcd(g,a,p)
        coefficients=[trim(pmul(left,c,p)) for c in coefficients]+[right]
    # k[z] is a PID: this is the scheme ideal, not a sampled vanishing test.
    divisions = [poly_divide(a, g, p) for a in minors]
    if any(any(r) for q, r in divisions):
        raise ArithmeticError('actual determinantal ideal generator')
    combination=[normal(0,p)]
    for c,a in zip(coefficients,minors):
        combination=affine_add(combination,pmul(c,a,p),p)
    if combination!=g:
        raise ArithmeticError('determinantal ideal Bezout reconstruction')
    z = scalar(point, p)
    fibre = [[normal(sum(c*z**i for i, c in enumerate(a)), p) for a in row]
             for row in A]
    rank = matrix_rank(fibre, p)
    nonempty = len(g) > 1  # After algebraic closure; not finite-field sampling.
    expected = len(A)-1
    return dict(model='actual trivial-bundle morphism on A1', characteristic=p,
                polynomial_order='1,z,z^2,...', source_rank=2, target_rank=len(A),
                matrix=wire(A, p), maximal_minor_rows=[list(v) for v in pairs],
                maximal_minors=wire(minors, p), determinantal_ideal_generator=wire(g, p),
                minor_quotients=wire([v[0] for v in divisions], p),
                ideal_bezout_coefficients=wire(coefficients,p),
                geometric_jump_nonempty=nonempty,
                actual_pure_codimension=1 if nonempty else None,
                determinantal_scheme_length=len(g)-1 if nonempty else 0,
                generic_rank=2, point=wire(z,p), fibre_matrix=wire(fibre,p),
                fibre_rank=rank, first_jump_at_point=rank<2, cokernel_dimension_jump=2-rank,
                expected_porteous_codimension=expected,
                expected_codimension_hypothesis_holds=nonempty and expected==1,
                fundamental_cycle_automatically_identified=False,
                normal_bundle_cohomology_binding=None,
                cycle_boundary='supplied bundle map gives minors; normal-family and Chow-class bindings absent',
                automatic_promotions=0)


# CH*(P1xP1)_Q basis1,V,H,P=VH; source-first/target-second correspondence.
CHOW_BASIS = ('1', 'V', 'H', 'VH')
CYCLE_PAIRS = ((0, 3), (1, 1), (1, 2), (2, 1), (2, 2), (3, 0))
CORRESPONDENCE_BASIS = ('1 x VH', 'V x V', 'V x H',
                        'H x V', 'H x H', 'VH x 1')
DELTA = [Fraction(v) for v in (1, 0, 1, 1, 0, 1)]


def chow_product(a, b):
    if len(a) != 4 or len(b) != 4:
        raise ValueError('four actual Chow-ring coordinates')
    return [a[0]*b[0], a[0]*b[1]+a[1]*b[0], a[0]*b[2]+a[2]*b[0],
            a[0]*b[3]+a[3]*b[0]+a[1]*b[2]+a[2]*b[1]]


def basis_vector(i, length=4):
    return [Fraction(int(i == j)) for j in range(length)]


def cycle_compose(left, right):
    """p13_*(p12^*right . p23^*left), actual product-cycle contraction."""
    out = [Fraction(0)]*6
    for i, (a, b) in enumerate(CYCLE_PAIRS):
        for j, (c, d) in enumerate(CYCLE_PAIRS):
            middle = chow_product(basis_vector(d), basis_vector(a))[3]
            if middle:
                out[CYCLE_PAIRS.index((c, b))] += left[i]*right[j]*middle
    return out


def cycle_action(cycle, z):
    out = [Fraction(0)]*4
    for x, (a, b) in zip(cycle, CYCLE_PAIRS):
        out[b] += x*chow_product(z, basis_vector(a))[3]
    return out


def exact_vector(xs, length):
    if type(xs) is not list or len(xs) != length:
        raise ValueError(f'exact literal cycle coordinates length{length}')
    return [rational(x) for x in xs]


def constant_model(p):
    p = characteristic(p)
    field = 'Q' if p == 0 else f'F{p}'
    return dict(DVR=field+'[[pi]]', uniformizer='pi', fraction_field=field+'((pi))',
                residue_field=field, X='P1_R x_R P1_R', Y='P1_R', ambient_tensor_power=2,
                model_constructor='product of relative projective lines over named DVR',
                smooth=True, proper=True, projective=True,
                sections=dict(V='{[1:0]} x P1_R', H='P1_R x {[1:0]}',
                              point='([1:0],[1:0])'),
                cycle_coefficients='Q;not residue-field coefficients',
                Chow_ring='Q[V,H]/(V^2,H^2)', integral_VH=1,
                arbitrary_family_or_Hodge_lift_supplied=False)


def chow_specialization_constructor(p, projector, inclusion, retraction):
    model = constant_model(p)
    P, A, B = [exact_vector(v,6) for v in (projector,inclusion,retraction)]
    if cycle_compose(P,P) != P:
        raise ValueError('supplied algebraic correspondence is not an idempotent projector')
    if cycle_compose(A,P) != A or cycle_compose(P,B) != B:
        raise ValueError('supplied correspondences do not bind the projector summand')
    if cycle_compose(B,A) != P:
        raise ValueError('supplied split correspondence beta*alpha must equal projector')
    # Named relative section products extend each coordinate to Xx_R X.
    # Their reductions are the same named cycles, with identical contractions.
    tate = [basis_vector(i,6) for i in (5,3,2,0)]
    if any(cycle_compose(x,y) != (x if i==j else [Fraction(0)]*6)
           for i,x in enumerate(tate) for j,y in enumerate(tate)):
        raise ArithmeticError('four relative orthogonal Tate projectors')
    if [sum(c[i] for c in tate) for i in range(6)] != DELTA:
        raise ArithmeticError('actual diagonal decomposition')
    return dict(model=model, correspondence_basis=list(CORRESPONDENCE_BASIS),
                variance='source-first,target-second;composition via middle intersection and pushforward',
                generic_fibre_cycles=wire([P,A,B]), special_fibre_cycles=wire([P,A,B]),
                specialization_coordinate_map=wire([basis_vector(i,6) for i in range(6)]),
                supplied_projector_idempotent=True, supplied_split_relation=True,
                specialized_projector_idempotent=True, specialized_split_relation=True,
                four_orthogonal_tate_projectors=dict(zip(('pi0','piV','piH','pi4'),wire(tate))),
                diagonal_cycle=wire(DELTA),
                projector_action_columns=wire([cycle_action(P,basis_vector(i)) for i in range(4)]),
                motive_scope='supplied rational projector summand of constant h(P1xP1)',
                universal_specialization_theorem_executed=False,
                Hodge_lift_constructed=False, general_supersingular_Tate_claim=False,
                automatic_promotions=0)


def degree_two_constructor(p, cycle):
    model = constant_model(p)
    z = exact_vector(cycle,4)
    # Actual relative graph equations: S*t^2-T*s^2=0, U*v-V*u=0.
    graph = [Fraction(v) for v in (1,0,2,1,0,2)]
    transpose = [graph[CYCLE_PAIRS.index((b,a))] for a,b in CYCLE_PAIRS]
    twice_delta = [2*x for x in DELTA]
    if cycle_compose(graph,transpose) != twice_delta:
        raise ArithmeticError('graph push-pull degree2 cycle identity')
    pull = lambda a: cycle_action(transpose,a)
    push = lambda a: cycle_action(graph,a)
    for i in range(4):
        for j in range(4):
            a,b = basis_vector(i),basis_vector(j)
            if pull(chow_product(a,b)) != chow_product(pull(a),pull(b)):
                raise ArithmeticError('actual pullback ring homomorphism')
            if push(chow_product(pull(a),b)) != chow_product(a,push(b)):
                raise ArithmeticError('actual projection formula')
    return dict(model=model, map='([s:t],[u:v])->([s^2:t^2],[u:v])',
                finite_flat_degree=2, affine_extension='R[z,y]->R[x,y];z->x^2',
                free_module_basis=['1','x'], relation='x^2-z',
                graph_divisor_classes=['2V_source+V_target','H_source+H_target'],
                graph_cycle=wire(graph), transpose_graph_cycle=wire(transpose),
                chow_basis=list(CHOW_BASIS), input_cycle=wire(z),
                pullback_diagonal=['1','2','1','2'], pushforward_diagonal=['2','1','2','1'],
                pullback=wire(pull(z)), pushforward=wire(push(z)),
                push_pull=wire(push(pull(z))), degree_multiple=wire([2*x for x in z]),
                graph_push_pull=wire(cycle_compose(graph,transpose)),
                rational_split_retraction_cycle=wire([x/2 for x in graph]),
                specialization_preserves_graph_and_transpose=True,
                separable=p!=2, unramified=False,
                ramification_boundary='finite-flat push-pull does not require unramifiedness;char2 inseparable remains degree2',
                arbitrary_degree_two_cover_supplied=False, automatic_promotions=0)


def kahler_constructor(a, b):
    """Actual product FS form over C; diagnostic output may be nonpositive."""
    a,b = rational(a),rational(b)
    positive = a>0 and b>0
    return dict(model='P1_C x P1_C', coefficient_slice='Q subset R',
                alpha_coefficients=wire([a,b]), chi_coefficients=['1','1'],
                cup_square=wire(2*a*b), mixed_with_chi=wire(a+b),
                intersections_with_V_H=wire([b,a]),
                actual_form='a*pr1^omega_FS+b*pr2^omega_FS;integral_P1(omega_FS)=1',
                relative_hermitian_eigenvalues=wire([a,b]),
                component_containing_chi=positive, positive_form_constructed=positive,
                top_square_positive=2*a*b>0,
                top_and_mixed_positive=(2*a*b>0 and a+b>0),
                negative_branch_positive_square=(a<0 and b<0),
                curve_obstructions=[name for name,c in (('V',b),('H',a)) if c<=0],
                positive_path_to_chi_coefficients=[wire([a,b]),['1','1']] if positive else None,
                straight_path_affine_coefficients=wire([[a,1-a],[b,1-b]]) if positive else None,
                positive_path_parameter_interval='0<=t<=1',
                arbitrary_compact_Kahler_geometry_constructed=False,
                nonlinear_Hessian_solution_constructed=False,
                formal_verification=False, automatic_promotions=0)


def fixture(mode='cox-conic'):
    if type(mode) is not str or mode not in MODES:
        raise ValueError('named geometric construction mode')
    common = dict(schema=SCHEMA,input_sort=INPUT_SORT,baseline=BASELINE,mode=mode,
                  source_pins=deepcopy(SOURCE_PINS),
                  realization='named actual maps,families,algebraic cycles and product forms only',
                  authority='receiver-local written proof and exact finite companion;source theorem distinct',
                  automatic_promotions=0)
    if mode=='cox-conic':
        common.update(characteristic=0,map_kind='veronese',
                      image_transform=[[1,0,0],[0,1,0],[0,0,1]],
                      normal_guard='everywhere-injective-differential;characteristic-aware-E')
    elif mode=='rank-minors':
        common.update(characteristic=0,matrix=[[[1],[0]],[[0],[0,1]]],point='0',
                      cycle_guard='actual-minor-scheme;no-automatic-Porteous-cycle-or-normal-family-binding')
    elif mode=='chow-specialization':
        c = ['0','1/2','1/2','1/2','1/2','0']
        common.update(characteristic=3,projector=c,inclusion=list(c),retraction=list(c),
                      family_guard='constant-P1xP1-over-named-DVR;smooth-proper-from-constructor',
                      coefficient='rational-Chow-correspondences;not-Hodge-labels')
    elif mode=='degree-two-transfer':
        common.update(characteristic=3,cycle=['1','2','3','4'],
                      family_guard='constant-P1xP1-over-named-DVR;actual-coordinate-square-map',
                      coefficient='rational-Chow-correspondences;finite-flat-degree2-not-etale')
    else:
        common.update(a='2',b='3',
                      branch='component-containing-chi;not-top-self-intersection-only',
                      coefficient='exact-rational-slice-of-real-(1,1)-classes-on-P1xP1_C')
    return common


def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:
        raise ValueError('literal geometric packet')
    expected = fixture(packet.get('mode'))
    variable = {
        'cox-conic': {'characteristic','map_kind','image_transform'},
        'rank-minors': {'characteristic','matrix','point'},
        'chow-specialization': {'characteristic','projector','inclusion','retraction'},
        'degree-two-transfer': {'characteristic','cycle'},
        'kahler-cone': {'a','b'},
    }[packet['mode']]
    if (set(packet)!=set(expected) or
            any(type(packet[k]) is not type(v) or packet[k]!=v
                for k,v in expected.items() if k not in variable)):
        raise ValueError('changed realization/source/coefficient/branch/authority guard')
    mode = packet['mode']
    if mode=='cox-conic':
        result = conic_constructor(packet['characteristic'],packet['image_transform'],packet['map_kind'])
    elif mode=='rank-minors':
        result = rank_minor_constructor(packet['matrix'],packet['point'],packet['characteristic'])
    elif mode=='chow-specialization':
        result = chow_specialization_constructor(packet['characteristic'],packet['projector'],
                                                  packet['inclusion'],packet['retraction'])
    elif mode=='degree-two-transfer':
        result = degree_two_constructor(packet['characteristic'],packet['cycle'])
    else:
        result = kahler_constructor(packet['a'],packet['b'])
        if not result['component_containing_chi']:
            raise ValueError('positive-component guard: require a>0,b>0;top-square-only rejected')
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=result),
                output_sort=OUTPUT_SORT,automatic_promotions=0)


analyze = execute = receive_packet


def certificate():
    return dict(schema='Theory345NamedGeometricCertificate-v1',baseline=BASELINE,
                modes=list(MODES),source_pins=deepcopy(SOURCE_PINS),
                literal_fixtures={m:fixture(m) for m in MODES},
                authority='written finite named-construction proofs;not formal/source-global realization',
                automatic_promotions=0)
