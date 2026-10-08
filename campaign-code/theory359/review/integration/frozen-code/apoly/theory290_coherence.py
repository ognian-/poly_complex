"""Exact Whitney--polynomial comparison on the oriented 1- and 2-simplex.

All coefficients are fractions.  The arity-three transfer is independently
checked in a declared unsuspended convention; no all-arity C-infinity claim
or algebraic-cycle existence is inferred from these finite checks.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product, permutations
from math import factorial, gcd, lcm
import json


def parity_sign(exponent):
    return -1 if exponent % 2 else 1


def rational(value):
    if isinstance(value, bool) or not isinstance(value, (int, str, Fraction)):
        raise ValueError("exact rational coefficient required")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid rational coefficient") from exc


def _clean(terms):
    return {key: rational(value) for key, value in terms.items() if value}


def _poly_mul(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            key = tuple(i+j for i, j in zip(a, b))
            result[key] = result.get(key, Fraction(0)) + x*y
    return _clean(result)


def _poly_pow(poly, power, n):
    result = {(0,)*n: Fraction(1)}
    for _ in range(power):
        result = _poly_mul(result, poly)
    return result


def _wedge_sign(left, right):
    if set(left).intersection(right):
        return 0
    return (-1)**sum(i > j for i in left for j in right)


@dataclass(eq=True)
class Form:
    n: int
    degree: int
    terms: dict

    def __post_init__(self):
        if type(self.n) is not int or self.n < 0 or type(self.degree) is not int:
            raise ValueError("invalid form dimension/degree")
        normalized = {}
        for (powers, wedge), coefficient in self.terms.items():
            if (len(powers) != self.n or any(type(p) is not int or p < 0 for p in powers)
                    or len(wedge) != self.degree or tuple(sorted(set(wedge))) != wedge
                    or any(type(i) is not int or i < 0 or i >= self.n for i in wedge)):
                raise ValueError("invalid polynomial differential monomial")
            q = rational(coefficient)
            if q:
                normalized[(powers, wedge)] = q
        self.terms = normalized

    def __add__(self, other):
        if (self.n, self.degree) != (other.n, other.degree):
            raise ValueError("form grading mismatch")
        result = dict(self.terms)
        for key, value in other.terms.items():
            result[key] = result.get(key, Fraction(0)) + value
        return Form(self.n, self.degree, result)

    def __neg__(self):
        return self.scale(-1)

    def __sub__(self, other):
        return self + (-other)

    def scale(self, coefficient):
        q = rational(coefficient)
        return Form(self.n, self.degree, {key: q*x for key, x in self.terms.items()})

    def __mul__(self, other):
        if self.n != other.n:
            raise ValueError("ambient dimension mismatch")
        result = {}
        for (a, i), x in self.terms.items():
            for (b, j), y in other.terms.items():
                sign = _wedge_sign(i, j)
                if sign:
                    key = (tuple(p+q for p, q in zip(a, b)), tuple(sorted(i+j)))
                    result[key] = result.get(key, Fraction(0)) + sign*x*y
        return Form(self.n, self.degree+other.degree, result)

    def d(self):
        result = {}
        for (powers, wedge), coefficient in self.terms.items():
            for j, exponent in enumerate(powers):
                sign = _wedge_sign((j,), wedge)
                if exponent and sign:
                    p = list(powers)
                    p[j] -= 1
                    key = (tuple(p), tuple(sorted((j,)+wedge)))
                    result[key] = result.get(key, Fraction(0)) + coefficient*exponent*sign
        return Form(self.n, self.degree+1, result)

    def pullback(self, images, target_dimension):
        """Pull back along a polynomial map; images are target 0-forms."""
        if len(images) != self.n or any((f.n, f.degree) != (target_dimension, 0) for f in images):
            raise ValueError("map dimensions do not agree")
        result = Form(target_dimension, self.degree, {})
        polys = [{powers: q for (powers, _), q in f.terms.items()} for f in images]
        for (powers, wedge), q in self.terms.items():
            polynomial = {(0,)*target_dimension: q}
            for p, image in zip(powers, polys):
                polynomial = _poly_mul(polynomial, _poly_pow(image, p, target_dimension))
            term = Form(target_dimension, 0, {(p, ()): v for p, v in polynomial.items()})
            for j in wedge:
                term = term * images[j].d()
            result = result + term
        return result

    def is_zero(self):
        return not self.terms


def constant(n, value):
    return Form(n, 0, {((0,)*n, ()): rational(value)})


def coordinate(n, j):
    powers = [0]*n
    powers[j] = 1
    return Form(n, 0, {(tuple(powers), ()): Fraction(1)})


def monomial_form(n, powers, wedge=()):
    return Form(n, len(wedge), {(tuple(powers), tuple(wedge)): Fraction(1)})


def barycentric(n):
    coordinates = [coordinate(n, j) for j in range(n)]
    first = constant(n, 1)
    for c in coordinates:
        first = first-c
    return (first, *coordinates)


def simplices(n, degree):
    if degree < 0 or degree > n:
        return ()
    return tuple(combinations(range(n+1), degree+1))


@dataclass(eq=True, frozen=True)
class Cochain:
    n: int
    degree: int
    values: tuple

    def __post_init__(self):
        if self.n not in (1, 2) or type(self.n) is not int or type(self.degree) is not int:
            raise ValueError("this receiver is the interval or triangle")
        if len(self.values) != len(simplices(self.n, self.degree)):
            raise ValueError("cochain degree/rank mismatch")
        object.__setattr__(self, "values", tuple(rational(q) for q in self.values))

    def __add__(self, other):
        if (self.n, self.degree) != (other.n, other.degree):
            raise ValueError("cochain grading mismatch")
        return Cochain(self.n, self.degree, tuple(a+b for a, b in zip(self.values, other.values)))

    def __neg__(self):
        return self.scale(-1)

    def __sub__(self, other):
        return self + (-other)

    def scale(self, coefficient):
        q = rational(coefficient)
        return Cochain(self.n, self.degree, tuple(q*x for x in self.values))

    def d(self):
        if self.degree < 0:
            return Cochain(self.n, self.degree+1,
                           (Fraction(0),)*len(simplices(self.n, self.degree+1)))
        source = dict(zip(simplices(self.n, self.degree), self.values))
        values = tuple(sum(((-1)**j*source[sigma[:j]+sigma[j+1:]]
                            for j in range(len(sigma))), Fraction(0))
                       for sigma in simplices(self.n, self.degree+1))
        return Cochain(self.n, self.degree+1, values)

    def is_zero(self):
        return not any(self.values)


def cochain_basis(n):
    result = []
    for degree in range(n+1):
        for i in range(len(simplices(n, degree))):
            values = [Fraction(0)]*len(simplices(n, degree))
            values[i] = Fraction(1)
            result.append(Cochain(n, degree, tuple(values)))
    return result


def whitney_simplex(n, sigma):
    lambdas = barycentric(n)
    k = len(sigma)-1
    result = Form(n, k, {})
    for j, vertex in enumerate(sigma):
        term = lambdas[vertex].scale((-1)**j*factorial(k))
        for other in sigma[:j]+sigma[j+1:]:
            term = term*lambdas[other].d()
        result = result+term
    return result


def whitney(cochain):
    result = Form(cochain.n, cochain.degree, {})
    for sigma, q in zip(simplices(cochain.n, cochain.degree), cochain.values):
        result = result+whitney_simplex(cochain.n, sigma).scale(q)
    return result


def integrate_standard_simplex(form):
    """Integral x^a dx_1...dx_n = prod(a_i!)/(n+sum(a_i))!."""
    if form.degree != form.n:
        raise ValueError("only a top-degree form can be integrated")
    result = Fraction(0)
    for (powers, wedge), q in form.terms.items():
        if wedge != tuple(range(form.n)):
            raise ValueError("invalid orientation")
        numerator = 1
        for exponent in powers:
            numerator *= factorial(exponent)
        result += q*Fraction(numerator, factorial(form.n+sum(powers)))
    return result


def integration(form):
    if form.n not in (1, 2):
        raise ValueError("this receiver is the interval or triangle")
    values = []
    for sigma in simplices(form.n, form.degree):
        k = form.degree
        images = []
        for j in range(form.n):
            vertex = int(sigma[0] == j+1)
            image = constant(k, vertex)
            for r, endpoint in enumerate(sigma[1:]):
                image = image+coordinate(k, r).scale(int(endpoint == j+1)-vertex)
            images.append(image)
        values.append(integrate_standard_simplex(form.pullback(images, k)))
    return Cochain(form.n, form.degree, tuple(values))


def simplex_form_pullback(form, vertex_map):
    """Affine pullback along a vertex map, retaining induced orientations."""
    target_dimension = len(vertex_map)-1
    if (target_dimension not in (1, 2) or any(type(i) is not int or not 0 <= i <= form.n
                                             for i in vertex_map)):
        raise ValueError("invalid bounded simplex vertex map")
    lambdas = barycentric(target_dimension)
    images = []
    for j in range(form.n):
        image = constant(target_dimension, 0)
        for k, vertex in enumerate(vertex_map):
            if vertex == j+1:
                image = image+lambdas[k]
        images.append(image)
    return form.pullback(images, target_dimension)


def simplex_cochain_pullback(cochain, vertex_map):
    target_dimension = len(vertex_map)-1
    if (target_dimension not in (1, 2) or any(type(i) is not int or not 0 <= i <= cochain.n
                                             for i in vertex_map)):
        raise ValueError("invalid bounded simplex vertex map")
    source = dict(zip(simplices(cochain.n, cochain.degree), cochain.values))
    values = []
    for sigma in simplices(target_dimension, cochain.degree):
        vertices = tuple(vertex_map[i] for i in sigma)
        if len(set(vertices)) != len(vertices):
            values.append(Fraction(0))
        else:
            sign = (-1)**sum(vertices[i] > vertices[j] for i in range(len(vertices))
                            for j in range(i+1, len(vertices)))
            values.append(sign*source[tuple(sorted(vertices))])
    return Cochain(target_dimension, cochain.degree, tuple(values))


def vertex_homotopy(form, vertex):
    """Integral of du coefficient in phi_i(u,x)^*form, phi_i=e_i+u(x-e_i)."""
    if not 0 <= vertex <= form.n:
        raise ValueError("unknown simplex vertex")
    if form.degree <= 0:
        return Form(form.n, form.degree-1, {})
    u = coordinate(form.n+1, 0)
    images = []
    for j in range(form.n):
        v = int(vertex == j+1)
        images.append(constant(form.n+1, v)+u*(coordinate(form.n+1, j+1)-constant(form.n+1, v)))
    pulled = form.pullback(images, form.n+1)
    result = {}
    for (powers, wedge), q in pulled.terms.items():
        if wedge and wedge[0] == 0:
            key = (powers[1:], tuple(j-1 for j in wedge[1:]))
            result[key] = result.get(key, Fraction(0))+q/Fraction(powers[0]+1)
    return Form(form.n, form.degree-1, result)


def dupont(form):
    """Degree -1 contraction with dH+Hd = id-WI, in dimensions <=2."""
    if form.n not in (1, 2):
        raise ValueError("Dupont receiver dimension is bounded by two")
    result = Form(form.n, form.degree-1, {})
    for k in range(form.n):
        for sigma in simplices(form.n, k):
            term = form
            for vertex in sigma:
                term = vertex_homotopy(term, vertex)
            result = result+(whitney_simplex(form.n, sigma)*term).scale((-1)**k)
    return result


@lru_cache(maxsize=8192)
def m2(a, b):
    if a.n != b.n:
        raise ValueError("receiver mismatch")
    return integration(whitney(a)*whitney(b))


@lru_cache(maxsize=8192)
def m3(a, b, c):
    """Convention: delta(m3)(a,b,c) = (a*b)*c-a*(b*c)."""
    if len({a.n, b.n, c.n}) != 1:
        raise ValueError("receiver mismatch")
    wa, wb, wc = whitney(a), whitney(b), whitney(c)
    return integration((dupont(wa*wb)*wc).scale(-1)
                       +(wa*dupont(wb*wc)).scale(parity_sign(a.degree)))


def associator(a, b, c):
    return m2(m2(a, b), c)-m2(a, m2(b, c))


def m3_differential(a, b, c):
    return (m3(a, b, c).d()+m3(a.d(), b, c)
            +m3(a, b.d(), c).scale(parity_sign(a.degree))
            +m3(a, b, c.d()).scale(parity_sign(a.degree+b.degree)))


def form_basis(n, max_polynomial_degree):
    result = []
    for powers in product(range(max_polynomial_degree+1), repeat=n):
        if sum(powers) <= max_polynomial_degree:
            for k in range(n+1):
                for wedge in combinations(range(n), k):
                    result.append(monomial_form(n, powers, wedge))
    return result


def _shuffle_sign(order, degrees):
    exponent = sum(degrees[order[i]]*degrees[order[j]]
                   for i in range(len(order)) for j in range(i+1, len(order))
                   if order[i] > order[j])
    return parity_sign(exponent)


def suspended_m3(a, b, c):
    """Suspension convention b3(sa,sb,sc)=(-1)^|b| s m3(a,b,c)."""
    return m3(a, b, c).scale(parity_sign(b.degree))


def shuffle_residual(a, b, c, left_size):
    args = (a, b, c)
    degrees = tuple(x.degree-1 for x in args)
    result = Cochain(a.n, a.degree+b.degree+c.degree-1,
                     (Fraction(0),)*len(simplices(a.n, a.degree+b.degree+c.degree-1)))
    for order in permutations(range(3)):
        if (tuple(i for i in order if i < left_size) == tuple(range(left_size))
                and tuple(i for i in order if i >= left_size) == tuple(range(left_size, 3))):
            result = result+suspended_m3(*(args[i] for i in order)).scale(_shuffle_sign(order, degrees))
    return result


def rational_solve(matrix, target):
    """Exact linear solve with zero free variables; no geometric authority."""
    if not matrix or any(len(row) != len(matrix[0]) for row in matrix) or len(target) != len(matrix):
        raise ValueError("nonempty rectangular matrix and matching target required")
    width = len(matrix[0])
    if not width:
        raise ValueError("a producer column is required")
    rows = [[rational(x) for x in row]+[rational(y)] for row, y in zip(matrix, target)]
    pivot_row = 0
    pivots = []
    for column in range(width):
        pivot = next((r for r in range(pivot_row, len(rows)) if rows[r][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        divisor = rows[pivot_row][column]
        rows[pivot_row] = [x/divisor for x in rows[pivot_row]]
        for r in range(len(rows)):
            if r != pivot_row:
                q = rows[r][column]
                rows[r] = [x-q*y for x, y in zip(rows[r], rows[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    if any(not any(row[:width]) and row[-1] for row in rows):
        return None
    answer = [Fraction(0)]*width
    for row, pivot in enumerate(pivots):
        answer[pivot] = rows[row][-1]
    assert all(sum((rational(x)*y for x, y in zip(row, answer)), Fraction(0)) == rational(t)
               for row, t in zip(matrix, target))
    return tuple(answer)


def rank_one_saturation(generators, target):
    """Exact image of Z^r -> Z, retaining integral index and rational lift."""
    if not generators or any(type(x) is not int for x in generators) or type(target) is not int:
        raise ValueError("integral generator row and target required")
    divisor = 0
    for x in generators:
        divisor = gcd(divisor, abs(x))
    lift = rational_solve([generators], [target])
    denominator = None if lift is None else lcm(*(q.denominator for q in lift))
    return {"smith_nonzero_entry": divisor or None,
            "integral_image": target == 0 if divisor == 0 else target % divisor == 0,
            "rational_image": lift is not None,
            "rational_lift": None if lift is None else [str(x) for x in lift],
            "chosen_lift_denominator": denominator,
            "warning": "chosen rational-lift denominator is not an integral-solvability decision"}


def _determinant(matrix):
    if not matrix:
        return 1
    return sum((-1)**j*matrix[0][j]*_determinant(
        [row[:j]+row[j+1:] for row in matrix[1:]]) for j in range(len(matrix)))


def smith_entries(matrix):
    """Smith nonzero entries from exact determinantal divisors, at most 5x6.

    No unimodular basis transformations are asserted or needed here.
    """
    if (not matrix or not matrix[0] or len(matrix) > 5 or len(matrix[0]) > 6
            or any(len(row) != len(matrix[0]) for row in matrix)
            or any(type(x) is not int for row in matrix for x in row)):
        raise ValueError("a rectangular integral matrix bounded by 5x6 is required")
    previous = 1
    answer = []
    for k in range(1, min(len(matrix), len(matrix[0]))+1):
        divisor = 0
        for rows in combinations(range(len(matrix)), k):
            for cols in combinations(range(len(matrix[0])), k):
                minor = [[matrix[i][j] for j in cols] for i in rows]
                divisor = gcd(divisor, abs(_determinant(minor)))
        if divisor == 0:
            break
        answer.append(divisor//previous)
        previous = divisor
    return tuple(answer)


def lattice_membership(matrix, target):
    """Integral membership plus the order of target modulo the column lattice.

    Equal-rank determinantal divisors compute [L+Z target:L].  This is an
    exact lattice statement, not proof that any input column is algebraic.
    """
    if (len(matrix) != len(target) or any(type(x) is not int for x in target)
            or not matrix or len(matrix[0]) > 5):
        raise ValueError("integral matrix <=5x5 and matching target required")
    entries = smith_entries(matrix)
    augmented = smith_entries([list(row)+[x] for row, x in zip(matrix, target)])
    lift = rational_solve(matrix, target)
    if len(augmented) > len(entries):
        order = None
    else:
        d1 = d2 = 1
        for d in entries:
            d1 *= d
        for d in augmented:
            d2 *= d
        order = d1//d2
    return {"smith_nonzero_entries": list(entries),
            "rational_lift": None if lift is None else [str(q) for q in lift],
            "rational_image": lift is not None,
            "integral_image": order == 1,
            "target_order_mod_image": order,
            "chosen_lift_denominator": None if lift is None else lcm(*(q.denominator for q in lift))}


def conic_cycle_assembly():
    """A genuine P2 divisor fixture, distinct from the Theory284 receiver.

    q=X0 X1-X2^2 and l=X2.  The homogeneous rational function q/l^2 has
    divisor Q-2L.  This geometry is proved in the companion derivation;
    arithmetic checks here certify the presentation and class assembly.
    """
    x0, x1, x2 = [coordinate(3, j) for j in range(3)]
    q, denominator = x0*x1-x2*x2, x2*x2
    assert {sum(powers) for powers, _ in q.terms} == {2}
    assert {sum(powers) for powers, _ in denominator.terms} == {2}
    assert q.d() == x1*x0.d()+x0*x1.d()-(x2*x2.d()).scale(2)
    # The three partial derivatives X1, X0, -2X2 have no projective common zero.
    class_matrix = [[2]]
    target = [1]
    lattice = lattice_membership(class_matrix, target)
    assert rational_solve(class_matrix, target) == (Fraction(1, 2),)
    return {"variety": "P2_C", "producer": "Q=V(X0*X1-X2^2)",
            "reference_cycle": "L=V(X2)", "codimension": 1,
            "cohomological_degree": 2, "real_chain_degree": 2,
            "rational_function": "(X0*X1-X2^2)/X2^2",
            "principal_divisor_relation": "[Q]-2[L]=0 in CH1(P2)",
            "cycle_class_matrix_in_line_basis": class_matrix,
            "target": target, "assembled_cycle": "(1/2)[Q]", "lattice": lattice,
            "expanded_cycle_palette": lattice_membership([[2, 1]], target),
            "scope": "restricted conic generator lattice, not an integral Hodge obstruction",
            "authority": "explicit divisor argument plus exact coefficient reconstruction"}


def build_report(max_polynomial_degree=3):
    if not __debug__:
        raise RuntimeError("exact audit assertions must remain enabled; do not use python -O")
    if type(max_polynomial_degree) is not int or not 0 <= max_polynomial_degree <= 8:
        raise ValueError("audit polynomial degree must be between zero and eight")
    report = {"schema": "theory290-rational-coherence-v1",
              "baseline": "f54ddfebdbcc52645b670939c9494a1799220f86",
              "coefficient": "Q", "simplex_orientation": "increasing vertex order",
              "automatic_promotions": 0, "simplex_checks": {}}
    for n in (1, 2):
        checks = {"polynomial_basis": 0, "contraction": 0, "stokes": 0,
                  "d_squared": 0, "h_squared": 0, "integration_h": 0,
                  "whitney_chain": 0, "integration_whitney": 0, "h_whitney": 0,
                  "m2_commutativity": 0, "m2_leibniz": 0,
                  "m3_associator": 0, "m3_shuffle_12": 0, "m3_shuffle_21": 0}
        for form in form_basis(n, max_polynomial_degree):
            checks["polynomial_basis"] += 1
            assert form.d().d().is_zero()
            checks["d_squared"] += 1
            assert dupont(form).d()+dupont(form.d()) == form-whitney(integration(form))
            checks["contraction"] += 1
            assert integration(form.d()) == integration(form).d()
            checks["stokes"] += 1
            assert dupont(dupont(form)).is_zero()
            checks["h_squared"] += 1
            assert integration(dupont(form)).is_zero()
            checks["integration_h"] += 1
        basis = cochain_basis(n)
        for a in basis:
            assert whitney(a.d()) == whitney(a).d()
            checks["whitney_chain"] += 1
            assert integration(whitney(a)) == a
            checks["integration_whitney"] += 1
            assert dupont(whitney(a)).is_zero()
            checks["h_whitney"] += 1
        for a, b in product(basis, repeat=2):
            assert m2(a, b) == m2(b, a).scale((-1)**(a.degree*b.degree))
            checks["m2_commutativity"] += 1
            assert m2(a, b).d() == m2(a.d(), b)+m2(a, b.d()).scale((-1)**a.degree)
            checks["m2_leibniz"] += 1
        nonzero_associators = 0
        m3_denominators = set()
        for a, b, c in product(basis, repeat=3):
            assert associator(a, b, c) == m3_differential(a, b, c)
            checks["m3_associator"] += 1
            nonzero_associators += not associator(a, b, c).is_zero()
            m3_denominators.update(q.denominator for q in m3(a, b, c).values if q)
            for p in (1, 2):
                assert shuffle_residual(a, b, c, p).is_zero()
                checks["m3_shuffle_12" if p == 1 else "m3_shuffle_21"] += 1
        report["simplex_checks"][str(n)] = {"checks": checks,
            "max_polynomial_degree": max_polynomial_degree,
            "nonzero_basis_associators": nonzero_associators,
            "nonzero_m2_coefficient_denominators": sorted({q.denominator
                for a, b in product(basis, repeat=2) for q in m2(a, b).values if q}),
            "nonzero_m3_coefficient_denominators": sorted(m3_denominators),
            "failures": 0}
    e0, _, edge = cochain_basis(1)
    report["interval_witness"] = {
        "m2_e0_edge": [str(x) for x in m2(e0, edge).values],
        "associator_e0_e0_edge": [str(x) for x in associator(e0, e0, edge).values],
        "m3_e0_edge_edge": [str(x) for x in m3(e0, edge, edge).values],
        "denominator_origins": {"integration_x_dx": "1/2", "integration_x2_dx": "1/3",
            "m2": "1/2", "m3": "1/12", "chain_incidence": "integral units"}}
    report["saturation_controls"] = {
        "two_times_hyperplane_toy": rank_one_saturation([2], 1),
        "bezout_toy": rank_one_saturation([2, 3], 1),
        "missing_producer": rank_one_saturation([0], 1),
        "outside_rational_span": rational_solve([[1], [0]], [0, 1])}
    report["integral_incidence"] = {
        "interval_d0": [[-1, 1]],
        "triangle_d0": [[-1, 1, 0], [-1, 0, 1], [0, -1, 1]],
        "triangle_d1": [[1, -1, 1]],
        "interval_d0_smith": list(smith_entries([[-1, 1]])),
        "triangle_d0_smith": list(smith_entries([[-1, 1, 0], [-1, 0, 1], [0, -1, 1]])),
        "triangle_d1_smith": list(smith_entries([[1, -1, 1]])),
        "guard": "torsion-free incidence does not remove transfer or producer-lattice denominators"}
    report["actual_algebraic_cycle_assembly"] = conic_cycle_assembly()
    report["source_comparison"] = {
        "primary": "https://arxiv.org/html/math/0610912v2",
        "version": "math/0610912v2, 2008-03-20",
        "anchors": ["Theorem12 (commutative transfer)", "Theorems15-17 (simplicial contraction)",
                    "Proposition19 (interval Bernoulli coefficients)"],
        "scope": "source proves all-arity theorem; this implementation certifies arities <=3",
        "sign_guard": "our h_i integrates vertex-to-point path and H satisfies id-WI=dH+Hd; signs are locally checked"}
    report["geometric_receiver"] = {
        "source": "theory284-hodge.md:147-174",
        "shape": "eR -> e directsum NS(D_i)_Q(-1) -> Hdg4(I_e) -> 0",
        "authority": "source-scoped existing same-object theorem; no matrices reconstructed here",
        "necessary_input": ["actual algebraic producer cycles", "same-object cycle-class matrix",
                            "rational Hodge-compatible lift", "proper pushforward/correspondence certificates"],
        "new_capability": "exact rational coefficient assembly after a certified matrix is supplied",
        "not_supplied": ["general Hodge cycle existence", "unprojected surjectivity", "arbitrary-variety transport"]}
    report["nonclaims"] = ["no all-arity C-infinity certification", "no global triangulation/de Rham comparison",
        "no mixed-Hodge or period comparison", "no geometry follows from simplex acyclicity",
        "rational cycle coefficients do not mean equations defined over Q",
        "no integral formality or denominator-free rationalization"]
    return report


if __name__ == "__main__":
    print(json.dumps(build_report(), indent=2, sort_keys=True))
