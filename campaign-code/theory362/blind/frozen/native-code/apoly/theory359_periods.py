"""Advisory puncture-repaired elliptic tubes on the literal Fermat open set.

The original receiver remains its three-skeleton. Formal cube boundaries name
its attachment cycles; no original C4 is adjoined. Written analytic and marking
proofs are separate from these exact finite checks. Root adjudicates authority.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
import theory348_integral as native

PAIRS = tuple(combinations(range(5), 2))
SCHEMA = 'Theory359ActualSNCEllipticTubeInput-v1'
INPUT_SORT = 'ActualSNCEllipticTubeInput359'
OUTPUT_SORT = 'ActualSNCEllipticTubeConstruction359'


def permutation_guard(forward):
    if type(forward) is not tuple or sorted(forward) != list(range(5)) or any(type(x) is not int for x in forward):
        raise ValueError('literal permutation of five projective coordinates')


def permutation_sign(forward):
    permutation_guard(forward)
    return (-1) ** sum(forward[i] > forward[j] for i in range(5) for j in range(i+1, 5))


def phase_matrix(forward):
    """New Z_forward[r]=old Z_r; affine phase map L is integral unimodular."""
    permutation_guard(forward)
    inverse = tuple(forward.index(i) for i in range(5))
    return tuple(tuple(int(inverse[r] == a)-int(inverse[0] == a) for a in range(1, 5)) for r in range(1, 5))


def transform_origin(vertex, forward):
    L = phase_matrix(forward)
    return tuple((sum(L[r][a]*(vertex[a]+1) for a in range(4))-1) % 3 for r in range(4))


def formal_attachment(vertex):
    """Boundary of a naming cube in the separate completion, retained as C3."""
    address = native.cell_address(vertex, (0, 1, 2, 3), native.COMPLETED)
    return native.boundary(4, {address: 1}, native.COMPLETED)


def pair_guard(pair, sheet_x=0, sheet_y=0):
    if type(pair) is not tuple or any(type(i) is not int for i in pair) or pair not in PAIRS or any(type(k) is not int or not 0 <= k < 3 for k in (sheet_x, sheet_y)):
        raise ValueError('ordered projective boundary pair and two sheets 0..2')
    return tuple(i for i in range(5) if i not in pair)


def elliptic_tube_chain(pair, sheet_x=0, sheet_y=0):
    """Integral native commutator square times two oriented normal circles."""
    complement = pair_guard(pair, sheet_x, sheet_y)
    forward = complement + pair
    sign = permutation_sign(forward)
    parts = []
    for a, b in product(range(3), repeat=2):
        vertex = transform_origin((sheet_x, sheet_y, a, b), forward)
        parts.append((formal_attachment(vertex), sign))
    chain = native.add(*parts)
    if native.boundary(3, chain):
        raise AssertionError('native tube chain did not close')
    return chain


def elliptic_tube_coordinates(pair, sheet_x=0, sheet_y=0):
    return native.top_coordinates(elliptic_tube_chain(pair, sheet_x, sheet_y))


def actual_point(pair, segment, parameter, radius, normal_turns, sheet_x=0, sheet_y=0):
    """Exact algebraic sample on the four piecewise smooth lifted meridians.

    Entire-map branch proof is in the companion advisory. Parameter belongs to
    [0,1], and the closed-loop segments are A,B,A inverse,B inverse.
    """
    from sage.all import QQ, QQbar, PolynomialRing
    complement = pair_guard(pair, sheet_x, sheet_y)
    if type(segment) is not int or not 0 <= segment < 4:
        raise ValueError('literal meridian segment 0..3')
    parameter, radius = F(parameter), F(radius)
    turns = tuple(F(a) for a in normal_turns)
    if not 0 <= parameter <= 1 or len(turns) != 2 or any(not 0 <= a < 1 for a in turns) or not 0 < 4*radius**3 < 1:
        raise ValueError('parameter in [0,1], two canonical turns and 0<4radius^3<1')
    if max(parameter.denominator, *(a.denominator for a in turns)) > 120:
        raise ValueError('bounded algebraic sample turn denominators at most120')
    def root_sector(value):
        ring = PolynomialRing(QQbar, 'h'); h = ring.gen()
        roots = (h**3-value).roots(multiplicities=False)
        roots = [r for r in roots if r.real() > 0 and r.real()**2 > 3*r.imag()**2]
        if len(roots) != 1:
            raise AssertionError('unique analytic root sector failed')
        return roots[0]
    tau = parameter if segment < 2 else 1-parameter
    e = QQbar.zeta(tau.denominator)**tau.numerator
    third = QQbar.zeta(3*tau.denominator)**tau.numerator
    eta, zeta = QQbar.zeta(6), QQbar.zeta(3)
    c, h = root_sector(QQbar(QQ(1)/2)), root_sector(2-e)
    if segment == 0:
        x, y0 = eta*c*third, eta*c*h
    elif segment == 1:
        x, y0 = zeta*eta*c*h, eta*c*third
    elif segment == 2:
        x, y0 = eta*c*third, zeta*eta*c*h
    else:
        x, y0 = eta*c*h, eta*c*third
    x *= zeta**sheet_x; y0 *= zeta**sheet_y
    q = tuple(QQbar(QQ(str(radius)))*QQbar.zeta(a.denominator)**a.numerator for a in turns)
    w = x**3
    correction = root_sector(1+(q[0]**3+q[1]**3)/(1+w))
    canonical = (QQbar(1), x, y0*correction, q[0], q[1])
    forward = complement + pair
    Z = [None]*5
    for i in range(5):
        Z[forward[i]] = canonical[i]
    affine = tuple(Z[i]/Z[0] for i in range(1, 5))
    residual = 1+sum(z**3 for z in affine)
    if residual or any(z == 0 for z in affine):
        raise AssertionError('literal actual-X equation/nonzero check failed')
    return {'projective': tuple(Z), 'affine': affine, 'equation_residual': residual,
            'all_coordinates_nonzero': True, 'analytic_root_sector': True}


def period_character(receiver_pair, source_pair, sheet_x=0, sheet_y=0, form=1):
    """Exact cyclotomic factor, with the Gamma scalar kept separate.

    Form1: dx/y^2 wedge dlog normal1 wedge dlog normal2;
    form2: x dx/y wedge dlog normal1 wedge dlog normal2.
    Own scalar is eta*Beta(1/3,1/3) or eta^-1*Beta(2/3,2/3),
    multiplied by (2*pi*i)^2. Distinct pair periods vanish by normal deck.
    """
    pair_guard(receiver_pair); pair_guard(source_pair, sheet_x, sheet_y)
    if type(form) is not int or form not in (1, 2):
        raise ValueError('literal algebraic receiving form 1 or2')
    if receiver_pair != source_pair:
        return (0, 0)
    exponent = (form*(sheet_x+sheet_y)) % 3
    return ((1, 0), (0, 1), (-1, -1))[exponent]


def family():
    return tuple((pair, sx, sy) for pair in PAIRS for sx, sy in product(range(3), repeat=2))


def inherited_torus_form_on_tube(receiver_triple, power, source_pair, sheet_x=0, sheet_y=0):
    """Old algebraic torus form period divided by (2*pi*i)^3 in Q(zeta3).

    When one character is trivial, a meridian has an actual logarithmic
    residue; it must not be discarded by a zero-monodromy factor. The two
    nonchart-character case uses Beta(1/3,2/3)=2*pi/sqrt(3).
    """
    import theory358_periods as inherited
    inherited.stratum_guard(receiver_triple, 0)
    complement = pair_guard(source_pair, sheet_x, sheet_y)
    if type(power) is not int or not 0 <= power <= 2:
        raise ValueError('literal old form power 0..2')
    j, x, y = complement
    receiving_complement = tuple(i for i in range(5) if i not in receiver_triple)
    if not power or not set(receiving_complement).issubset(complement):
        return (F(0), F(0))
    zeta = ((1, 0), (0, 1), (-1, -1))
    def multiply(a, b):
        return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
    if receiving_complement == (x, y):
        rows = [[-1, int(i == source_pair[0]), int(i == source_pair[1])] for i in receiver_triple]
        D = inherited.det3(rows)
        factor = multiply((-1, -2), zeta[power*(sheet_y-sheet_x) % 3])
    else:
        remaining = y if receiving_complement == (j, x) else x
        rows = [[int(i == remaining), int(i == source_pair[0]), int(i == source_pair[1])] for i in receiver_triple]
        D = inherited.det3(rows)
        eta_power = (1, 1) if power == 1 else (0, 1)
        shift = sheet_x if remaining == y else sheet_y
        difference = (zeta[power][0]-1, zeta[power][1])
        if remaining == x:
            difference = tuple(-c for c in difference)
        factor = multiply(multiply(eta_power, zeta[power*shift % 3]), difference)
    return tuple(F(D*c, 3) for c in factor)


def exact_family_receipt():
    """Independent integer matrices, Smith factors and period-character rank."""
    from sage.all import ZZ, QQ, CyclotomicField, matrix
    import theory358_periods as inherited
    labels = native.top_labels()
    tubes = [elliptic_tube_coordinates(*item) for item in family()]
    tori = [inherited.top_coordinates(I, k) for I in inherited.TRIPLES for k in range(3)]
    def columns(coordinates):
        return matrix(ZZ, [[c.get(label, 0) for c in coordinates] for label in labels])
    tube_matrix, torus_matrix = columns(tubes), columns(tori)
    def smith_receipt(M):
        D, U, V = M.smith_form()
        if U*M*V != D:
            raise AssertionError('Smith transformation identity')
        return {'rank': int(M.rank()), 'smith_nonzero': [int(D[i, i]) for i in range(min(D.nrows(), D.ncols())) if D[i, i]],
                'transformation_identity': True}
    K = CyclotomicField(3); zeta = K.gen()
    periods = matrix(K, [[sum(K(c)*zeta**i for i, c in enumerate(period_character(pair, item[0], item[1], item[2], f)))
                          for item in family()] for pair in PAIRS for f in (1, 2)])
    forms = [(I, 0) for I in inherited.TRIPLES if 0 not in I]+[(I, a) for I in inherited.TRIPLES for a in (1, 2)]
    old_forms_old_cycles = matrix(K, [[sum(K(c)*(-zeta**2)**i for i, c in enumerate(inherited.normalized_period(I, a, J, k)))
                                       for J in inherited.TRIPLES for k in range(3)] for I, a in forms])
    old_forms_new_cycles = matrix(K, [[sum(K(str(c))*zeta**i for i, c in enumerate(inherited_torus_form_on_tube(I, a, *item)))
                                       for item in family()] for I, a in forms])
    full_periods = old_forms_old_cycles.augment(old_forms_new_cycles).stack(matrix(K, 20, 30).augment(periods))
    combined = torus_matrix.augment(tube_matrix)
    if full_periods*combined.right_kernel_matrix().transpose():
        raise AssertionError('global algebraic period matrix violates native relations')
    base = elliptic_tube_chain((3, 4))
    native_reconstructed = native.add(*[(formal_attachment((0, 0, a, b)), 1) for a, b in product(range(3), repeat=2)])
    if base != native_reconstructed:
        raise AssertionError('base commutator square marking')
    # Compact naive norm ideal in R2=Z[gx,gy]/(Nx,Ny), basis1,gx,gy,gxgy.
    norm_ideal = matrix(ZZ, [[2, -1], [1, 1], [1, -2], [2, -1]])
    compact_selected = torus_matrix.augment(columns([elliptic_tube_coordinates(pair, k, 0) for pair in PAIRS for k in (0, 1)]))
    return {'family_count': len(tubes), 'native_tubes': smith_receipt(tube_matrix),
            'inherited_tori': smith_receipt(torus_matrix),
            'combined_tubes_and_tori': smith_receipt(torus_matrix.augment(tube_matrix)),
            'tube_period_character_rank': int(periods.rank()),
            'full_actual_algebraic_period_matrix_rank': int(full_periods.rank()),
            'full_actual_algebraic_period_matrix_shape': list(full_periods.dimensions()),
            'full_actual_algebraic_periods_annihilate_native_relations': True,
            'inherited_tori_plus_twenty_selected_tubes': smith_receipt(compact_selected),
            'periods_annihilate_native_family_relations': not bool(periods*tube_matrix.right_kernel_matrix().transpose()),
            'base_commutator_native_cells': len(base), 'base_square_times_two_circles_checked': True,
            'naive_compact_norm_ideal': smith_receipt(norm_ideal),
            'original_C4_added': 0, 'automatic_promotions': 0,
            'authority': 'advisory exact finite checks plus separate written analytic marking and period proof'}


def compact_elliptic_receipt():
    """Independent nine-sheet lifted figure-eight, then literal puncture fills."""
    from sage.all import ZZ, matrix
    vertices = tuple(product(range(3), repeat=2))
    edges = tuple((a, b, direction) for a, b in vertices for direction in (0, 1))
    def vector(terms):
        return [sum(c for e, c in terms if e == edge) for edge in edges]
    D = matrix(ZZ, [[int(v == ((a+int(d == 0)) % 3, (b+int(d == 1)) % 3))-int(v == (a, b))
                    for a, b, d in edges] for v in vertices])
    H = D.right_kernel_matrix().transpose()
    punctures = [vector([((a, b, 0), 1) for a in range(3)]) for b in range(3)]
    punctures += [vector([((a, b, 1), 1) for b in range(3)]) for a in range(3)]
    punctures += [vector([e for k in range(3) for e in ((((a+k) % 3, k, 0), 1), (((a+k+1) % 3, k, 1), 1))]) for a in range(3)]
    def commutator(a, b):
        return vector([((a, b, 0), 1), (((a+1) % 3, b, 1), 1), ((a, (b+1) % 3, 0), -1), ((a, b, 1), -1)])
    def homology_coordinates(cycles):
        C = matrix(ZZ, cycles).transpose()
        if D*C:
            raise AssertionError('cover graph cycle not closed')
        coordinates = H.solve_right(C)
        if coordinates.base_ring() != ZZ:
            coordinates = matrix(ZZ, coordinates)
        if H*coordinates != C:
            raise AssertionError('integral graph homology reconstruction')
        return coordinates
    P = homology_coordinates(punctures)
    primitive = P.augment(homology_coordinates([commutator(0, 0), commutator(1, 0)]))
    differences = P.augment(homology_coordinates([
        [a-b for a, b in zip(commutator(0, 0), commutator(1, 0))],
        [a-b for a, b in zip(commutator(1, 0), commutator(2, 0))]]))
    action_residuals = homology_coordinates([
        [a+b+c for a,b,c in zip(commutator(2,0), commutator(0,0), commutator(1,0))],
        [a-b for a,b in zip(commutator(0,1), commutator(1,0))],
        [a-b for a,b in zip(commutator(1,1), commutator(2,0))]])
    if P.augment(action_residuals).rank() != P.rank():
        raise AssertionError('marked compact Eisenstein deck action failed')
    def factors(M):
        S, U, V = M.smith_form()
        if U*M*V != S:
            raise AssertionError('independent compact quotient Smith identity')
        return [int(S[i, i]) for i in range(min(S.dimensions())) if S[i, i]]
    return {'cover_graph_vertices': 9, 'cover_graph_edges': 18, 'punctured_curve_H1_rank': 10,
            'puncture_lattice_rank': int(P.rank()), 'puncture_smith_factors': factors(P),
            'compact_H1_rank': 2, 'two_selected_commutators_smith': factors(primitive),
            'two_augmentation_differences_smith': factors(differences),
            'selected_commutators_primitive_compact_basis': factors(primitive) == [1]*10,
            'augmentation_difference_compact_index': 3,
            'both_compact_deck_action_matrix': [[0,-1],[1,-1]],
            'action_residuals_in_primitive_puncture_lattice': True,
            'automatic_promotions': 0}


def cm_rational_map_receipt():
    from sage.all import QQ, ZZ, PolynomialRing, matrix
    M = matrix(ZZ, [[0,-1],[1,-1]]); J = matrix(ZZ, [[0,1],[-1,0]])
    ring = PolynomialRing(QQ, ['x','y']); x,y = ring.gens(); fraction = ring.fraction_field()
    U, V = fraction(-12/(x+y)), fraction(36*(x-y)/(x+y))
    residual = V**2-U**3+432
    target = fraction(1728*(x**3+y**3+1)/(x+y)**3)
    if residual != target or M**2+M+matrix.identity(ZZ,2) or M.transpose()*J*M != J:
        raise AssertionError('actual CM matrix/rational curve identity failed')
    return {'compact_marked_action': [[0,-1],[1,-1]], 'Eisenstein_relation_exact': True,
            'symplectic_action_exact': True, 'one_minus_action_determinant': int((matrix.identity(ZZ,2)-M).det()),
            'rational_curve_map': {'U':'-12/(x+y)', 'V':'36*(x-y)/(x+y)', 'receiver':'V^2=U^3-432',
                'residual':'1728*(x^3+y^3+1)/(x+y)^3', 'actual_tube_residual':'-1728*(q_r^3+q_s^3)/(x+y)^3'},
            'global_X_to_fixed_E_rational_map_supplied': False, 'KS_tensor_supplied': False,
            'primitive_higher_CM_field_target_supplied': False, 'automatic_promotions': 0}


def fixture():
    return {'schema': SCHEMA, 'pair': [0, 4], 'sheets': [0, 1], 'radius': '1/4',
            'branch': 'positive-sector-cube-root',
            'commutator': 'positive-A-B-A-inverse-B-inverse',
            'sample': {'segment': 1, 'parameter': '1/4', 'normal_turns': ['1/3', '1/6']},
            'automatic_promotions': 0, 'source_card_cast': False, 'original_C4_added': 0}


def receive_packet(packet):
    """Strict actual construction ingress. Source cards and cycle outputs reject."""
    fields = {'schema', 'pair', 'sheets', 'radius', 'branch', 'commutator', 'sample',
              'automatic_promotions', 'source_card_cast', 'original_C4_added'}
    if type(packet) is not dict or set(packet) != fields or packet['schema'] != SCHEMA:
        raise ValueError('literal elliptic tube operand fields required')
    if (type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0 or
        packet['source_card_cast'] is not False or type(packet['original_C4_added']) is not int or packet['original_C4_added'] != 0):
        raise ValueError('original C4 absent and automatic promotions zero')
    if packet['branch'] != 'positive-sector-cube-root' or packet['commutator'] != 'positive-A-B-A-inverse-B-inverse':
        raise ValueError('fixed analytic branch and oriented four-meridian loop required')
    if type(packet['pair']) is not list or type(packet['sheets']) is not list or len(packet['sheets']) != 2:
        raise ValueError('literal ordered pair and two integral sheets required')
    pair, (sx, sy) = tuple(packet['pair']), packet['sheets']
    complement = pair_guard(pair, sx, sy)
    def rational(value):
        if type(value) is not str or len(value) > 64:
            raise ValueError('bounded canonical rational string')
        try:
            result = F(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError('exact canonical rational string') from error
        if str(result) != value or max(abs(result.numerator), result.denominator) > 10**6:
            raise ValueError('bounded exact canonical rational')
        return result
    sample = packet['sample']
    if type(sample) is not dict or set(sample) != {'segment', 'parameter', 'normal_turns'} or type(sample['normal_turns']) is not list:
        raise ValueError('literal meridian sample operands required')
    radius = rational(packet['radius'])
    if not 0 < 4*radius**3 < 1:
        raise ValueError('normal radius must satisfy 0<4radius^3<1')
    point = actual_point(pair, sample['segment'], rational(sample['parameter']), radius,
                         tuple(rational(a) for a in sample['normal_turns']), sx, sy)
    chain = elliptic_tube_chain(pair, sx, sy)
    coordinates = native.top_coordinates(chain)
    eta_coefficients = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    periods = []
    for f in (1, 2):
        exponent = (1+2*(sx+sy)) % 6 if f == 1 else (-1+4*(sx+sy)) % 6
        periods.append({'form': 'dx/y^2 wedge dlog(nr) wedge dlog(ns)' if f == 1 else 'x dx/y wedge dlog(nr) wedge dlog(ns)',
                        'normalized_by': '(2*pi*i)^2', 'eta_basis_coefficients': list(eta_coefficients[exponent]),
                        'eta_branch': 'exp(pi*i/3)', 'Gamma_scalar': 'Gamma(1/3)^2/Gamma(2/3)' if f == 1 else 'Gamma(2/3)^2/Gamma(4/3)',
                        'algebraic_deRham_on_actual_X': True,
                        'compact_elliptic_residue_type': 'holomorphic' if f == 1 else 'second kind; infinity pole outside X'})
    return {'accepted': True, 'input_sort': INPUT_SORT, 'output_sort': OUTPUT_SORT,
            'analysis': {'pair': list(pair), 'curve_chart_complement': list(complement), 'sheets': [sx, sy],
                'radius': str(radius), 'branch': packet['branch'], 'commutator': packet['commutator'],
                'physical_formula': 'w=-exp(2*pi*i*t)/2 on A, w=-1+exp(2*pi*i*t)/2 on B; x^3=w, y0^3=-1-w with continued roots; q_r,q_s=epsilon exp(2*pi*i*u); y=y0*(1+(q_r^3+q_s^3)/(1+w))^(1/3); projective coordinates placed in(j,a,b,r,s), then divide by Z0',
                'sample_affine_minimal_polynomials': [str(z.minpoly()) for z in point['affine']],
                'actual_equation_exact_zero': point['equation_residual'] == 0,
                'all_coordinates_nonzero': point['all_coordinates_nonzero'],
                'native_chain': {str(a): c for a, c in chain.items()}, 'native_chain_boundary': {},
                'native_top_coordinates': [{'label': [kind, list(index) if type(index) is tuple else index], 'coefficient': c} for (kind, index), c in coordinates.items()],
                'periods': periods, 'original_C4_added': 0, 'all84_period_basis': False, 'full_integral_MHS_split': False,
                'marking_authority': 'written phase corridor homotopy and oriented puncture linking; exact finite chain and coordinate checks separate',
                'period_authority': 'written meridian/Beta and normal-circle Cauchy proofs; source formulas are guarded inputs'},
            'authority': 'advisory actual algebraic sample, exact native chain and companion written mathematical proofs',
            'automatic_promotions': 0, 'source_card_cast': False}
