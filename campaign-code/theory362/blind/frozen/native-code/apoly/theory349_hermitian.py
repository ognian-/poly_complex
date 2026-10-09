"""Actual F4 cubic-surface lines, full comparison and integral lattice.

The algebraic producers and finite-field arithmetic are native. Identification
with full l-adic H2 uses the separately stated standard geometry imports in
theory349-hermitian.md. No characteristic-zero or higher-dimensional claim.
"""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_SORT = SCHEMA = 'Theory349HermitianGeneratorInput-v1'
OUTPUT_SORT = 'NativeF4HermitianCycleLattice'
MODES = ('line-lattice', 'plane-divisor-relation', 'primitive-lattice', 'line-relation-compiler')
SOURCE = ROOT.parent / 'poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex'
SOURCE_SHA256 = 'd702e389ce394a0dad7433f2e88480957a4f9e917203e5ab9bbb9fceb96ddb8d'
FIELD = 'F2[w]/(w^2+w+1), elements 0,1,w,w+1 coded 0,1,2,3'


def mul(a, b):
    """Polynomial multiplication in the specified F4, not modulo four."""
    out = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                out ^= 1 << (i+j)
    if out & 4: out ^= 7
    return out


def fpow(a, n):
    out = 1
    for _ in range(n): out = mul(out, a)
    return out


def dot(a, b):
    out = 0
    for x, y in zip(a, b): out ^= mul(x, y)
    return out


def rref(rows, width=4):
    a = [list(row) for row in rows]
    pivots = []
    for j in range(width):
        k = next((k for k in range(len(pivots), len(a)) if a[k][j]), None)
        if k is None: continue
        i = len(pivots)
        a[i], a[k] = a[k], a[i]
        inv = fpow(a[i][j], 2)
        a[i] = [mul(v, inv) for v in a[i]]
        for k in range(len(a)):
            if k != i and a[k][j]:
                c = a[k][j]
                a[k] = [v ^ mul(c, w) for v, w in zip(a[k], a[i])]
        pivots.append(j)
    return tuple(tuple(row) for row in a[:len(pivots)]), tuple(pivots)


def nullspace(rows, width=4):
    a, pivots = rref(rows, width)
    out = []
    for j in range(width):
        if j in pivots: continue
        v = [0]*width; v[j] = 1
        for i, p in enumerate(pivots): v[p] = a[i][j]
        out.append(tuple(v))
    return tuple(out)


def canonical_point(v):
    c = next(x for x in v if x)
    return tuple(mul(x, fpow(c, 2)) for x in v)


def cubic_coefficients(u, v):
    # F(su+tv): coefficients s^3,s^2t,st^2,t^3. In char2 all four
    # binomial coefficients of degree3 equal one.
    return (dot(u, [fpow(x, 2) for x in u]),
            dot([fpow(x, 2) for x in u], v),
            dot(u, [fpow(x, 2) for x in v]),
            dot(v, [fpow(x, 2) for x in v]))


@lru_cache(maxsize=1)
def lines():
    """Exhaust all 357 two-dimensional F4 subspaces, retain polynomial zeros."""
    isotropic = []
    total = 0
    for pivots in combinations(range(4), 2):
        slots = [(i, j) for i, p in enumerate(pivots)
                 for j in range(p+1, 4) if j not in pivots]
        for values in product(range(4), repeat=len(slots)):
            a = [[0]*4 for _ in range(2)]
            for i, p in enumerate(pivots): a[i][p] = 1
            for (i, j), x in zip(slots, values): a[i][j] = x
            total += 1
            if not any(cubic_coefficients(*a)): isotropic.append(tuple(map(tuple, a)))
    assert total == 357 and len(isotropic) == 27 and len(set(isotropic)) == 27
    # Independent explicit producers: three pair partitions, nine choices each.
    paired = set()
    for (i, j), (k, l) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
        for a, b in product((1, 2, 3), repeat=2):
            u, v = [0]*4, [0]*4
            u[i], u[j], v[k], v[l] = a, 1, b, 1
            paired.add(rref([u, v])[0])
    assert paired == set(isotropic)
    return tuple(sorted(isotropic))


def intersection(a, b):
    if a == b: return -1
    dimension = 4-len(rref(a+b)[0])
    assert dimension in (0, 1)
    return dimension


@lru_cache(maxsize=1)
def gram():
    ls = lines()
    return tuple(tuple(intersection(a, b) for b in ls) for a in ls)


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a): return list(map(list, zip(*a)))


def inverse(a):
    n = len(a)
    b = [[Q(v) for v in row]+[Q(i == j) for j in range(n)] for i, row in enumerate(a)]
    for j in range(n):
        p = next((i for i in range(j, n) if b[i][j]), None)
        if p is None: raise ValueError('singular rational matrix')
        b[j], b[p] = b[p], b[j]
        c = b[j][j]; b[j] = [v/c for v in b[j]]
        for i in range(n):
            if i != j:
                c = b[i][j]; b[i] = [v-c*w for v, w in zip(b[i], b[j])]
    return [row[n:] for row in b]


def determinant(a):
    b = [[Q(v) for v in row] for row in a]
    d = Q(1)
    for j in range(len(a)):
        p = next((i for i in range(j, len(a)) if b[i][j]), None)
        if p is None: return Q(0)
        if p != j: b[j], b[p] = b[p], b[j]; d = -d
        c = b[j][j]; d *= c
        for i in range(j+1, len(a)):
            t = b[i][j]/c
            for k in range(j, len(a)): b[i][k] -= t*b[j][k]
    return d


@lru_cache(maxsize=1)
def marked_basis():
    g = gram()
    def extend(chosen, available):
        if len(chosen) == 6: return chosen
        for j, x in enumerate(available):
            result = extend(chosen+(x,), tuple(y for y in available[j+1:] if g[x][y] == 0))
            if result is not None: return result
        return None
    six = extend((), tuple(range(27)))
    assert six is not None
    seventh = next(i for i in range(27) if i not in six and sum(g[i][j] for j in six) == 2)
    return six+(seventh,)


@lru_cache(maxsize=1)
def lattice_data():
    g, marked = gram(), marked_basis()
    bg = [[g[i][j] for j in marked] for i in marked]
    inv = inverse(bg)
    assert determinant(bg) == 1 and all(v.denominator == 1 for row in inv for v in row)
    inv = [[int(v) for v in row] for row in inv]
    coordinates = [[int(v) for v in matmul([[g[i][j] for j in marked]], inv)[0]] for i in range(27)]
    assert matmul(matmul(coordinates, bg), transpose(coordinates)) == list(map(list, g))
    assert [coordinates[i] for i in marked] == [[int(i == j) for j in range(7)] for i in range(7)]
    h = matmul([[1]*7], inv)[0]
    assert matmul(matmul([h], bg), transpose([h])) == [[3]]
    assert matmul([h], transpose(matmul(coordinates, bg))) == [[1]*27]
    # Integral basis change: H = actual seventh line + the two E it meets.
    meets = [j for j in range(6) if bg[6][j] == 1]
    H = [int(j in meets) for j in range(6)]+[1]
    canonical = [H]+[[int(i == j) for j in range(7)] for i in range(6)]
    diag = [[(1 if i == 0 else -1) if i == j else 0 for j in range(7)] for i in range(7)]
    assert abs(determinant(canonical)) == 1
    assert matmul(matmul(canonical, bg), transpose(canonical)) == diag
    expected_h = [3*H[j]-sum(int(i == j) for i in range(6)) for j in range(7)]
    assert h == expected_h
    return dict(marked_line_ids=list(marked), six_skew_line_ids=list(marked[:6]),
        seventh_meets_skew_indices=meets, basis_gram=bg, determinant=1,
        inverse_gram=inv, all_line_coordinates=coordinates,
        hyperplane_coordinates=h, hyperplane_square=3,
        canonical_H_and_E_rows=canonical, canonical_gram=diag,
        all_lines_span_numerical_lattice_integrally=True,
        nonzero_Gram_Smith_factors=[1]*7, Gram_radical_rank=20,
        integral_saturation_index=1,
        integral_scope='codimension1 cycles modulo numerical equivalence on X/F4bar; not integral singular cohomology',
        canonical_H_is_numerical_divisor=True, blowdown_morphism_constructed=False)


def _poly_mul(a, b):
    out = {}
    for I, x in a.items():
        for J, y in b.items():
            K = tuple(i+j for i, j in zip(I, J))
            out[K] = out.get(K, 0) ^ mul(x, y)
    return {I: x for I, x in out.items() if x}


def linear_poly(row):
    return {tuple(int(i == j) for i in range(len(row))): x for j, x in enumerate(row) if x}


def polynomial_rows(p): return [[list(I), x] for I, x in sorted(p.items())]


@lru_cache(maxsize=1)
def points_and_planes():
    points = {canonical_point(v) for v in product(range(4), repeat=4)
              if any(v) and not dot(v, [fpow(x, 2) for x in v])}
    assert len(points) == 45
    planes = []
    for p in sorted(points):
        form = canonical_point(tuple(fpow(x, 2) for x in p))
        ids = [i for i, line in enumerate(lines()) if all(dot(form, u) == 0 for u in line)]
        assert len(ids) == 3
        planes.append((p, form, tuple(ids)))
    assert len({form for _, form, _ in planes}) == 45
    return tuple(planes)


def plane_relation(plane=0):
    if type(plane) is not int or not 0 <= plane < 45: raise ValueError('literal plane0..44')
    point, form, ids = points_and_planes()[plane]
    basis = nullspace([form])
    restricted_cubic = {}
    for i in range(4):
        f = linear_poly([row[i] for row in basis])
        f3 = _poly_mul(_poly_mul(f, f), f)
        for I, x in f3.items(): restricted_cubic[I] = restricted_cubic.get(I, 0) ^ x
    restricted_cubic = {I: x for I, x in restricted_cubic.items() if x}
    assert restricted_cubic
    factors = []
    for i in ids:
        ideal = nullspace(lines()[i])
        restricted = [[dot(r, v) for v in basis] for r in ideal]
        rows, _ = rref(restricted, 3)
        assert len(rows) == 1
        factors.append(rows[0])
    p = {(0, 0, 0): 1}
    for factor in factors: p = _poly_mul(p, linear_poly(factor))
    first = min(p)
    unit = mul(restricted_cubic[first], fpow(p[first], 2))
    assert unit and restricted_cubic == {I: mul(unit, x) for I, x in p.items()}
    lat = lattice_data()
    sum_coordinates = [sum(lat['all_line_coordinates'][i][j] for i in ids) for j in range(7)]
    assert sum_coordinates == lat['hyperplane_coordinates']
    return dict(plane_id=plane, tangent_point=list(point), actual_plane_form=list(form),
        actual_plane_parametrization=list(map(list, basis)), actual_line_ids=list(ids),
        restricted_cubic=polynomial_rows(restricted_cubic),
        actual_linear_factors=list(map(list, factors)), factorization_unit=unit,
        geometric_multiplicities=[1, 1, 1], class_coordinates=sum_coordinates,
        relation='hyperplane divisor = three actual reduced lines in CH1(X)',
        principal_relation_to_plane0=dict(numerator=list(form), denominator=list(points_and_planes()[0][1]),
            divisor_positive_lines=list(ids), divisor_negative_lines=list(points_and_planes()[0][2])),
        geometric_relation_kind='literal rational function and scheme divisor factorization',
        singular_bounding_chain_over_C_supplied=False)


def primitive_lattice():
    lat = lattice_data(); bg = lat['basis_gram']; canonical = lat['canonical_H_and_E_rows']
    H, Es = canonical[0], canonical[1:]
    roots = [[Es[i][j]-Es[i+1][j] for j in range(7)] for i in range(5)]
    roots.append([H[j]-sum(Es[i][j] for i in range(3)) for j in range(7)])
    pg = matmul(matmul(roots, bg), transpose(roots))
    assert determinant(pg) == 3
    assert matmul(matmul(roots, bg), transpose([lat['hyperplane_coordinates']])) == [[0]]*6
    assert all((-1)**k * determinant([row[:k] for row in pg[:k]]) > 0 for k in range(1, 7))
    return dict(root_rows_in_marked_line_basis=roots, negative_E6_gram=pg,
        determinant=3, rank=6, primitive_form_negative_definite=True,
        hyperplane_is_primitive=True,
        exact_kernel_equation='3*a+sum(b_i)=0 in basis H,E1,...,E6',
        integral_root_expansion='last root coefficient a; chain coefficients cumulative sums of b_i+a for first3, b_i for last3',
        ambient_integral_lattice_unimodular=True,
        hyperplane_plus_primitive_direct_sum_index=3,
        primitive_discriminant_prime=3,
        primitive_discriminant_is_not_ambient_generator_discriminant=True)


@lru_cache(maxsize=1)
def principal_relation_basis():
    """Integer row operations on actual plane-ratio divisors, retaining recipes.

    Only row operations are used: identity in all twenty unmarked coordinates
    certifies generation of the FULL primitive integral relation kernel.
    """
    marked = marked_basis()
    rest = [i for i in range(27) if i not in marked]
    triples = [ids for _, _, ids in points_and_planes()]
    full = [[int(j in ids)-int(j in triples[0]) for j in range(27)] for ids in triples[1:]]
    a = [[row[j] for j in rest] for row in full]
    u = [[int(i == j) for j in range(44)] for i in range(44)]
    def swap(i, j):
        a[i], a[j] = a[j], a[i]; u[i], u[j] = u[j], u[i]
    def subtract(i, j, q):
        a[i] = [x-q*y for x, y in zip(a[i], a[j])]
        u[i] = [x-q*y for x, y in zip(u[i], u[j])]
    for col in range(20):
        k = next((i for i in range(col, 44) if a[i][col]), None)
        assert k is not None
        swap(col, k)
        while True:
            i = next((i for i in range(col+1, 44) if a[i][col]), None)
            if i is None: break
            subtract(i, col, a[i][col]//a[col][col])
            if a[i][col]: swap(i, col)
        if a[col][col] < 0:
            a[col] = [-x for x in a[col]]; u[col] = [-x for x in u[col]]
        assert a[col][col] == 1
        for i in range(col): subtract(i, col, a[i][col])
    assert a[:20] == [[int(i == j) for j in range(20)] for i in range(20)]
    assert a[20:] == [[0]*20 for _ in range(24)]
    reduced_full = matmul(u[:20], full)
    coordinates = lattice_data()['all_line_coordinates']
    for i, line in enumerate(rest):
        expected = [int(j == line) for j in range(27)]
        for k, address in enumerate(marked): expected[address] -= coordinates[line][k]
        assert reduced_full[i] == expected
    return dict(unmarked_line_ids=rest, original_plane_ratio_divisors=full,
        integer_plane_ratio_recipes=u[:20], actual_principal_divisor_kernel_basis=reduced_full,
        reduced_unmarked_columns=a[:20], integral_relation_kernel_rank=20,
        principal_relation_saturation_index=1, max_recipe_coefficient=max(abs(x) for row in u[:20] for x in row),
        proof='actual plane factorizations plus invertible integer row operations; no Picard rationality import')


def compile_line_relation(relation):
    if type(relation) is not list or len(relation) != 27 or any(type(x) is not int for x in relation):
        raise ValueError('literal27 integer line coefficients')
    coordinates = lattice_data()['all_line_coordinates']
    target = matmul([relation], coordinates)[0]
    if any(target):
        return dict(status='nonzero-class-obstruction', literal_line_coefficients=relation,
            full_class_coordinates=target, rational_function=None, geometric_relation_supplied=False)
    basis = principal_relation_basis()
    coefficients = [relation[i] for i in basis['unmarked_line_ids']]
    recipe = matmul([coefficients], basis['integer_plane_ratio_recipes'])[0]
    assert matmul([recipe], basis['original_plane_ratio_divisors'])[0] == relation
    powers = [-sum(recipe)]+recipe
    divisor = [0]*27
    for power, (_, _, ids) in zip(powers, points_and_planes()):
        for i in ids: divisor[i] += power
    assert divisor == relation and sum(powers) == 0
    numerator, denominator = [], []
    for i, power in enumerate(powers):
        if power:
            term = dict(plane_id=i, exponent=abs(power), actual_linear_form=list(points_and_planes()[i][1]))
            (numerator if power > 0 else denominator).append(term)
    return dict(status='principal-relation-constructed', literal_line_coefficients=relation,
        full_class_coordinates=target, rational_function=dict(numerator=numerator, denominator=denominator,
            degree=sum(term['exponent'] for term in numerator),
            equal_numerator_denominator_degree=True),
        actual_principal_divisor=divisor, geometric_relation_supplied=True,
        entire_integral_line_relation_kernel_generated=True,
        coefficient_scope='integer divisors of rational functions on X/F4',
        complex_singular_chain_supplied=False)


def line_lattice():
    ls, g = lines(), gram()
    lat = lattice_data()
    # Exact spectrum without trusting the source prediction: cubic annihilator,
    # rank7 via factorization through a unimodular seven-line basis, row sums9,
    # trace -27. The 9-eigenspace is the row-sum line, multiplicity1; -6 has6.
    I = [[int(i == j) for j in range(27)] for i in range(27)]
    m9 = [[g[i][j]-9*I[i][j] for j in range(27)] for i in range(27)]
    p6 = [[g[i][j]+6*I[i][j] for j in range(27)] for i in range(27)]
    assert matmul(matmul(g, m9), p6) == [[0]*27 for _ in range(27)]
    assert all(sum(row) == 9 for row in g) and sum(g[i][i] for i in range(27)) == -27
    producers = []
    for i, line in enumerate(ls):
        producers.append(dict(line_id=i, basis=list(map(list, line)),
            ideal_linear_forms=list(map(list, nullspace(line))),
            restriction_coefficients=list(cubic_coefficients(*line))))
    intersection_points = []
    for i, j in combinations(range(27), 2):
        if g[i][j] == 1:
            ker = nullspace(nullspace(ls[i])+nullspace(ls[j]))
            assert len(ker) == 1
            point = canonical_point(ker[0])
            assert not dot(point, [fpow(x, 2) for x in point])
            intersection_points.append(dict(line_ids=[i, j], point=list(point), multiplicity=1))
    assert len(intersection_points) == 135
    # c(TX)=(1+h)^4/(1+3h): c1=h, c2=3h^2; integral c2=9.
    c1, c2_coefficient, degree = 4-3, 6-4*3+3*3, 3
    euler = c2_coefficient*degree
    b2 = euler-2
    assert (c1, c2_coefficient, euler, b2) == (1, 3, 9, 7)
    return dict(field=FIELD, equation='x0^3+x1^3+x2^3+x3^3=0',
        smoothness_partials='x_i^2; common zero only origin',
        enumerated_two_subspaces=357, actual_line_producers=producers,
        intersection_points=intersection_points, gram=list(map(list, g)),
        spectrum=[dict(eigenvalue=9, multiplicity=1), dict(eigenvalue=-6, multiplicity=6),
                  dict(eigenvalue=0, multiplicity=20)],
        cohomology_dimension_derivation=dict(normal_sequence_c1_coefficient=c1,
            normal_sequence_c2_coefficient=c2_coefficient, degree=degree,
            l_adic_Euler_characteristic=euler, b0=1, b1=0, b3=0, b4=1, b2=b2),
        full_comparison=dict(target='H2_et(X/F4bar,Q_l(1)), prime l != 2',
            target_dimension=b2, actual_independent_cycle_count=7, full_span=True,
            imports=['weak Lefschetz', 'Poincare duality', 'l-adic Gauss-Bonnet',
                     'cycle classes compatible with intersections'],
            written_proof='theory349-hermitian.md; standard imports not machine-proved'),
        lattice=lat, p_adic_minimal_receiver=dict(p=2, q=2, m=1,
            source_upper_bound=2, actual_nonzero_Gram_Smith_factors=[1]*7,
            actual_ambient_discriminant=1, actual_saturation_index=1,
            source_bound_sharp_on_this_receiver=False),
        integral_etale_torsion_claim=False, complex_Fermat_adapter=False,
        general_Hermitian_p_adic_theorem_promoted=False)


def fixture(mode='line-lattice'):
    if mode not in MODES: raise ValueError('declared Hermitian mode')
    relation = principal_relation_basis()['actual_principal_divisor_kernel_basis'][0]
    return dict(schema=SCHEMA, mode=mode, receiver='smooth cubic surface sum x_i^3=0 over F4',
        field=FIELD, comparison='Q_l(1) etale H2, l=3; integral numerical divisor lattice',
        grading='codimension1 cycles on surface; H2 with Tate twist1',
        orientation='geometric divisor intersection: self -1, transverse point +1',
        plane=1, relation=list(relation), automatic_promotions=0)


def receive_packet(p):
    if type(p) is not dict or type(p.get('mode')) is not str or p['mode'] not in MODES:
        raise ValueError('explicit actual Hermitian packet')
    expected = fixture(p['mode'])
    if set(p) != set(expected): raise ValueError('exact Hermitian packet fields')
    for k in expected:
        if k in ('plane', 'relation'): continue
        if type(p[k]) is not type(expected[k]) or p[k] != expected[k]:
            raise ValueError('Hermitian field/receiver/grading/intersection/comparison authority guard')
    if type(p['plane']) is not int or not 0 <= p['plane'] < 45: raise ValueError('literal tangent plane')
    if type(p['relation']) is not list or len(p['relation']) != 27 or any(type(x) is not int for x in p['relation']):
        raise ValueError('literal27 integer line coefficients')
    result = (line_lattice() if p['mode'] == 'line-lattice' else
              plane_relation(p['plane']) if p['mode'] == 'plane-divisor-relation' else
              primitive_lattice() if p['mode'] == 'primitive-lattice' else compile_line_relation(p['relation']))
    out = dict(output_sort=OUTPUT_SORT, mode=p['mode'], result=result,
        authority='exact native algebraic construction; full comparison proved with stated geometry imports',
        automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=p, result=out), automatic_promotions=0)


def certificate():
    assert sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    return dict(schema='Theory349HermitianEvidence-v1', automatic_promotions=0,
        source=dict(path=str(SOURCE), sha256=SOURCE_SHA256, version='mirrored identifier lacks version suffix'),
        modes={m: receive_packet(fixture(m))['analysis']['result'] for m in MODES},
        all_actual_plane_divisor_relations=[plane_relation(i) for i in range(45)],
        full_integral_principal_relation_kernel=principal_relation_basis(),
        all_marked_relation_rational_functions=[compile_line_relation(row)
            for row in principal_relation_basis()['actual_principal_divisor_kernel_basis']],
        source_only_higher_dimensional_dependencies=[
            'Shimada: N/Lambda finite p-group is needed for global integral q^m inclusion',
            'tame Fermat-character multiplicity extension from complex statements to char p != degree',
            'Witt-vector character splitting, torus trace and prime-to-p stabilizers'],
        source_general_upper_bound_not_saturation_formula=True)


if __name__ == '__main__':
    (ROOT/'theory349-hermitian-evidence.json').write_text(json.dumps(certificate(), indent=2, sort_keys=True)+'\n')
