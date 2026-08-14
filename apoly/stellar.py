"""All-degree stellar weights and the first rank-two Frobenius boundary model.

This module closes the polynomial stellar problem from ``audit-2.md`` §6.3.
It deliberately has two sharply separated layers.

All-degree stellar theorem
==========================

Let ``k`` be a field and call a polynomial ``g(x,y)`` *strictly alternating*
when

``g(y,x) = -g(x,y)`` and ``g(x,x) = 0``.

When ``char(k) != 2`` the diagonal condition follows from skew-symmetry.  In
characteristic two it is essential: the sign representation is trivial, so
skew-symmetry alone means symmetry and permits diagonal monomials.

An oriented face weight is a strictly alternating polynomial ``m(a,b,c)``.
Suppose the stellar identity

``m(a,b,c) = m(v,a,b) + m(v,b,c) + m(v,c,a)``                 (S)

holds as a polynomial identity.  Put ``g(x,y) = m(0,x,y)``.  Substituting
``v=0`` in (S) gives, without division and in every characteristic,

``m(a,b,c) = g(a,b) + g(b,c) + g(c,a) =: delta(g)(a,b,c)``.

Strict alternation of ``m`` makes ``g`` strictly alternating.  Conversely,
if ``g`` is strictly alternating then the six terms involving ``v`` cancel
in pairs, so ``delta(g)`` satisfies (S).  Thus every oriented stellar weight
is a simplicial coboundary, and every such coboundary is stellar.

The gauge kernel is exact as well.  If ``delta(g)=0``, evaluation on
``(0,x,y)`` gives

``g(x,y) = g(0,y) - g(0,x) = h(x) - h(y)``

with ``h(t)=-g(0,t)``.  Therefore, in total degree at most ``D``,

``S_<=D = Alt_2,<=D / {h(x)-h(y)}``.                         (Q)

This proof also uses no division.  To identify a basis, compare monomial
coefficients.  Strictly alternating two-variable polynomials have basis

``g_{p,q}(x,y) = x**p*y**q - x**q*y**p``, ``p>q>=0``.

The statement remains true in characteristic two because the explicit
diagonal-vanishing condition removes ``x**q*y**q``; off-diagonal orbit sums
are exactly the displayed ``g_{p,q}`` after ``-=+``.  The gradient subspace
is precisely the span of ``g_{p,0}``, ``p>=1``.  Applying ``delta`` leaves

``m_{p,q}(x,y,z) = det([[1,1,1], [x**p,y**p,z**p],
                         [x**q,y**q,z**q]])``,

for ``p>q>=1`` and ``p+q<=D``.  Spanning follows from (Q).  Independence is
immediate because the coefficient of ``x**p*y**q*z**0`` in ``m_{p,q}`` is
one and no other indexed basis vector contains that monomial.

For ``D=0`` the number of pairs is zero.  For ``D>=1`` and
``r=floor((D-1)/2)``, the number of pairs is

``sum(q=1..r, D-2*q) = r*(D-r-1) = floor((D-1)**2/4)``.

The last equality follows by the two exhaustive cases ``D=2s`` and
``D=2s+1``.  Hence the dimension formula is a theorem for every ``D>=0``,
not an inference from a bounded computation.

Closed-boundary no-go and characteristic two
==============================================

For an oriented triangular 2-chain ``C``, linearity gives the cochain
Stokes identity ``<delta(g),C> = <g,partial(C)>``.  On a closed oriented
simplicial boundary, every edge occurs twice with opposite induced
orientation, so the sum of every stellar face weight is zero.  In
characteristic two the two contributions are equal rather than visibly
opposite, but their sum is ``2*g=0``; the no-go still holds modulo two.

If face identity forgets orientation, then in characteristic different from
two a weight required to be both symmetric and alternating is zero.  In
characteristic two the sign is invisible: the determinant weights are
symmetric under permutations while still vanishing on repeated vertices.
Consequently an orientation-corruption test is meaningful over characteristic
different from two and necessarily invisible over characteristic two.

Rank-two Frobenius escape
=========================

The scalar no-go motivates tensor data, but it does not construct a
``Phi``/Turaev--Viro bridge.  The first self-contained algebraic boundary
system considered here is the commutative rank-two algebra

``A = k[x]/(x**2 - alpha*x - beta)``

with counit ``epsilon(1)=u`` and ``epsilon(x)=w``.  Associativity and the unit
are automatic.  The Frobenius pairing in the basis ``(1,x)`` is

``B = [[u, w], [w, alpha*w + beta*u]]``

with determinant ``d = u*(alpha*w + beta*u) - w**2``.  It is a Frobenius
algebra exactly when ``d != 0``.  The inverse pairing defines the unique
adjoint coproduct; the code checks counit, coassociativity, and both Frobenius
identities symbolically.

For normalized specialness ``mu after Delta = id``, the Euler element is

``e = ((alpha*w + 2*beta*u) + (u*alpha - 2*w)*x) / d``.

Thus the two numerator equations are ``u*alpha-2*w=0`` and
``alpha*w+2*beta*u-d=0``.  Also ``epsilon(e)=rank(A)=2``; if ``e=1`` then
``u=2``.  In characteristic different from two the first equation gives
``w=alpha``.  In characteristic two, nondegeneracy plus the two equations
gives ``alpha,w != 0``, ``u=0=2``, and again ``w=alpha``.  Consequently the
unique nondegenerate normalized-special solution in every characteristic is

``epsilon(1)=2, epsilon(x)=alpha``, with
``alpha**2 + 4*beta != 0``.  In characteristic two this condition is exactly
``alpha != 0``.  This is the trace counit of the separable quadratic algebra.

Scope: this rank-two solution is an exact Frobenius boundary algebra and a
genuine escape from face-only scalar weights.  No observable relating it to
the repository's arithmetic ``Phi``, and no TV boundary/module-category
construction, is supplied or claimed.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Hashable, Iterable, Mapping, Sequence

import sympy as sp

__all__ = [
    "basis_pairs",
    "stellar_dimension",
    "edge_potential",
    "determinant_weight",
    "coboundary_expr",
    "stellar_defect_expr",
    "generic_alternating_potential",
    "oriented_edge_boundary",
    "is_closed_oriented_boundary",
    "tetrahedron_boundary",
    "octahedron_boundary",
    "corrupt_face_orientation",
    "face_weight_sum",
    "edge_boundary_weight_sum",
    "RankTwoFrobenius",
    "rank2_pairing_determinant",
    "rank2_specialness_numerators",
    "rank2_trace_frobenius",
    "rank2_trace_checks_mod_prime",
    "frobenius_boundary_scope",
]


# ---------------------------------------------------------------------------
# All-degree stellar classification
# ---------------------------------------------------------------------------


def basis_pairs(D: int) -> tuple[tuple[int, int], ...]:
    """Return all determinant-basis indices in total degree at most ``D``.

    The order is deterministic: increasing ``p+q``, then ``q``, then ``p``.
    The theorem in the module docstring proves that this is a basis in every
    degree and every characteristic, provided *strict* alternation is used in
    characteristic two.
    """
    if not isinstance(D, int) or D < 0:
        raise ValueError("D must be a nonnegative integer")
    pairs = [
        (p, q)
        for q in range(1, D + 1)
        for p in range(q + 1, D + 1)
        if p + q <= D
    ]
    return tuple(sorted(pairs, key=lambda pair: (sum(pair), pair[1], pair[0])))


def stellar_dimension(D: int) -> int:
    """Dimension of oriented polynomial stellar weights of degree ``<=D``.

    This returns ``floor((D-1)^2/4)`` for every integer ``D>=0``.  It is a
    closed formula proved by counting the all-degree determinant basis, not a
    fitted sequence.
    """
    if not isinstance(D, int) or D < 0:
        raise ValueError("D must be a nonnegative integer")
    return (D - 1) ** 2 // 4


def edge_potential(p: int, q: int, x: sp.Expr, y: sp.Expr) -> sp.Expr:
    """The strictly alternating edge polynomial ``g_{p,q}(x,y)``.

    ``q=0`` is allowed here; those elements are exactly the gradient/gauge
    directions killed by the cyclic coboundary.
    """
    if not (isinstance(p, int) and isinstance(q, int) and p > q >= 0):
        raise ValueError("expected integer exponents p > q >= 0")
    return sp.expand(x**p * y**q - x**q * y**p)


def determinant_weight(
    p: int,
    q: int,
    x: sp.Expr,
    y: sp.Expr,
    z: sp.Expr,
) -> sp.Expr:
    """The determinant basis weight ``m_{p,q}(x,y,z)``.

    The basis range is ``p>q>=1``.  The returned determinant is exactly
    ``delta(g_{p,q})`` in the polynomial ring, including after reduction to
    characteristic two.
    """
    if not (isinstance(p, int) and isinstance(q, int) and p > q >= 1):
        raise ValueError("expected integer exponents p > q >= 1")
    matrix = sp.Matrix(
        [[1, 1, 1], [x**p, y**p, z**p], [x**q, y**q, z**q]]
    )
    return sp.expand(matrix.det())


def _simultaneous_substitute(
    expr: sp.Expr,
    old: tuple[sp.Symbol, ...],
    new: tuple[sp.Expr, ...],
) -> sp.Expr:
    return expr.subs(dict(zip(old, new)), simultaneous=True)


def coboundary_expr(
    g: sp.Expr,
    edge_symbols: tuple[sp.Symbol, sp.Symbol],
    face_symbols: tuple[sp.Expr, sp.Expr, sp.Expr],
) -> sp.Expr:
    """Return ``delta(g)(a,b,c)=g(a,b)+g(b,c)+g(c,a)`` exactly."""
    u, w = edge_symbols
    a, b, c = face_symbols
    return sp.expand(
        _simultaneous_substitute(g, (u, w), (a, b))
        + _simultaneous_substitute(g, (u, w), (b, c))
        + _simultaneous_substitute(g, (u, w), (c, a))
    )


def stellar_defect_expr(
    m: sp.Expr,
    face_symbols: tuple[sp.Symbol, sp.Symbol, sp.Symbol],
    v: sp.Expr,
) -> sp.Expr:
    """Return the polynomial defect of the oriented stellar equation.

    Zero means
    ``m(a,b,c)=m(v,a,b)+m(v,b,c)+m(v,c,a)`` identically.
    """
    a, b, c = face_symbols
    old = (a, b, c)
    rhs = (
        _simultaneous_substitute(m, old, (v, a, b))
        + _simultaneous_substitute(m, old, (v, b, c))
        + _simultaneous_substitute(m, old, (v, c, a))
    )
    return sp.expand(m - rhs)


def generic_alternating_potential(
    D: int,
    x: sp.Symbol,
    y: sp.Symbol,
    *,
    prefix: str = "c",
) -> tuple[sp.Expr, dict[tuple[int, int], sp.Symbol]]:
    """Generic strictly alternating edge polynomial of total degree ``<=D``.

    The returned coefficient dictionary includes ``q=0`` gradient directions.
    Its coboundary automatically drops precisely those entries, giving a
    direct symbolic spanning certificate for the determinant basis.
    """
    if not isinstance(D, int) or D < 0:
        raise ValueError("D must be a nonnegative integer")
    coefficients: dict[tuple[int, int], sp.Symbol] = {}
    result = sp.Integer(0)
    for q in range(0, D + 1):
        for p in range(q + 1, D + 1):
            if p + q > D:
                continue
            coefficient = sp.Symbol(f"{prefix}_{p}_{q}")
            coefficients[(p, q)] = coefficient
            result += coefficient * edge_potential(p, q, x, y)
    return sp.expand(result), coefficients


# ---------------------------------------------------------------------------
# Oriented closed meshes and cochain Stokes cancellation
# ---------------------------------------------------------------------------

Face = tuple[Hashable, Hashable, Hashable]


def oriented_edge_boundary(faces: Iterable[Face]) -> dict[tuple[Hashable, Hashable], int]:
    """Integral oriented edge boundary of a triangular 2-chain.

    Each face ``(a,b,c)`` contributes ``(a,b)+(b,c)+(c,a)``.  Edges are
    stored in a deterministic canonical direction and zero coefficients are
    omitted.  A consistently oriented closed triangulated surface has the
    empty dictionary.
    """
    face_tuple = tuple(faces)
    vertex_order: dict[Hashable, int] = {}
    for face in face_tuple:
        for vertex in face:
            if vertex not in vertex_order:
                vertex_order[vertex] = len(vertex_order)

    boundary: Counter[tuple[Hashable, Hashable]] = Counter()
    for face in face_tuple:
        if len(face) != 3 or len(set(face)) != 3:
            raise ValueError(f"not a nondegenerate oriented triangle: {face!r}")
        a, b, c = face
        for u, w in ((a, b), (b, c), (c, a)):
            if vertex_order[u] < vertex_order[w]:
                boundary[(u, w)] += 1
            else:
                boundary[(w, u)] -= 1
    return {edge: coefficient for edge, coefficient in boundary.items() if coefficient}


def is_closed_oriented_boundary(faces: Iterable[Face]) -> bool:
    """Whether every edge cancels with the opposite induced orientation."""
    return not oriented_edge_boundary(tuple(faces))


def tetrahedron_boundary() -> tuple[Face, ...]:
    """Consistently oriented boundary of the simplex ``[0,1,2,3]``."""
    return ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))


def octahedron_boundary() -> tuple[Face, ...]:
    """Consistently outward-oriented octahedral sphere.

    Vertices ``0,1`` are the north/south poles and ``2,3,4,5`` form the
    cyclic equator.
    """
    return (
        (0, 2, 3),
        (0, 3, 4),
        (0, 4, 5),
        (0, 5, 2),
        (1, 3, 2),
        (1, 4, 3),
        (1, 5, 4),
        (1, 2, 5),
    )


def corrupt_face_orientation(faces: Sequence[Face], index: int = 0) -> tuple[Face, ...]:
    """Reverse one face, producing the deterministic negative control."""
    if not 0 <= index < len(faces):
        raise IndexError("face index out of range")
    result = list(faces)
    a, b, c = result[index]
    result[index] = (a, c, b)
    return tuple(result)


def face_weight_sum(
    faces: Iterable[Face],
    vertex_values: Mapping[Hashable, sp.Expr],
    weight: sp.Expr,
    symbols: tuple[sp.Symbol, sp.Symbol, sp.Symbol],
) -> sp.Expr:
    """Evaluate and sum an oriented polynomial face weight on a mesh."""
    a, b, c = symbols
    total = sp.Integer(0)
    for i, j, k in faces:
        try:
            values = (vertex_values[i], vertex_values[j], vertex_values[k])
        except KeyError as exc:
            raise KeyError(f"missing scalar value for vertex {exc.args[0]!r}") from exc
        total += _simultaneous_substitute(weight, (a, b, c), values)
    return sp.expand(total)


def edge_boundary_weight_sum(
    faces: Iterable[Face],
    vertex_values: Mapping[Hashable, sp.Expr],
    edge_weight: sp.Expr,
    symbols: tuple[sp.Symbol, sp.Symbol],
) -> sp.Expr:
    """Evaluate an edge cochain on the integral boundary of ``faces``.

    For a strictly alternating ``edge_weight`` this is exactly the sum of its
    coboundary over the faces, providing a concrete cochain-Stokes check even
    when the input chain is not closed.
    """
    u, w = symbols
    total = sp.Integer(0)
    for (i, j), coefficient in oriented_edge_boundary(tuple(faces)).items():
        try:
            values = (vertex_values[i], vertex_values[j])
        except KeyError as exc:
            raise KeyError(f"missing scalar value for vertex {exc.args[0]!r}") from exc
        total += coefficient * _simultaneous_substitute(
            edge_weight, (u, w), values
        )
    return sp.expand(total)


# ---------------------------------------------------------------------------
# First rank-two Frobenius boundary system
# ---------------------------------------------------------------------------


def _simplify_expr(expr: sp.Expr) -> sp.Expr:
    return sp.factor(sp.cancel(sp.together(expr)))


def _simplify_matrix(matrix: sp.Matrix) -> sp.Matrix:
    return matrix.applyfunc(_simplify_expr)


def _matrix_zero(matrix: sp.Matrix) -> bool:
    return all(_simplify_expr(entry) == 0 for entry in matrix)


@dataclass(frozen=True)
class RankTwoFrobenius:
    """The exact rank-two commutative Frobenius boundary system.

    The basis is ``(1,x)``, multiplication is ``x^2=alpha*x+beta``, and the
    counit values are ``eps_one`` and ``eps_x``.  Methods use the inverse
    Frobenius pairing, so callers must impose :attr:`pairing_determinant`
    nonzero.  Symbolic residual methods are identities in the localization at
    that determinant.
    """

    alpha: sp.Expr
    beta: sp.Expr
    eps_one: sp.Expr
    eps_x: sp.Expr

    @property
    def basis(self) -> tuple[sp.Matrix, sp.Matrix]:
        return (sp.Matrix([1, 0]), sp.Matrix([0, 1]))

    @property
    def counit_vector(self) -> sp.Matrix:
        return sp.Matrix([self.eps_one, self.eps_x])

    @property
    def pairing_matrix(self) -> sp.Matrix:
        return sp.Matrix(
            [
                [self.eps_one, self.eps_x],
                [self.eps_x, self.alpha * self.eps_x + self.beta * self.eps_one],
            ]
        )

    @property
    def pairing_determinant(self) -> sp.Expr:
        return _simplify_expr(self.pairing_matrix.det())

    @property
    def inverse_pairing(self) -> sp.Matrix:
        return _simplify_matrix(self.pairing_matrix.inv())

    def multiply(self, left: sp.Matrix, right: sp.Matrix) -> sp.Matrix:
        """Multiply two coefficient columns in the basis ``(1,x)``."""
        a0, a1 = left
        b0, b1 = right
        return sp.Matrix(
            [
                a0 * b0 + self.beta * a1 * b1,
                a0 * b1 + a1 * b0 + self.alpha * a1 * b1,
            ]
        ).applyfunc(sp.expand)

    def left_multiplication(self, element: sp.Matrix) -> sp.Matrix:
        """Matrix of multiplication by ``element``."""
        a0, a1 = element
        return sp.Matrix(
            [[a0, self.beta * a1], [a1, a0 + self.alpha * a1]]
        )

    def counit(self, element: sp.Matrix) -> sp.Expr:
        return _simplify_expr((self.counit_vector.T * element)[0])

    def coproduct(self, element: sp.Matrix) -> sp.Matrix:
        """Coefficient matrix of ``Delta(element)`` in ``e_i tensor e_j``."""
        return _simplify_matrix(self.left_multiplication(element) * self.inverse_pairing)

    def multiply_tensor(self, tensor: sp.Matrix) -> sp.Matrix:
        """Apply multiplication to a 2-by-2 tensor coefficient matrix."""
        result = sp.zeros(2, 1)
        e0, e1 = self.basis
        for i, left in enumerate((e0, e1)):
            for j, right in enumerate((e0, e1)):
                result += tensor[i, j] * self.multiply(left, right)
        return _simplify_matrix(result)

    @property
    def euler_element(self) -> sp.Matrix:
        """The handle/Euler element ``mu(Delta(1))``."""
        return self.multiply_tensor(self.coproduct(self.basis[0]))

    def unit_residuals(self) -> tuple[sp.Matrix, ...]:
        one = self.basis[0]
        return tuple(
            _simplify_matrix(residual)
            for element in self.basis
            for residual in (
                self.multiply(one, element) - element,
                self.multiply(element, one) - element,
            )
        )

    def associativity_residuals(self) -> tuple[sp.Matrix, ...]:
        result = []
        for a in self.basis:
            for b in self.basis:
                for c in self.basis:
                    lhs = self.multiply(self.multiply(a, b), c)
                    rhs = self.multiply(a, self.multiply(b, c))
                    result.append(_simplify_matrix(lhs - rhs))
        return tuple(result)

    def counit_residuals(self) -> tuple[sp.Matrix, ...]:
        eps = self.counit_vector
        result = []
        for element in self.basis:
            tensor = self.coproduct(element)
            result.append(_simplify_matrix(tensor.T * eps - element))
            result.append(_simplify_matrix(tensor * eps - element))
        return tuple(result)

    def frobenius_residuals(self) -> tuple[sp.Matrix, ...]:
        """Residuals for both Frobenius maps on all basis tensors."""
        result = []
        e0, e1 = self.basis
        basis = (e0, e1)
        for i, left in enumerate(basis):
            for j, right in enumerate(basis):
                lhs = self.coproduct(self.multiply(left, right))

                # (mu tensor id)(id tensor Delta)(left tensor right)
                delta_right = self.coproduct(right)
                rhs_left = sp.zeros(2, 2)
                for k, middle in enumerate(basis):
                    product = self.multiply(left, middle)
                    for ell in range(2):
                        for out in range(2):
                            rhs_left[out, ell] += delta_right[k, ell] * product[out]

                # (id tensor mu)(Delta tensor id)(left tensor right)
                delta_left = self.coproduct(left)
                rhs_right = sp.zeros(2, 2)
                for k in range(2):
                    for ell, middle in enumerate(basis):
                        product = self.multiply(middle, right)
                        for out in range(2):
                            rhs_right[k, out] += delta_left[k, ell] * product[out]

                result.append(_simplify_matrix(lhs - rhs_left))
                result.append(_simplify_matrix(lhs - rhs_right))
        return tuple(result)

    def coassociativity_residuals(self) -> tuple[sp.Expr, ...]:
        """Residual coefficients of ``(Delta tensor id)Delta`` and its mate."""
        residuals: list[sp.Expr] = []
        for element in self.basis:
            first = self.coproduct(element)
            lhs = [[[sp.Integer(0) for _ in range(2)] for _ in range(2)] for _ in range(2)]
            rhs = [[[sp.Integer(0) for _ in range(2)] for _ in range(2)] for _ in range(2)]
            for j in range(2):
                delta_j = self.coproduct(self.basis[j])
                for k in range(2):
                    coefficient = first[j, k]
                    for a in range(2):
                        for b in range(2):
                            lhs[a][b][k] += coefficient * delta_j[a, b]
            for j in range(2):
                for k in range(2):
                    coefficient = first[j, k]
                    delta_k = self.coproduct(self.basis[k])
                    for a in range(2):
                        for b in range(2):
                            rhs[j][a][b] += coefficient * delta_k[a, b]
            residuals.extend(
                _simplify_expr(lhs[a][b][c] - rhs[a][b][c])
                for a in range(2)
                for b in range(2)
                for c in range(2)
            )
        return tuple(residuals)

    def specialness_residuals(self) -> tuple[sp.Matrix, ...]:
        return tuple(
            _simplify_matrix(self.multiply_tensor(self.coproduct(element)) - element)
            for element in self.basis
        )

    def exact_checks(self, *, require_special: bool = False) -> dict[str, bool]:
        """Exact symbolic law checks in the localization at ``det(B)``."""
        checks = {
            "unit": all(_matrix_zero(item) for item in self.unit_residuals()),
            "associativity": all(
                _matrix_zero(item) for item in self.associativity_residuals()
            ),
            "counit": all(_matrix_zero(item) for item in self.counit_residuals()),
            "frobenius": all(
                _matrix_zero(item) for item in self.frobenius_residuals()
            ),
            "coassociativity": all(
                _simplify_expr(item) == 0 for item in self.coassociativity_residuals()
            ),
        }
        if require_special:
            checks["special"] = all(
                _matrix_zero(item) for item in self.specialness_residuals()
            )
        return checks


def rank2_pairing_determinant(
    alpha: sp.Expr,
    beta: sp.Expr,
    eps_one: sp.Expr,
    eps_x: sp.Expr,
) -> sp.Expr:
    """Closed formula for the rank-two Frobenius pairing determinant."""
    return _simplify_expr(
        eps_one * (alpha * eps_x + beta * eps_one) - eps_x**2
    )


def rank2_specialness_numerators(
    alpha: sp.Expr,
    beta: sp.Expr,
    eps_one: sp.Expr,
    eps_x: sp.Expr,
) -> tuple[sp.Expr, sp.Expr]:
    """Numerators whose vanishing is equivalent to normalized specialness.

    The pairing determinant must additionally be nonzero.
    """
    determinant = rank2_pairing_determinant(alpha, beta, eps_one, eps_x)
    x_coefficient = eps_one * alpha - 2 * eps_x
    constant_coefficient = alpha * eps_x + 2 * beta * eps_one - determinant
    return (_simplify_expr(constant_coefficient), _simplify_expr(x_coefficient))


def rank2_trace_frobenius(alpha: sp.Expr, beta: sp.Expr) -> RankTwoFrobenius:
    """The unique normalized-special rank-two solution when discriminant != 0.

    The counit is the regular trace: ``epsilon(1)=2`` and
    ``epsilon(x)=alpha``.  Its pairing determinant is
    ``alpha**2+4*beta``.  In characteristic two, interpret the integer
    coefficients in the field, so ``epsilon(1)=0`` and nondegeneracy means
    ``alpha != 0``.
    """
    return RankTwoFrobenius(alpha, beta, sp.Integer(2), alpha)


def _mod_inverse_matrix_2(matrix: tuple[tuple[int, int], tuple[int, int]], p: int):
    a, b = matrix[0]
    c, d = matrix[1]
    determinant = (a * d - b * c) % p
    if determinant == 0:
        raise ValueError("degenerate Frobenius pairing modulo p")
    inverse_det = pow(determinant, -1, p)
    return (
        ((d * inverse_det) % p, (-b * inverse_det) % p),
        ((-c * inverse_det) % p, (a * inverse_det) % p),
    )


def rank2_trace_checks_mod_prime(p: int, alpha: int, beta: int) -> dict[str, bool]:
    """Exact finite-field regression for the trace-special rank-two system.

    This is used especially for characteristic two, where SymPy's rational
    symbolic localization cannot represent the changed sign behavior.
    """
    if not isinstance(p, int) or not sp.isprime(p):
        raise ValueError("p must be prime")
    alpha %= p
    beta %= p
    eps = (2 % p, alpha)
    pairing = (
        (eps[0], eps[1]),
        (eps[1], (alpha * eps[1] + beta * eps[0]) % p),
    )
    inverse_pairing = _mod_inverse_matrix_2(pairing, p)
    basis = ((1, 0), (0, 1))

    def add(left, right):
        return tuple((left[i] + right[i]) % p for i in range(2))

    def scale(scalar, element):
        return tuple((scalar * element[i]) % p for i in range(2))

    def multiply(left, right):
        a0, a1 = left
        b0, b1 = right
        return (
            (a0 * b0 + beta * a1 * b1) % p,
            (a0 * b1 + a1 * b0 + alpha * a1 * b1) % p,
        )

    def left_matrix(element):
        a0, a1 = element
        return ((a0 % p, beta * a1 % p), (a1 % p, (a0 + alpha * a1) % p))

    def matrix_multiply(left, right):
        return tuple(
            tuple(sum(left[i][k] * right[k][j] for k in range(2)) % p for j in range(2))
            for i in range(2)
        )

    def coproduct(element):
        return matrix_multiply(left_matrix(element), inverse_pairing)

    def tensor_multiply(tensor):
        result = (0, 0)
        for i in range(2):
            for j in range(2):
                result = add(result, scale(tensor[i][j], multiply(basis[i], basis[j])))
        return result

    unit_ok = all(
        multiply(basis[0], element) == element == multiply(element, basis[0])
        for element in basis
    )
    associativity_ok = all(
        multiply(multiply(a, b), c) == multiply(a, multiply(b, c))
        for a in basis
        for b in basis
        for c in basis
    )
    counit_ok = True
    frobenius_ok = True
    coassociativity_ok = True
    for element in basis:
        tensor = coproduct(element)
        left_counit = tuple(sum(eps[i] * tensor[i][j] for i in range(2)) % p for j in range(2))
        right_counit = tuple(sum(tensor[i][j] * eps[j] for j in range(2)) % p for i in range(2))
        counit_ok &= left_counit == element == right_counit

        lhs3 = [[[0 for _ in range(2)] for _ in range(2)] for _ in range(2)]
        rhs3 = [[[0 for _ in range(2)] for _ in range(2)] for _ in range(2)]
        for j in range(2):
            delta_j = coproduct(basis[j])
            for k in range(2):
                for a in range(2):
                    for b in range(2):
                        lhs3[a][b][k] = (
                            lhs3[a][b][k] + tensor[j][k] * delta_j[a][b]
                        ) % p
        for j in range(2):
            for k in range(2):
                delta_k = coproduct(basis[k])
                for a in range(2):
                    for b in range(2):
                        rhs3[j][a][b] = (
                            rhs3[j][a][b] + tensor[j][k] * delta_k[a][b]
                        ) % p
        coassociativity_ok &= lhs3 == rhs3

    for left in basis:
        for right in basis:
            lhs = coproduct(multiply(left, right))
            delta_right = coproduct(right)
            rhs_left = [[0, 0], [0, 0]]
            for k in range(2):
                product = multiply(left, basis[k])
                for ell in range(2):
                    for out in range(2):
                        rhs_left[out][ell] = (
                            rhs_left[out][ell] + delta_right[k][ell] * product[out]
                        ) % p
            delta_left = coproduct(left)
            rhs_right = [[0, 0], [0, 0]]
            for k in range(2):
                for ell in range(2):
                    product = multiply(basis[ell], right)
                    for out in range(2):
                        rhs_right[k][out] = (
                            rhs_right[k][out] + delta_left[k][ell] * product[out]
                        ) % p
            frobenius_ok &= lhs == tuple(tuple(row) for row in rhs_left)
            frobenius_ok &= lhs == tuple(tuple(row) for row in rhs_right)

    special_ok = all(tensor_multiply(coproduct(element)) == element for element in basis)
    determinant = (alpha * alpha + 4 * beta) % p
    return {
        "nondegenerate": determinant != 0,
        "unit": unit_ok,
        "associativity": associativity_ok,
        "counit": counit_ok,
        "coassociativity": coassociativity_ok,
        "frobenius": frobenius_ok,
        "special": special_ok,
    }


def frobenius_boundary_scope() -> dict[str, bool]:
    """Machine-readable scope boundary for the rank-two construction."""
    return {
        "rank_two_frobenius_algebra_solved": True,
        "face_only_scalar_no_go_escaped": True,
        "phi_observable_constructed": False,
        "turaev_viro_boundary_constructed": False,
    }
