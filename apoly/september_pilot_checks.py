"""Bounded source-instance checks, not whole-paper or atlas theorem promotion."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd, isqrt, prod


P1 = ["00000", "10000", "01000", "10100", "01100", "10010", "01010",
      "11110", "00001", "10001", "01001", "00101", "00011"]
PSTAR = ["0000", "0001", "1100", "1010", "1001", "0110", "0101", "0011", "1111"]
HEIGHT_ROWS = [("01100", "10001", "10100", "01001"),
               ("10100", "00011", "10010", "00101"),
               ("01010", "00101", "01100", "00011"),
               ("10010", "01001", "01010", "10001")]


def check_singular_feedback_kernel_control():
    """Exact periodic FIR relay counterexample, not general feedback dynamics."""
    size = 3
    h = [[Fraction(1, 3) - int(i == j) for j in range(size)]
         for i in range(size)]

    def multiply(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(size))
                 for j in range(size)] for i in range(size)]

    def act(a, x):
        return [sum(a[i][j] * x[j] for j in range(size))
                for i in range(size)]

    h2 = multiply(h, h)
    assert multiply(h2, h) == h
    assert multiply(h, h2) == h
    assert all(h2[i][j] == h2[j][i] for i in range(size)
               for j in range(size))
    # The four Penrose identities hold for h_dagger=h.
    u = [Fraction(2, 3), Fraction(-1, 3), Fraction(-1, 3)]
    relay = [int(value > Fraction(1, 2)) - int(value < Fraction(-1, 2))
             for value in u]
    assert relay == [1, 0, 0]
    assert [-value for value in act(h, relay)] == u
    w = [relay[i] + act(h, u)[i] for i in range(size)]
    assert w == [Fraction(1, 3)] * size
    assert act(h, w) == [0, 0, 0]
    norm_dagger = max(sum(abs(value) for value in row) for row in h)
    claimed_lower = 1 / norm_dagger
    amplitude = max(abs(value) for value in u)
    assert amplitude == Fraction(2, 3)
    assert claimed_lower == Fraction(3, 4)
    assert claimed_lower - amplitude == Fraction(1, 12)
    return {"schema": "SeptemberFeedbackKernelControl-v1",
            "period": size,
            "stable_FIR_coefficients": ["-2/3", "1/3", "1/3"],
            "relay_deadzone": "1/2", "relay_output": relay,
            "periodic_solution": list(map(str, u)),
            "retained_kernel_component": list(map(str, w)),
            "actual_amplitude": str(amplitude),
            "printed_lower_bound": str(claimed_lower),
            "violation": str(claimed_lower - amplitude),
            "authority": "exact-finite-computational",
            "scope": "singular P=3 deadzone relay lower-bound claim only; no stability or general dynamics theorem",
            "automatic_promotions": 0}


def check_mean_field_cutoff_control():
    """Printed max cutoff fails; an exact sum-based witness needs no PDE claim."""
    cases = []
    for n in (2, 4, 8, 16):
        a, delta = Fraction(1, n**2), Fraction(1, n**6)
        printed_cutoff = n**3
        product_value = printed_cutoff * (a + delta)
        claimed_bound = Fraction(1, n) + Fraction(1, n**3)
        assert product_value > claimed_bound
        # A dyadic alternative is bounded by both reciprocal square roots.
        repaired_cutoff = n
        assert repaired_cutoff * (a + delta) <= claimed_bound
        cases.append({"N": n, "printed_product": str(product_value),
                      "printed_claimed_bound": str(claimed_bound),
                      "alternative_cutoff": repaired_cutoff})
    return {"schema": "SeptemberMeanFieldCutoffControl-v1", "cases": cases,
            "authority": "exact-finite-computational",
            "scope": "scalar cutoff products only; not Euler-Poisson convergence",
            "automatic_promotions": 0}


def check_divisor_pair_controls():
    """Exact 08596 instances; no probabilistic or asymptotic theorem claim."""
    def small_divisor(n):
        return next(d for d in range(isqrt(n), 0, -1) if n % d == 0)

    def inspect(n_input, f):
        inverse = pow(f, -1, n_input)
        r = (f * inverse - 1) // n_input
        n = n_input * r
        m = small_divisor(n)
        defect = m + n // m - f - inverse
        factored = (f - m) * (n // m - f) - 1
        assert f * defect == factored
        return {"N": n_input, "f": f, "inverse": inverse, "r": r,
                "small_divisor": m, "minimum_defect": defect,
                "factored_numerator": factored}

    def accepted(n_input):
        return [f for f in range(1, n_input - 1)
                if 2 * f > n_input and gcd(f, n_input) == 1
                and 2 * ((f * pow(f, -1, n_input) - 1) // n_input) >= f]

    positive, hostile = inspect(5, 2), inspect(8, 5)
    assert positive["minimum_defect"] == 1
    assert hostile["minimum_defect"] == 0 and accepted(8) == [5]
    empty = [n for n in range(4, 301)
             if any(n % d == 0 for d in range(2, isqrt(n) + 1))
             and not accepted(n)]
    assert empty == [4, 6, 9, 10, 18, 25]
    # The source's complement union uses a<b<a/k; it omits squares.
    x, k = 4, Fraction(1, 2)
    complement = {n for n in range(1, x + 1)
                  if small_divisor(n) ** 2 >= k * n}
    union = {a * b for a in range(1, isqrt(x // 2) + 1)
             for b in range(a + 1, x // a + 1) if b < a / k}
    assert 4 in complement and 4 not in union
    return {"schema": "SeptemberFiniteDivisorControls-v1",
            "positive": positive, "accepted_invalid": hostile,
            "N8_accepted_candidates": accepted(8),
            "empty_acceptance_windows_N4_to_300": empty,
            "square_omitted_from_printed_complement_union": 4,
            "authority": "exact-finite-computational",
            "scope": "literal k=1/2 algorithm and displayed finite instances only",
            "automatic_promotions": 0}


def check_02778():
    vectors = [tuple(map(int, vertex)) for vertex in P1]
    target = (1, 1, 1, 1, 2)
    fiber = [c for c in combinations_with_replacement(range(len(vectors)), 3)
             if tuple(sum(vectors[i][j] for i in c) for j in range(5)) == target]
    counts = [tuple(c.count(i) for i in range(len(vectors))) for c in fiber]
    # At fixed multidegree the positive difference has the same degree as the
    # negative difference. A common monomial factor leaves a degree<=2 move.
    edges = [(i, j) for i, j in combinations(range(len(fiber)), 2)
             if sum(max(0, a - b) for a, b in zip(counts[i], counts[j])) <= 2]
    remaining = set(range(len(fiber)))
    components = []
    while remaining:
        todo, component = [min(remaining)], set()
        while todo:
            current = todo.pop()
            if current in component:
                continue
            component.add(current)
            todo.extend(b if a == current else a for a, b in edges
                        if a == current or b == current)
        remaining -= component
        components.append(sorted(component))
    star_vectors = [tuple(map(int, vertex)) for vertex in PSTAR]
    hole = (1, 1, 1, 0)
    decompositions = [(a, b) for a, b in combinations_with_replacement(range(9), 2)
                      if tuple(star_vectors[a][j] + star_vectors[b][j]
                               for j in range(4)) == hole]
    cone_vertices = ["0000", "1100", "1010", "0110"]
    cone_sum = tuple(sum(Fraction(int(vertex[j]), 2) for vertex in cone_vertices)
                     for j in range(4))
    height_sum = dict.fromkeys(P1, 0)
    for a, b, c, d in HEIGHT_ROWS:
        height_sum[a] += 1
        height_sum[b] += 1
        height_sum[c] -= 1
        height_sum[d] -= 1
    assert len(fiber) == 5 and sorted(map(len, components)) == [1, 4]
    assert not decompositions and cone_sum == hole
    assert all(value == 0 for value in height_sum.values())
    return {"fiber_monomials": [[P1[i] for i in c] for c in fiber],
            "quadratic_edges": edges, "components": components,
            "Pstar_decompositions": decompositions, "height_sum": height_sum,
            "scope": "exact displayed instances only; no census or atlas binding",
            "automatic_promotions": 0}


def check_matrix_mechanisms():
    """Finite real-matrix controls, not the general analytic source theorem.

    For phi(T)=tr(TT*)+tr((TT*)^2), the z*zbar coefficient follows
    directly by multiplying A+zB+zbar C+z*zbar D, independently of
    the source's spectral functional calculus.
    """
    def transpose(a):
        return tuple(zip(*a))

    def multiply(a, b):
        return tuple(tuple(sum(x * y for x, y in zip(row, column))
                           for column in zip(*b)) for row in a)

    def trace(a):
        return sum(a[i][i] for i in range(len(a)))

    def inspect(t, s):
        tt, st = transpose(t), transpose(s)
        a, b = multiply(t, tt), multiply(s, tt)
        c, d = multiply(t, st), multiply(s, st)
        direct = trace(d) + trace(multiply(a, d)) + trace(multiply(d, a))
        direct += trace(multiply(b, c)) + trace(multiply(c, b))
        spectral = trace(d) + 2 * trace(multiply(a, d))
        spectral += 2 * trace(multiply(multiply(s, multiply(tt, t)), st))
        assert direct == spectral
        assert direct >= trace(d)
        return direct

    matrices = [((a,), (b,)) for a, b in product((-1, 0, 1), repeat=2)]
    count = 0
    for t, s in product(matrices, repeat=2):
        inspect(t, s)
        count += 1
    identity = ((1, 0), (0, 1))
    repeated_value = inspect(identity, identity)
    assert repeated_value == 10
    # Erasing the linear term gives phi=tr((TT*)^2). At T=0 its
    # mixed Hessian is zero even for nonzero S, not strictly positive.
    zero_limit_hostile = inspect(((0,), (0,)), ((1,), (0,))) - 1
    assert zero_limit_hostile == 0
    # A complemented isometry alone does not make compression multiplicative.
    swap = ((0, 1), (1, 0))
    compressed_swap = swap[0][0]
    compressed_product = multiply(swap, swap)[0][0]
    assert compressed_swap == 0 and compressed_product == 1
    return {"schema": "SeptemberFiniteMatrixControls-v1",
            "real_two_by_one_hessian_cases": count,
            "repeated_singular_value_control": repeated_value,
            "zero_limit_hostile_hessian": zero_limit_hostile,
            "compression_of_swap": compressed_swap,
            "compression_of_swap_squared": compressed_product,
            "authority": "exact-finite-computational",
            "scope": "displayed real finite matrix instances; no general source theorem or atlas binding",
            "automatic_promotions": 0}


def check_commutator_encoding_and_witness():
    """Exact finite controls for 05386; not its primary-decomposition theorem."""
    def multiply(a, b):
        return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                           for j in range(2)) for i in range(2))

    def encode(a):
        return (a[0][0] - a[1][1], a[0][1] + a[1][0],
                a[0][1] - a[1][0])

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1],
                a[2] * b[0] - a[0] * b[2],
                a[0] * b[1] - a[1] * b[0])

    def twist(a):
        return (-a[0], -a[1], a[2])

    matrices = [((a, b), (c, d))
                for a, b, c, d in product((-1, 0, 1), repeat=4)]
    count = 0
    for a, b in product(matrices, repeat=2):
        ab, ba = multiply(a, b), multiply(b, a)
        bracket = tuple(tuple(ab[i][j] - ba[i][j] for j in range(2))
                        for i in range(2))
        assert encode(bracket) == twist(cross(encode(a), encode(b)))
        count += 1

    basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

    def recursive_value(vectors):
        value = cross(vectors[0], vectors[1])
        for vector in vectors[2:]:
            value = cross(twist(value), vector)
        return value

    def jacobian(vectors):
        # Each variable block occurs linearly. Replacing a block by a basis
        # vector evaluates its exact partial derivative, not a numerical step.
        columns = []
        for index in range(len(vectors)):
            for vector in basis:
                replaced = list(vectors)
                replaced[index] = vector
                columns.append(recursive_value(replaced))
        return [list(row) for row in zip(*columns)]

    def rank(matrix):
        rows = [[Fraction(value) for value in row] for row in matrix]
        pivot_row = 0
        for column in range(len(rows[0])):
            found = next((i for i in range(pivot_row, len(rows))
                          if rows[i][column]), None)
            if found is None:
                continue
            rows[pivot_row], rows[found] = rows[found], rows[pivot_row]
            pivot = rows[pivot_row][column]
            rows[pivot_row] = [value / pivot for value in rows[pivot_row]]
            for i in range(len(rows)):
                if i != pivot_row:
                    scale = rows[i][column]
                    rows[i] = [x - scale * y
                               for x, y in zip(rows[i], rows[pivot_row])]
            pivot_row += 1
            if pivot_row == len(rows):
                break
        return pivot_row

    q = (basis[0], basis[0])
    zero = (0, 0, 0)
    ranks = [rank(jacobian(vectors))
             for vectors in (q, (*q, zero), (*q, basis[0]))]
    assert ranks == [2, 0, 2]
    assert all(recursive_value(vectors) == zero
               for vectors in (q, (*q, zero), (*q, basis[0])))
    # The traceless-coordinate map (x,y,z)->(2x,y+z,y-z) is
    # not injective mod2: nonzero (1,0,0) has zero image.
    characteristic_two_image = tuple(value % 2 for value in (2, 0, 0))
    assert characteristic_two_image == zero
    return {"schema": "SeptemberCommutatorFiniteControls-v1",
            "matrix_pair_cases": count,
            "inherited_rank": ranks[0], "zero_padding_rank": ranks[1],
            "transverse_extension_rank": ranks[2],
            "characteristic_two_nonzero_preimage": [1, 0, 0],
            "characteristic_two_image": list(characteristic_two_image),
            "authority": "exact-finite-computational",
            "scope": "finite encoding and k2-to-k3 witness controls only; no general radicality, component count or atlas binding",
            "automatic_promotions": 0}


def check_lefschetz_characteristic_controls():
    """Tiny quotient rings only: a dimension profile does not encode map rank."""
    def rank_mod_prime(matrix, prime):
        rows = [[value % prime for value in row] for row in matrix]
        pivot_row = 0
        for column in range(len(rows[0])):
            found = next((i for i in range(pivot_row, len(rows))
                          if rows[i][column]), None)
            if found is None:
                continue
            rows[pivot_row], rows[found] = rows[found], rows[pivot_row]
            inverse = pow(rows[pivot_row][column], -1, prime)
            rows[pivot_row] = [value * inverse % prime
                               for value in rows[pivot_row]]
            for i in range(len(rows)):
                if i != pivot_row:
                    scale = rows[i][column]
                    rows[i] = [(x - scale * y) % prime
                               for x, y in zip(rows[i], rows[pivot_row])]
            pivot_row += 1
            if pivot_row == len(rows):
                break
        return pivot_row

    def basis(variables, degree):
        return [exponents for exponents in product((0, 1), repeat=variables)
                if sum(exponents) == degree]

    def raising(variables, degree):
        source, target = basis(variables, degree), basis(variables, degree + 1)
        return [[sum(tuple(exponent + (i == variable)
                           for i, exponent in enumerate(column)) == row
                         for variable in range(variables))
                 for column in source] for row in target]

    profile = [len(basis(2, degree)) for degree in range(3)]
    ranks = {str(prime): [rank_mod_prime(raising(2, degree), prime)
                         for degree in range(2)] for prime in (2, 3)}
    # In k[x,y]/(x^2,y^2), (x+y)^2 = 2xy; the basis is unchanged.
    square_ranks = {str(prime): rank_mod_prime([[2]], prime)
                    for prime in (2, 3)}
    three_variable_ranks = {str(prime): rank_mod_prime(raising(3, 1), prime)
                            for prime in (2, 3)}
    assert profile == [1, 2, 1] and ranks == {"2": [1, 1], "3": [1, 1]}
    assert square_ranks == {"2": 0, "3": 1}
    assert three_variable_ranks == {"2": 2, "3": 3}
    theta_sum, threshold = 3, 2  # a=(1,1,1), q=2 in the source criterion.
    assert theta_sum > threshold
    return {"schema": "SeptemberFiniteLefschetzControls-v1",
            "two_variable_graded_dimensions": profile,
            "adjacent_ranks_by_characteristic": ranks,
            "square_ranks_by_characteristic": square_ranks,
            "three_variable_middle_ranks": three_variable_ranks,
            "q2_digit_defect": theta_sum - threshold,
            "authority": "exact-finite-computational",
            "scope": "displayed square-zero polynomial quotients in characteristics 2 and 3 only; no general source theorem",
            "automatic_promotions": 0}


def check_ehrhart_profile_controls():
    """Exact 10513 counts, not independent proof of its triangulation theorem."""
    def compositions(total, parts):
        if parts == 1:
            yield (total,)
            return
        for first in range(total + 1):
            for rest in compositions(total - first, parts - 1):
                yield (first, *rest)

    def cayley_diagonal_count(d, alpha, beta, dilation, offset):
        # Sum over b0 explicitly, but convolve identical remaining fibres.
        total = 0
        for b0 in range(dilation + 1):
            degree = dilation - b0
            constant = alpha * b0 + offset
            coefficients = [1] + [0] * degree
            for _ in range(d):
                coefficients = [sum(coefficients[j] * (constant + beta * (i - j))
                                    for j in range(i + 1))
                                for i in range(degree + 1)]
            total += coefficients[degree]
        return total

    def h_coefficients(values, dimension, indices):
        return [sum((-1) ** (r - k) * comb(dimension + 1, r - k) * values[k]
                    for k in range(r + 1)) for r in indices]

    # Independent tiny uncompressed reconstruction of the convolution route.
    for d in (1, 2, 3):
        for k in range(4):
            direct = sum(prod(2 * b[0] + 5 * b[i] + 1
                              for i in range(1, d + 1))
                         for b in compositions(k, d + 1))
            assert direct == cayley_diagonal_count(d, 2, 5, k, 1)

    values = [cayley_diagonal_count(20, 50, 800, k, 1) for k in range(21)]
    h = h_coefficients(values, 40, (18, 19, 20))
    printed = [949 ** 20 - 2879 * 899 ** 19 + 1288210 * 849 ** 18,
               899 ** 20 - 1829 * 849 ** 19, 849 ** 20]
    assert h == printed
    assert 100 * (h[0] - h[1]) > h[2] > 0
    assert 100 * (h[2] - h[1]) > h[2]
    smooth_values = [cayley_diagonal_count(20, 5000, 80000, k, k + 1)
                     for k in range(21)]
    smooth_h = h_coefficients(smooth_values, 40, (18, 19, 20))
    assert 100 * (smooth_h[0] - smooth_h[1]) > smooth_h[2] > 0
    assert 100 * (smooth_h[2] - smooth_h[1]) > 3 * smooth_h[2]

    smooth_series = [sum(prod((1000 * (b[0] + b[i]) + k + 1)
                             * (1000 * b[i] + k + 1) for i in range(1, 4))
                        for b in compositions(k, 4)) for k in (1, 2, 3)]
    assert smooth_series == [8096288256, 82112599942290, 1074277139082321920]
    series_defect = smooth_series[0] * smooth_series[2] - smooth_series[1] ** 2
    assert series_defect == 1955178315558917866776927420

    gorenstein_values = [1] + [sum(prod((b[0] + b[i] + 1) ** 12
                                      * (2 * b[i] + 1) ** 12 for i in range(1, 4))
                                 for b in compositions(k, 4)) for k in (1, 2, 3)]
    assert gorenstein_values[1:] == [75249823744, 28580771904240372372,
                                    11304054820081833547500261376]
    gh = h_coefficients(gorenstein_values, 75, (1, 2, 3))
    gorenstein_defect = gh[0] * gh[2] - gh[1] ** 2
    assert gorenstein_defect == 33767772755382700161244430421001196588
    interior_defect = (gorenstein_values[1] * gorenstein_values[3]
                       - gorenstein_values[2] ** 2)
    assert interior_defect == 33767610161455765017372268884710005360

    smooth_interior = []
    for k in (5, 6, 7):
        terms = []
        for shifted in compositions(k - 4, 4):
            b = tuple(x + 1 for x in shifted)
            w = prod((1000 * (b[0] + b[i]) + k - 1)
                     * (2000 * b[i] + k - 1) for i in range(1, 4))
            terms.append(w ** 30)
        assert len(terms) == {5: 4, 6: 10, 7: 20}[k]
        smooth_interior.append(sum(terms))
    assert (107 * smooth_interior[1] ** 2
            < 100 * smooth_interior[0] * smooth_interior[2]
            < 108 * smooth_interior[1] ** 2)
    return {"schema": "SeptemberFiniteEhrhartControls-v1",
            "dimension40_h_indices": [18, 19, 20], "dimension40_h_values": h,
            "dimension40_smooth_h_values": smooth_h,
            "smooth_dimension9_counts": smooth_series,
            "smooth_dimension9_log_concavity_defect": series_defect,
            "gorenstein_dimension75_counts": gorenstein_values[1:],
            "gorenstein_h_values": gh, "gorenstein_h_defect": gorenstein_defect,
            "gorenstein_interior_series_defect": interior_defect,
            "smooth_dimension183_interior_interval_verified": True,
            "tiny_direct_composition_cross_checks": 12,
            "authority": "exact-finite-computational",
            "scope": "displayed integer-count/coefficient instances; geometric IDP, smoothness and Gorenstein proofs remain source-scoped",
            "automatic_promotions": 0}


def check_eml_variant_controls():
    """Exact rational multiplexer and formal-exponential quotient controls."""
    def beta(m):
        return 2 * m if m >= 0 else -2 * m - 1

    def ibeta(p):
        return p // 2 if p % 2 == 0 else -(p + 1) // 2

    def unpack(x):
        integer = x.numerator // x.denominator
        odd, level = beta(integer) + 1, 0
        while odd % 2 == 0:
            odd //= 2
            level += 1
        return Fraction(ibeta((odd - 1) // 2)) + x - integer, level

    def rho(value, level):
        integer = value.numerator // value.denominator
        return Fraction(ibeta(2 ** level * (2 * beta(integer) + 1) - 1)) + value - integer

    def shift(x):
        value, level = unpack(x)
        return rho(value, level + 1)

    def diamond(x, y):
        if y == x:
            return shift(x)
        if y == shift(x):
            return rho(x, 0)
        u, lx = unpack(x)
        v, ly = unpack(y)
        if ly == 0:
            if lx == 1:
                return u + v
            if lx == 2:
                return u - v
            if lx == 3:
                return u * v
            if lx == 4 and v != 0:
                return u / v
        return x

    samples = sorted({Fraction(m, denominator) for m in range(-8, 9)
                      for denominator in (1, 2, 3)})
    operations_checked = 0
    for x in samples:
        value, level = unpack(x)
        assert rho(value, level) == x
        encoded_x = diamond(x, diamond(x, x))
        assert encoded_x == rho(x, 0)
        for y in samples:
            encoded_y = diamond(y, diamond(y, y))
            left = encoded_x
            expected = (x + y, x - y, x * y, x / y if y else None)
            for result in expected:
                left = diamond(left, left)
                if result is not None:
                    assert diamond(left, encoded_y) == result
                    operations_checked += 1

    t_values = (Fraction(2), Fraction(3, 2), Fraction(-1), Fraction(1, 3))
    for t in t_values:
        assert (t ** 3 - t) / (t ** 2 - t) - 1 == t
    assert 1 ** 2 - 1 == 0
    return {"schema": "SeptemberFiniteEMLVariantControls-v1",
            "rational_sample_count": len(samples),
            "multiplexer_arithmetic_checks": operations_checked,
            "formal_exponential_quotient_checks": len(t_values),
            "formal_t1_denominator_zero": True,
            "authority": "exact-finite-computational",
            "scope": "bounded rational diamond instances and formal t=exp(z) algebra only; no analytic completeness or training guarantee",
            "automatic_promotions": 0}


def check_annular_resolution_controls():
    """Reconstruct source 11084's cut-open resolutions as exact cycle graphs."""
    # Figure's bottom-to-top rows: (crossing number, braid letter).
    crossing_rows = [((1, -2), (7, 4)), ((2, 1), (8, -5)),
                     ((3, 1), (9, -5)), ((4, 1), (10, -5)),
                     ((5, -2), (11, 4)), ((6, 1), (12, 5))]
    state = tuple(map(int, "000000011100"))

    def resolution(bits):
        graph = {(level, strand): [] for level in range(7) for strand in range(6)}

        def edge(x, y, winding=0):
            graph[x].append((y, winding))
            graph[y].append((x, -winding))

        affected = {}
        for level, crossings in enumerate(crossing_rows):
            active = set()
            for number, letter in crossings:
                i = abs(letter) - 1
                active.update((i, i + 1))
                corners = ((level, i), (level, i + 1),
                           (level + 1, i), (level + 1, i + 1))
                affected[number] = corners
                turnback = (bits[number - 1] == 0) == (letter < 0)
                if turnback:
                    edge(corners[0], corners[1])
                    edge(corners[2], corners[3])
                else:
                    edge(corners[0], corners[2])
                    edge(corners[1], corners[3])
            for i in range(6):
                if i not in active:
                    edge((level, i), (level + 1, i))
        edge((0, 2), (0, 3))
        edge((6, 2), (6, 3))
        for i in (0, 1, 4, 5):
            edge((6, i), (0, i), 1)
        assert all(len(neighbors) == 2 for neighbors in graph.values())
        remaining, components, winding_numbers = set(graph), [], []
        while remaining:
            start = min(remaining)
            previous, current, winding, vertices = None, start, 0, set()
            while True:
                vertices.add(current)
                neighbor, increment = next((v, w) for v, w in graph[current]
                                           if v != previous)
                winding += increment
                previous, current = current, neighbor
                if current == start:
                    break
            remaining -= vertices
            components.append(vertices)
            winding_numbers.append(abs(winding))
        assert all(w in (0, 1) for w in winding_numbers)
        return components, winding_numbers, affected

    components, winding, corners = resolution(state)
    assert sorted(winding) == [0, 1, 1, 1, 1]
    outgoing = [i + 1 for i, bit in enumerate(state) if bit == 0]
    incoming = [i + 1 for i, bit in enumerate(state) if bit == 1]
    essential_counts = {}
    for number in outgoing + incoming:
        changed = list(state)
        changed[number - 1] = 1 - changed[number - 1]
        next_components, next_winding, _ = resolution(changed)
        essential_counts[str(number)] = sum(next_winding)
        if number in (1, 2, 3, 4, 5):
            involved = [i for i, c in enumerate(components)
                        if c.intersection(corners[number])]
            assert len(involved) == 2
            assert sorted(winding[i] for i in involved) == [0, 1]
            assert len(next_components) == 4 and sum(next_winding) == 4
        else:
            assert sum(next_winding) == 2

    # Top-annular coefficient in the displayed mirror-half calculation.
    coefficient = {}
    for exponent, value in [(2, -1), (-2, -1), (6, 1), (2, -1),
                            (-2, 2), (-6, -1), (-6, 1), (-2, -1),
                            (2, 2), (6, -1)]:
        coefficient[exponent] = coefficient.get(exponent, 0) + value
    assert all(value == 0 for value in coefficient.values())
    return {"schema": "SeptemberFiniteAnnularControls-v1",
            "enhanced_state": "000000011100",
            "resolution_winding_numbers": sorted(winding),
            "outgoing_crossings": outgoing, "incoming_crossings": incoming,
            "single_toggle_essential_counts": essential_counts,
            "outgoing_contractible_essential_merges": [1, 2, 3, 4, 5],
            "displayed_top_coefficient_zero": True,
            "authority": "exact-finite-computational",
            "scope": "figure-code cut-open cycle graph and displayed Laurent cancellation; not full AKh, diagram-isotopy, hyperbolicity or a general wrapping theorem",
            "automatic_promotions": 0}


def check_signature_truncation_control():
    """Two based rectangles: levels one/two vanish, level three does not.

    This exact BV polygon is a finite-truncation separator, not a check of
    the full Hambly--Lyons theorem or of the supplied converse proof.
    """
    steps = [(1, 0), (0, 1), (-1, 0), (0, -1),
             (-1, 0), (0, 1), (1, 0), (0, -1)]
    signature = {(): Fraction(1)}
    for step in steps:
        exponential = {(): Fraction(1)}
        factorial = 1
        for degree in range(1, 4):
            factorial *= degree
            for word in product(range(2), repeat=degree):
                value = Fraction(prod(step[i] for i in word), factorial)
                if value:
                    exponential[word] = value
        following = {}
        for left, a in signature.items():
            for right, b in exponential.items():
                if len(left) + len(right) <= 3:
                    word = left + right
                    following[word] = following.get(word, Fraction(0)) + a * b
        signature = {word: value for word, value in following.items() if value}
    assert all(not signature.get(word, 0)
               for degree in (1, 2) for word in product(range(2), repeat=degree))
    assert signature[(0, 0, 1)] == 1
    return {"schema": "SeptemberFiniteSignatureControl-v1",
            "steps": steps, "zero_levels": [1, 2],
            "level_three_xxy": int(signature[(0, 0, 1)]),
            "nonzero_level_three": {"".join("xy"[i] for i in word): int(value)
                                     for word, value in signature.items()
                                     if len(word) == 3},
            "authority": "exact-finite-computational",
            "scope": "degree-three tensor product for one eight-step BV polygon; no all-level identity or native factoring-tree assertion",
            "automatic_promotions": 0}


def check_fano_shallow_cover_control():
    """Exhaust every native subset of one explicitly realized Fano plane."""
    edges = [tuple(i for i in range(1, 8) if i in (a, b, a ^ b))
             for a, b in combinations(range(1, 8), 2)]
    edges = sorted(set(edges))
    assert len(edges) == 7 and all(len(edge) == 3 for edge in edges)
    assert all(sum(v in edge for edge in edges) == 3 for v in range(1, 8))
    cover_counts = {2: 0, 3: 0}
    minimum_maximum = 7
    for selected in product((0, 1), repeat=7):
        degrees = [sum(chosen for edge, chosen in zip(edges, selected) if v in edge)
                   for v in range(1, 8)]
        if min(degrees) >= 1:
            minimum_maximum = min(minimum_maximum, max(degrees))
            for maximum in cover_counts:
                cover_counts[maximum] += max(degrees) <= maximum
    assert cover_counts[2] == 0 and cover_counts[3] > 0
    assert minimum_maximum == 3
    return {"schema": "SeptemberFiniteFanoCoverControl-v1",
            "edges": edges, "subsets_checked": 128,
            "cover_counts": {str(k): v for k, v in cover_counts.items()},
            "minimum_cover_maximum_degree": minimum_maximum,
            "authority": "exact-finite-computational",
            "scope": "one seven-edge Fano plane; no general floating-variable algorithm, local lemma or topological matching theorem verification",
            "automatic_promotions": 0}


def check_formal_ck_coefficient_control():
    """Check scalar coefficient/index bookkeeping, not Clifford analysis."""
    from math import factorial

    def closed(k, ell):
        if k >= ell:
            return (Fraction(factorial(k - ell),
                             2 ** (2 * ell) * factorial(k) * factorial(ell)),
                    k - ell, 2 * ell)
        return (Fraction(-factorial(ell - k - 1),
                         2 ** (2 * k + 1) * factorial(k) * factorial(ell)),
                ell - k - 1, 2 * k + 1)

    checked = 0
    for k in range(9):
        for ell in range(1, 10):
            coefficient, layer, power = closed(k, ell)
            old_coefficient, old_layer, old_power = closed(ell - 1, k)
            assert coefficient == -old_coefficient / (2 * ell)
            assert (layer, power) == (old_layer, old_power + 1)
            checked += 1
    # With g_k=(k!)^2 independent of y, the kth layer is k! z^k.
    coefficients = [factorial(k) for k in range(13)]
    ratios = [Fraction(coefficients[k + 1], coefficients[k]) for k in range(12)]
    assert ratios == list(range(1, 13))
    return {"schema": "SeptemberFiniteFormalCKControl-v1",
            "recurrence_cases": checked, "factorial_growth_ratios": list(map(int, ratios)),
            "transverse_constant_layer": "z^k g_k/k!",
            "authority": "exact-finite-computational",
            "scope": "finite scalar coefficients and layer indices; no convergence, Clifford PDE, Fischer decomposition or Bessel operator theorem verification",
            "automatic_promotions": 0}


def check_colon_variable_controls():
    """Generator-resolved colons; the hostile case is NOT an edge ideal."""
    def divides(a, b):
        return all(x <= y for x, y in zip(a, b))

    def colon(generators, monomial):
        candidates = sorted(set(tuple(max(0, x - y) for x, y in zip(g, monomial))
                                for g in generators))
        return [g for g in candidates if not any(h != g and divides(h, g)
                                                for h in candidates)]

    edge_colon = colon([(1, 1, 0), (0, 1, 1)], (0, 1, 0))
    general_colon = colon([(2, 0), (0, 2)], (1, 0))
    variable_only = [(1, 0)]
    assert edge_colon == [(0, 0, 1), (1, 0, 0)]
    assert general_colon == [(0, 2), (1, 0)]
    assert not any(divides(g, (0, 2)) for g in variable_only)
    return {"schema": "SeptemberFiniteColonControls-v1",
            "path_edge_colon_minimal_generators": edge_colon,
            "general_monomial_colon_minimal_generators": general_colon,
            "variable_only_projection": variable_only,
            "lost_generator": [0, 2],
            "hostile_is_edge_ideal": False,
            "authority": "exact-finite-computational",
            "scope": "two displayed monomial ideals only; hostile control does not refute the edge-ideal source theorem",
            "automatic_promotions": 0}


if __name__ == "__main__":
    import json
    print(json.dumps(check_02778(), sort_keys=True, indent=2))
