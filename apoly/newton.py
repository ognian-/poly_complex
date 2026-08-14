"""Exact Newton polytopes for the signed-measure viewpoint (§20).

The signature ``c_K`` is a signed atomic measure on the exponent lattice and
its support's convex hull is the Newton polytope.  Multiplication of complexes
is convolution of measures, so Newton polytopes add by Minkowski sum (eq. 35);
addition can shrink the polytope through cancellation (eq. 36).

The trust boundary in this module is deliberately small and fail-closed:

* exponent extraction is performed by SymPy over exact integer exponents;
* convex hulls are constructed by Sage ``Polyhedron`` over ``QQ``;
* returned vertices are accepted only when every coordinate is integral.

There is no floating-point hull, LP, rank computation, rounding, or numerical
fallback.  A nontrivial hull request raises
``ExactPolyhedronBackendUnavailable`` when Sage's exact polyhedral backend is
not importable.

Dimension conventions are explicit.  ``ambient_dim`` is the length of the
tracked exponent coordinate order.  ``affine_dim`` is ``-1`` for the empty
polytope, ``0`` for a point, and otherwise the exact affine-hull dimension.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from numbers import Integral
from typing import Iterable, Mapping, Sequence

import sympy as sp

from .core import ArithComplex

__all__ = [
    "ExactPolyhedronBackendUnavailable",
    "var_order",
    "support_points",
    "newton_vertices",
    "minkowski_sum",
    "newton_of_expr",
    "polytope_dimensions",
    "lattice_width",
    "coordinate_lattice_widths",
    "minkowski_decomposition_vertices",
    "decomposition_matches",
    "cube_vertices",
    "cube_segment_summands",
    "CubeNormalCone",
    "cube_normal_fan",
    "ExactTropicalPolynomial",
    "exact_tropical_polynomial",
    "check_minkowski_multiplication",
    "polytope_report",
]


class ExactPolyhedronBackendUnavailable(RuntimeError):
    """Raised when an exact convex hull cannot be constructed.

    In particular, this exception is never converted into a numerical hull.
    """


def _signature_support_items(signature: Mapping) -> tuple[tuple[object, int], ...]:
    """Return the nonzero items of an exact integer signed signature.

    A dictionary is a coefficient function, not merely a bag of keys.  In
    particular an explicit zero coefficient is absent from Newton/tropical
    support.  Work 47 already required exact exponent data; Work 66 makes the
    equally important coefficient-side convention explicit and rejects
    Boolean, floating, rational-nonintegral, and symbolic coefficients rather
    than guessing whether they vanish.
    """

    items: list[tuple[object, int]] = []
    for monomial, raw_coefficient in signature.items():
        if isinstance(raw_coefficient, bool):
            raise TypeError("Boolean signature coefficients are not integers")
        if isinstance(raw_coefficient, Integral) or isinstance(
            raw_coefficient, sp.Integer
        ):
            coefficient = int(raw_coefficient)
        else:
            # Sage integers need not register with ``numbers.Integral``.
            parent = getattr(raw_coefficient, "parent", None)
            try:
                parent_name = str(parent()) if callable(parent) else ""
            except Exception:  # pragma: no cover - defensive introspection
                parent_name = ""
            if parent_name != "Integer Ring":
                raise TypeError(
                    "signed-signature coefficients must be exact integers; "
                    f"got {raw_coefficient!r} ({type(raw_coefficient).__name__})"
                )
            coefficient = int(raw_coefficient)
        if coefficient != 0:
            items.append((monomial, coefficient))
    return tuple(items)


def _validate_variable_order(
    variables: Sequence[sp.Symbol],
) -> tuple[sp.Symbol, ...]:
    """Return an unambiguous exact exponent-coordinate order.

    Distinct SymPy symbols may print with the same name when their assumptions
    differ.  Reports serialize coordinates by name, so accepting both would
    make ordering hash-seed dependent and the serialized result ambiguous.
    """
    order = tuple(variables)
    if any(not isinstance(variable, sp.Symbol) for variable in order):
        raise TypeError("Newton coordinate variables must be SymPy symbols")
    if len(set(order)) != len(order):
        raise ValueError("Newton coordinate order contains a repeated symbol")
    names = [variable.name for variable in order]
    if len(set(names)) != len(names):
        raise ValueError(
            "Newton coordinate order contains distinct symbols with the same name"
        )
    return order


def var_order(*exprs) -> tuple[sp.Symbol, ...]:
    """Canonical unambiguous ambient order for expressions and signatures."""
    syms: set[sp.Symbol] = set()
    for expr in exprs:
        if isinstance(expr, ArithComplex):
            syms |= {var for mono in expr.signature() for var, _ in mono.exps}
        elif isinstance(expr, dict):
            for mono, _ in _signature_support_items(expr):
                syms |= {var for var, _ in mono.exps}
        elif isinstance(expr, sp.Expr):
            syms |= set(expr.free_symbols)
    return _validate_variable_order(sorted(syms, key=lambda symbol: symbol.name))


def _exact_nonnegative_exponent(value) -> int:
    """Validate a signature exponent without truncation or boolean coercion."""
    try:
        exponent = _exact_integer(value)
    except TypeError as exc:
        raise ValueError(f"monomial exponent must be an exact integer: {value!r}") from exc
    if exponent < 0:
        raise ValueError(f"monomial exponent must be nonnegative: {exponent}")
    return exponent


def _signature_points(
    monomials: Iterable,
    vorder: tuple[sp.Symbol, ...],
) -> list[tuple[int, ...]]:
    """Validate and embed signature monomials in ``vorder`` exactly."""
    vidx = {variable: index for index, variable in enumerate(vorder)}
    points: list[tuple[int, ...]] = []
    for mono in monomials:
        exponents = getattr(mono, "exps", None)
        if not isinstance(exponents, tuple):
            raise TypeError("signature keys must expose a tuple-valued exps field")
        vector = [0] * len(vorder)
        seen: set[sp.Symbol] = set()
        for variable, raw_exponent in exponents:
            if not isinstance(variable, sp.Symbol):
                raise TypeError("monomial variables must be SymPy symbols")
            if variable not in vidx:
                raise ValueError(
                    f"coordinate order omits signature variable {variable!r}"
                )
            if variable in seen:
                raise ValueError(f"signature monomial repeats variable {variable!r}")
            seen.add(variable)
            vector[vidx[variable]] = _exact_nonnegative_exponent(raw_exponent)
        points.append(tuple(vector))
    return points


def _exponent_points(
    obj,
    vorder: tuple[sp.Symbol, ...],
) -> list[tuple[int, ...]]:
    """Return exact exponent vectors in the coordinate system ``vorder``."""
    vorder = _validate_variable_order(vorder)
    if isinstance(obj, ArithComplex):
        return _signature_points(obj.signature(), vorder)
    if isinstance(obj, dict):
        return _signature_points(
            (monomial for monomial, _ in _signature_support_items(obj)),
            vorder,
        )
    expr = sp.expand(obj)
    if expr == 0:
        return []
    variables = vorder
    missing = set(expr.free_symbols) - set(variables)
    if missing:
        omitted = ", ".join(sorted(variable.name for variable in missing))
        raise ValueError(f"coordinate order omits polynomial variables: {omitted}")
    if variables and not expr.is_polynomial(*variables):
        raise ValueError(f"expression is not polynomial in {variables!r}: {expr!r}")

    # Do not construct ``sympy.Poly`` here.  Its default dense distributed
    # representation allocates through every missing degree, so even the
    # two-term polynomial ``1 + x**(2**53 + 1)`` is impractical.  Expanded
    # expression terms expose the same sparse exponent data directly.
    points: list[tuple[int, ...]] = []
    for term in sp.Add.make_args(expr):
        powers = term.as_powers_dict()
        exponent_vector: list[int] = []
        for variable in variables:
            exponent = powers.get(variable, sp.Integer(0))
            if exponent.is_integer is not True or exponent < 0:
                raise ValueError(
                    f"term {term!r} has non-polynomial exponent {exponent!r} "
                    f"for {variable!r}"
                )
            exponent_vector.append(int(exponent))
        points.append(tuple(exponent_vector))
    return points


def support_points(
    obj,
    vorder: tuple[sp.Symbol, ...] | None = None,
) -> list[tuple[int, ...]]:
    """Return the sorted exponent-lattice support of ``obj`` in ``vorder``."""
    if vorder is None:
        vorder = var_order(obj)
    return sorted(set(_exponent_points(obj, vorder)))


def _exact_integer(value) -> int:
    """Convert an exact integral scalar without accepting floats or rounding."""
    if isinstance(value, bool):
        raise TypeError("boolean coordinates are not exponent-lattice integers")
    if isinstance(value, Integral) or isinstance(value, sp.Integer):
        return int(value)

    # Sage integers are not guaranteed to register with numbers.Integral.
    parent = getattr(value, "parent", None)
    if callable(parent):
        try:
            parent_name = str(parent())
        except Exception:  # pragma: no cover - defensive introspection only
            parent_name = ""
        if parent_name == "Integer Ring":
            return int(value)

    raise TypeError(
        "Newton points must have exact integer coordinates; "
        f"got {value!r} ({type(value).__name__})"
    )


def _normalise_points(
    points: Iterable[Sequence[int]],
    ambient_dim: int | None = None,
) -> tuple[list[tuple[int, ...]], int]:
    """Validate lattice points and their fixed ambient exponent dimension."""
    normalised = [tuple(_exact_integer(value) for value in point) for point in points]

    if ambient_dim is not None:
        ambient_dim = _exact_integer(ambient_dim)
        if ambient_dim < 0:
            raise ValueError("ambient_dim must be nonnegative")

    if normalised:
        inferred = len(normalised[0])
        if any(len(point) != inferred for point in normalised):
            raise ValueError("all Newton points must have the same ambient dimension")
        if ambient_dim is not None and ambient_dim != inferred:
            raise ValueError(
                f"ambient_dim={ambient_dim} does not match point dimension {inferred}"
            )
        ambient_dim = inferred
    elif ambient_dim is None:
        # An unembedded empty point list has no coordinates to infer.  Its
        # backwards-compatible default is the unique zero-dimensional ambient
        # lattice; callers with a tracked variable order pass it explicitly.
        ambient_dim = 0

    return normalised, ambient_dim


def _sage_polyhedron(points: Sequence[tuple[int, ...]]):
    """Construct the exact rational hull or raise; never select a float path."""
    try:
        from sage.all import Polyhedron, QQ
    except (ImportError, ModuleNotFoundError) as exc:  # pragma: no cover - env gate
        raise ExactPolyhedronBackendUnavailable(
            "Sage Polyhedron over QQ is required for exact Newton hulls"
        ) from exc

    try:
        polyhedron = Polyhedron(vertices=list(points), base_ring=QQ)
    except (ImportError, ModuleNotFoundError) as exc:  # pragma: no cover - backend gate
        raise ExactPolyhedronBackendUnavailable(
            "Sage could not load an exact rational polyhedral backend"
        ) from exc

    if polyhedron.base_ring() is not QQ:
        raise ExactPolyhedronBackendUnavailable(
            f"exact rational hull requested, received base ring {polyhedron.base_ring()}"
        )
    return polyhedron


def _convex_hull(
    points: Iterable[Sequence[int]],
    *,
    ambient_dim: int | None = None,
) -> list[tuple[int, ...]]:
    """Return sorted lattice vertices of the exact rational convex hull.

    The empty hull and a singleton are decided definitionally.  Every other
    hull is delegated to Sage over ``QQ`` and fails closed if that exact
    backend is unavailable.  Since the input points are integral, every hull
    vertex must be one of those points and hence integral; output conversion
    checks this rather than rounding.
    """
    normalised, _ = _normalise_points(points, ambient_dim)
    unique = sorted(set(normalised))
    if len(unique) <= 1:
        return unique

    polyhedron = _sage_polyhedron(unique)
    vertices: list[tuple[int, ...]] = []
    for vertex in polyhedron.vertex_generator():
        coordinates = tuple(vertex.vector())
        integral_coordinates: list[int] = []
        for coordinate in coordinates:
            if coordinate.denominator() != 1:
                raise ArithmeticError(
                    "an integral input hull unexpectedly produced a nonintegral vertex"
                )
            integral_coordinates.append(int(coordinate))
        vertices.append(tuple(integral_coordinates))
    return sorted(vertices)


def polytope_dimensions(
    points: Iterable[Sequence[int]],
    *,
    ambient_dim: int | None = None,
) -> tuple[int, int]:
    """Return ``(affine_dim, ambient_dim)`` using exact conventions.

    The affine dimension is ``-1`` for the empty polytope and ``0`` for a
    point.  For an empty polytope embedded in a tracked exponent lattice,
    provide ``ambient_dim``; without it the ambient dimension defaults to 0.
    """
    normalised, resolved_ambient = _normalise_points(points, ambient_dim)
    unique = sorted(set(normalised))
    if not unique:
        return -1, resolved_ambient
    if len(unique) == 1:
        return 0, resolved_ambient
    affine_dim = int(_sage_polyhedron(unique).dim())
    return affine_dim, resolved_ambient


def newton_vertices(
    obj,
    vorder: tuple[sp.Symbol, ...] | None = None,
) -> list[tuple[int, ...]]:
    """Return exact Newton-polytope vertices in the tracked variable order."""
    if vorder is None:
        vorder = var_order(obj)
    return _convex_hull(_exponent_points(obj, vorder), ambient_dim=len(vorder))


def newton_of_expr(
    expr: sp.Expr,
    vorder: tuple[sp.Symbol, ...] | None = None,
) -> list[tuple[int, ...]]:
    """Compatibility alias for :func:`newton_vertices` on SymPy expressions."""
    return newton_vertices(expr, vorder)


def minkowski_sum(
    A: list[tuple[int, ...]],
    B: list[tuple[int, ...]],
) -> list[tuple[int, ...]]:
    """Return the exact hull of pairwise sums of two lattice polytopes."""
    normalised_a, ambient_a = _normalise_points(A)
    normalised_b, ambient_b = _normalise_points(B)
    if not normalised_a or not normalised_b:
        return []
    if ambient_a != ambient_b:
        raise ValueError("Minkowski sum needs equal ambient dimension")
    summed = [
        tuple(a[index] + b[index] for index in range(ambient_a))
        for a, b in product(normalised_a, normalised_b)
    ]
    return _convex_hull(summed, ambient_dim=ambient_a)


def lattice_width(
    points: Iterable[Sequence[int]],
    direction: Sequence[int],
    *,
    ambient_dim: int | None = None,
) -> int:
    """Return the exact lattice width in a nonzero integral direction.

    For a finite lattice polytope ``P`` and integral covector ``u`` this is
    ``max_{x in P}<u,x> - min_{x in P}<u,x>``.  Vertices suffice because the
    objective is linear.  The empty polytope has no width and is rejected;
    no normalization or floating conversion is performed.
    """

    normalised, resolved_ambient = _normalise_points(points, ambient_dim)
    if not normalised:
        raise ValueError("the empty polytope has no lattice width")
    if isinstance(direction, (str, bytes)):
        raise TypeError("a lattice direction must be a coordinate sequence")
    try:
        exact_direction = tuple(_exact_integer(value) for value in direction)
    except TypeError as exc:
        raise TypeError("a lattice direction must be a coordinate sequence") from exc
    if len(exact_direction) != resolved_ambient:
        raise ValueError(
            "lattice direction dimension does not match the polytope ambient dimension"
        )
    if not any(exact_direction):
        raise ValueError("lattice width requires a nonzero direction")
    values = [
        sum(exact_direction[index] * point[index]
            for index in range(resolved_ambient))
        for point in normalised
    ]
    return int(max(values) - min(values))


def coordinate_lattice_widths(
    points: Iterable[Sequence[int]],
    *,
    ambient_dim: int | None = None,
) -> tuple[int, ...]:
    """Widths in the standard exponent-lattice coordinate directions."""

    normalised, resolved_ambient = _normalise_points(points, ambient_dim)
    if not normalised and resolved_ambient:
        raise ValueError("the empty polytope has no coordinate widths")
    if resolved_ambient == 0:
        if not normalised:
            raise ValueError("the empty polytope has no coordinate widths")
        return ()
    return tuple(
        lattice_width(
            normalised,
            tuple(1 if coordinate == index else 0
                  for coordinate in range(resolved_ambient)),
            ambient_dim=resolved_ambient,
        )
        for index in range(resolved_ambient)
    )


def minkowski_decomposition_vertices(
    summands: Sequence[Sequence[Sequence[int]]],
    *,
    ambient_dim: int,
) -> list[tuple[int, ...]]:
    """Evaluate a finite exact Minkowski decomposition by its vertex lists.

    The empty sum is the origin point in the declared ambient lattice.  An
    empty summand makes the whole Minkowski sum empty, exactly as for Newton
    polytopes of a product containing the zero polynomial.
    """

    ambient_dim = _exact_integer(ambient_dim)
    if ambient_dim < 0:
        raise ValueError("ambient_dim must be nonnegative")
    current: list[tuple[int, ...]] = [tuple(0 for _ in range(ambient_dim))]
    for raw_summand in summands:
        summand, resolved = _normalise_points(raw_summand, ambient_dim)
        if resolved != ambient_dim:  # pragma: no cover - normalization enforces this
            raise AssertionError("summand ambient dimension drift")
        if not summand:
            return []
        current = minkowski_sum(current, summand)
    return current


def decomposition_matches(
    target_vertices: Iterable[Sequence[int]],
    summands: Sequence[Sequence[Sequence[int]]],
    *,
    ambient_dim: int,
) -> bool:
    """Whether the displayed exact Minkowski summands reconstruct a target."""

    target, resolved = _normalise_points(target_vertices, ambient_dim)
    target_hull = _convex_hull(target, ambient_dim=resolved)
    rebuilt = minkowski_decomposition_vertices(summands, ambient_dim=resolved)
    return target_hull == rebuilt


def cube_vertices(n: int) -> tuple[tuple[int, ...], ...]:
    """The exact lattice vertices of the Newton cube ``[0,1]^n``."""

    n = _exact_integer(n)
    if n < 0:
        raise ValueError("cube dimension must be nonnegative")
    return tuple(product((0, 1), repeat=n))


def cube_segment_summands(
    n: int,
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    """The coordinate-segment decomposition ``[0,1]^n=sum_i[0,e_i]``."""

    n = _exact_integer(n)
    if n < 0:
        raise ValueError("cube dimension must be nonnegative")
    origin = tuple(0 for _ in range(n))
    return tuple(
        (
            origin,
            tuple(1 if coordinate == index else 0 for coordinate in range(n)),
        )
        for index in range(n)
    )


@dataclass(frozen=True)
class CubeNormalCone:
    """One cone of the exact normal fan of ``[0,1]^n``.

    ``face_state[i]`` is ``-1`` when coordinate ``i`` is fixed at zero,
    ``0`` when it is free, and ``+1`` when it is fixed at one.  We use the
    tropical *minimum* convention: the corresponding cone has ray ``+e_i``
    in the first case and ``-e_i`` in the last.  Free coordinates impose the
    equality ``w_i=0`` and contribute no ray.
    """

    face_state: tuple[int, ...]
    rays: tuple[tuple[int, ...], ...]
    face_dimension: int
    cone_dimension: int

    def verifies(self) -> bool:
        n = len(self.face_state)
        if (
            any(type(state) is not int or state not in (-1, 0, 1)
                for state in self.face_state)
            or type(self.face_dimension) is not int
            or type(self.cone_dimension) is not int
        ):
            return False
        expected_rays = tuple(
            tuple(
                (1 if state == -1 else -1) if coordinate == index else 0
                for coordinate in range(n)
            )
            for index, state in enumerate(self.face_state)
            if state != 0
        )
        return (
            self.rays == expected_rays
            and self.face_dimension == self.face_state.count(0)
            and self.cone_dimension == n - self.face_dimension
        )


def cube_normal_fan(n: int) -> tuple[CubeNormalCone, ...]:
    """All ``3^n`` cones of the exact normal fan of the Newton cube."""

    n = _exact_integer(n)
    if n < 0:
        raise ValueError("cube dimension must be nonnegative")
    cones = []
    for state in product((-1, 0, 1), repeat=n):
        rays = tuple(
            tuple(
                (1 if value == -1 else -1) if coordinate == index else 0
                for coordinate in range(n)
            )
            for index, value in enumerate(state)
            if value != 0
        )
        cones.append(
            CubeNormalCone(
                tuple(state),
                rays,
                tuple(state).count(0),
                n - tuple(state).count(0),
            )
        )
    return tuple(cones)


def _exact_rational(value) -> Fraction:
    """Convert an exact rational scalar to ``Fraction`` without floats."""

    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("tropical weights must be exact rational numbers")
    if isinstance(value, Fraction):
        return value
    if isinstance(value, Integral) or isinstance(value, sp.Integer):
        return Fraction(int(value), 1)
    if isinstance(value, sp.Rational):
        return Fraction(int(value.p), int(value.q))
    numerator = getattr(value, "numerator", None)
    denominator = getattr(value, "denominator", None)
    parent = getattr(value, "parent", None)
    try:
        parent_name = str(parent()) if callable(parent) else ""
    except Exception:  # pragma: no cover - defensive introspection
        parent_name = ""
    if parent_name in {"Integer Ring", "Rational Field"}:
        num = numerator() if callable(numerator) else numerator
        den = denominator() if callable(denominator) else denominator
        return Fraction(int(num), int(den))
    raise TypeError(
        "tropical weights must be exact rational numbers; "
        f"got {value!r} ({type(value).__name__})"
    )


@dataclass(frozen=True)
class ExactTropicalPolynomial:
    """A tropical polynomial with trivial coefficient valuation, exactly.

    Its terms are the exponent support of a nonzero ordinary polynomial and
    ``evaluate(w)=min_alpha <alpha,w>``.  Coefficient signs and magnitudes do
    not enter the trivial valuation, but zero coefficients have already been
    removed by :func:`support_points`.
    """

    variable_names: tuple[str, ...]
    support: tuple[tuple[int, ...], ...]

    def verifies(self) -> bool:
        try:
            return (
                type(self.variable_names) is tuple
                and len(set(self.variable_names)) == len(self.variable_names)
                and all(type(name) is str and name for name in self.variable_names)
                and type(self.support) is tuple
                and self.support == tuple(sorted(set(self.support)))
                and all(
                    type(point) is tuple
                    and len(point) == len(self.variable_names)
                    and all(type(value) is int and value >= 0 for value in point)
                    for point in self.support
                )
            )
        except (TypeError, ValueError):
            return False

    def evaluate(self, weights: Sequence) -> Fraction:
        if not self.verifies():
            raise ValueError("malformed exact tropical polynomial")
        if not self.support:
            raise ValueError("the zero polynomial has tropical value +infinity")
        exact_weights = tuple(_exact_rational(value) for value in weights)
        if len(exact_weights) != len(self.variable_names):
            raise ValueError("tropical weight dimension does not match the support")
        return min(
            sum(
                Fraction(exponent, 1) * exact_weights[index]
                for index, exponent in enumerate(point)
            )
            for point in self.support
        )

    def active_set(self, weights: Sequence) -> tuple[tuple[int, ...], ...]:
        value = self.evaluate(weights)
        exact_weights = tuple(_exact_rational(weight) for weight in weights)
        return tuple(
            point
            for point in self.support
            if sum(
                Fraction(exponent, 1) * exact_weights[index]
                for index, exponent in enumerate(point)
            )
            == value
        )


def exact_tropical_polynomial(
    obj,
    vorder: tuple[sp.Symbol, ...] | None = None,
) -> ExactTropicalPolynomial:
    """Build the exact trivial-valuation tropical polynomial of ``obj``."""

    if vorder is None:
        vorder = var_order(obj)
    vorder = _validate_variable_order(vorder)
    return ExactTropicalPolynomial(
        tuple(variable.name for variable in vorder),
        tuple(support_points(obj, vorder)),
    )


def check_minkowski_multiplication(K: ArithComplex, L: ArithComplex):
    """Verify eq. 35 in one unified exact exponent coordinate order.

    Returns ``(ok, product_vertices, minkowski_vertices, var_order)`` even in
    ambient dimension zero.  A nonzero constant has Newton polytope ``[()]``;
    the zero polynomial has the empty Newton polytope.
    """
    pK = K.value()
    pL = L.value()
    order = var_order(pK, pL)
    newton_k = newton_vertices(pK, order)
    newton_l = newton_vertices(pL, order)
    product_vertices = newton_vertices(sp.expand(pK * pL), order)
    minkowski_vertices = minkowski_sum(newton_k, newton_l)
    return (
        set(product_vertices) == set(minkowski_vertices),
        product_vertices,
        minkowski_vertices,
        order,
    )


def polytope_report(K: ArithComplex) -> dict:
    """Report support, vertices, and exact affine/ambient dimensions."""
    order = var_order(K)
    vertices = newton_vertices(K, order)
    points = support_points(K, order)
    affine_dim, ambient_dim = polytope_dimensions(
        vertices,
        ambient_dim=len(order),
    )
    return {
        "phi": str(K.value()),
        "var_order": [var.name for var in order],
        "support_size": len(points),
        "newton_vertices": vertices,
        "n_vertices": len(vertices),
        # ``dim`` was the historical field.  It now honestly reports affine
        # rather than exponent-coordinate dimension; named fields remove any
        # remaining ambiguity for consumers.
        "dim": affine_dim,
        "affine_dim": affine_dim,
        "ambient_dim": ambient_dim,
    }
