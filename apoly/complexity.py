"""Exact finite geometry/circuit complexity panel (Audit-3 Work 66).

There are two deliberately separate scopes.

``p_n = product_i (1+x_i)``
    The expanded signed-monomial support has coefficient ``l1=2^n`` while a
    concrete factored arithmetic DAG has ``2n-1`` operation nodes for ``n>0``.
    Its Newton polytope is the cube, displayed exactly as the sum of ``n``
    coordinate segments; its tropical polynomial and complete normal fan are
    computed without floating arithmetic.

Frozen Work-62 panel
    Every one of the 1,470 labelled presentations is measured on the complete
    preregistered ``n in {4,5}`` carrier census.  Pareto comparison is made
    only inside an exact ``Phi`` fibre.  Every Hasse matching on each boundary
    carrier is exhausted through :mod:`apoly.morse`, so the reported relative
    Morse minima are not the output of one greedy seed.

The APIs here compute finite classifications and concrete circuit upper
bounds.  They do not claim globally minimal arithmetic circuits, an efficient
minimal-geometry algorithm, or universal Morse/circuit inequalities.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, fields, is_dataclass
from itertools import combinations, permutations
from numbers import Integral
from typing import Iterable, Mapping, Sequence

import sympy as sp

from .ball_census import (
    BallCensus,
    FROZEN_WORK62_BOUNDS,
    FROZEN_WORK62_DIGEST,
    LabelledBallRecord,
    PhiKey,
    enumerate_ball_census,
)
from .circuit import (
    Circuit,
    Const,
    Op,
    Var,
    eval_circuit,
    explicit_copies,
    from_polynomial,
    size_report,
)
from .core import ArithComplex, make_vars
from .morse import (
    AcyclicMatchingCatalogue,
    MatchingProfile,
    cellular_boundary,
    enumerate_acyclic_matchings,
)
from .newton import (
    ExactTropicalPolynomial,
    coordinate_lattice_widths,
    cube_normal_fan,
    cube_segment_summands,
    cube_vertices,
    decomposition_matches,
    exact_tropical_polynomial,
    lattice_width,
    newton_vertices,
    support_points,
)


DECLARED_VERTEX_COUNTS = (4, 5)
PARETO_COORDINATES = (
    "total_faces",
    "vertices",
    "zero_scaffolding",
    "maximum_face_valence",
    "f0",
    "f1",
    "f2",
    "f3",
)


def _exact_payload_equal(left, right) -> bool:
    """Recursively compare certificate payloads without numeric coercion."""

    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact_payload_equal(getattr(left, field.name),
                                 getattr(right, field.name))
            for field in fields(left)
        )
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _exact_payload_equal(a, b) for a, b in zip(left, right)
        )
    return left == right


def _exact_nonnegative_integer(value, name: str) -> int:
    if isinstance(value, bool):
        raise TypeError(f"{name} must be an exact nonnegative integer")
    if isinstance(value, Integral) or isinstance(value, sp.Integer):
        result = int(value)
    else:
        parent = getattr(value, "parent", None)
        try:
            parent_name = str(parent()) if callable(parent) else ""
        except Exception:  # pragma: no cover - defensive introspection
            parent_name = ""
        if parent_name != "Integer Ring":
            raise TypeError(f"{name} must be an exact nonnegative integer")
        result = int(value)
    if result < 0:
        raise ValueError(f"{name} must be nonnegative")
    return result


def product_one_plus(
    n: int,
    *,
    names: Sequence[str] | None = None,
) -> tuple[sp.Expr, tuple[sp.Symbol, ...]]:
    """Return ``p_n=prod_i(1+x_i)`` and its literal coordinate order."""

    n = _exact_nonnegative_integer(n, "n")
    if names is None:
        variable_names = tuple(f"x{index}" for index in range(n))
    else:
        if (
            isinstance(names, (str, bytes))
            or not isinstance(names, Sequence)
            or len(names) != n
            or any(type(name) is not str or not name for name in names)
            or len(set(names)) != n
        ):
            raise ValueError("names must be distinct nonempty strings, one per variable")
        variable_names = tuple(names)
    variables = tuple(sp.Symbol(name, integer=True) for name in variable_names)
    expression: sp.Expr = sp.Integer(1)
    for variable in variables:
        expression *= 1 + variable
    return sp.expand(expression), variables


def coefficient_l1(expression: sp.Expr, variables: Sequence[sp.Symbol]) -> int:
    """Exact coefficient ``l1`` norm in a declared complete variable order."""

    if isinstance(expression, (bool, float)):
        raise TypeError("coefficient l1 requires an exact integer polynomial")
    variables = tuple(variables)
    if any(not isinstance(variable, sp.Symbol) for variable in variables):
        raise TypeError("coefficient coordinates must be SymPy symbols")
    if len(set(variables)) != len(variables):
        raise ValueError("coefficient coordinates contain a repeated symbol")
    if len({variable.name for variable in variables}) != len(variables):
        raise ValueError("coefficient coordinates contain ambiguous symbol names")
    expression = sp.expand(expression)
    if set(expression.free_symbols) - set(variables):
        raise ValueError("the coefficient order omits a polynomial variable")
    if expression == 0:
        return 0
    if not variables:
        if expression.is_Integer is not True:
            raise ValueError("the expression is not an integer polynomial")
        return abs(int(expression))
    try:
        polynomial = sp.Poly(expression, *variables, domain=sp.ZZ)
    except (sp.PolynomialError, TypeError, ValueError) as exc:
        raise ValueError("the expression is not an exact integer polynomial") from exc
    return sum(abs(int(coefficient)) for coefficient in polynomial.coeffs())


def factored_cube_dag(n: int) -> Circuit:
    """A concrete shared, binary, factored DAG for ``product_i(1+x_i)``.

    One constant-``1`` leaf is shared by all factor additions.  There are
    exactly ``n`` addition nodes and ``n-1`` multiplication nodes for ``n>0``.
    This is an explicit linear upper bound, not a circuit-minimality claim.
    """

    n = _exact_nonnegative_integer(n, "n")
    circuit = Circuit()
    one = circuit.add_node(Const(1))
    if n == 0:
        circuit.outputs = [one]
        return circuit
    factors = []
    for index in range(n):
        variable = circuit.add_node(Var(f"x{index}"))
        factors.append(circuit.add_node(Op("add", (one, variable))))
    output = factors[0]
    for factor in factors[1:]:
        output = circuit.add_node(Op("mul", (output, factor)))
    circuit.outputs = [output]
    return circuit


@dataclass(frozen=True)
class CircuitProfile:
    value: str
    operation_size: int
    total_nodes: int
    n_var: int
    n_const: int
    n_add: int
    n_mul: int
    n_copy: int
    depth: int
    sharing_excess: int
    maximum_fanout: int
    explicit_copy_operation_size: int


def circuit_profile(circuit: Circuit) -> CircuitProfile:
    """Exact reachable-node and fan-out data for one arithmetic DAG."""

    report = size_report(circuit)
    reachable = circuit.reachable()
    readers = circuit.readers()
    fanouts = tuple(
        sum(1 for reader in readers[node] if reader in reachable)
        for node in reachable
    )
    copied = explicit_copies(circuit)
    return CircuitProfile(
        str(sp.expand(eval_circuit(circuit))),
        report["size"],
        len(reachable),
        report["n_var"],
        report["n_const"],
        report["n_add"],
        report["n_mul"],
        report["n_copy"],
        report["depth"],
        sum(max(0, fanout - 1) for fanout in fanouts),
        max(fanouts, default=0),
        size_report(copied)["size"],
    )


@dataclass(frozen=True)
class CubeFamilyReport:
    """Exact support, geometry, tropical, fan, and circuit data for one ``n``."""

    n: int
    variable_names: tuple[str, ...]
    support: tuple[tuple[int, ...], ...]
    coefficient_l1: int
    newton_vertices: tuple[tuple[int, ...], ...]
    minkowski_summands: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    coordinate_widths: tuple[int, ...]
    normal_fan_cones: int
    maximal_normal_cones: int
    tropical_terms: int
    factorized_tropical_summands: int
    factored_circuit: CircuitProfile
    expanded_circuit: CircuitProfile

    @property
    def flat_active_face_lower_bound(self) -> int:
        return self.coefficient_l1

    def verifies(self) -> bool:
        if type(self) is not CubeFamilyReport:
            return False
        try:
            rebuilt = cube_family_report(self.n)
        except (ArithmeticError, AttributeError, TypeError, ValueError):
            return False
        return _exact_payload_equal(self, rebuilt)


def cube_family_report(n: int) -> CubeFamilyReport:
    """Compute the complete exact Work-66 data row for ``p_n``."""

    n = _exact_nonnegative_integer(n, "n")
    expression, variables = product_one_plus(n)
    support = tuple(support_points(expression, variables))
    expected_cube = cube_vertices(n)
    vertices = tuple(newton_vertices(expression, variables))
    summands = cube_segment_summands(n)
    if support != expected_cube or vertices != expected_cube:
        raise AssertionError("p_n support/Newton hull is not the exact Boolean cube")
    if not decomposition_matches(vertices, summands, ambient_dim=n):
        raise AssertionError("coordinate segments did not reconstruct the Newton cube")
    tropical = exact_tropical_polynomial(expression, variables)
    fan = cube_normal_fan(n)
    if not tropical.verifies() or not all(cone.verifies() for cone in fan):
        raise AssertionError("exact tropical polynomial or cube normal fan is malformed")
    factored = factored_cube_dag(n)
    expanded = from_polynomial(expression)
    if sp.expand(eval_circuit(factored) - expression) != 0:
        raise AssertionError("factored cube DAG does not evaluate to p_n")
    if sp.expand(eval_circuit(expanded) - expression) != 0:
        raise AssertionError("expanded cube circuit does not evaluate to p_n")
    return CubeFamilyReport(
        n,
        tuple(variable.name for variable in variables),
        support,
        coefficient_l1(expression, variables),
        vertices,
        summands,
        coordinate_lattice_widths(vertices, ambient_dim=n),
        len(fan),
        sum(cone.cone_dimension == n for cone in fan),
        len(tropical.support),
        n,
        circuit_profile(factored),
        circuit_profile(expanded),
    )


def cube_tropical_polynomial(n: int) -> ExactTropicalPolynomial:
    expression, variables = product_one_plus(n)
    return exact_tropical_polynomial(expression, variables)


def cube_tropical_factorized_value(weights: Sequence) -> object:
    """The exact factorized formula ``sum_i min(0,w_i)``."""

    # Reuse the exact rational validation/evaluation boundary rather than
    # importing a private scalar converter from ``apoly.newton``.
    n = len(weights)
    tropical = cube_tropical_polynomial(n)
    zero = tropical.evaluate(tuple(0 for _ in range(n)))
    return sum((min(zero, tropical.evaluate(
        tuple(weight if index == coordinate else 0
              for index in range(n))))
                for coordinate, weight in enumerate(weights)), zero)


def _boundary_triangles(
    tetrahedra: Sequence[Sequence[int]],
) -> tuple[tuple[int, int, int], ...]:
    incidence = Counter(
        tuple(sorted(face))
        for tetrahedron in tetrahedra
        for face in combinations(tetrahedron, 3)
    )
    return tuple(sorted(face for face, count in incidence.items() if count == 1))


def _carrier_cells(
    tetrahedra: Sequence[Sequence[int]],
) -> tuple[tuple[tuple[int, ...], ...], ...]:
    return tuple(
        tuple(sorted({
            tuple(sorted(cell))
            for tetrahedron in tetrahedra
            for cell in combinations(tetrahedron, dimension)
        }))
        for dimension in range(1, 5)
    )


@dataclass(frozen=True)
class GeometryMetrics:
    """Presentation-sensitive exact metrics for one labelled Work-62 ball.

    ``total_faces`` means all distinct two-dimensional simplices of the full
    carrier, including interior triangles.  ``maximum_face_valence`` is the
    maximum number of vertices on a two-face (three throughout this frozen
    simplicial panel).  ``maximum_vertex_valence`` is retained as a separate
    one-skeleton diagnostic but is not a Pareto coordinate. ``zero_scaffolding`` is
    the number of boundary triangles whose literal vertex product is zero;
    cancellation between two nonzero faces is not scaffolding.  ``cell_counts``
    is the full nonempty ``(f0,f1,f2,f3)`` vector.
    """

    canonical_key: object
    phi_key: PhiKey
    total_faces: int
    vertices: int
    zero_scaffolding: int
    maximum_face_valence: int
    maximum_vertex_valence: int
    cell_counts: tuple[int, int, int, int]
    total_cells: int
    boundary_faces: int
    active_boundary_faces: int

    @property
    def pareto_vector(self) -> tuple[int, ...]:
        return (
            self.total_faces,
            self.vertices,
            self.zero_scaffolding,
            self.maximum_face_valence,
            *self.cell_counts,
        )

    def verifies(self, record: LabelledBallRecord) -> bool:
        if type(self) is not GeometryMetrics:
            return False
        try:
            rebuilt = geometry_metrics(record)
        except (AssertionError, AttributeError, IndexError, KeyError,
                TypeError, ValueError):
            return False
        return _exact_payload_equal(self, rebuilt)


def geometry_metrics(record: LabelledBallRecord) -> GeometryMetrics:
    """Compute all declared carrier metrics directly from one frozen record."""

    if type(record) is not LabelledBallRecord:
        raise TypeError("a Work-62 LabelledBallRecord is required")
    cells = _carrier_cells(record.tetrahedra)
    cell_counts = tuple(len(dimension) for dimension in cells)
    if len(cell_counts) != 4:  # pragma: no cover - construction is fixed
        raise AssertionError("carrier f-vector does not have four dimensions")
    vertices, edges, faces, tetrahedra = cells
    degrees = Counter()
    for left, right in edges:
        degrees[left] += 1
        degrees[right] += 1
    boundary = _boundary_triangles(record.tetrahedra)
    zero_scaffolding = sum(
        any(record.label_tokens[vertex] == "0" for vertex in face)
        for face in boundary
    )
    if len(boundary) != record.boundary_triangle_count:
        raise AssertionError("Work-62 boundary count drift")
    return GeometryMetrics(
        record.canonical_key,
        record.phi_key,
        len(faces),
        len(vertices),
        zero_scaffolding,
        max((len(face) for face in faces), default=0),
        max(degrees.values(), default=0),
        cell_counts,  # type: ignore[arg-type]
        sum(cell_counts),
        len(boundary),
        len(boundary) - zero_scaffolding,
    )


def dominates(left: GeometryMetrics, right: GeometryMetrics) -> bool:
    """Strict Pareto dominance on the eight declared minimized coordinates."""

    if type(left) is not GeometryMetrics or type(right) is not GeometryMetrics:
        raise TypeError("dominance is defined on GeometryMetrics")
    left_vector = left.pareto_vector
    right_vector = right.pareto_vector
    return (
        all(a <= b for a, b in zip(left_vector, right_vector))
        and any(a < b for a, b in zip(left_vector, right_vector))
    )


@dataclass(frozen=True)
class ParetoClass:
    phi_key: PhiKey
    vector: tuple[int, ...]
    member_keys: tuple[object, ...]


def pareto_classes(metrics: Sequence[GeometryMetrics]) -> tuple[ParetoClass, ...]:
    """Exact nondominated metric classes inside one semantic fibre."""

    metrics = tuple(metrics)
    if not metrics:
        return ()
    if any(type(metric) is not GeometryMetrics for metric in metrics):
        raise TypeError("Pareto input must contain only GeometryMetrics")
    phi_key = metrics[0].phi_key
    if any(metric.phi_key != phi_key for metric in metrics):
        raise ValueError("Pareto comparison is only defined inside one Phi fibre")
    by_vector: dict[tuple[int, ...], list[object]] = {}
    for metric in metrics:
        by_vector.setdefault(metric.pareto_vector, []).append(metric.canonical_key)
    vectors = tuple(sorted(by_vector))
    frontier = tuple(
        vector
        for vector in vectors
        if not any(
            other != vector
            and all(left <= right for left, right in zip(other, vector))
            and any(left < right for left, right in zip(other, vector))
            for other in vectors
        )
    )
    return tuple(
        ParetoClass(
            phi_key,
            vector,
            tuple(sorted(by_vector[vector])),
        )
        for vector in frontier
    )


@dataclass(frozen=True)
class FrozenParetoPanel:
    census_digest: str
    declared_vertex_counts: tuple[int, ...]
    metrics: tuple[GeometryMetrics, ...]
    fiber_frontiers: tuple[tuple[PhiKey, tuple[ParetoClass, ...]], ...]
    vertex_slice_frontiers: tuple[
        tuple[tuple[int, PhiKey], tuple[ParetoClass, ...]], ...
    ]

    @property
    def phi_fibers(self) -> int:
        return len(self.fiber_frontiers)

    @property
    def frontier_metric_classes(self) -> int:
        return sum(len(frontier) for _, frontier in self.fiber_frontiers)

    @property
    def frontier_presentations(self) -> int:
        return sum(
            len(metric_class.member_keys)
            for _, frontier in self.fiber_frontiers
            for metric_class in frontier
        )

    def verifies(self, census: BallCensus | None = None) -> bool:
        """Replay the complete frozen geometry and every Pareto frontier."""

        if type(self) is not FrozenParetoPanel:
            return False
        try:
            rebuilt = build_frozen_pareto_panel(census)
        except (AssertionError, AttributeError, IndexError, KeyError,
                LookupError, TypeError, ValueError):
            return False
        return _exact_payload_equal(self, rebuilt)


def build_frozen_pareto_panel(
    census: BallCensus | None = None,
) -> FrozenParetoPanel:
    """Classify every frozen Work-62 presentation and every ``n`` slice."""

    if census is None:
        census = enumerate_ball_census(freeze_for_work63=True)
    if (
        type(census) is not BallCensus
        or census.bounds != FROZEN_WORK62_BOUNDS
        or census.canonical_digest != FROZEN_WORK62_DIGEST
        or not census.is_frozen_work62_universe()
    ):
        raise ValueError("Work 66 requires the complete frozen Work-62 universe")
    metrics = tuple(geometry_metrics(record) for record in census.records)
    if tuple(sorted({metric.vertices for metric in metrics})) != DECLARED_VERTEX_COUNTS:
        raise AssertionError("the declared n={4,5} panel changed")
    fibers: dict[PhiKey, list[GeometryMetrics]] = {}
    slices: dict[tuple[int, PhiKey], list[GeometryMetrics]] = {}
    for metric in metrics:
        fibers.setdefault(metric.phi_key, []).append(metric)
        slices.setdefault((metric.vertices, metric.phi_key), []).append(metric)
    fiber_frontiers = tuple(
        (phi_key, pareto_classes(values))
        for phi_key, values in sorted(fibers.items(), key=lambda item: item[0])
    )
    slice_frontiers = tuple(
        (key, pareto_classes(values))
        for key, values in sorted(slices.items(), key=lambda item: item[0])
    )
    return FrozenParetoPanel(
        census.canonical_digest,
        DECLARED_VERTEX_COUNTS,
        metrics,
        fiber_frontiers,
        slice_frontiers,
    )


def _phi_key_verifies(phi_key: PhiKey) -> bool:
    return (
        type(phi_key) is tuple
        and all(
            type(term) is tuple
            and len(term) == 2
            and type(term[0]) is tuple
            and len(term[0]) == 2
            and all(type(exponent) is int and exponent >= 0
                    for exponent in term[0])
            and type(term[1]) is int
            and term[1] != 0
            for term in phi_key
        )
        and len({term[0] for term in phi_key}) == len(phi_key)
        and phi_key == tuple(
            sorted(phi_key, key=lambda term: term[0], reverse=True)
        )
    )


def phi_key_expression(phi_key: PhiKey) -> sp.Expr:
    if not _phi_key_verifies(phi_key):
        raise ValueError("malformed sparse Phi key")
    a, b = make_vars(("a", "b"))
    return sp.expand(sum(
        sp.Integer(coefficient) * a ** exponents[0] * b ** exponents[1]
        for exponents, coefficient in phi_key
    ))


def shared_polynomial_dag(phi_key: PhiKey) -> Circuit:
    """Canonical two-variable DAG sharing variables, powers, and constants.

    This is a reproducible common-subexpression-eliminated presentation and a
    circuit upper bound for the finite panel.  It is not asserted minimal.
    """

    if not _phi_key_verifies(phi_key):
        raise ValueError("malformed sparse Phi key")
    circuit = Circuit()
    if not phi_key:
        circuit.outputs = [circuit.add_node(Const(0))]
        return circuit
    max_exponents = tuple(max(term[0][index] for term in phi_key)
                          for index in range(2))
    variable_nodes: dict[int, int] = {}
    powers: dict[tuple[int, int], int] = {}
    for index, maximum in enumerate(max_exponents):
        if maximum == 0:
            continue
        variable = circuit.add_node(Var(("a", "b")[index]))
        variable_nodes[index] = variable
        powers[(index, 1)] = variable
        for exponent in range(2, maximum + 1):
            powers[(index, exponent)] = circuit.add_node(
                Op("mul", (powers[(index, exponent - 1)], variable))
            )
    constants: dict[int, int] = {}

    def constant(value: int) -> int:
        if value not in constants:
            constants[value] = circuit.add_node(Const(value))
        return constants[value]

    terms = []
    for exponents, coefficient in phi_key:
        factors = [
            powers[(index, exponent)]
            for index, exponent in enumerate(exponents)
            if exponent
        ]
        if not factors:
            term = constant(coefficient)
        elif coefficient == 1 and len(factors) == 1:
            term = factors[0]
        else:
            if coefficient != 1:
                factors.insert(0, constant(coefficient))
            term = factors[0] if len(factors) == 1 else circuit.add_node(
                Op("mul", tuple(factors))
            )
        terms.append(term)
    output = terms[0] if len(terms) == 1 else circuit.add_node(Op("add", tuple(terms)))
    circuit.outputs = [output]
    if sp.expand(eval_circuit(circuit) - phi_key_expression(phi_key)) != 0:
        raise AssertionError("shared polynomial DAG evaluation drift")
    return circuit


def _surface_boundary(record: LabelledBallRecord):
    a, b = make_vars(("a", "b"))
    values = {"-1": -1, "0": 0, "1": 1, "a": a, "b": b}
    boundary = _boundary_triangles(record.tetrahedra)
    complex_ = ArithComplex(
        labels={index: values[token]
                for index, token in enumerate(record.label_tokens)},
        boundary=list(boundary),
        name="frozen Work-62 boundary for exhaustive Work-66 Morse census",
    )
    return cellular_boundary(complex_), boundary


def _active_face_indices(
    record: LabelledBallRecord,
    boundary: Sequence[Sequence[int]],
) -> tuple[int, ...]:
    return tuple(
        index
        for index, face in enumerate(boundary)
        if all(record.label_tokens[vertex] != "0" for vertex in face)
    )


def _carrier_vertex_isomorphism(
    source: Sequence[Sequence[int]],
    target: Sequence[Sequence[int]],
) -> Mapping[int, int]:
    """Exhibit a vertex permutation between two small Work-62 carriers."""

    source_tetrahedra = tuple(sorted(tuple(sorted(tet)) for tet in source))
    target_tetrahedra = tuple(sorted(tuple(sorted(tet)) for tet in target))
    source_vertices = tuple(sorted({vertex for tet in source_tetrahedra for vertex in tet}))
    target_vertices = tuple(sorted({vertex for tet in target_tetrahedra for vertex in tet}))
    if len(source_vertices) != len(target_vertices):
        raise ValueError("carrier presentations have different vertex counts")
    for target_order in permutations(target_vertices):
        mapping = dict(zip(source_vertices, target_order))
        image = tuple(sorted(
            tuple(sorted(mapping[vertex] for vertex in tetrahedron))
            for tetrahedron in source_tetrahedra
        ))
        if image == target_tetrahedra:
            return mapping
    raise ValueError("carrier presentations are not combinatorially isomorphic")


def _transported_active_face_indices(
    record: LabelledBallRecord,
    target_tetrahedra: Sequence[Sequence[int]],
    target_boundary: Sequence[Sequence[int]],
) -> tuple[int, ...]:
    mapping = _carrier_vertex_isomorphism(record.tetrahedra, target_tetrahedra)
    target_index = {
        tuple(sorted(face)): index for index, face in enumerate(target_boundary)
    }
    active = []
    for face in _boundary_triangles(record.tetrahedra):
        if all(record.label_tokens[vertex] != "0" for vertex in face):
            image = tuple(sorted(mapping[vertex] for vertex in face))
            active.append(target_index[image])
    return tuple(sorted(active))


@dataclass(frozen=True)
class MorseCircuitComparison:
    canonical_key: object
    phi_key: PhiKey
    vertices: int
    tetrahedra: int
    boundary_cell_counts: tuple[int, int, int]
    active_faces: int
    unrestricted_enumerated_matchings: int
    unrestricted_acyclic_matchings: int
    relative_enumerated_matchings: int
    relative_acyclic_matchings: int
    minimum_relative_critical_cells: int
    relative_critical_vectors: tuple[tuple[int, int, int], ...]
    minimum_relative_critical_faces: int
    minimum_relative_decorated_faces: int
    minimum_transferred_decorated_faces: int
    shared_circuit_operations: int
    shared_circuit_nodes: int
    shared_circuit_excess_fanout: int
    shared_explicit_copy_operations: int


@dataclass(frozen=True)
class MorseCircuitPanel:
    census_digest: str
    comparisons: tuple[MorseCircuitComparison, ...]
    catalogue_summaries: tuple[
        tuple[object, tuple[int, int, int], int, int, int], ...
    ]

    def verifies(self, census: BallCensus | None = None) -> bool:
        """Replay all four catalogues and every frozen labelled comparison."""

        if type(self) is not MorseCircuitPanel:
            return False
        try:
            rebuilt = build_morse_circuit_panel(census, enumeration_order="reverse")
        except (AssertionError, AttributeError, IndexError, KeyError,
                LookupError, TypeError, ValueError):
            return False
        return _exact_payload_equal(self, rebuilt)


def build_morse_circuit_panel(
    census: BallCensus | None = None,
    *,
    enumeration_order: str = "lex",
) -> MorseCircuitPanel:
    """Exhaust acyclic matchings and compare finite Morse/circuit measures."""

    if census is None:
        census = enumerate_ball_census(freeze_for_work63=True)
    if (
        type(census) is not BallCensus
        or census.bounds != FROZEN_WORK62_BOUNDS
        or census.canonical_digest != FROZEN_WORK62_DIGEST
        or not census.is_frozen_work62_universe()
    ):
        raise ValueError("Work 66 requires the complete frozen Work-62 universe")
    carrier_data: dict[int, tuple[object, tuple, object,
                                  AcyclicMatchingCatalogue, MatchingProfile]] = {}
    for carrier in census.carriers:
        sample = next(record for record in census.records
                      if record.tetrahedra == carrier.tetrahedra)
        cb, boundary = _surface_boundary(sample)
        catalogue = enumerate_acyclic_matchings(cb, order=enumeration_order)
        if not catalogue.verifies(cb):
            raise AssertionError("an exhaustive matching catalogue failed replay")
        unrestricted = catalogue._profile_from_verified_catalogue(cb)
        if (
            unrestricted.minimum_total_critical_cells != 2
            or unrestricted.minimum_critical_faces != 1
        ):
            raise AssertionError("a frozen S2 boundary lacks a perfect Morse vector")
        carrier_data[carrier.tetrahedron_count] = (
            cb, boundary, carrier.tetrahedra, catalogue, unrestricted
        )

    profile_cache: dict[tuple[object, tuple[int, ...]], MatchingProfile] = {}
    circuit_cache: dict[PhiKey, CircuitProfile] = {}
    comparisons = []
    for record in census.records:
        cb, boundary, representative, catalogue, unrestricted = carrier_data[
            record.tetrahedron_count
        ]
        active = _transported_active_face_indices(
            record, representative, boundary
        )
        cache_key = (record.tetrahedron_count, active)
        if cache_key not in profile_cache:
            profile_cache[cache_key] = catalogue._profile_from_verified_catalogue(
                cb, freeze_faces=active
            )
        relative = profile_cache[cache_key]
        if record.phi_key not in circuit_cache:
            circuit_cache[record.phi_key] = circuit_profile(
                shared_polynomial_dag(record.phi_key)
            )
        circuit = circuit_cache[record.phi_key]
        # Under relative reduction every active face is frozen and remains
        # nonzero-decorated.  Under unrestricted transfer a perfect S2 Morse
        # vector leaves one 2-cell carrying the whole Phi; it is nonzero iff
        # the sparse Phi key is nonempty.
        comparisons.append(MorseCircuitComparison(
            record.canonical_key,
            record.phi_key,
            record.vertices,
            record.tetrahedron_count,
            catalogue.cell_counts,
            len(active),
            unrestricted.enumerated_matchings,
            len(catalogue.acyclic_masks),
            relative.enumerated_matchings,
            relative.acyclic_matchings,
            relative.minimum_total_critical_cells,
            relative.critical_vectors_at_minimum_total,
            relative.minimum_critical_faces,
            len(active),
            0 if not record.phi_key else 1,
            circuit.operation_size,
            circuit.total_nodes,
            circuit.sharing_excess,
            circuit.explicit_copy_operation_size,
        ))
    summaries = tuple(
        (
            tetrahedra,
            catalogue.cell_counts,
            catalogue.enumerated_matchings,
            len(catalogue.acyclic_masks),
            catalogue.cyclic_matchings,
        )
        for tetrahedron_count, (_, _, representative, catalogue, _) in sorted(
            carrier_data.items()
        )
        for tetrahedra in (representative,)
    )
    return MorseCircuitPanel(
        census.canonical_digest,
        tuple(comparisons),
        summaries,
    )


def failed_bound_counterexamples(
    panel: MorseCircuitPanel,
) -> Mapping[str, MorseCircuitComparison]:
    """Retain literal witnesses against both naive total-critical bounds."""

    if type(panel) is not MorseCircuitPanel:
        raise TypeError("a MorseCircuitPanel is required")
    lower_failure = next(
        comparison
        for comparison in panel.comparisons
        if comparison.minimum_relative_critical_cells
        < comparison.shared_circuit_operations
    )
    upper_failure = next(
        comparison
        for comparison in panel.comparisons
        if comparison.minimum_relative_critical_cells
        > comparison.shared_circuit_operations
    )
    decorated_lower_failure = next(
        comparison
        for comparison in panel.comparisons
        if comparison.minimum_transferred_decorated_faces
        < comparison.shared_circuit_operations
    )
    decorated_upper_failure = next(
        comparison
        for comparison in panel.comparisons
        if comparison.minimum_relative_decorated_faces
        > comparison.shared_circuit_operations
    )
    return {
        "relative-critical >= shared-circuit": lower_failure,
        "relative-critical <= shared-circuit": upper_failure,
        "transferred-decorated >= shared-circuit": decorated_lower_failure,
        "relative-decorated <= shared-circuit": decorated_upper_failure,
    }


def alternative_carrier_presentations(
    panel: FrozenParetoPanel,
) -> tuple[GeometryMetrics, GeometryMetrics]:
    """One equal-``Phi`` pair on different Work-62 carrier presentations."""

    by_phi: dict[PhiKey, list[GeometryMetrics]] = {}
    for metric in panel.metrics:
        by_phi.setdefault(metric.phi_key, []).append(metric)
    for values in by_phi.values():
        for left, right in combinations(values, 2):
            if (
                left.cell_counts != right.cell_counts
                and left.canonical_key[1] != right.canonical_key[1]
            ):
                return left, right
    raise LookupError("no alternative carrier presentation in the frozen panel")


__all__ = [
    "DECLARED_VERTEX_COUNTS",
    "PARETO_COORDINATES",
    "product_one_plus",
    "coefficient_l1",
    "factored_cube_dag",
    "CircuitProfile",
    "circuit_profile",
    "CubeFamilyReport",
    "cube_family_report",
    "cube_tropical_polynomial",
    "cube_tropical_factorized_value",
    "GeometryMetrics",
    "geometry_metrics",
    "dominates",
    "ParetoClass",
    "pareto_classes",
    "FrozenParetoPanel",
    "build_frozen_pareto_panel",
    "phi_key_expression",
    "shared_polynomial_dag",
    "MorseCircuitComparison",
    "MorseCircuitPanel",
    "build_morse_circuit_panel",
    "failed_bound_counterexamples",
    "alternative_carrier_presentations",
]
