"""Exact changed-receiver geometry probes, with explicit bounded authority."""
from __future__ import annotations

import ast
from fractions import Fraction as F
from itertools import combinations, product, permutations
from hashlib import sha256
import json
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def multiply(a, b, p=None):
    out = {}
    for m, c in a.items():
        for n, d in b.items():
            v = tuple(x + y for x, y in zip(m, n))
            out[v] = out.get(v, 0) + c * d
    if p:
        out = {m: c % p for m, c in out.items()}
    return {m: c for m, c in out.items() if c}


def polynomial(expression, n):
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return {(0,) * n: node.value} if node.value else {}
        if isinstance(node, ast.Name) and node.id in ['x' + str(i) for i in range(n)]:
            i = int(node.id[1:]); return {tuple(int(j == i) for j in range(n)): 1}
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return {m: -c for m, c in visit(node.operand).items()}
        if isinstance(node, ast.BinOp):
            a = visit(node.left)
            if isinstance(node.op, ast.Pow):
                assert isinstance(node.right, ast.Constant) and type(node.right.value) is int
                b = {(0,) * n: 1}
                for _ in range(node.right.value): b = multiply(a, b)
                return b
            b = visit(node.right)
            if isinstance(node.op, ast.Mult): return multiply(a, b)
            if isinstance(node.op, (ast.Add, ast.Sub)):
                out = dict(a); sign = -1 if isinstance(node.op, ast.Sub) else 1
                for m, c in b.items(): out[m] = out.get(m, 0) + sign * c
                return {m: c for m, c in out.items() if c}
        raise ValueError('restricted exact integral polynomial syntax')
    return visit(ast.parse(expression.replace('^', '**'), mode='eval').body)


def value(poly, vector, p):
    return sum(c * prod(vector[i] ** e for i, e in enumerate(m)) for m, c in poly.items()) % p


def prod(items):
    r = 1
    for x in items: r *= x
    return r


def restrict(poly, rows, p):
    images = [{tuple(int(k == i) for k in range(3)): rows[i][j] % p
               for i in range(3) if rows[i][j] % p} for j in range(6)]
    out = {}
    for m, c in poly.items():
        term = {(0, 0, 0): c % p}
        for j, e in enumerate(m):
            for _ in range(e): term = multiply(term, images[j], p)
        for a, b in term.items(): out[a] = (out.get(a, 0) + b) % p
    return {m: c for m, c in out.items() if c}


def rref_planes(p):
    """Every Gr(3,6)(F_p) point exactly once, in its unique RREF chart."""
    if p not in (2, 3): raise ValueError('bounded prime2 or3 census')
    for pivots in combinations(range(6), 3):
        free = [(i, j) for i in range(3) for j in range(pivots[i] + 1, 6) if j not in pivots]
        for vals in product(range(p), repeat=len(free)):
            rows = [[0] * 6 for _ in range(3)]
            for i, j in enumerate(pivots): rows[i][j] = 1
            for (i, j), v in zip(free, vals): rows[i][j] = v
            yield pivots, rows


def cubic_plane_census(p=2):
    path = ROOT / 'theory329-scroll-receiver.json'
    receiver = json.loads(path.read_text()); poly = polynomial(receiver['integral_cubic'], 6)
    count = 0; candidates = []; point_survivors = 0; restriction_survivors = 0
    charts = {}
    for pivots, rows in rref_planes(p):
        count += 1; key = ','.join(map(str, pivots)); charts[key] = charts.get(key, 0) + 1
        if any(value(poly, r, p) for r in rows): continue
        if any(value(poly, [rows[i][k] + rows[j][k] for k in range(6)], p)
               for i, j in combinations(range(3), 2)): continue
        point_survivors += 1
        if restrict(poly, rows, p): continue
        restriction_survivors += 1
        candidates.append({'pivots': list(pivots), 'rref_basis': rows})
    expected = prod((p ** (6 - i) - 1) for i in range(3)) // prod((p ** (3 - i) - 1) for i in range(3))
    assert count == expected
    return {'schema': 'Theory358CompleteFinitePlaneCensus-v1', 'prime': p,
            'receiver': 'literal Theory329 integral cubic in P5, reduced modulo prime',
            'receiver_sha256': sha256(path.read_bytes()).hexdigest(),
            'ambient_grassmannian_points': count, 'expected_gaussian_binomial': expected,
            'all_rref_charts': charts, 'point_filter_survivors': point_survivors,
            'contained_planes': restriction_survivors, 'planes': candidates,
            'exact_polynomial_restriction_not_point_only': True,
            'rational_plane_excluded_by_proper_specialization': not candidates,
            'geometric_plane_over_extension_excluded': False,
            'rational_surface_producer_supplied': False,
            'authority': 'complete exact Fp census; rational implication requires proper Grassmannian specialization argument',
            'automatic_promotions': 0}


def affine_solutions(matrix, rhs, p, cap=4096):
    a = [[x % p for x in r] + [y % p] for r, y in zip(matrix, rhs)]
    n = len(matrix[0]); pivots = []; k = 0
    for j in range(n):
        i = next((i for i in range(k, len(a)) if a[i][j]), None)
        if i is None: continue
        a[k], a[i] = a[i], a[k]
        inv = pow(a[k][j], -1, p); a[k] = [x * inv % p for x in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                c = a[i][j]; a[i] = [(x - c * y) % p for x, y in zip(a[i], a[k])]
        pivots.append(j); k += 1
    if any(not any(row[:n]) and row[n] for row in a): return [], {'rank': k, 'consistent': False, 'rref_augmented': a}
    free = [j for j in range(n) if j not in pivots]
    if p ** len(free) > cap: raise ValueError('declared lift branch cap')
    out = []
    for z in product(range(p), repeat=len(free)):
        v = [0] * n
        for j, x in zip(free, z): v[j] = x
        for i, j in enumerate(pivots): v[j] = (a[i][n] - sum(a[i][l] * v[l] for l in free)) % p
        out.append(v)
    return out, {'rank': k, 'consistent': True, 'nullity': len(free), 'rref_augmented': a}


def cubic_plane_lifts(census, max_exponent=5, cap=8192):
    """All exact local Grassmannian lifts, including every nonpivot entry.

    The unique RREF reduction labels the open chart. A p-adic lift in that
    chart may have nonzero lower-left entries; all nine complement entries
    are varied. This is essential for complete prime-power obstruction.
    """
    p = census['prime']; path = ROOT / 'theory329-scroll-receiver.json'
    poly = polynomial(json.loads(path.read_text())['integral_cubic'], 6)
    monomials = sorted((i, j, 3 - i - j) for i in range(4) for j in range(4 - i))
    active = [(list(q['pivots']), [list(r) for r in q['rref_basis']]) for q in census['planes']]
    levels = [{'exponent': 1, 'modulus': p, 'contained_plane_charts': len(active)}]
    all_obstructions = []
    for exponent in range(1, max_exponent):
        modulus = p ** exponent; next_modulus = modulus * p; lifted = []
        for index, (pivots, rows) in enumerate(active):
            positions = [(i, j) for i in range(3) for j in range(6) if j not in pivots]
            base = restrict(poly, rows, next_modulus)
            assert all(c % modulus == 0 for c in base.values())
            columns = []
            for i, j in positions:
                changed = [list(r) for r in rows]; changed[i][j] += modulus
                delta = restrict(poly, changed, next_modulus)
                columns.append([((delta.get(m, 0) - base.get(m, 0)) // modulus) % p for m in monomials])
            matrix = list(map(list, zip(*columns)))
            rhs = [(-base.get(m, 0) // modulus) % p for m in monomials]
            solutions, receipt = affine_solutions(matrix, rhs, p, cap)
            if not solutions:
                all_obstructions.append({'from_exponent': exponent, 'chart': pivots, 'basis': rows,
                                         'monomials': monomials, 'linear_rhs': rhs, 'jacobian': matrix,
                                         'linear_obstruction': receipt})
            for correction in solutions:
                new_rows = [list(r) for r in rows]
                for (i, j), c in zip(positions, correction): new_rows[i][j] += modulus * c
                assert not restrict(poly, new_rows, next_modulus)
                lifted.append((pivots, new_rows))
            if len(lifted) > cap: raise ValueError('global Grassmannian lift cap reached')
        active = lifted
        levels.append({'exponent': exponent + 1, 'modulus': next_modulus,
                       'contained_plane_charts': len(active)})
        if not active: break
    return {'schema': 'Theory358ExactGrassmannianPrimePowerLifts-v1', 'prime': p,
            'receiver_sha256': sha256(path.read_bytes()).hexdigest(),
            'levels': levels, 'branch_cap': cap, 'all_nine_chart_variables_varied': True,
            'obstructions': all_obstructions,
            'surviving_charts': [{'pivots': a, 'basis': b} for a, b in active],
            'rational_plane_excluded_by_proper_specialization': not active,
            'geometric_plane_over_extension_excluded': False,
            'automatic_promotions': 0,
            'reopening': 'An extension-valued geometric plane or a different surface is outside the rational-plane scope; changed cubic equation requires a new census.'}


def determinant(matrix):
    n = len(matrix); out = F(0)
    for sigma in permutations(range(n)):
        inversions = sum(sigma[i] > sigma[j] for i in range(n) for j in range(i + 1, n))
        out += (-1) ** inversions * prod(matrix[i][sigma[i]] for i in range(n))
    return out


def gale_fourfold(nodes=(0, 1, 2, 4, 7, 11)):
    if len(nodes) != 6: raise ValueError('six distinct rational evaluation nodes')
    nodes = tuple(F(x) for x in nodes)
    if len(set(nodes)) != 6: raise ValueError('six distinct rational evaluation nodes')
    weights = tuple(1 / prod(a - b for b in nodes if b != a) for a in nodes)
    p = [[a ** k for a in nodes] for k in range(3)]
    q = [[p[k][i] * weights[i] for i in range(6)] for k in range(3)]
    moments = [sum(w * a ** k for w, a in zip(weights, nodes)) for k in range(5)]
    assert moments == [0] * 5
    minors = []
    for cols in combinations(range(6), 3):
        dp = determinant([[row[j] for j in cols] for row in p])
        dq = determinant([[row[j] for j in cols] for row in q])
        assert dp and dq
        minors.append({'columns': list(cols), 'P_minor': str(dp), 'Q_minor': str(dq)})
    pairing = [[sum(p[i][k] * q[j][k] for k in range(6)) for j in range(3)] for i in range(3)]
    assert pairing == [[0] * 3 for _ in range(3)]
    degree_source = 2 ** 3
    top_pullback = comb(4, 2) * degree_source ** 2
    return {'schema': 'Theory358SixCoordinateGaleFourfold-v1',
            'nodes': list(map(str, nodes)), 'weights': list(map(str, weights)),
            'P': [list(map(str, row)) for row in p], 'Q': [list(map(str, row)) for row in q],
            'lagrange_moments_0_through_4': list(map(str, moments)),
            'all_maximal_minors': minors, 'orthogonal_pairing': [[str(x) for x in r] for r in pairing],
            'parameters': {'root_exponent_n': 2, 'dimension_d': 2, 'dual_dimension': 2, 'coordinates_m': 6},
            'sources': 'X_P: Q*(x_i^2)=0; X_Q: P*(y_i^2)=0, smooth three-quadric complete intersection K3 surfaces in P5',
            'actual_map': '[x],[y] -> [x_i*y_i] on X_P times X_Q to sum z_i^2=0 in P5',
            'basepoint_guard': 'each source has at most2zero coordinates; their union has at most4of6',
            'source_hyperplane_square': degree_source, 'target_hyperplane_fourth_power': 2,
            'pullback_hyperplane': 'h1+h2', 'top_pullback_integral': top_pullback,
            'generic_map_degree': top_pullback // 2,
            'graph_isomorphisms': ['j_plus: y_i=alpha_i*x_i, alpha_i^2=w_i',
                                   'j_minus: negate alpha_0 only'],
            'graph_target_planes': 'M_plus=P diag(alpha_i); M_minus=single-coordinate reflection(M_plus)',
            'graph_to_plane_degree': 2 ** 5,
            'middle_target_basis': ['[M_plus]', '[M_minus]'],
            'target_middle_gram': [[1, 0], [0, 1]],
            'actual_source_cycle_preimages': ['(1/32)[Graph(j_plus)]', '(1/32)[Graph(j_minus)]'],
            'coefficient': 'Q Chow/Betti coefficients on fixed complex varieties; radicals in map equations do not assert Q descent',
            'native_realization': 'actual projective morphism and algebraic graphs; full proof in geometry/derivations.md',
            'standing_cubic_octic_and_KS_discharge': False,
            'primitive_character_nonzero_not_inferred_from_quadric_target': True,
            'automatic_promotions': 0}


def higher_thimble(n):
    if n not in (5, 7): raise ValueError('changed five/seven-dimensional total-family receiver')
    sphere = {tuple(2 * i + int(s < 0) for i, s in enumerate(signs)): prod(signs)
              for signs in product((-1, 1), repeat=n)}
    cone = {(2 * n,) + face: c for face, c in sphere.items()}
    def boundary(chain):
        out = {}
        for face, c in chain.items():
            for j in range(len(face)):
                f = face[:j] + face[j + 1:]; out[f] = out.get(f, 0) + (-1) ** j * c
        return {f: c for f, c in out.items() if c}
    assert not boundary(sphere) and boundary(cone) == sphere
    return {'dimension': n, 'sphere_dimension': n - 1, 'integral_simplices': len(cone),
            'all_internal_seams_cancel': True, 'literal_boundary_equals_sphere': True,
            'receiver': 'sum z_i^2=s in C^n times A1_s; real ball maps by z_i=a_i,s=sum a_i²',
            'smooth_fibre_fill': False, 'fibre_obstruction': 'fibre sum z_i²=1 retracts onto real S^(n−1), so boundary generator is nonzero',
            'prescribed_ruling_or_ambient_boundary_supplied': False, 'automatic_promotions': 0}


def semistable_quadric():
    return {'receiver': 'Bl_origin of x0*x1+x2²=t², ramified double-base family',
            'chart_X0_1': {'x0': 'r', 'x1': 'r*(T²−z²)', 'x2': 'r*z', 't': 'r*T'},
            'chart_equation': 'Y+z²−T²=0, eliminateY',
            'other_direction_charts': {'X1': 'symmetric toX0',
                'X2': 'X*Y+1=T²; t=r*T, gradient(Y,X,−2T) never zero',
                'T': 'X*Y+Z²=1; t=r, gradient(Y,X,2Z) never zero'},
            'central_equation': 'r*T=0', 'smooth_chart': 'A3_(r,z,T)',
            'central_components': ['exceptional smooth quadric E=Q2', 'strict central resolution F2'],
            'intersection': 'smooth conic E intersect F2', 'reduced_SNC_over_t': True,
            'deck': 'T -> −T, swaps the two rulings of E',
            'single_small_resolution_chosen': False,
            'semistable_over_unramified_s': False, 'over_s_central_equation': '(r*T)²=0',
            'lifted_thimble_boundary': 'outer sphere minus exceptional real sphere; the exceptional boundary is not discarded',
            'full_fibre_filler_supplied': False, 'automatic_promotions': 0}


def nonconstant_multirees(cutoff=12):
    basis_counts = []
    for m in range(cutoff + 1):
        basis = [(a, b, c, d) for a in range(m + 1) for b in range(m + 1)
                 for c in range(m + 1) for d in range(m // 2 + 1)
                 if a + b + c + 2 * d == m and not (a and b)]
        assert len(basis) == comb(m + 2, 2)
        basis_counts.append(len(basis))
    return {'receiver': '(P2,D=V(xy−z²)+V(z)); characteristic0, conic/line transverse',
            'valuations': ['ord_(xy−z²)', 'ord_z'],
            'actual_ring': 'k[t1,t2,x,y,U2,U1]/(xy−t1*U1−t2²*U2²)',
            'degrees': {'x': 1, 'y': 1, 'U2': 1, 'U1': 2, 't1': 0, 't2': 0},
            'torus_identification': 'U1=(xy−z²)/t1; U2=z/t2',
            'standard_monomial_rule': 'x^a*y^b*U2^c*U1^d, not botha,b positive',
            'basis_counts': basis_counts, 'Hilbert_function': 'binom(m+2,2) for everym',
            'flat_free_graded_base_modules': True,
            'general_t1_nonzero_fibre': 'P2', 'central_fibre': 'xy=0 in P(1,1,1,2)',
            'nonconstant': True, 'marked_conic_strict_transform': 'U1=0',
            'central_conic': 'xy=0,U1=0: two reduced P1 components',
            'geodesic_source_simplex_guard': False,
            'guard_obstruction': 'central fibre reducible, whereas source geodesic simplex requires geometrically integral fibres',
            'compiler_specific_cycle_specialization': False, 'automatic_promotions': 0}


def gf4mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & 4: a ^= 7
    return r


def gf4rank(rows):
    a = [list(r) for r in rows]; k = 0
    for j in range(len(a[0])):
        i = next((i for i in range(k, len(a)) if a[i][j]), None)
        if i is None: continue
        a[k], a[i] = a[i], a[k]
        inv = next(z for z in (1, 2, 3) if gf4mul(z, a[k][j]) == 1)
        a[k] = [gf4mul(x, inv) for x in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                c = a[i][j]; a[i] = [x ^ gf4mul(c, y) for x, y in zip(a[i], a[k])]
        k += 1
    return k


def hermitian_cubic_saturation():
    lines = []; count = 0
    def pairing(u, v):
        out = 0
        for x, y in zip(u, v): out ^= gf4mul(x, gf4mul(y, y))
        return out
    for pivots in combinations(range(4), 2):
        free = [(i, j) for i in range(2) for j in range(pivots[i] + 1, 4) if j not in pivots]
        for values in product(range(4), repeat=len(free)):
            rows = [[0] * 4 for _ in range(2)]
            for i, j in enumerate(pivots): rows[i][j] = 1
            for (i, j), x in zip(free, values): rows[i][j] = x
            count += 1
            if all(pairing(u, v) == 0 for u in rows for v in rows): lines.append(rows)
    assert count == 357 and len(lines) == 27
    meet = [[int(i != j and gf4rank(lines[i] + lines[j]) == 3) for j in range(27)] for i in range(27)]
    def skew_clique(chosen, candidates):
        if len(chosen) == 6: return chosen
        for i in candidates:
            result = skew_clique(chosen + [i], [j for j in candidates if j > i and not meet[i][j]])
            if result: return result
        return None
    six = skew_clique([], list(range(27))); assert six is not None
    seventh = next(i for i in range(27) if i not in six and sum(meet[i][j] for j in six) == 2)
    chosen = six + [seventh]
    gram = [[-1 if i == j else meet[a][b] for j, b in enumerate(chosen)] for i, a in enumerate(chosen)]
    assert determinant(gram) == 1
    return {'receiver': 'Hermitian surface sum x_i³=0 in P3 over F4, q=2',
            'field_encoding': '0,1,a,a+1 as0,1,2,3; a²=a+1',
            'complete_Gr2_4_F4_points': count, 'actual_lines': lines,
            'line_count': len(lines), 'six_mutually_skew_line_indices': six,
            'seventh_line_index': seventh, 'selected_cycle_gram': gram,
            'gram_determinant': 1, 'saturation_index': 1,
            'geometric_authority_guard': 'Smooth cubic surface has numerical Picard rank7; line selfsquare−1 by adjunction, distinct meeting lines intersect1. With that standard rank theorem this unimodular rank7 actual line lattice equals N1.',
            'general_Hermitian_saturation': False, 'automatic_promotions': 0}


def bounded_connecting_controls():
    # Nontrivial cocycle on a genuine finite subgroup of SL3(Z): commuting
    # diagonal order-two elements. A scalar coboundary on an abelian group
    # is symmetric, whereas this multiplier has antisymmetric commutator.
    group = list(product((0, 1), repeat=2))
    add = lambda a, b: tuple(x ^ y for x, y in zip(a, b))
    sigma = lambda a, b: (-1) ** (a[1] * b[0])
    assert all(sigma(a, b) * sigma(add(a, b), c) == sigma(b, c) * sigma(a, add(b, c))
               for a in group for b in group for c in group)
    assert sigma((1, 0), (0, 1)) != sigma((0, 1), (1, 0))
    return {'building': {'receiver': 'C2xC2 diagonal subgroup of SL3(Z), acting on rational flags',
            'generators': ['diag(−1,−1,1)', 'diag(−1,1,−1)'],
            'multiplier': 'sigma((a,b),(c,d))=(−1)^(b*c)',
            '64_cocycle_identities_checked': True, 'non_coboundary': True,
            'lattice_extension_or_rigidity_producer': False},
        'Floer': {'changed_weight': 2, 'primitive_pullback': '2z*dtheta+z*dphi−z*(dphi+2*dtheta)=0',
            'Z2_curved_DGA_control': 'D=T[[0,1],[1,0]],m0=D²=T²I,d=[D,−]_super,d²=[T²I,−]=0',
            'scalar_m1_squared_equals_m0_Id_rule_valid_generally': False,
            'geometric_disk_counts_or_response_supplied': False},
        'Jacobian': {'receiver': 'compact-type E union E, selected general stability chamber stable under component exchange',
            'component_swap_on_H1': 'swap two rank2 blocks', 'H2_Q_dimension': 6,
            'H4_Q_dimension': 1, 'exchange_on_top_H4': 1,
            'universal_six_degree4_cycle_generators': False},
        'definable': {'changed_graph': 'P1->[X0³:X1³] in P1',
            'saturated_graph_ideal': '(Y0*X1³−Y1*X0³)', 'proper_graph': True,
            'source_unspecified_period_map_equations': False},
        'affine_preimage': {'map': '(x,y)->(x+y,2x+2y)',
            'target_equation_u_eq1_v_eq3': 'empty: v=2u forces3=2',
            'target_equation_u_eq1_v_eq2': '(x,y)=(s,1−s)', 'nonlinear_inverse': False},
        'prismatic': {'receiver_attempt': 'positive-dimensional formal torus over O_Cp',
            'source_perfect_complex_and_acyclicity_guard': 'Need actual prismatic q-deRham chart, Frobenius and Nygaard matching maps; point lengths do not produce them',
            'degree_zero_q_derivative_on_T_to_the_p': '[p]_q*T^p; [p]_q=1+q+...+q^(p−1)',
            'actual_positive_dimensional_prismatic_complex_supplied': False},
        'automatic_promotions': 0}


def primitive_seventh_root_fourfactor():
    # Actual B=Jac(y²=x^7−1); phi acts on holomorphic forms by indices1,2,3.
    holomorphic = {1, 2, 3}
    signs = {a: tuple(1 if a * g % 7 in holomorphic else -1 for g in (1, 2, 3)) for a in range(1, 7)}
    balanced = []; unpaired = []
    for labels in product(range(1, 7), repeat=4):
        if any(sum(signs[a][i] for a in labels) for i in range(3)): continue
        paired = any(all(signs[labels[i]][k] == -signs[labels[j]][k] for k in range(3)) and
                     all(signs[labels[h]][k] == -signs[labels[l]][k] for k in range(3))
                     for i, j, h, l in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)])
        balanced.append(list(labels))
        if not paired: unpaired.append(list(labels))
    assert balanced and not unpaired
    return {'receiver': 'B=Jac(y²=x^7−1), phi:x->zeta7*x; K=Q(zeta7), six retained physical eigenindices',
            'complete_sign_functions': {str(k): list(v) for k, v in signs.items()},
            'checked_ordered_label_quadruples': 6 ** 4, 'balanced_quadruples': len(balanced),
            'balanced_unpaired_quadruples': unpaired,
            'bounded_conclusion': 'Every all-Galois-balanced four-slot physical tensor on this actual Jacobian pairs into two opposite-label divisor factors.',
            'other_arities_and_other_CM_types_excluded': False, 'explicit_numeric_theta_marking_supplied': False,
            'automatic_promotions': 0}


def affine_prism(n=4):
    if n not in (4, 6): raise ValueError('selected four/six-simplex receiver')
    simplex = tuple(range(n + 1))
    def boundary(chain):
        out = {}
        for s, c in chain.items():
            for j in range(len(s)):
                t = s[:j] + s[j + 1:]; out[t] = out.get(t, 0) + (-1) ** j * c
        return {t: c for t, c in out.items() if c}
    def prism(chain):
        out = {}
        for s, c in chain.items():
            for j in range(len(s)):
                t = tuple((0, v) for v in s[:j + 1]) + tuple((1, v) for v in s[j:])
                out[t] = out.get(t, 0) + (-1) ** j * c
        return {t: c for t, c in out.items() if c}
    chain = {simplex: 1}; p = prism(chain); dp = boundary(p); pd = prism(boundary(chain))
    total = dict(dp)
    for t, c in pd.items(): total[t] = total.get(t, 0) + c
    total = {t: c for t, c in total.items() if c}
    assert total == {tuple((1, v) for v in simplex): 1, tuple((0, v) for v in simplex): -1}
    return {'dimension': n, 'prism_simplices': len(p), 'integral_full_seam_identity': True,
            'identity': 'dP+Pd=top−bottom', 'map': 'H_t(x)=(x1+t*x2,x2,...,xn)',
            'Jacobian_determinant': 1, 'actual_singular_chain_composition': True,
            'source_global_routed_boxes_and_observer_avoidance_supplied': False,
            'selected_CW_mapping_cylinder_retraction': '(x,t)->(x,(1−s)t)',
            'old_nonzero_homology_killed': False, 'automatic_promotions': 0}


INPUT_SORT = 'Theory358GeometricReceiverInput'
OUTPUT_SORT = 'Theory358GeometricReceiverConstruction'


def fixture(mode='gale-fourfold'):
    modes = {'gale-fourfold': ({'nodes': ['0', '1', '2', '4', '7', '11']}, 'Q Chow/Betti over C'),
             'cubic-plane-local': ({'prime': 2, 'max_exponent': 5}, 'literal integral cubic; Z/2^e charts'),
             'semistable-quadric': ({}, 'Q; characteristic not2; ramifiedbase t'),
             'nonconstant-multirees': ({'cutoff': 12}, 'characteristic0; weighted graded ring'),
             'hermitian-cubic': ({}, 'F4 equations; integral numerical divisor lattice'),
             'five-thimble': ({'dimension': 5}, 'integral singular chains in named total quadric family'),
             'seven-thimble': ({'dimension': 7}, 'integral singular chains in named total quadric family')}
    if mode not in modes: raise ValueError('named geometric mode')
    parameters, coefficient = modes[mode]
    return {'schema': INPUT_SORT + '-v1', 'mode': mode,
            'parameters': parameters, 'coefficient': coefficient,
            'automatic_promotions': 0, 'source_card_cast': False}


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != set(fixture()): raise ValueError('literal geometric packet fields')
    if packet['schema'] != INPUT_SORT + '-v1' or type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0 or packet['source_card_cast'] is not False:
        raise ValueError('schema/authority guard')
    mode = packet['mode']
    expected = fixture(mode)
    if packet['coefficient'] != expected['coefficient']: raise ValueError('coefficient/receiver guard')
    if type(packet['parameters']) is not dict or set(packet['parameters']) != set(expected['parameters']):
        raise ValueError('exact changed receiver parameters')
    if mode == 'gale-fourfold':
        nodes = packet['parameters']['nodes']
        if type(nodes) is not list or len(nodes) != 6 or any(type(x) is not str or len(x) > 64 for x in nodes):
            raise ValueError('six literal bounded rational strings')
        if any(abs(F(x).numerator) > 10000 or F(x).denominator > 10000 for x in nodes): raise ValueError('finite rational resource window')
        result = gale_fourfold(nodes)
    elif mode == 'cubic-plane-local':
        if packet['parameters'] != expected['parameters']: raise ValueError('frozen cubic obstruction prime/depth only')
        result = cubic_plane_lifts(cubic_plane_census(2), 5)
    else:
        if packet['parameters'] != expected['parameters']: raise ValueError('frozen changed receiver parameters only')
        result = {'semistable-quadric': semistable_quadric, 'nonconstant-multirees': nonconstant_multirees,
                  'hermitian-cubic': hermitian_cubic_saturation,
                  'five-thimble': lambda: higher_thimble(5), 'seven-thimble': lambda: higher_thimble(7)}[mode]()
    return {'accepted': True, 'automatic_promotions': 0, 'analysis': {'result': {
        'output_sort': OUTPUT_SORT, 'mode': mode, 'construction': result,
        'proof': 'campaign-code/theory358/geometry/derivations.md',
        'authority': 'exact changed receiver computation; written geometric interpretation separate',
        'automatic_promotions': 0}}}


if __name__ == '__main__':
    print(json.dumps({str(p): cubic_plane_census(p) for p in (2, 3)}, indent=2, sort_keys=True))
