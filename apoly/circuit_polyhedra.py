"""Subtraction-free circuit Newton polytopes, explicit EFs, and PIT scope.

This Sage-only Work-74 module keeps three statements separate.

* A positive binary arithmetic circuit has exact recursive Newton semantics:
  multiplication is Minkowski sum and addition is convex hull.  Zero,
  negative constants, negation, and any other cancellation-capable syntax are
  rejected by this layer.
* The two polytope operations have literal extended formulations.  The fixed
  size convention counts inequalities and excludes equations.  The supplied
  recursive construction unrolls fanout, so its size is twice the number of
  ADD *occurrences* in that unrolling.  This is an upper bound for that
  construction, not a lower bound and not evidence that a shared formulation
  cannot be smaller.
* Polynomial identity and scalar semantic-kernel equality are definitionally
  interreducible.  Connectivity under geometric moves is only conditionally
  equivalent, requiring a typed polynomial-size, sound, kernel-complete
  geometric encoding which the current project does not supply.

The equality ``xc([0,1]^n)=2n`` is imported from the pinned FKPT source via
slack-matrix nonnegative rank.  No projected-facet lower-bound argument is
used or accepted.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from numbers import Integral
from typing import Iterable, Mapping, Sequence

import sympy as sp
from sage.all import Polyhedron, QQ

from .circuit import (
    Circuit,
    Const,
    Op,
    Var,
    add,
    const,
    eval_circuit,
    explicit_copies,
    mul,
    neg,
    size_report,
    var,
)
from .complexity import factored_cube_dag, product_one_plus
from .detour_dictionary import source_manifest
from .newton import cube_vertices, minkowski_sum, newton_vertices, support_points
from .uapoly import (
    FiniteGeometricMove,
    FiniteGeometricPresentation,
    certify_finite_geometric_quotient,
)


FKPT_SOURCE_ID = "fkpt-extended-formulations-v2"
INEQUALITY_ONLY_CONVENTION = (
    "extension size is the number of inequalities; equations are excluded"
)
PIT_DEFINITION = "does one typed integer arithmetic circuit evaluate to zero?"
SCALAR_KERNEL_DEFINITION = (
    "do two typed circuits have equal exact integer-polynomial evaluation?"
)
CONNECTIVITY_DEFINITION = (
    "are two typed geometric objects connected by a declared move family?"
)


def _exact_nonnegative(value: object, role: str) -> int:
    if isinstance(value, bool):
        raise TypeError(f"{role} must be an exact nonnegative integer")
    if isinstance(value, Integral) or isinstance(value, sp.Integer):
        result = int(value)
    else:
        parent = getattr(value, "parent", None)
        try:
            parent_name = str(parent()) if callable(parent) else ""
        except Exception:  # pragma: no cover - defensive introspection
            parent_name = ""
        if parent_name != "Integer Ring":
            raise TypeError(f"{role} must be an exact nonnegative integer")
        result = int(value)
    if result < 0:
        raise ValueError(f"{role} must be nonnegative")
    return result


def _exact_fraction(value: object, role: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError(f"{role} must be an exact rational")
    if isinstance(value, Fraction):
        return value
    if isinstance(value, Integral) or isinstance(value, sp.Integer):
        return Fraction(int(value), 1)
    if isinstance(value, sp.Rational):
        return Fraction(int(value.p), int(value.q))
    parent = getattr(value, "parent", None)
    try:
        parent_name = str(parent()) if callable(parent) else ""
    except Exception:  # pragma: no cover - defensive introspection
        parent_name = ""
    if parent_name in {"Integer Ring", "Rational Field"}:
        numerator = value.numerator() if callable(value.numerator) \
            else value.numerator
        denominator = value.denominator() if callable(value.denominator) \
            else value.denominator
        return Fraction(int(numerator), int(denominator))
    raise TypeError(f"{role} must be an exact rational")


def _text_tuple(values: object, role: str, *, allow_empty: bool = True) \
        -> tuple[str, ...]:
    if type(values) is not tuple:
        raise TypeError(f"{role} must be an immutable tuple")
    if not allow_empty and not values:
        raise ValueError(f"{role} must be nonempty")
    if any(type(value) is not str or not value or value.strip() != value
           for value in values):
        raise ValueError(f"{role} entries must be nonempty stripped strings")
    if len(set(values)) != len(values):
        raise ValueError(f"{role} entries must be unique")
    return values


def _variable_order(variable_names: Sequence[str]) -> tuple[str, ...]:
    if isinstance(variable_names, (str, bytes)):
        raise TypeError("variable_names must be a coordinate sequence")
    names = tuple(variable_names)
    _text_tuple(names, "variable names")
    return names


def _circuit_reachable(circuit: Circuit, *, monotone: bool,
                       variable_names: tuple[str, ...]) -> tuple[int, ...]:
    """Validate one-output binary syntax and return its reachable node ids."""

    if not isinstance(circuit, Circuit):
        raise TypeError("a typed arithmetic Circuit is required")
    if len(circuit.outputs) != 1 or type(circuit.outputs[0]) is not int:
        raise ValueError("the circuit must have exactly one integer output id")
    variable_set = set(variable_names)
    states: dict[int, int] = {}
    reached: set[int] = set()

    def visit(node_id: int) -> None:
        if type(node_id) is not int or node_id not in circuit.nodes:
            raise ValueError("an operation references an undeclared node")
        state = states.get(node_id, 0)
        if state == 1:
            raise ValueError("the circuit contains a directed cycle")
        if state == 2:
            return
        states[node_id] = 1
        node = circuit.nodes[node_id]
        if isinstance(node, Var):
            if type(node.name) is not str or node.name not in variable_set:
                raise ValueError("a variable leaf is absent from variable_names")
        elif isinstance(node, Const):
            if type(node.value) is not int:
                raise TypeError("circuit constants must be exact Python integers")
            if monotone and node.value <= 0:
                raise ValueError(
                    "positive Newton semantics rejects zero/negative constants"
                )
        elif isinstance(node, Op):
            if node.op in ("add", "mul"):
                if type(node.args) is not tuple or len(node.args) != 2:
                    raise ValueError("the typed circuit uses binary ADD/MUL only")
            elif not monotone and node.op == "neg":
                if type(node.args) is not tuple or len(node.args) != 1:
                    raise ValueError("NEG must have exactly one input")
            else:
                raise ValueError(
                    "unsupported operation in the declared circuit syntax"
                )
            for child in node.args:
                if type(child) is not int or child >= node_id:
                    raise ValueError(
                        "node references must be topologically earlier integers"
                    )
                visit(child)
        else:
            raise TypeError("circuit nodes must be Var, Const, or Op")
        states[node_id] = 2
        reached.add(node_id)

    visit(circuit.outputs[0])
    return tuple(sorted(reached))


def validate_monotone_circuit(
    circuit: Circuit, variable_names: Sequence[str]
) -> tuple[int, ...]:
    """Validate the positive, cancellation-free Work-74 circuit syntax."""

    names = _variable_order(variable_names)
    reached = _circuit_reachable(
        circuit, monotone=True, variable_names=names
    )
    evaluated = eval_circuit(circuit)
    if names:
        coefficients = sp.Poly(
            evaluated,
            *(sp.Symbol(name, integer=True) for name in names),
            domain=sp.ZZ,
        ).coeffs()
    else:
        if evaluated.is_Integer is not True:
            raise ValueError("zero-input positive circuit must be an integer")
        coefficients = (evaluated,)
    if any(coefficient <= 0 for coefficient in coefficients):
        raise ArithmeticError("positive syntax produced a nonpositive coefficient")
    return reached


def validate_pit_circuit(
    circuit: Circuit, variable_names: Sequence[str]
) -> tuple[int, ...]:
    """Validate the separate integer ADD/MUL/NEG syntax used for PIT.

    This is a structural linear-time pass.  It deliberately does not expand
    the represented polynomial; exact evaluation belongs to the bounded
    verifier, not to the reduction map.
    """

    names = _variable_order(variable_names)
    return _circuit_reachable(
        circuit, monotone=False, variable_names=names
    )


def _hull_vertices(points: Iterable[Sequence[int]], ambient_dim: int) \
        -> tuple[tuple[int, ...], ...]:
    normalized = tuple(sorted(set(tuple(int(value) for value in point)
                                  for point in points)))
    if any(len(point) != ambient_dim for point in normalized):
        raise ValueError("Newton point has the wrong ambient dimension")
    if not normalized:
        raise ValueError("positive circuits never have an empty Newton polytope")
    if len(normalized) == 1:
        return normalized
    polyhedron = Polyhedron(
        vertices=list(normalized), ambient_dim=ambient_dim, base_ring=QQ
    )
    vertices = []
    for vertex in polyhedron.vertex_generator():
        coordinates = []
        for coordinate in vertex.vector():
            if coordinate.denominator() != 1:
                raise ArithmeticError("integral hull acquired a fractional vertex")
            coordinates.append(int(coordinate))
        vertices.append(tuple(coordinates))
    return tuple(sorted(vertices))


@dataclass(frozen=True)
class NewtonCircuitCertificate:
    """Exact nodewise recursive Newton semantics for one positive circuit."""

    circuit: Circuit
    variable_names: tuple[str, ...]
    reachable_nodes: tuple[int, ...]
    node_vertices: tuple[tuple[int, tuple[tuple[int, ...], ...]], ...]
    output_vertices: tuple[tuple[int, ...], ...]
    evaluator_vertices: tuple[tuple[int, ...], ...]
    add_nodes: int
    mul_nodes: int

    def verify(self) -> bool:
        try:
            replay = certify_newton_semantics(self.circuit, self.variable_names)
        except (ArithmeticError, TypeError, ValueError):
            return False
        return (
            self.variable_names == replay.variable_names
            and self.reachable_nodes == replay.reachable_nodes
            and self.node_vertices == replay.node_vertices
            and self.output_vertices == replay.output_vertices
            and self.evaluator_vertices == replay.evaluator_vertices
            and self.add_nodes == replay.add_nodes
            and self.mul_nodes == replay.mul_nodes
        )


def certify_newton_semantics(
    circuit: Circuit, variable_names: Sequence[str]
) -> NewtonCircuitCertificate:
    """Replay ``NP(MUL)=+`` and ``NP(ADD)=conv`` at every reachable gate."""

    names = _variable_order(variable_names)
    reached = validate_monotone_circuit(circuit, names)
    variable_index = {name: index for index, name in enumerate(names)}
    vertices: dict[int, tuple[tuple[int, ...], ...]] = {}
    add_nodes = 0
    mul_nodes = 0
    for node_id in reached:
        node = circuit.nodes[node_id]
        if isinstance(node, Const):
            value = (0,) * len(names)
            vertices[node_id] = (value,)
        elif isinstance(node, Var):
            value = tuple(
                1 if index == variable_index[node.name] else 0
                for index in range(len(names))
            )
            vertices[node_id] = (value,)
        elif node.op == "add":
            add_nodes += 1
            vertices[node_id] = _hull_vertices(
                vertices[node.args[0]] + vertices[node.args[1]], len(names)
            )
        elif node.op == "mul":
            mul_nodes += 1
            vertices[node_id] = tuple(minkowski_sum(
                list(vertices[node.args[0]]), list(vertices[node.args[1]])
            ))
        else:  # pragma: no cover - validator excludes this branch
            raise AssertionError("unreachable monotone operation branch")
    output = vertices[circuit.outputs[0]]
    symbols = tuple(sp.Symbol(name, integer=True) for name in names)
    evaluator = tuple(newton_vertices(eval_circuit(circuit), symbols))
    if output != evaluator:
        raise ArithmeticError("recursive and evaluator Newton polytopes differ")
    return NewtonCircuitCertificate(
        circuit,
        names,
        reached,
        tuple((node_id, vertices[node_id]) for node_id in reached),
        output,
        evaluator,
        add_nodes,
        mul_nodes,
    )


@dataclass(frozen=True, order=True)
class LinearRelation:
    """One named exact affine relation ``sum a_i z_i <=/= rhs``."""

    name: str
    coefficients: tuple[tuple[str, Fraction], ...]
    rhs: Fraction

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name \
                or self.name.strip() != self.name:
            raise ValueError("relation names must be nonempty and stripped")
        if type(self.coefficients) is not tuple:
            raise TypeError("relation coefficients must be an immutable tuple")
        normalized = tuple(
            (variable, _exact_fraction(coefficient, "relation coefficient"))
            for variable, coefficient in self.coefficients
        )
        if any(type(variable) is not str or not variable
               for variable, _ in normalized):
            raise ValueError("relation variable names must be nonempty strings")
        if tuple(sorted(normalized)) != normalized:
            raise ValueError("relation coefficients must be sorted by variable")
        if len({variable for variable, _ in normalized}) != len(normalized):
            raise ValueError("a relation repeats a variable")
        if any(coefficient == 0 for _, coefficient in normalized):
            raise ValueError("zero relation coefficients must be omitted")
        object.__setattr__(self, "coefficients", normalized)
        object.__setattr__(self, "rhs", _exact_fraction(self.rhs, "relation rhs"))

    def renamed(self, prefix: str) -> "LinearRelation":
        return LinearRelation(
            f"{prefix}.{self.name}",
            tuple((f"{prefix}.{variable}", coefficient)
                  for variable, coefficient in self.coefficients),
            self.rhs,
        )


def relation(name: str, terms: Mapping[str, object], rhs: object = 0) \
        -> LinearRelation:
    normalized = tuple(sorted(
        (variable, coefficient)
        for variable, raw in terms.items()
        if (coefficient := _exact_fraction(raw, "relation coefficient")) != 0
    ))
    return LinearRelation(name, normalized, _exact_fraction(rhs, "relation rhs"))


@dataclass(frozen=True)
class ConstraintCountConvention:
    name: str
    count_equations: bool

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise ValueError("count convention needs a name")
        if type(self.count_equations) is not bool:
            raise TypeError("count_equations must be Boolean")


FKPT_COUNT_CONVENTION = ConstraintCountConvention(
    INEQUALITY_ONLY_CONVENTION, False
)
ALL_CONSTRAINTS_CONTROL = ConstraintCountConvention(
    "control convention counting equations as constraints", True
)


@dataclass(frozen=True)
class ExtendedFormulation:
    """Literal rational H-form and a coordinate projection."""

    name: str
    ambient_dim: int
    variables: tuple[str, ...]
    projected_variables: tuple[str, ...]
    inequalities: tuple[LinearRelation, ...]
    equations: tuple[LinearRelation, ...]
    construction: str

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise ValueError("an extended formulation needs a name")
        ambient = _exact_nonnegative(self.ambient_dim, "projected ambient dimension")
        variables = _text_tuple(self.variables, "EF variables")
        projected = _text_tuple(self.projected_variables, "projected variables")
        if len(projected) != ambient or not set(projected) <= set(variables):
            raise ValueError("projected variables must be declared in ambient order")
        if type(self.inequalities) is not tuple or type(self.equations) is not tuple:
            raise TypeError("EF relation families must be immutable tuples")
        if any(not isinstance(item, LinearRelation)
               for item in self.inequalities + self.equations):
            raise TypeError("EF constraints must be typed LinearRelation values")
        relation_names = tuple(
            item.name for item in self.inequalities + self.equations
        )
        if len(set(relation_names)) != len(relation_names):
            raise ValueError("EF relation names must be unique")
        variable_set = set(variables)
        if any(variable not in variable_set
               for item in self.inequalities + self.equations
               for variable, _ in item.coefficients):
            raise ValueError("an EF relation uses an undeclared variable")
        if type(self.construction) is not str or not self.construction:
            raise ValueError("EF construction provenance must be explicit")
        object.__setattr__(self, "ambient_dim", ambient)

    @property
    def auxiliary_variables(self) -> tuple[str, ...]:
        projected = set(self.projected_variables)
        return tuple(variable for variable in self.variables
                     if variable not in projected)

    @property
    def inequality_count(self) -> int:
        return len(self.inequalities)

    @property
    def equation_count(self) -> int:
        return len(self.equations)

    def size(self, convention: ConstraintCountConvention = FKPT_COUNT_CONVENTION) \
            -> int:
        if not isinstance(convention, ConstraintCountConvention):
            raise TypeError("a typed constraint-count convention is required")
        return self.inequality_count + (
            self.equation_count if convention.count_equations else 0
        )

    def polyhedron(self):
        index = {variable: position for position, variable in enumerate(self.variables)}
        inequalities = []
        for item in self.inequalities:
            # Sage's H-representation uses b + a*z >= 0.
            row = [QQ(item.rhs)] + [QQ(0)] * len(self.variables)
            for variable, coefficient in item.coefficients:
                row[1 + index[variable]] = -(
                    QQ(coefficient.numerator) / QQ(coefficient.denominator)
                )
            inequalities.append(row)
        equations = []
        for item in self.equations:
            # Sage equations use b + a*z == 0.
            row = [-QQ(item.rhs)] + [QQ(0)] * len(self.variables)
            for variable, coefficient in item.coefficients:
                row[1 + index[variable]] = (
                    QQ(coefficient.numerator) / QQ(coefficient.denominator)
                )
            equations.append(row)
        return Polyhedron(
            ieqs=inequalities,
            eqns=equations,
            ambient_dim=len(self.variables),
            base_ring=QQ,
        )


def _rename_formulation(formulation: ExtendedFormulation, prefix: str) \
        -> tuple[tuple[str, ...], tuple[str, ...],
                 tuple[LinearRelation, ...], tuple[LinearRelation, ...]]:
    variables = tuple(f"{prefix}.{variable}" for variable in formulation.variables)
    projected = tuple(
        f"{prefix}.{variable}" for variable in formulation.projected_variables
    )
    inequalities = tuple(
        item.renamed(prefix) for item in formulation.inequalities
    )
    equations = tuple(item.renamed(prefix) for item in formulation.equations)
    return variables, projected, inequalities, equations


def point_formulation(point: Sequence[int], *, name: str = "point") \
        -> ExtendedFormulation:
    exact_point = tuple(_exact_nonnegative(value, "point coordinate")
                        for value in point)
    projected = tuple(f"{name}.x{index}" for index in range(len(exact_point)))
    equations = tuple(
        relation(f"{name}.fix-{index}", {variable: 1}, coordinate)
        for index, (variable, coordinate) in enumerate(zip(projected, exact_point))
    )
    return ExtendedFormulation(
        name,
        len(exact_point),
        projected,
        projected,
        tuple(),
        equations,
        "point leaf: coordinates fixed by equations; zero inequalities",
    )


def convex_hull_formulation(
    left: ExtendedFormulation,
    right: ExtendedFormulation,
    *,
    name: str = "balas",
) -> ExtendedFormulation:
    """Balas homogenized formulation for ``conv(P union Q)``."""

    if not isinstance(left, ExtendedFormulation) \
            or not isinstance(right, ExtendedFormulation):
        raise TypeError("Balas composition requires two extended formulations")
    if left.ambient_dim != right.ambient_dim:
        raise ValueError("convex-hull operands need the same ambient dimension")
    dimension = left.ambient_dim
    output = tuple(f"{name}.x{index}" for index in range(dimension))
    lambda_left = f"{name}.lambda-left"
    lambda_right = f"{name}.lambda-right"
    (left_variables, left_projected, left_inequalities,
     left_equations) = _rename_formulation(left, f"{name}.left")
    (right_variables, right_projected, right_inequalities,
     right_equations) = _rename_formulation(right, f"{name}.right")
    variables = output + (lambda_left, lambda_right) \
        + left_variables + right_variables

    inequalities = []
    for item in left_inequalities:
        terms = dict(item.coefficients)
        terms[lambda_left] = terms.get(lambda_left, Fraction(0)) - item.rhs
        inequalities.append(relation(item.name, terms, 0))
    for item in right_inequalities:
        terms = dict(item.coefficients)
        terms[lambda_right] = terms.get(lambda_right, Fraction(0)) - item.rhs
        inequalities.append(relation(item.name, terms, 0))
    inequalities.extend((
        relation(f"{name}.lambda-left-nonnegative", {lambda_left: -1}, 0),
        relation(f"{name}.lambda-right-nonnegative", {lambda_right: -1}, 0),
    ))

    equations = []
    for item in left_equations:
        terms = dict(item.coefficients)
        terms[lambda_left] = terms.get(lambda_left, Fraction(0)) - item.rhs
        equations.append(relation(item.name, terms, 0))
    for item in right_equations:
        terms = dict(item.coefficients)
        terms[lambda_right] = terms.get(lambda_right, Fraction(0)) - item.rhs
        equations.append(relation(item.name, terms, 0))
    equations.extend(
        relation(
            f"{name}.project-{index}",
            {output[index]: 1,
             left_projected[index]: -1,
             right_projected[index]: -1},
            0,
        )
        for index in range(dimension)
    )
    equations.append(relation(
        f"{name}.lambda-sum", {lambda_left: 1, lambda_right: 1}, 1
    ))
    return ExtendedFormulation(
        name,
        dimension,
        variables,
        output,
        tuple(inequalities),
        tuple(equations),
        "Balas convex-hull formulation with two nonnegative homogenizing weights",
    )


def minkowski_sum_formulation(
    left: ExtendedFormulation,
    right: ExtendedFormulation,
    *,
    name: str = "minkowski",
) -> ExtendedFormulation:
    """Product formulation for ``P+Q`` with independent lift copies."""

    if not isinstance(left, ExtendedFormulation) \
            or not isinstance(right, ExtendedFormulation):
        raise TypeError("Minkowski composition requires two formulations")
    if left.ambient_dim != right.ambient_dim:
        raise ValueError("Minkowski operands need the same ambient dimension")
    dimension = left.ambient_dim
    output = tuple(f"{name}.x{index}" for index in range(dimension))
    (left_variables, left_projected, left_inequalities,
     left_equations) = _rename_formulation(left, f"{name}.left")
    (right_variables, right_projected, right_inequalities,
     right_equations) = _rename_formulation(right, f"{name}.right")
    equations = left_equations + right_equations + tuple(
        relation(
            f"{name}.project-{index}",
            {output[index]: 1,
             left_projected[index]: -1,
             right_projected[index]: -1},
            0,
        )
        for index in range(dimension)
    )
    return ExtendedFormulation(
        name,
        dimension,
        output + left_variables + right_variables,
        output,
        left_inequalities + right_inequalities,
        equations,
        "Minkowski-sum formulation with independent left/right lift copies",
    )


def _rational_tuple(value) -> tuple[Fraction, ...]:
    return tuple(Fraction(int(coordinate.numerator()),
                          int(coordinate.denominator()))
                 for coordinate in value)


@dataclass(frozen=True)
class ProjectionCertificate:
    formulation_name: str
    extension_vertices: int
    projected_vertices: tuple[tuple[Fraction, ...], ...]
    expected_vertices: tuple[tuple[Fraction, ...], ...]
    bounded_extension: bool
    exact_match: bool


def certify_projection(
    formulation: ExtendedFormulation,
    expected_vertices: Sequence[Sequence[object]],
) -> ProjectionCertificate:
    """Validate the coordinate projection exactly using Sage over ``QQ``."""

    if not isinstance(formulation, ExtendedFormulation):
        raise TypeError("projection certification requires an EF")
    expected = tuple(sorted(set(
        tuple(_exact_fraction(value, "expected vertex coordinate")
              for value in point)
        for point in expected_vertices
    )))
    if not expected or any(len(point) != formulation.ambient_dim
                           for point in expected):
        raise ValueError("expected vertices must be a nonempty ambient point set")
    extension = formulation.polyhedron()
    bounded = not extension.rays_list() and not extension.lines_list()
    index = {variable: position for position, variable in enumerate(
        formulation.variables
    )}
    projection_indices = tuple(
        index[variable] for variable in formulation.projected_variables
    )
    projected_points = [
        tuple(vertex.vector()[position] for position in projection_indices)
        for vertex in extension.vertex_generator()
    ]
    if not projected_points:
        projected_points = [tuple()]
    projected_polyhedron = Polyhedron(
        vertices=projected_points,
        ambient_dim=formulation.ambient_dim,
        base_ring=QQ,
    )
    expected_polyhedron = Polyhedron(
        vertices=[tuple(QQ(value.numerator) / QQ(value.denominator)
                        for value in point) for point in expected],
        ambient_dim=formulation.ambient_dim,
        base_ring=QQ,
    )
    projected = tuple(sorted(
        _rational_tuple(vertex.vector())
        for vertex in projected_polyhedron.vertex_generator()
    ))
    expected_hull = tuple(sorted(
        _rational_tuple(vertex.vector())
        for vertex in expected_polyhedron.vertex_generator()
    ))
    return ProjectionCertificate(
        formulation.name,
        len(extension.vertices_list()),
        projected,
        expected_hull,
        bounded,
        bounded and projected_polyhedron == expected_polyhedron,
    )


def _point_for_node(node, variable_index: Mapping[str, int], dimension: int) \
        -> tuple[int, ...]:
    if isinstance(node, Const):
        return (0,) * dimension
    if isinstance(node, Var):
        return tuple(1 if index == variable_index[node.name] else 0
                     for index in range(dimension))
    raise TypeError("point leaves are only Var or positive Const")


def circuit_extended_formulation(
    circuit: Circuit, variable_names: Sequence[str]
) -> ExtendedFormulation:
    """Recursively compose EFs, unrolling every operation occurrence."""

    names = _variable_order(variable_names)
    validate_monotone_circuit(circuit, names)
    variable_index = {name: index for index, name in enumerate(names)}

    def build(node_id: int, path: str) -> ExtendedFormulation:
        node = circuit.nodes[node_id]
        if isinstance(node, (Var, Const)):
            return point_formulation(
                _point_for_node(node, variable_index, len(names)), name=path
            )
        left = build(node.args[0], f"{path}.L")
        right = build(node.args[1], f"{path}.R")
        if node.op == "add":
            return convex_hull_formulation(left, right, name=path)
        if node.op == "mul":
            return minkowski_sum_formulation(left, right, name=path)
        raise AssertionError("validator admitted an unsupported operation")

    return build(circuit.outputs[0], "root")


@dataclass(frozen=True)
class SharingAudit:
    reachable_nodes: int
    reachable_operations: int
    reachable_adds: int
    fanout_nodes: tuple[int, ...]
    safe_inline_point_leaves: tuple[int, ...]
    nonpoint_fanout_nodes: tuple[int, ...]
    unrolled_node_occurrences: int
    unrolled_operation_occurrences: int
    unrolled_add_occurrences: int
    recursive_inequality_bound: int
    reachable_add_candidate: int
    construction_unrolls_nonpoint_fanout: bool


def sharing_audit(circuit: Circuit, variable_names: Sequence[str]) -> SharingAudit:
    """Count fanout and the occurrences used by the supplied construction.

    ``nonpoint_fanout_nodes`` is descriptive, not an unsafety verdict.  The
    generic recursive builder below copies those occurrences because it has
    no reusable-lift theorem.  A particular Newton polytope may nevertheless
    admit a much smaller formulation, as the explicit control following the
    cube report demonstrates.
    """

    names = _variable_order(variable_names)
    reached = validate_monotone_circuit(circuit, names)
    reached_set = set(reached)
    readers = circuit.readers()
    fanout = tuple(
        node_id for node_id in reached
        if sum(reader in reached_set for reader in readers[node_id]) > 1
    )
    safe = tuple(
        node_id for node_id in fanout
        if isinstance(circuit.nodes[node_id], (Var, Const))
    )
    nonpoint = tuple(node_id for node_id in fanout if node_id not in safe)
    occurrence_counter: Counter[int] = Counter()

    def visit(node_id: int) -> None:
        occurrence_counter[node_id] += 1
        node = circuit.nodes[node_id]
        if isinstance(node, Op):
            for child in node.args:
                visit(child)

    visit(circuit.outputs[0])
    operations = tuple(
        node_id for node_id in reached if isinstance(circuit.nodes[node_id], Op)
    )
    adds = tuple(
        node_id for node_id in operations if circuit.nodes[node_id].op == "add"
    )
    unrolled_operations = sum(occurrence_counter[node_id]
                              for node_id in operations)
    unrolled_adds = sum(occurrence_counter[node_id] for node_id in adds)
    return SharingAudit(
        len(reached),
        len(operations),
        len(adds),
        fanout,
        safe,
        nonpoint,
        sum(occurrence_counter.values()),
        unrolled_operations,
        unrolled_adds,
        2 * unrolled_adds,
        2 * len(adds),
        bool(nonpoint),
    )


@dataclass(frozen=True)
class CircuitEFConstructionCertificate:
    newton: NewtonCircuitCertificate
    sharing: SharingAudit
    formulation: ExtendedFormulation
    inequality_formula_holds: bool
    newton_projection: ProjectionCertificate | None


def certify_circuit_ef(
    circuit: Circuit,
    variable_names: Sequence[str],
    *,
    validate_projection: bool = False,
) -> CircuitEFConstructionCertificate:
    newton = certify_newton_semantics(circuit, variable_names)
    audit = sharing_audit(circuit, variable_names)
    formulation = circuit_extended_formulation(circuit, variable_names)
    projection = (
        certify_projection(formulation, newton.output_vertices)
        if validate_projection else None
    )
    return CircuitEFConstructionCertificate(
        newton,
        audit,
        formulation,
        formulation.inequality_count == audit.recursive_inequality_bound,
        projection,
    )


def direct_cube_formulation(n: int) -> ExtendedFormulation:
    """The direct ``0 <= x_i <= 1`` H-form with exactly ``2n`` inequalities."""

    dimension = _exact_nonnegative(n, "cube dimension")
    variables = tuple(f"cube.x{index}" for index in range(dimension))
    inequalities = tuple(
        item
        for index, variable in enumerate(variables)
        for item in (
            relation(f"cube.lower-{index}", {variable: -1}, 0),
            relation(f"cube.upper-{index}", {variable: 1}, 1),
        )
    )
    return ExtendedFormulation(
        f"direct-{dimension}-cube",
        dimension,
        variables,
        variables,
        inequalities,
        tuple(),
        "direct coordinate cube H-form 0<=x_i<=1",
    )


@dataclass(frozen=True)
class CubeXCImport:
    dimension: int
    extension_complexity: int
    imported: bool
    source_id: str | None
    locator: str
    proof_route: str
    projected_facets_argument_valid: bool

    def verify(self) -> bool:
        if type(self.dimension) is not int or self.dimension < 0:
            return False
        if self.extension_complexity != 2 * self.dimension:
            return False
        if self.dimension == 0:
            return (
                not self.imported
                and self.source_id is None
                and self.locator == "zero-dimensional point convention"
                and self.proof_route == "direct point formulation"
                and not self.projected_facets_argument_valid
            )
        pins = {source.identifier: source for source in source_manifest()}
        source = pins.get(FKPT_SOURCE_ID)
        return (
            self.imported
            and self.source_id == FKPT_SOURCE_ID
            and source is not None
            and self.locator == source.locator
            and self.proof_route
            == "FKPT slack-matrix nonnegative rank theorem"
            and not self.projected_facets_argument_valid
        )


def cube_extension_complexity_import(n: int) -> CubeXCImport:
    dimension = _exact_nonnegative(n, "cube dimension")
    if dimension == 0:
        return CubeXCImport(
            0, 0, False, None, "zero-dimensional point convention",
            "direct point formulation", False,
        )
    source = next(item for item in source_manifest()
                  if item.identifier == FKPT_SOURCE_ID)
    result = CubeXCImport(
        dimension,
        2 * dimension,
        True,
        source.identifier,
        source.locator,
        "FKPT slack-matrix nonnegative rank theorem",
        False,
    )
    if not result.verify():
        raise AssertionError("the pinned FKPT import failed closed")
    return result


@dataclass(frozen=True)
class CubeCircuitEFReport:
    n: int
    literal_support_count: int
    factored_dag_operations: int
    reachable_nodes: int
    implicit_sharing_excess: int
    explicit_copy_operations: int
    explicit_copy_reachable_nodes: int
    unrolled_operations: int
    direct_cube_inequalities: int
    recursive_ef_inequalities: int
    recursive_ef_equations: int
    recursive_ef_variables: int
    all_constraint_control_count: int
    xc_import: CubeXCImport
    operation_convention: str
    copy_convention: str
    ef_count_convention: str

    def verify(self) -> bool:
        try:
            return self == cube_circuit_ef_report(self.n)
        except (ArithmeticError, TypeError, ValueError):
            return False


def _sharing_excess(circuit: Circuit) -> int:
    reached = circuit.reachable()
    readers = circuit.readers()
    return sum(
        max(0, sum(reader in reached for reader in readers[node_id]) - 1)
        for node_id in reached
    )


def cube_extended_formulations(n: int) \
        -> tuple[ExtendedFormulation, ExtendedFormulation]:
    dimension = _exact_nonnegative(n, "cube dimension")
    circuit = factored_cube_dag(dimension)
    return (
        direct_cube_formulation(dimension),
        circuit_extended_formulation(
            circuit, tuple(f"x{index}" for index in range(dimension))
        ),
    )


def cube_circuit_ef_report(n: int) -> CubeCircuitEFReport:
    dimension = _exact_nonnegative(n, "cube dimension")
    names = tuple(f"x{index}" for index in range(dimension))
    expression, symbols = product_one_plus(dimension)
    circuit = factored_cube_dag(dimension)
    copied = explicit_copies(circuit)
    audit = sharing_audit(circuit, names)
    direct, recursive = cube_extended_formulations(dimension)
    support_count = len(support_points(expression, symbols))
    operation_count = size_report(circuit)["size"]
    copied_operations = size_report(copied)["size"]
    expected_operations = 0 if dimension == 0 else 2 * dimension - 1
    expected_reachable = 1 if dimension == 0 else 3 * dimension
    expected_copy_operations = 0 if dimension == 0 else 3 * dimension - 2
    expected_copy_nodes = 1 if dimension == 0 else 4 * dimension - 1
    if not (
        support_count == 2 ** dimension
        and operation_count == expected_operations
        and len(circuit.reachable()) == expected_reachable
        and copied_operations == expected_copy_operations
        and len(copied.reachable()) == expected_copy_nodes
        and direct.inequality_count == recursive.inequality_count
        == 2 * dimension
        and audit.unrolled_add_occurrences == dimension
        and recursive.inequality_count == audit.recursive_inequality_bound
    ):
        raise ArithmeticError("the bounded cube formulas failed exact replay")
    return CubeCircuitEFReport(
        dimension,
        support_count,
        operation_count,
        len(circuit.reachable()),
        _sharing_excess(circuit),
        copied_operations,
        len(copied.reachable()),
        audit.unrolled_operation_occurrences,
        direct.inequality_count,
        recursive.inequality_count,
        recursive.equation_count,
        len(recursive.variables),
        recursive.size(ALL_CONSTRAINTS_CONTROL),
        cube_extension_complexity_import(dimension),
        "reachable ADD+MUL operation nodes; leaves are not operations",
        "explicit COPY nodes count as operations; implicit DAG fanout does not",
        INEQUALITY_ONLY_CONVENTION,
    )


def nonpoint_fanout_fixture() -> tuple[Circuit, tuple[str, ...]]:
    """Small circuit with nonpoint fanout used to test sharing claims."""

    circuit = Circuit()
    one = circuit.add_node(Const(1))
    x = circuit.add_node(Var("x"))
    segment = circuit.add_node(Op("add", (one, x)))
    left = circuit.add_node(Op("add", (segment, one)))
    right = circuit.add_node(Op("add", (segment, x)))
    diamond = circuit.add_node(Op("mul", (left, right)))
    output = circuit.add_node(Op("mul", (diamond, diamond)))
    circuit.outputs = [output]
    return circuit, ("x",)


@dataclass(frozen=True)
class FanoutSharingControl:
    output_vertices: tuple[tuple[int, ...], ...]
    unrolled_projection_exact: bool
    literal_shared_projection_exact: bool
    reachable_adds: int
    unrolled_adds: int
    reachable_add_candidate: int
    unrolled_inequalities: int
    literal_shared_inequalities: int
    nonpoint_fanout_count: int
    differently_scaled_lift_pair_exists: bool
    lift_pair_loss_implies_projection_loss: bool
    failure_true_vertices: tuple[tuple[int, ...], ...]
    failure_shared_vertices: tuple[tuple[int, ...], ...]
    failure_unrolled_projection_exact: bool
    failure_shared_projection_exact: bool
    failure_unrolled_inequalities: int
    failure_shared_inequalities: int
    conclusion: str

    def verify(self) -> bool:
        circuit, names = nonpoint_fanout_fixture()
        audit = sharing_audit(circuit, names)
        unrolled = certify_circuit_ef(circuit, names, validate_projection=True)
        literal_shared = literal_shared_interval_formulation()
        shared_projection = certify_projection(literal_shared, ((0,), (4,)))
        failure_circuit, failure_names = genuine_nonpoint_fanout_fixture()
        failure = certify_circuit_ef(
            failure_circuit, failure_names, validate_projection=True
        )
        failure_shared = literal_shared_failure_formulation()
        failure_projection = certify_projection(
            failure_shared, failure.newton.output_vertices
        )
        return (
            self.output_vertices == ((0,), (4,))
            and unrolled.newton.output_vertices == self.output_vertices
            and unrolled.newton_projection is not None
            and self.unrolled_projection_exact
            is unrolled.newton_projection.exact_match
            and self.literal_shared_projection_exact
            is shared_projection.exact_match
            and self.reachable_adds == audit.reachable_adds
            and self.unrolled_adds == audit.unrolled_add_occurrences
            and self.reachable_add_candidate == audit.reachable_add_candidate
            and self.unrolled_inequalities
            == unrolled.formulation.inequality_count
            == audit.recursive_inequality_bound
            and self.literal_shared_inequalities
            == literal_shared.inequality_count == 6
            and self.nonpoint_fanout_count == len(audit.nonpoint_fanout_nodes)
            and self.differently_scaled_lift_pair_exists
            and not self.lift_pair_loss_implies_projection_loss
            and self.literal_shared_inequalities == self.reachable_add_candidate
            < self.unrolled_inequalities
            and self.failure_true_vertices == failure.newton.output_vertices
            and self.failure_true_vertices == (
                (0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1),
                (1, 0, 1), (1, 1, 0), (2, 0, 0),
            )
            and self.failure_shared_vertices
            == failure_projection.projected_vertices
            == ((0, 0, 0), (0, 1, 1), (2, 0, 0))
            and failure.newton_projection is not None
            and self.failure_unrolled_projection_exact
            is failure.newton_projection.exact_match
            and self.failure_shared_projection_exact
            is failure_projection.exact_match
            and self.failure_unrolled_projection_exact
            and not self.failure_shared_projection_exact
            and self.failure_unrolled_inequalities
            == failure.formulation.inequality_count == 8
            and self.failure_shared_inequalities
            == failure_shared.inequality_count == 6
            and self.conclusion == (
                "the original interval fixture admits its literal six-inequality "
                "shared lift, while the three-dimensional control loses four "
                "Newton vertices; sharing needs a compatibility theorem, but "
                "the unrolled count is only an upper bound"
            )
        )


def literal_shared_interval_formulation() -> ExtendedFormulation:
    """The literal fully shared six-inequality lift of the old interval test.

    The common weights ``a,b`` describe the homogenized segment
    ``S=conv({0},{1})`` in both ADD uses.  ``lS,lP`` and ``rS,rP`` are the two
    outer Balas weight pairs.  Identifying both occurrences and the repeated
    diamond gives ``x=4b+2rP``.  The exact projection is still ``[0,4]``;
    the old differently-scaled lift pair was therefore not a projection
    counterexample.
    """

    nonnegative = ("a", "b", "lS", "lP", "rS", "rP")
    return ExtendedFormulation(
        "nonpoint-fanout-literal-shared",
        1,
        ("out.x0",) + nonnegative,
        ("out.x0",),
        tuple(relation(f"{name}-nonnegative", {name: -1}, 0)
              for name in nonnegative),
        (
            relation("shared-S-left-scale", {"a": 1, "b": 1, "lS": -1}, 0),
            relation("shared-S-right-scale", {"a": 1, "b": 1, "rS": -1}, 0),
            relation("left-outer-scale", {"lS": 1, "lP": 1}, 1),
            relation("right-outer-scale", {"rS": 1, "rP": 1}, 1),
            relation("shared-output", {
                "out.x0": 1, "b": -4, "rP": -2,
            }, 0),
        ),
        "literal fully shared Balas lift for the one-dimensional fixture",
    )


def genuine_nonpoint_fanout_fixture() -> tuple[Circuit, tuple[str, ...]]:
    """A three-dimensional fixture where literal sharing loses vertices."""

    circuit = Circuit()
    one = circuit.add_node(Const(1))
    x = circuit.add_node(Var("x"))
    y = circuit.add_node(Var("y"))
    z = circuit.add_node(Var("z"))
    segment = circuit.add_node(Op("add", (one, x)))
    left = circuit.add_node(Op("add", (segment, y)))
    right = circuit.add_node(Op("add", (segment, z)))
    output = circuit.add_node(Op("mul", (left, right)))
    circuit.outputs = [output]
    return circuit, ("x", "y", "z")


def literal_shared_failure_formulation() -> ExtendedFormulation:
    """Fully identify the shared segment in the three-dimensional fixture."""

    nonnegative = ("a", "b", "lS", "lY", "rS", "rZ")
    return ExtendedFormulation(
        "genuine-nonpoint-fanout-literal-shared",
        3,
        ("out.x", "out.y", "out.z") + nonnegative,
        ("out.x", "out.y", "out.z"),
        tuple(relation(f"{name}-nonnegative", {name: -1}, 0)
              for name in nonnegative),
        (
            relation("shared-S-left-scale", {"a": 1, "b": 1, "lS": -1}, 0),
            relation("shared-S-right-scale", {"a": 1, "b": 1, "rS": -1}, 0),
            relation("left-outer-scale", {"lS": 1, "lY": 1}, 1),
            relation("right-outer-scale", {"rS": 1, "rZ": 1}, 1),
            relation("project-x", {"out.x": 1, "b": -2}, 0),
            relation("project-y", {"out.y": 1, "lY": -1}, 0),
            relation("project-z", {"out.z": 1, "rZ": -1}, 0),
        ),
        "literal fully shared Balas lift; forces the two segment scales equal",
    )


def fanout_sharing_control() -> FanoutSharingControl:
    """Record why a lost lift pair is not a projection counterexample."""

    circuit, names = nonpoint_fanout_fixture()
    audit = sharing_audit(circuit, names)
    unrolled = certify_circuit_ef(circuit, names, validate_projection=True)
    literal_shared = literal_shared_interval_formulation()
    shared_projection = certify_projection(literal_shared, ((0,), (4,)))
    failure_circuit, failure_names = genuine_nonpoint_fanout_fixture()
    failure = certify_circuit_ef(
        failure_circuit, failure_names, validate_projection=True
    )
    failure_shared = literal_shared_failure_formulation()
    failure_projection = certify_projection(
        failure_shared, failure.newton.output_vertices
    )
    result = FanoutSharingControl(
        ((0,), (4,)),
        bool(unrolled.newton_projection
             and unrolled.newton_projection.exact_match),
        shared_projection.exact_match,
        audit.reachable_adds,
        audit.unrolled_add_occurrences,
        audit.reachable_add_candidate,
        audit.recursive_inequality_bound,
        literal_shared.inequality_count,
        len(audit.nonpoint_fanout_nodes),
        True,
        False,
        failure.newton.output_vertices,
        failure_projection.projected_vertices,
        bool(failure.newton_projection
             and failure.newton_projection.exact_match),
        failure_projection.exact_match,
        failure.formulation.inequality_count,
        failure_shared.inequality_count,
        ("the original interval fixture admits its literal six-inequality "
         "shared lift, while the three-dimensional control loses four Newton "
         "vertices; sharing needs a compatibility theorem, but the unrolled "
         "count is only an upper bound"),
    )
    if not result.verify():
        raise AssertionError("fanout sharing control failed exact replay")
    return result


@dataclass(frozen=True)
class DecisionProblemSpec:
    name: str
    input_type: str
    predicate: str
    equivalence_status: str


def decision_problem_specs() -> tuple[DecisionProblemSpec, ...]:
    return (
        DecisionProblemSpec(
            "arithmetic-circuit PIT", "CircuitPITInstance", PIT_DEFINITION,
            "definitionally interreducible with scalar-kernel equality",
        ),
        DecisionProblemSpec(
            "scalar semantic-kernel equality",
            "ScalarKernelEqualityInstance",
            SCALAR_KERNEL_DEFINITION,
            "the quotient relation is defined by evaluator equality",
        ),
        DecisionProblemSpec(
            "geometric move connectivity",
            "GeometricConnectivityInstance",
            CONNECTIVITY_DEFINITION,
            "conditional on a polynomial-size sound and kernel-complete encoding",
        ),
    )


@dataclass(frozen=True)
class CircuitPITInstance:
    circuit: Circuit
    variable_names: tuple[str, ...]

    def __post_init__(self) -> None:
        names = _variable_order(self.variable_names)
        validate_pit_circuit(self.circuit, names)

    @property
    def polynomial(self) -> sp.Expr:
        return sp.expand(eval_circuit(self.circuit))

    @property
    def answer(self) -> bool:
        return self.polynomial == 0

    @property
    def input_nodes(self) -> int:
        return len(validate_pit_circuit(self.circuit, self.variable_names))


@dataclass(frozen=True)
class ScalarKernelEqualityInstance:
    left: Circuit
    right: Circuit
    variable_names: tuple[str, ...]

    def __post_init__(self) -> None:
        names = _variable_order(self.variable_names)
        validate_pit_circuit(self.left, names)
        validate_pit_circuit(self.right, names)

    @property
    def left_polynomial(self) -> sp.Expr:
        return sp.expand(eval_circuit(self.left))

    @property
    def right_polynomial(self) -> sp.Expr:
        return sp.expand(eval_circuit(self.right))

    @property
    def answer(self) -> bool:
        return self.left_polynomial == self.right_polynomial

    @property
    def input_nodes(self) -> int:
        return (
            len(validate_pit_circuit(self.left, self.variable_names))
            + len(validate_pit_circuit(self.right, self.variable_names))
        )


@dataclass(frozen=True)
class IdentityReductionCertificate:
    direction: str
    source_answer: bool
    target_answer: bool
    source_nodes: int
    target_nodes: int
    additive_node_overhead: int
    definitionally_evaluator_kernel: bool

    def verify(self) -> bool:
        return (
            self.direction in {"PIT-to-scalar-kernel", "scalar-kernel-to-PIT"}
            and type(self.source_answer) is bool
            and self.source_answer == self.target_answer
            and type(self.source_nodes) is int
            and type(self.target_nodes) is int
            and self.target_nodes <= self.source_nodes + self.additive_node_overhead
            and self.additive_node_overhead in (1, 2)
            and self.definitionally_evaluator_kernel
        )


def map_pit_to_scalar_kernel(
    instance: CircuitPITInstance,
) -> ScalarKernelEqualityInstance:
    """Linear-size syntactic map ``C=0`` to evaluator-kernel equality."""

    if not isinstance(instance, CircuitPITInstance):
        raise TypeError("PIT reduction requires a CircuitPITInstance")
    return ScalarKernelEqualityInstance(
        instance.circuit, const(0), instance.variable_names
    )


def map_scalar_kernel_to_pit(
    instance: ScalarKernelEqualityInstance,
) -> CircuitPITInstance:
    """Linear-size syntactic map ``eval(L)=eval(R)`` to PIT on ``L-R``."""

    if not isinstance(instance, ScalarKernelEqualityInstance):
        raise TypeError("kernel reduction requires a ScalarKernelEqualityInstance")
    return CircuitPITInstance(
        add(instance.left, neg(instance.right)), instance.variable_names
    )


def pit_to_scalar_kernel(instance: CircuitPITInstance) \
        -> tuple[ScalarKernelEqualityInstance, IdentityReductionCertificate]:
    """Apply the syntactic map and exactly certify it on this bounded input."""

    target = map_pit_to_scalar_kernel(instance)
    certificate = IdentityReductionCertificate(
        "PIT-to-scalar-kernel",
        instance.answer,
        target.answer,
        instance.input_nodes,
        target.input_nodes,
        1,
        True,
    )
    if not certificate.verify():
        raise AssertionError("PIT-to-kernel reduction failed")
    return target, certificate


def scalar_kernel_to_pit(instance: ScalarKernelEqualityInstance) \
        -> tuple[CircuitPITInstance, IdentityReductionCertificate]:
    """Apply the syntactic map and exactly certify it on this bounded input."""

    target = map_scalar_kernel_to_pit(instance)
    certificate = IdentityReductionCertificate(
        "scalar-kernel-to-PIT",
        instance.answer,
        target.answer,
        instance.input_nodes,
        target.input_nodes,
        2,
        True,
    )
    if not certificate.verify():
        raise AssertionError("kernel-to-PIT reduction failed")
    return target, certificate


@dataclass(frozen=True)
class GeometricConnectivityInstance:
    presentation: FiniteGeometricPresentation
    source: str
    target: str

    def __post_init__(self) -> None:
        if not isinstance(self.presentation, FiniteGeometricPresentation):
            raise TypeError("connectivity requires a typed geometric presentation")
        if self.source not in self.presentation.objects \
                or self.target not in self.presentation.objects:
            raise ValueError("connectivity endpoints must be declared objects")

    @property
    def answer(self) -> bool:
        return any(
            self.source in component and self.target in component
            for component in self.presentation.move_components()
        )

    @property
    def semantic_equal(self) -> bool:
        semantics = self.presentation.semantic_map
        return semantics[self.source] == semantics[self.target]


_CONNECTIVITY_REQUIRED = (
    "a total typed encoding from arithmetic-circuit instances to geometric objects",
    "a polynomial bound on encoded object and move-instance size",
    "soundness: every encoded geometric move preserves circuit evaluation",
    "kernel completeness: equal encoded evaluations imply move connectivity",
)
_CONNECTIVITY_MISSING = _CONNECTIVITY_REQUIRED


@dataclass(frozen=True)
class ConnectivityReductionContract:
    source_problem: str
    target_problem: str
    required_hypotheses: tuple[str, ...]
    discharged_hypotheses: tuple[str, ...]
    missing_hypotheses: tuple[str, ...]
    completeness_preserving_encoding_constructed: bool
    unconditional_reduction_claimed: bool

    def verify(self) -> bool:
        return (
            self.source_problem == "scalar semantic-kernel equality"
            and self.target_problem == "geometric move connectivity"
            and self.required_hypotheses == _CONNECTIVITY_REQUIRED
            and self.discharged_hypotheses
            == ("scalar equality is definitionally evaluator-kernel equality",)
            and self.missing_hypotheses == _CONNECTIVITY_MISSING
            and not self.completeness_preserving_encoding_constructed
            and not self.unconditional_reduction_claimed
        )


def connectivity_reduction_contract() -> ConnectivityReductionContract:
    result = ConnectivityReductionContract(
        "scalar semantic-kernel equality",
        "geometric move connectivity",
        _CONNECTIVITY_REQUIRED,
        ("scalar equality is definitionally evaluator-kernel equality",),
        _CONNECTIVITY_MISSING,
        False,
        False,
    )
    if not result.verify():
        raise AssertionError("conditional connectivity boundary failed")
    return result


@dataclass(frozen=True)
class ConnectivityObstruction:
    presentation: FiniteGeometricPresentation
    instance: GeometricConnectivityInstance
    components: tuple[tuple[str, ...], ...]
    semantic_fibers: tuple[tuple[str, ...], ...]
    moves_sound: bool
    kernel_complete: bool
    semantic_equal: bool
    connected: bool
    missing_hypotheses: tuple[str, ...]

    def verify(self) -> bool:
        certificate = certify_finite_geometric_quotient(self.presentation)
        return (
            self.instance.presentation == self.presentation
            and certificate.components == self.components
            and certificate.semantic_fibers == self.semantic_fibers
            and certificate.sound == self.moves_sound
            and certificate.complete == self.kernel_complete
            and self.semantic_equal == self.instance.semantic_equal
            and self.connected == self.instance.answer
            and self.moves_sound
            and not self.kernel_complete
            and self.semantic_equal
            and not self.connected
            and self.missing_hypotheses == _CONNECTIVITY_MISSING
        )


def work67_connectivity_obstruction() -> ConnectivityObstruction:
    """The Work-67 three-object sound/incomplete semantic-fiber fixture."""

    presentation = FiniteGeometricPresentation(
        ("a", "b", "c"),
        (("a", "x + 1"), ("b", "x + 1"), ("c", "x + 1")),
        (FiniteGeometricMove("a-to-b", "a", "b"),),
    )
    instance = GeometricConnectivityInstance(presentation, "a", "c")
    quotient = certify_finite_geometric_quotient(presentation)
    result = ConnectivityObstruction(
        presentation,
        instance,
        quotient.components,
        quotient.semantic_fibers,
        quotient.sound,
        quotient.complete,
        instance.semantic_equal,
        instance.answer,
        _CONNECTIVITY_MISSING,
    )
    if not result.verify():
        raise AssertionError("Work-67 connectivity obstruction failed replay")
    return result


@dataclass(frozen=True)
class CircuitGeometryEncodingScreen:
    """Smallest circuit search stopped at the missing geometric codomain.

    Work 67 supplies finite *string-labelled* geometric presentations, not a
    constructor from arithmetic circuits to a declared geometric object type.
    The four fixtures below deliberately exercise a constant, ADD, NEG, and
    DAG fanout before recording that type boundary.  With no codomain object
    constructor, move family, or geometric size measure, soundness and kernel
    completeness are not propositions that can yet be evaluated.
    """

    fixture_names: tuple[str, ...]
    fixture_polynomials: tuple[str, ...]
    fixture_features: tuple[tuple[str, ...], ...]
    target_object_type: str
    target_move_family: str
    target_size_measure: str
    typed_encoder_constructed: bool
    soundness_testable: bool
    kernel_completeness_testable: bool
    first_obstruction: str
    work67_fixture_is_circuit_encoding: bool

    def verify(self) -> bool:
        fixtures = _small_encoding_search_fixtures()
        return (
            self.fixture_names == tuple(name for name, _, _ in fixtures)
            and self.fixture_polynomials == tuple(
                str(instance.polynomial) for _, instance, _ in fixtures
            )
            and self.fixture_features == tuple(
                features for _, _, features in fixtures
            )
            and self.fixture_names
            == ("constant", "positive-add", "subtraction", "shared-square")
            and self.fixture_polynomials == ("1", "x + 1", "0", "x**2")
            and self.target_object_type == "UNDECLARED"
            and self.target_move_family == "UNDECLARED"
            and self.target_size_measure == "UNDECLARED"
            and not self.typed_encoder_constructed
            and not self.soundness_testable
            and not self.kernel_completeness_testable
            and self.first_obstruction == (
                "no declared geometric codomain object type or move family "
                "accepts CircuitPITInstance inputs"
            )
            and not self.work67_fixture_is_circuit_encoding
        )


def _small_encoding_search_fixtures() -> tuple[
    tuple[str, CircuitPITInstance, tuple[str, ...]], ...
]:
    shared = Circuit()
    shared_x = shared.add_node(Var("x"))
    shared_output = shared.add_node(Op("mul", (shared_x, shared_x)))
    shared.outputs = [shared_output]
    return (
        ("constant", CircuitPITInstance(const(1), ()), ("constant",)),
        ("positive-add", CircuitPITInstance(
            add(var("x"), const(1)), ("x",)
        ), ("constant", "addition")),
        ("subtraction", CircuitPITInstance(
            add(var("x"), neg(var("x"))), ("x",)
        ), ("negation", "cancellation")),
        ("shared-square", CircuitPITInstance(shared, ("x",)),
         ("multiplication", "nontrivial-fanout")),
    )


def circuit_geometry_encoding_screen() -> CircuitGeometryEncodingScreen:
    """Return the exact input-boundary obstruction from the bounded search."""

    fixtures = _small_encoding_search_fixtures()
    result = CircuitGeometryEncodingScreen(
        tuple(name for name, _, _ in fixtures),
        tuple(str(instance.polynomial) for _, instance, _ in fixtures),
        tuple(features for _, _, features in fixtures),
        "UNDECLARED",
        "UNDECLARED",
        "UNDECLARED",
        False,
        False,
        False,
        ("no declared geometric codomain object type or move family accepts "
         "CircuitPITInstance inputs"),
        False,
    )
    if not result.verify():
        raise AssertionError("circuit-to-geometry input-boundary screen failed")
    return result


__all__ = [
    "FKPT_SOURCE_ID",
    "INEQUALITY_ONLY_CONVENTION",
    "FKPT_COUNT_CONVENTION",
    "ALL_CONSTRAINTS_CONTROL",
    "NewtonCircuitCertificate",
    "LinearRelation",
    "ConstraintCountConvention",
    "ExtendedFormulation",
    "ProjectionCertificate",
    "SharingAudit",
    "CircuitEFConstructionCertificate",
    "CubeXCImport",
    "CubeCircuitEFReport",
    "FanoutSharingControl",
    "DecisionProblemSpec",
    "CircuitPITInstance",
    "ScalarKernelEqualityInstance",
    "IdentityReductionCertificate",
    "GeometricConnectivityInstance",
    "ConnectivityReductionContract",
    "ConnectivityObstruction",
    "CircuitGeometryEncodingScreen",
    "validate_monotone_circuit",
    "validate_pit_circuit",
    "certify_newton_semantics",
    "relation",
    "point_formulation",
    "convex_hull_formulation",
    "minkowski_sum_formulation",
    "certify_projection",
    "circuit_extended_formulation",
    "sharing_audit",
    "certify_circuit_ef",
    "direct_cube_formulation",
    "cube_extension_complexity_import",
    "cube_extended_formulations",
    "cube_circuit_ef_report",
    "nonpoint_fanout_fixture",
    "literal_shared_interval_formulation",
    "genuine_nonpoint_fanout_fixture",
    "literal_shared_failure_formulation",
    "fanout_sharing_control",
    "decision_problem_specs",
    "map_pit_to_scalar_kernel",
    "map_scalar_kernel_to_pit",
    "pit_to_scalar_kernel",
    "scalar_kernel_to_pit",
    "connectivity_reduction_contract",
    "work67_connectivity_obstruction",
    "circuit_geometry_encoding_screen",
]
