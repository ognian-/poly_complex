"""Exact defect algebra for signed faces, circuits, and small toric fibers.

This module implements the deliberately narrow claims of ``audit-2.md``
sections 5.1, 5.2, 5.4, 6.1, and 6.2:

* a signed face signature in the monoid ring, together with the universal
  factorisation of additive, sign-cancelling, face-local valuations;
* coefficient-sensitive circuit polynomials and their reciprocal-linear
  (Orlik--Terao) interpretation on the algebraic torus;
* broken-circuit, Tutte, characteristic, and Hilbert-series checks for small
  represented matroids;
* signed-unit signature matrices, whose Markov and Graver bases admit an
  exact closed form, and exact enumeration of their positive finite fibers;
* exact graph defects ``D = d Phi``, the generated scalar defect ideal, and
  minimax semantic-debt paths.

The scope matters.  A Markov basis connects *nonnegative lattice points* in
an algebraic fiber; it does not make those points triangulations.  Exactness
of the scalar graph cochain makes cycle sums telescope; it is not a
polygraphic coherence or syzygy theorem.  The no-go factorisation through
``Phi`` requires both move invariance and completeness of the move relation
on every ``Phi``-fiber.
"""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass
from functools import reduce
from itertools import combinations, product
from math import gcd, lcm
import heapq
from typing import Callable, Hashable, Iterable, Mapping, Sequence

import sympy as sp


Exponent = tuple[int, ...]
Signature = dict[Exponent, int]
IntVector = tuple[int, ...]


# ---------------------------------------------------------------------------
# Universal signed-face valuation
# ---------------------------------------------------------------------------


@dataclass(frozen=True, order=True)
class SignedFace:
    """A face occurrence with orientation sign and label exponent vector."""

    name: str
    sign: int
    exponent: Exponent

    def __post_init__(self) -> None:
        if self.sign not in (-1, 1):
            raise ValueError("a signed face has sign +1 or -1")
        if any(int(e) != e or e < 0 for e in self.exponent):
            raise ValueError("face exponents must be nonnegative integers")


def _clean_signature(signature: Mapping[Exponent, int]) -> Signature:
    return {tuple(a): int(c) for a, c in signature.items() if int(c) != 0}


def signed_face_signature(faces: Iterable[SignedFace]) -> Signature:
    """Return ``c_K = sum_F epsilon_F X^alpha_F`` as a sparse dictionary."""

    out: defaultdict[Exponent, int] = defaultdict(int)
    for face in faces:
        out[face.exponent] += face.sign
    return _clean_signature(out)


def add_signatures(left: Mapping[Exponent, int],
                   right: Mapping[Exponent, int]) -> Signature:
    """Addition in the monoid ring (disjoint union of face occurrences)."""

    out: defaultdict[Exponent, int] = defaultdict(int)
    for source in (left, right):
        for exponent, coefficient in source.items():
            out[tuple(exponent)] += int(coefficient)
    return _clean_signature(out)


def negate_signature(signature: Mapping[Exponent, int]) -> Signature:
    """Additive inverse in the monoid ring (orientation reversal)."""

    return _clean_signature({a: -c for a, c in signature.items()})


def convolve_signatures(left: Mapping[Exponent, int],
                        right: Mapping[Exponent, int]) -> Signature:
    """Monoid-ring product: coefficients convolve under exponent addition."""

    out: defaultdict[Exponent, int] = defaultdict(int)
    for a, ca in left.items():
        for b, cb in right.items():
            if len(a) != len(b):
                raise ValueError("signature exponent dimensions differ")
            out[tuple(x + y for x, y in zip(a, b))] += int(ca) * int(cb)
    return _clean_signature(out)


def reverse_faces(faces: Iterable[SignedFace]) -> tuple[SignedFace, ...]:
    """Reverse every face sign."""

    return tuple(SignedFace(f"-{f.name}", -f.sign, f.exponent) for f in faces)


def product_faces(left: Iterable[SignedFace],
                  right: Iterable[SignedFace]) -> tuple[SignedFace, ...]:
    """Cartesian face product, with multiplied signs and added exponents."""

    left = tuple(left)
    right = tuple(right)
    out: list[SignedFace] = []
    for f, g in product(left, right):
        if len(f.exponent) != len(g.exponent):
            raise ValueError("face exponent dimensions differ")
        out.append(SignedFace(
            f"{f.name}*{g.name}",
            f.sign * g.sign,
            tuple(x + y for x, y in zip(f.exponent, g.exponent)),
        ))
    return tuple(out)


def evaluate_signature(signature: Mapping[Exponent, int],
                       generator_value: Callable[[Exponent], object]):
    """Apply the unique additive factor determined on monoid generators.

    If ``v`` is any additive, sign-cancelling, face-local valuation whose
    value on a positive face of exponent ``alpha`` is ``w(alpha)``, then

    ``v(K) = sum_alpha c_K(alpha) w(alpha)``.

    This is the universal factorisation through ``c_K``: additivity splits a
    presentation into face occurrences, sign cancellation supplies integer
    coefficients, and face locality makes the contribution depend only on
    ``alpha``.  The executable equality is checked by
    :func:`face_local_valuation` in the experiment.
    """

    total = 0
    for exponent, coefficient in sorted(signature.items()):
        total = total + coefficient * generator_value(exponent)
    return total


def face_local_valuation(faces: Iterable[SignedFace],
                         generator_value: Callable[[Exponent], object]):
    """Evaluate a face-local valuation directly on occurrences."""

    return sum((f.sign * generator_value(f.exponent) for f in faces), 0)


@dataclass(frozen=True)
class FiniteNoGoFactor:
    """Factorisation on the finite image of a complete ``Phi`` relation.

    ``quotient_values`` defines the uniquely forced factor only on values of
    ``Phi`` represented by ``objects``.  No canonical extension to a larger
    declared codomain is constructed.
    """

    quotient_values: Mapping[Hashable, Hashable]
    components: tuple[frozenset[Hashable], ...]


def finite_complete_no_go(
    objects: Sequence[Hashable],
    edges: Iterable[tuple[Hashable, Hashable]],
    phi: Callable[[Hashable], Hashable],
    invariant: Callable[[Hashable], Hashable],
) -> FiniteNoGoFactor:
    """Verify the finite no-go theorem and return the factor through ``Phi``.

    Required hypotheses are checked, not assumed:

    1. every edge is sound (its endpoints have equal ``Phi``);
    2. every equal-``Phi`` fiber is connected by the supplied edges;
    3. the proposed invariant is constant on every edge.

    Under exactly those hypotheses the invariant is constant on each fiber,
    so ``I = Ibar o Phi``.  Without completeness, or without edge invariance,
    this conclusion is invalid; the function raises ``ValueError`` and makes
    no claim.
    """

    vertices = tuple(objects)
    vertex_set = set(vertices)
    adjacency = {v: set() for v in vertices}
    for u, v in edges:
        if u not in vertex_set or v not in vertex_set:
            raise ValueError("move edge has an endpoint outside objects")
        if phi(u) != phi(v):
            raise ValueError("move relation is not Phi-sound")
        if invariant(u) != invariant(v):
            raise ValueError("candidate invariant is not move-invariant")
        adjacency[u].add(v)
        adjacency[v].add(u)

    components: list[frozenset[Hashable]] = []
    component_of: dict[Hashable, int] = {}
    for start in vertices:
        if start in component_of:
            continue
        seen = {start}
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in sorted(adjacency[u], key=repr):
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
        idx = len(components)
        for v in seen:
            component_of[v] = idx
        components.append(frozenset(seen))

    fibers: defaultdict[Hashable, list[Hashable]] = defaultdict(list)
    for obj in vertices:
        fibers[phi(obj)].append(obj)
    for value, fiber in fibers.items():
        if len({component_of[v] for v in fiber}) != 1:
            raise ValueError(f"move relation is incomplete on Phi-fiber {value!r}")

    quotient = {value: invariant(fiber[0]) for value, fiber in fibers.items()}
    return FiniteNoGoFactor(quotient, tuple(components))


# ---------------------------------------------------------------------------
# Coefficient-sensitive circuits and Orlik--Terao polynomials
# ---------------------------------------------------------------------------


@dataclass(frozen=True, order=True)
class CircuitRelation:
    """A primitive integer dependence among represented columns."""

    coefficients: IntVector

    @property
    def support(self) -> tuple[int, ...]:
        return tuple(i for i, c in enumerate(self.coefficients) if c)


def _primitive_integer_vector(vector: Sequence[sp.Expr]) -> IntVector:
    rationals = [sp.Rational(v) for v in vector]
    denominator = reduce(lcm, (int(v.q) for v in rationals), 1)
    integers = [int(v * denominator) for v in rationals]
    divisor = reduce(gcd, (abs(v) for v in integers if v), 0) or 1
    integers = [v // divisor for v in integers]
    first = next(v for v in integers if v)
    if first < 0:
        integers = [-v for v in integers]
    return tuple(integers)


def represented_circuits(matrix: sp.Matrix | Sequence[Sequence[int]]) \
        -> tuple[CircuitRelation, ...]:
    """Enumerate every minimally dependent column set of a small matrix.

    Enumeration is exact over ``QQ`` and exponential in the number of
    columns, intentionally suitable only for the finite examples in Work 40.
    """

    A = sp.Matrix(matrix)
    n = A.cols
    circuits: list[CircuitRelation] = []
    for size in range(1, n + 1):
        for support in combinations(range(n), size):
            sub = A[:, support]
            if sub.rank() == size:
                continue
            if any(A[:, tuple(j for j in support if j != i)].rank() < size - 1
                   for i in support):
                continue
            nullspace = sub.nullspace()
            if len(nullspace) != 1:
                raise ValueError("minimal dependence did not have nullity one")
            primitive = _primitive_integer_vector(nullspace[0])
            full = [0] * n
            for i, coefficient in zip(support, primitive):
                full[i] = coefficient
            circuits.append(CircuitRelation(tuple(full)))
    return tuple(circuits)


def matroid_tutte_polynomial(
    matrix: sp.Matrix | Sequence[Sequence[int]],
    x: sp.Symbol | None = None,
    y: sp.Symbol | None = None,
) -> sp.Expr:
    """Compute the represented matroid's Tutte polynomial by subset ranks.

    This exact exponential enumerator is intended for the small represented
    examples used here.  Loops and parallel columns are handled by the rank
    formula without assuming simplicity.
    """

    A = sp.Matrix(matrix)
    x = sp.Symbol("x") if x is None else x
    y = sp.Symbol("y") if y is None else y
    ground_rank = int(A.rank())
    total = sp.S.Zero
    for size in range(A.cols + 1):
        for subset in combinations(range(A.cols), size):
            subset_rank = int(A[:, subset].rank()) if subset else 0
            total += ((x - 1) ** (ground_rank - subset_rank)
                      * (y - 1) ** (size - subset_rank))
    return sp.expand(total)


def matroid_characteristic_polynomial(
    matrix: sp.Matrix | Sequence[Sequence[int]],
    q: sp.Symbol | None = None,
) -> sp.Expr:
    """Compute ``chi_M(q)=sum_A (-1)^|A| q^(r-r(A))`` exactly."""

    A = sp.Matrix(matrix)
    q = sp.Symbol("q") if q is None else q
    ground_rank = int(A.rank())
    total = sp.S.Zero
    for size in range(A.cols + 1):
        for subset in combinations(range(A.cols), size):
            subset_rank = int(A[:, subset].rank()) if subset else 0
            total += (-1) ** size * q ** (ground_rank - subset_rank)
    return sp.expand(total)


def circuit_polynomial(circuit: CircuitRelation | Sequence[int],
                       variables: Sequence[sp.Symbol]) -> sp.Expr:
    """Return the coefficient-sensitive Orlik--Terao circuit polynomial.

    For ``sum_i lambda_i a_i = 0`` this is

    ``D_lambda = sum_i lambda_i product_{j in C\{i}} x_j``.
    """

    coefficients = (circuit.coefficients if isinstance(circuit, CircuitRelation)
                    else tuple(int(c) for c in circuit))
    support = [i for i, c in enumerate(coefficients) if c]
    if len(variables) != len(coefficients):
        raise ValueError("one variable is required per represented element")
    result = 0
    for i in support:
        monomial = sp.prod(variables[j] for j in support if j != i)
        result += coefficients[i] * monomial
    return sp.expand(result)


def orlik_terao_polynomials(matrix: sp.Matrix | Sequence[Sequence[int]],
                            variables: Sequence[sp.Symbol]) \
        -> tuple[tuple[CircuitRelation, sp.Expr], ...]:
    """Return all represented circuits with their OT generators."""

    return tuple((c, circuit_polynomial(c, variables))
                 for c in represented_circuits(matrix))


def torus_circuit_identity(circuit: CircuitRelation | Sequence[int],
                           variables: Sequence[sp.Symbol]) -> sp.Expr:
    """Verify symbolically ``D = product(x_j) * sum(lambda_i/x_i)``.

    The product and sum run only over the circuit support.  A return value of
    zero is the exact identity after cancellation.
    """

    coefficients = (circuit.coefficients if isinstance(circuit, CircuitRelation)
                    else tuple(int(c) for c in circuit))
    support = [i for i, c in enumerate(coefficients) if c]
    product_x = sp.prod(variables[i] for i in support)
    reciprocal_linear = sum(coefficients[i] / variables[i] for i in support)
    return sp.factor(circuit_polynomial(coefficients, variables)
                     - product_x * reciprocal_linear)


def reciprocal_in_rowspace(matrix: sp.Matrix | Sequence[Sequence[int]],
                           torus_point: Sequence[sp.Expr]) -> bool:
    """Test exactly whether ``(1/x_i)`` lies in the row space of ``matrix``."""

    A = sp.Matrix(matrix)
    if len(torus_point) != A.cols or any(sp.Rational(x) == 0 for x in torus_point):
        raise ValueError("a nonzero coordinate is required for every column")
    reciprocal = sp.Matrix([[1 / sp.Rational(x) for x in torus_point]])
    return A.col_join(reciprocal).rank() == A.rank()


def circuit_zeroes_on_torus(
    matrix: sp.Matrix | Sequence[Sequence[int]],
    torus_point: Sequence[sp.Expr],
    variables: Sequence[sp.Symbol],
) -> bool:
    """Test all circuit polynomials at one exact nonzero point."""

    substitutions = dict(zip(variables, map(sp.Rational, torus_point)))
    return all(sp.factor(poly.subs(substitutions)) == 0
               for _, poly in orlik_terao_polynomials(matrix, variables))


def broken_circuits(circuits: Iterable[CircuitRelation],
                    ground_order: Sequence[int] | None = None) \
        -> tuple[frozenset[int], ...]:
    """Return the inclusion-minimal broken circuits ``C \ {min C}``."""

    circuits = tuple(circuits)
    n = len(circuits[0].coefficients) if circuits else 0
    order = tuple(range(n)) if ground_order is None else tuple(ground_order)
    rank = {element: i for i, element in enumerate(order)}
    raw = {
        frozenset(set(c.support) - {min(c.support, key=rank.__getitem__)})
        for c in circuits
    }
    minimal = [bc for bc in raw if not any(other < bc for other in raw)]
    return tuple(sorted(minimal, key=lambda s: (len(s), tuple(sorted(s)))))


def nbc_faces(n_elements: int, forbidden: Iterable[frozenset[int]]) \
        -> tuple[frozenset[int], ...]:
    """Faces of the no-broken-circuit simplicial complex."""

    forbidden = tuple(forbidden)
    faces = []
    for size in range(n_elements + 1):
        for face in combinations(range(n_elements), size):
            face_set = frozenset(face)
            if not any(bc <= face_set for bc in forbidden):
                faces.append(face_set)
    return tuple(faces)


def nbc_hilbert_series(n_elements: int,
                       forbidden: Iterable[frozenset[int]],
                       variable: sp.Symbol | None = None) -> sp.Expr:
    """Stanley--Reisner Hilbert series of the NBC complex.

    Uses the exact face formula ``sum_{F in Delta} (t/(1-t))^|F|``.
    """

    t = variable or sp.Symbol("t")
    series = sum((t / (1 - t)) ** len(face)
                 for face in nbc_faces(n_elements, forbidden))
    return sp.factor(series)


def _weak_compositions(total: int, parts: int) -> Iterable[IntVector]:
    if parts == 0:
        if total == 0:
            yield tuple()
        return
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in _weak_compositions(total - first, parts - 1):
            yield (first,) + rest


def monomial_ideal_hilbert_counts(generators: Iterable[IntVector],
                                  max_degree: int) -> tuple[int, ...]:
    """Count standard monomials degree-by-degree for a monomial ideal."""

    generators = tuple(tuple(map(int, g)) for g in generators)
    n = len(generators[0]) if generators else 0
    counts = []
    for degree in range(max_degree + 1):
        count = 0
        for exponent in _weak_compositions(degree, n):
            if not any(all(e >= g for e, g in zip(exponent, generator))
                       for generator in generators):
                count += 1
        counts.append(count)
    return tuple(counts)


def groebner_leading_exponents(polynomials: Sequence[sp.Expr],
                               variables: Sequence[sp.Symbol]) \
        -> tuple[IntVector, ...]:
    """Leading monomial generators for reverse-variable lexicographic order.

    This order makes the leading monomial of a circuit polynomial the product
    over its broken circuit when the ground order is ``0 < ... < n-1``.
    """

    variable_order = tuple(reversed(variables))
    basis = sp.groebner(polynomials, *variable_order, order="lex", domain=sp.QQ)
    raw: list[IntVector] = []
    for poly in basis.polys:
        exponents_ordered = poly.LM(order=basis.order).exponents
        by_variable = dict(zip(variable_order, exponents_ordered))
        raw.append(tuple(int(by_variable[v]) for v in variables))
    minimal = [g for g in raw if not any(
        h != g and all(a <= b for a, b in zip(h, g)) for h in raw
    )]
    return tuple(sorted(set(minimal)))


# ---------------------------------------------------------------------------
# Signed signature matrices, Markov/Graver moves, and geometric filters
# ---------------------------------------------------------------------------


@dataclass(frozen=True, order=True)
class SignatureColumn:
    """One candidate signed face column of ``B_l``."""

    name: str
    sign: int
    exponent: Exponent
    vertices: tuple[int, ...] | None = None

    def __post_init__(self) -> None:
        if self.sign not in (-1, 1):
            raise ValueError("signature-column sign must be +1 or -1")


@dataclass(frozen=True)
class SignatureConfiguration:
    """An explicit integer signature matrix with named columns and rows."""

    columns: tuple[SignatureColumn, ...]
    row_exponents: tuple[Exponent, ...]
    matrix: sp.ImmutableMatrix


def build_signature_matrix(columns: Iterable[SignatureColumn],
                           row_exponents: Sequence[Exponent] | None = None) \
        -> SignatureConfiguration:
    """Build ``B_l(e_F) = epsilon_F X^alpha_F`` exactly over ``ZZ``."""

    columns = tuple(columns)
    if not columns:
        raise ValueError("at least one signature column is required")
    rows = (tuple(row_exponents) if row_exponents is not None
            else tuple(sorted({column.exponent for column in columns})))
    row_index = {exponent: i for i, exponent in enumerate(rows)}
    data = [[0 for _ in columns] for _ in rows]
    for j, column in enumerate(columns):
        if column.exponent not in row_index:
            raise ValueError("column exponent is absent from requested rows")
        data[row_index[column.exponent]][j] = column.sign
    return SignatureConfiguration(columns, rows, sp.ImmutableMatrix(data))


def _monomial_exponent(expression: sp.Expr,
                       variables: Sequence[sp.Symbol]) -> Exponent:
    poly = sp.Poly(sp.expand(expression), *variables, domain=sp.QQ)
    terms = poly.terms()
    if len(terms) != 1 or terms[0][1] != 1:
        raise ValueError("labels must multiply to a coefficient-one monomial")
    return tuple(map(int, terms[0][0]))


def polygon_triangle_signature_configuration(
    labels: Sequence[sp.Expr],
    variables: Sequence[sp.Symbol],
    include_opposite_orientation: bool = False,
) -> SignatureConfiguration:
    """Candidate triangle-face matrix for a consistently oriented polygon.

    Geometric triangulations use the positive columns.  Setting
    ``include_opposite_orientation`` additionally includes a negative column
    for every triangle, demonstrating the signed matrix formalism; its fibers
    can be infinite because opposite pairs cancel.
    """

    columns: list[SignatureColumn] = []
    for triangle in combinations(range(len(labels)), 3):
        exponent = _monomial_exponent(
            sp.prod(labels[i] for i in triangle), variables)
        columns.append(SignatureColumn(
            "+" + "".join(map(str, triangle)), 1, exponent, triangle))
        if include_opposite_orientation:
            columns.append(SignatureColumn(
                "-" + "".join(map(str, triangle)), -1, exponent, triangle))
    return build_signature_matrix(columns)


def triangulation_incidence_vector(
    triangulation: Iterable[tuple[int, int, int]],
    configuration: SignatureConfiguration,
) -> IntVector:
    """Incidence vector of a positive oriented polygon triangulation."""

    index = {
        (column.sign, tuple(sorted(column.vertices or ()))): j
        for j, column in enumerate(configuration.columns)
    }
    vector = [0] * len(configuration.columns)
    for triangle in triangulation:
        key = (1, tuple(sorted(triangle)))
        if key not in index:
            raise ValueError("triangulation face has no positive matrix column")
        vector[index[key]] += 1
    return tuple(vector)


def matrix_image(matrix: sp.Matrix, vector: Sequence[int]) -> IntVector:
    """Exact integer matrix-vector product."""

    result = sp.Matrix(matrix) * sp.Matrix(tuple(map(int, vector)))
    return tuple(int(x) for x in result)


def is_kernel_move(matrix: sp.Matrix, move: Sequence[int]) -> bool:
    return all(x == 0 for x in matrix_image(matrix, move))


def _canonical_move(move: Sequence[int]) -> IntVector:
    move = tuple(map(int, move))
    first = next((x for x in move if x), 0)
    return tuple(-x for x in move) if first < 0 else move


def signed_unit_graver_basis(matrix: sp.Matrix) -> tuple[IntVector, ...]:
    """Unoriented Graver representatives for a signed-unit matrix.

    Every column must have exactly one nonzero entry, equal to ``+1`` or
    ``-1``.  Rows decouple.  A primitive kernel move is therefore exactly:

    * ``e_i - e_j`` for equal-sign columns in the same row; or
    * ``e_i + e_j`` for opposite-sign columns in the same row.

    These support-two moves are conformally indecomposable, so they are the
    Graver basis, represented once modulo the symmetry ``g <-> -g``.  The
    full Graver set also connects every nonnegative fiber, hence is *a*
    (generally nonminimal) Markov basis.  The routine constructs the complete
    finite Graver set modulo sign, not a norm-bounded approximation.
    """

    B = sp.Matrix(matrix)
    location: list[tuple[int, int]] = []
    for j in range(B.cols):
        nonzero = [(i, int(B[i, j])) for i in range(B.rows) if B[i, j] != 0]
        if len(nonzero) != 1 or abs(nonzero[0][1]) != 1:
            raise ValueError("matrix is not signed-unit")
        location.append(nonzero[0])

    moves: set[IntVector] = set()
    for i, j in combinations(range(B.cols), 2):
        row_i, sign_i = location[i]
        row_j, sign_j = location[j]
        if row_i != row_j:
            continue
        move = [0] * B.cols
        move[i] = 1
        move[j] = -1 if sign_i == sign_j else 1
        moves.add(_canonical_move(move))
    return tuple(sorted(moves))


def signed_unit_markov_basis(matrix: sp.Matrix) -> tuple[IntVector, ...]:
    """A deterministic minimal Markov basis for a signed-unit matrix.

    Within each row, choose the first positive and negative columns as roots.
    Star swaps redistribute within each sign class; one root cancellation
    connects the positive and negative classes when both occur.  There are
    ``number_of_columns - number_of_nonempty_rows`` unoriented moves.  This is
    inclusion-minimal: omitting an edge disconnects the corresponding tree of
    column variables (or separates the two sign classes).
    """

    B = sp.Matrix(matrix)
    by_row: list[dict[int, list[int]]] = [
        {1: [], -1: []} for _ in range(B.rows)
    ]
    for j in range(B.cols):
        nonzero = [(i, int(B[i, j])) for i in range(B.rows) if B[i, j] != 0]
        if len(nonzero) != 1 or abs(nonzero[0][1]) != 1:
            raise ValueError("matrix is not signed-unit")
        row, sign = nonzero[0]
        by_row[row][sign].append(j)

    moves: set[IntVector] = set()
    for signs in by_row:
        positive, negative = signs[1], signs[-1]
        for group in (positive, negative):
            if group:
                root = group[0]
                for j in group[1:]:
                    move = [0] * B.cols
                    move[root] = 1
                    move[j] = -1
                    moves.add(_canonical_move(move))
        if positive and negative:
            move = [0] * B.cols
            move[positive[0]] = 1
            move[negative[0]] = 1
            moves.add(_canonical_move(move))
    return tuple(sorted(moves))


def verify_signed_unit_graver_basis(
    matrix: sp.Matrix,
    moves: Iterable[Sequence[int]],
) -> bool:
    """Verify the exact support-two characterization used by the theorem."""

    B = sp.Matrix(matrix)
    actual = {_canonical_move(move) for move in moves}
    expected = set(signed_unit_graver_basis(B))
    if actual != expected or not all(is_kernel_move(B, move) for move in actual):
        return False
    return all(sum(x != 0 for x in move) == 2
               and reduce(gcd, (abs(x) for x in move if x), 0) == 1
               for move in actual)


def verify_signed_unit_markov_basis(
    matrix: sp.Matrix,
    moves: Iterable[Sequence[int]],
) -> bool:
    """Verify the deterministic tree/cancellation Markov construction."""

    B = sp.Matrix(matrix)
    actual = {_canonical_move(move) for move in moves}
    expected = set(signed_unit_markov_basis(B))
    if actual != expected or not all(is_kernel_move(B, move) for move in actual):
        return False
    nonempty_rows = sum(any(B[i, j] != 0 for j in range(B.cols))
                        for i in range(B.rows))
    return len(actual) == B.cols - nonempty_rows


def enumerate_positive_unit_fiber(matrix: sp.Matrix,
                                  target: Sequence[int]) -> tuple[IntVector, ...]:
    """Enumerate exactly a finite fiber for a positive unit-column matrix."""

    B = sp.Matrix(matrix)
    target = tuple(map(int, target))
    if len(target) != B.rows or any(value < 0 for value in target):
        raise ValueError("target must be a nonnegative vector of row size")
    groups: list[list[int]] = [[] for _ in range(B.rows)]
    for j in range(B.cols):
        nonzero = [(i, int(B[i, j])) for i in range(B.rows) if B[i, j] != 0]
        if len(nonzero) != 1 or nonzero[0][1] != 1:
            raise ValueError("finite enumerator requires positive unit columns")
        groups[nonzero[0][0]].append(j)

    row_compositions = [tuple(_weak_compositions(target[i], len(groups[i])))
                        for i in range(B.rows)]
    fiber: list[IntVector] = []
    for choices in product(*row_compositions):
        vector = [0] * B.cols
        for indices, composition in zip(groups, choices):
            for j, coefficient in zip(indices, composition):
                vector[j] = coefficient
        fiber.append(tuple(vector))
    return tuple(fiber)


def markov_fiber_connected(fiber: Iterable[IntVector],
                           moves: Iterable[IntVector]) -> bool:
    """Exact BFS verification that a finite nonnegative fiber is connected."""

    fiber_set = set(fiber)
    if not fiber_set:
        return True
    moves = tuple(moves)
    start = min(fiber_set)
    seen = {start}
    queue = deque([start])
    while queue:
        vector = queue.popleft()
        for move in moves:
            for sign in (-1, 1):
                candidate = tuple(x + sign * y for x, y in zip(vector, move))
                if min(candidate, default=0) < 0:
                    continue
                if candidate in fiber_set and candidate not in seen:
                    seen.add(candidate)
                    queue.append(candidate)
    return seen == fiber_set


def move_in_basis(move: Sequence[int],
                  basis: Iterable[Sequence[int]]) -> bool:
    """Membership in a sign-symmetric lattice-move basis."""

    canonical = _canonical_move(move)
    return canonical in {_canonical_move(candidate) for candidate in basis}


def induced_move_edges(points: Sequence[IntVector],
                       basis: Iterable[Sequence[int]]) \
        -> tuple[tuple[int, int], ...]:
    """Edges induced by a move basis on an explicitly filtered point set."""

    edges = []
    for i, j in combinations(range(len(points)), 2):
        difference = tuple(b - a for a, b in zip(points[i], points[j]))
        if move_in_basis(difference, basis):
            edges.append((i, j))
    return tuple(edges)


def decompose_positive_unit_move(matrix: sp.Matrix,
                                 move: Sequence[int]) -> tuple[IntVector, ...]:
    """Decompose a partition-matrix kernel move into atomic Graver swaps.

    All returned support-two swaps belong to the full Graver set.  That set
    is also a (usually nonminimal) Markov basis, but the swaps need not belong
    to the deterministic minimal tree basis returned by
    :func:`signed_unit_markov_basis`.
    """

    B = sp.Matrix(matrix)
    move = tuple(map(int, move))
    if not is_kernel_move(B, move):
        raise ValueError("move is not in the integer kernel")
    groups: list[list[int]] = [[] for _ in range(B.rows)]
    for j in range(B.cols):
        nonzero = [(i, int(B[i, j])) for i in range(B.rows) if B[i, j] != 0]
        if len(nonzero) != 1 or nonzero[0][1] != 1:
            raise ValueError("decomposition requires positive unit columns")
        groups[nonzero[0][0]].append(j)

    steps: list[IntVector] = []
    for indices in groups:
        additions = [j for j in indices for _ in range(max(move[j], 0))]
        removals = [j for j in indices for _ in range(max(-move[j], 0))]
        if len(additions) != len(removals):
            raise AssertionError("kernel balance failed within a row")
        for add, remove in zip(additions, removals):
            step = [0] * B.cols
            step[add] = 1
            step[remove] = -1
            steps.append(tuple(step))
    total = tuple(sum(step[j] for step in steps) for j in range(B.cols))
    if total != move:
        raise AssertionError("Graver decomposition does not sum to move")
    return tuple(steps)


def apply_move_path(start: Sequence[int],
                    steps: Iterable[Sequence[int]]) -> tuple[IntVector, ...]:
    """Apply oriented lattice moves, requiring every intermediate nonnegative."""

    current = tuple(map(int, start))
    path = [current]
    for step in steps:
        current = tuple(x + int(y) for x, y in zip(current, step))
        if min(current, default=0) < 0:
            raise ValueError("move path leaves the nonnegative orthant")
        path.append(current)
    return tuple(path)


def geometric_fiber_points(fiber: Iterable[IntVector],
                           geometric_vectors: Iterable[IntVector]) \
        -> tuple[IntVector, ...]:
    """Filter an algebraic fiber by an explicit finite realization set."""

    realizable = set(geometric_vectors)
    return tuple(sorted(set(fiber) & realizable))


# ---------------------------------------------------------------------------
# Exact graph cochains, defect ideals, and semantic debt
# ---------------------------------------------------------------------------


def graph_defect_cochain(potential: Mapping[Hashable, sp.Expr],
                         edges: Iterable[tuple[Hashable, Hashable]]) \
        -> dict[tuple[Hashable, Hashable], sp.Expr]:
    """Return the source-minus-target exact cochain ``D = d Phi``."""

    return {(u, v): sp.expand(potential[u] - potential[v]) for u, v in edges}


def path_defect_integral(path: Sequence[Hashable],
                         cochain: Mapping[tuple[Hashable, Hashable], sp.Expr]) \
        -> sp.Expr:
    """Integrate an oriented cochain along a path, reversing signs as needed."""

    total = 0
    for u, v in zip(path, path[1:]):
        if (u, v) in cochain:
            total += cochain[(u, v)]
        elif (v, u) in cochain:
            total -= cochain[(v, u)]
        else:
            raise ValueError(f"path step {(u, v)!r} is not a cochain edge")
    return sp.expand(total)


def verify_exact_graph_cochain(
    potential: Mapping[Hashable, sp.Expr],
    cochain: Mapping[tuple[Hashable, Hashable], sp.Expr],
    paths: Iterable[Sequence[Hashable]],
) -> bool:
    """Check telescoping on supplied paths (cycles are the endpoint-equal case)."""

    return all(sp.expand(path_defect_integral(path, cochain)
                         - potential[path[0]] + potential[path[-1]]) == 0
               for path in paths)


@dataclass(frozen=True)
class DefectIdeal:
    """Groebner presentation over ``QQ`` for supplied scalar defects."""

    symbols: tuple[sp.Symbol, ...]
    generators: tuple[sp.Expr, ...]
    basis: tuple[sp.Expr, ...]

    def reduce(self, expression: sp.Expr) -> sp.Expr:
        """Canonical remainder modulo the stored Groebner basis."""

        if not self.generators:
            return sp.expand(expression)
        groebner = sp.groebner(self.generators, *self.symbols,
                               order="lex", domain=sp.QQ)
        return sp.expand(groebner.reduce(sp.expand(expression))[1])


def universal_defect_ideal(defects: Iterable[sp.Expr],
                           symbols: Sequence[sp.Symbol]) -> DefectIdeal:
    """Return ``I_R = <D_r>`` for the supplied scalar local-rule defects.

    Computation is in ``QQ[symbols]``.  The quotient is universal only
    relative to this explicitly supplied finite scalar rule family: it is not
    a rule-scheme ideal for other graphs, polygons, or contexts.  This
    construction does not prove that the rules are complete, geometrically
    realizable, or coherently related in higher dimensions.
    """

    generators = tuple(sorted(
        {sp.expand(defect) for defect in defects if sp.expand(defect) != 0},
        key=str,
    ))
    if not generators:
        return DefectIdeal(tuple(symbols), tuple(), tuple())
    groebner = sp.groebner(generators, *symbols, order="lex", domain=sp.QQ)
    basis = tuple(sp.expand(poly.as_expr()) for poly in groebner.polys)
    return DefectIdeal(tuple(symbols), generators, basis)


def polynomial_l1_norm(expression: sp.Expr,
                       symbols: Sequence[sp.Symbol]) -> int:
    """Coefficient ``l1`` norm of an exact polynomial debt."""

    poly = sp.Poly(sp.expand(expression), *symbols, domain=sp.QQ)
    total = sum(abs(coefficient) for _, coefficient in poly.terms())
    if any(coefficient.q != 1 for _, coefficient in poly.terms()):
        raise ValueError("integer-coefficient debt required")
    return int(total)


@dataclass(frozen=True)
class DebtProfile:
    path: tuple[Hashable, ...]
    debts: tuple[sp.Expr, ...]
    height: int

    @property
    def balanced(self) -> bool:
        return bool(self.debts) and sp.expand(self.debts[-1]) == 0


def semantic_debt_profile(path: Sequence[Hashable],
                          potential: Mapping[Hashable, sp.Expr],
                          symbols: Sequence[sp.Symbol]) -> DebtProfile:
    """Debt along a path under ``r <- r + Phi(source)-Phi(target)``."""

    if not path:
        raise ValueError("a debt path must be nonempty")
    debt = sp.Integer(0)
    debts = [debt]
    for u, v in zip(path, path[1:]):
        debt = sp.expand(debt + potential[u] - potential[v])
        expected = sp.expand(potential[path[0]] - potential[v])
        if sp.expand(debt - expected) != 0:
            raise AssertionError("exact debt failed to telescope")
        debts.append(debt)
    height = max(polynomial_l1_norm(value, symbols) for value in debts)
    return DebtProfile(tuple(path), tuple(debts), height)


def zero_debt_path(adjacency: Mapping[Hashable, Iterable[Hashable]],
                   start: Hashable, target: Hashable,
                   potential: Mapping[Hashable, sp.Expr]) \
        -> tuple[Hashable, ...] | None:
    """Find a path contained in the initial potential level set, if one exists."""

    initial = potential[start]
    allowed = {v for v in adjacency if sp.expand(potential[v] - initial) == 0}
    if start not in allowed or target not in allowed:
        return None
    parent: dict[Hashable, Hashable | None] = {start: None}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        if u == target:
            break
        for v in sorted(adjacency[u], key=repr):
            if v in allowed and v not in parent:
                parent[v] = u
                queue.append(v)
    if target not in parent:
        return None
    path = []
    current: Hashable | None = target
    while current is not None:
        path.append(current)
        current = parent[current]
    return tuple(reversed(path))


def minimax_semantic_debt_path(
    adjacency: Mapping[Hashable, Iterable[Hashable]],
    start: Hashable,
    target: Hashable,
    potential: Mapping[Hashable, sp.Expr],
    symbols: Sequence[sp.Symbol],
) -> DebtProfile:
    """Compute ``min_P max_i ||r_i(P)||_1`` exactly on a finite graph.

    Because ``D = d Phi``, accumulated debt at a vertex is path-independent:
    ``r(v) = Phi(start)-Phi(v)``.  The problem is therefore a deterministic
    bottleneck shortest-path problem with that vertex weight.  Ties are
    broken first by path length and then lexicographically by ``repr``.
    """

    if sp.expand(potential[start] - potential[target]) != 0:
        raise ValueError("semantic-debt height here is defined for equal endpoints")
    vertex_weight = {
        v: polynomial_l1_norm(sp.expand(potential[start] - value), symbols)
        for v, value in potential.items()
    }
    start_path = (start,)
    heap: list[tuple[int, int, tuple[str, ...], Hashable, tuple[Hashable, ...]]] = [
        (vertex_weight[start], 0, (repr(start),), start, start_path)
    ]
    best: dict[Hashable, tuple[int, int, tuple[str, ...]]] = {}
    while heap:
        height, length, lexical, u, path = heapq.heappop(heap)
        score = (height, length, lexical)
        if u in best and best[u] <= score:
            continue
        best[u] = score
        if u == target:
            return semantic_debt_profile(path, potential, symbols)
        for v in sorted(adjacency[u], key=repr):
            new_path = path + (v,)
            new_score = (
                max(height, vertex_weight[v]),
                length + 1,
                lexical + (repr(v),),
            )
            if v not in best or new_score < best[v]:
                heapq.heappush(heap, (*new_score, v, new_path))
    raise ValueError("target is unreachable in the supplied graph")


__all__ = [
    "SignedFace", "signed_face_signature", "add_signatures",
    "negate_signature", "convolve_signatures", "reverse_faces",
    "product_faces", "evaluate_signature", "face_local_valuation",
    "FiniteNoGoFactor", "finite_complete_no_go",
    "CircuitRelation", "represented_circuits", "circuit_polynomial",
    "orlik_terao_polynomials", "torus_circuit_identity",
    "reciprocal_in_rowspace", "circuit_zeroes_on_torus",
    "matroid_tutte_polynomial", "matroid_characteristic_polynomial",
    "broken_circuits", "nbc_faces", "nbc_hilbert_series",
    "monomial_ideal_hilbert_counts", "groebner_leading_exponents",
    "SignatureColumn", "SignatureConfiguration", "build_signature_matrix",
    "polygon_triangle_signature_configuration",
    "triangulation_incidence_vector", "matrix_image", "is_kernel_move",
    "signed_unit_graver_basis", "signed_unit_markov_basis",
    "verify_signed_unit_graver_basis", "verify_signed_unit_markov_basis",
    "enumerate_positive_unit_fiber", "markov_fiber_connected",
    "move_in_basis", "induced_move_edges",
    "decompose_positive_unit_move", "apply_move_path",
    "geometric_fiber_points", "graph_defect_cochain",
    "path_defect_integral", "verify_exact_graph_cochain", "DefectIdeal",
    "universal_defect_ideal", "polynomial_l1_norm", "DebtProfile",
    "semantic_debt_profile", "zero_debt_path",
    "minimax_semantic_debt_path",
]
