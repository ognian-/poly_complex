"""Circuit-to-geometry boundary and the PIT shadow (Audit-4 Work 91).

The module implements one negative theorem boundary and one deliberately
incomplete positive prototype.

* The source family is Work 66's positive binary DAG for
  ``p_n = product_i (1+x_i)``.  Work 74 validates that exact circuit syntax.
* The unchanged target is Work 80's literal semantic-macroface evaluator.
  Every active face contributes one signed monomial occurrence, so Work 66's
  coefficient-``l1`` argument forces at least ``2^n`` active faces in every
  target evaluating to ``p_n``.  The source has ``2n-1`` operations and
  ``3n`` reachable node records for ``n>0``.
* :class:`CircuitMacroball` is a separately typed shared-DAG semantic
  prototype.  Its forgetful map expands every coefficient occurrence and
  then calls the genuine Work-80 section ``G``.  Expansion size is charged;
  no circuit move, geometric lift, connectivity theorem, or ``UAPoly`` is
  supplied.
* PIT enters geometric connectivity only through a six-premise conditional
  record.  The default record is inactive.

This is not a general arithmetic-circuit lower bound, an extension-complexity
lower bound, or a hardness theorem for geometric connectivity.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
import hashlib
import json
from numbers import Integral
from typing import Mapping, Sequence

import sympy as sp

from . import arithmetic_macroball as AM
from . import circuit_polyhedra as CP
from . import complexity as CX
from .circuit import Circuit, Const, Op, Var, eval_circuit, size_report


FLAT_TARGET_TYPE = "Work80.Macroball/literal-semantic-macrofaces"
FLAT_SIZE_MEASURE = "number of active semantic macrofaces"
CIRCUIT_SOURCE_TYPE = "Work74.positive-binary-arithmetic-DAG"
CIRCUIT_OPERATION_MEASURE = "reachable ADD+MUL operation nodes"
CIRCUIT_ENCODING_MEASURE = "reachable typed node records"
CIRCUIT_MACROBALL_TYPE = "Work91.CircuitMacroball/shared-semantic-DAG"
FORGETFUL_MAP_ID = "work91.expand-coefficients-then-Work80.G-v1"
LEAN_NO_ENCODER_THEOREM = (
    "EnvLean.CircuitGeometryBoundary.no_polynomial_output_encoder"
)


def _exact_nat(value: object, role: str) -> int:
    if isinstance(value, bool):
        raise TypeError(f"{role} must be an exact nonnegative integer")
    if isinstance(value, Integral) or isinstance(value, sp.Integer):
        answer = int(value)
    else:
        parent = getattr(value, "parent", None)
        try:
            parent_name = str(parent()) if callable(parent) else ""
        except Exception:  # pragma: no cover - defensive foreign scalar check
            parent_name = ""
        if parent_name != "Integer Ring":
            raise TypeError(f"{role} must be an exact nonnegative integer")
        answer = int(value)
    if answer < 0:
        raise ValueError(f"{role} must be nonnegative")
    return answer


def _text_tuple(value: object, role: str) -> tuple[str, ...]:
    if type(value) is not tuple:
        raise TypeError(f"{role} must be an immutable tuple")
    if any(type(item) is not str or not item or item.strip() != item
           for item in value):
        raise ValueError(f"{role} entries must be nonempty stripped strings")
    if len(set(value)) != len(value):
        raise ValueError(f"{role} entries must be unique")
    return value


def _canonical_data(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, sp.Basic):
        return {"sympy-srepr": sp.srepr(value)}
    if is_dataclass(value) and not isinstance(value, type):
        return {
            field.name: _canonical_data(getattr(value, field.name))
            for field in fields(value)
        }
    if type(value) is tuple:
        return [_canonical_data(item) for item in value]
    if type(value) is dict:
        return {
            str(key): _canonical_data(item)
            for key, item in sorted(value.items(), key=lambda row: repr(row[0]))
        }
    if value is None or type(value) in (bool, int, str):
        return value
    raise TypeError(f"canonical encoder refuses {type(value).__name__}")


def canonical_digest(value: object) -> str:
    payload = json.dumps(
        _canonical_data(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


class CircuitDomain(str, Enum):
    """Disjoint source syntaxes; positivity is load-bearing for the theorem."""

    POSITIVE = "positive-binary-add-mul"
    INTEGER_PIT = "integer-binary-add-mul-neg"


@dataclass(frozen=True, order=True)
class SharedNodeRecord:
    """One immutable node of a densely reindexed shared circuit DAG."""

    identifier: int
    kind: str
    inputs: tuple[int, ...]
    variable: str | None = None
    constant: int | None = None

    def __post_init__(self) -> None:
        identifier = _exact_nat(self.identifier, "node identifier")
        if type(self.kind) is not str or self.kind not in {
            "var", "const", "add", "mul", "neg",
        }:
            raise ValueError("unknown shared circuit node kind")
        if type(self.inputs) is not tuple or any(
            type(item) is not int or item < 0 for item in self.inputs
        ):
            raise TypeError("node inputs must be exact immutable identifiers")
        if self.kind == "var":
            if (type(self.variable) is not str or not self.variable
                    or self.constant is not None or self.inputs):
                raise ValueError("VAR carries only one nonempty variable payload")
        elif self.kind == "const":
            if (type(self.constant) is not int or isinstance(self.constant, bool)
                    or self.variable is not None or self.inputs):
                raise ValueError("CONST carries only one exact integer payload")
        elif self.kind in {"add", "mul"}:
            if (len(self.inputs) != 2 or self.variable is not None
                    or self.constant is not None):
                raise ValueError("ADD/MUL must have exactly two inputs and no payload")
        else:
            if (len(self.inputs) != 1 or self.variable is not None
                    or self.constant is not None):
                raise ValueError("NEG must have exactly one input and no payload")
        if any(child >= identifier for child in self.inputs):
            raise ValueError("shared DAG inputs must be topologically earlier")


@dataclass(frozen=True)
class SharedCircuitDAG:
    """Immutable, replayable semantic DAG used by ``CircuitMacroball``."""

    domain: CircuitDomain
    variable_names: tuple[str, ...]
    nodes: tuple[SharedNodeRecord, ...]
    output: int

    def __post_init__(self) -> None:
        if type(self.domain) is not CircuitDomain:
            raise TypeError("shared circuit domain must be a CircuitDomain")
        _text_tuple(self.variable_names, "variable names")
        if type(self.nodes) is not tuple or any(
            type(node) is not SharedNodeRecord for node in self.nodes
        ):
            raise TypeError("shared nodes must be immutable SharedNodeRecord values")
        if not self.nodes or tuple(node.identifier for node in self.nodes) \
                != tuple(range(len(self.nodes))):
            raise ValueError("shared nodes must use one dense topological identifier range")
        if type(self.output) is not int or self.output != len(self.nodes) - 1:
            raise ValueError("the unique output must be the last reachable node")
        circuit = self.to_circuit()
        if self.domain is CircuitDomain.POSITIVE:
            CP.validate_monotone_circuit(circuit, self.variable_names)
        else:
            CP.validate_pit_circuit(circuit, self.variable_names)

    def to_circuit(self) -> Circuit:
        circuit = Circuit()
        for record in self.nodes:
            if record.kind == "var":
                node = Var(record.variable)  # type: ignore[arg-type]
            elif record.kind == "const":
                node = Const(record.constant)  # type: ignore[arg-type]
            else:
                node = Op(record.kind, record.inputs)
            if circuit.add_node(node) != record.identifier:
                raise AssertionError("dense circuit reconstruction changed an identifier")
        circuit.outputs = [self.output]
        return circuit

    @property
    def reachable_node_records(self) -> int:
        return len(self.nodes)

    @property
    def operation_nodes(self) -> int:
        return sum(node.kind in {"add", "mul", "neg"} for node in self.nodes)

    @property
    def polynomial(self) -> sp.Expr:
        return sp.expand(eval_circuit(self.to_circuit()))

    def verifies(self) -> bool:
        try:
            rebuilt = shared_circuit_dag(
                self.to_circuit(), self.variable_names, self.domain
            )
        except (ArithmeticError, TypeError, ValueError):
            return False
        return rebuilt == self


def shared_circuit_dag(
    circuit: Circuit,
    variable_names: Sequence[str],
    domain: CircuitDomain = CircuitDomain.POSITIVE,
) -> SharedCircuitDAG:
    """Snapshot exactly the reachable part of a Work-74 circuit."""

    if type(domain) is not CircuitDomain:
        raise TypeError("domain must be a CircuitDomain")
    if isinstance(variable_names, (str, bytes)):
        raise TypeError("variable_names must be a coordinate sequence")
    names = tuple(variable_names)
    _text_tuple(names, "variable names")
    if domain is CircuitDomain.POSITIVE:
        reached = CP.validate_monotone_circuit(circuit, names)
    else:
        reached = CP.validate_pit_circuit(circuit, names)
    remap = {old: new for new, old in enumerate(reached)}
    records: list[SharedNodeRecord] = []
    for old in reached:
        identifier = remap[old]
        node = circuit.nodes[old]
        if isinstance(node, Var):
            records.append(SharedNodeRecord(identifier, "var", (), node.name, None))
        elif isinstance(node, Const):
            records.append(SharedNodeRecord(identifier, "const", (), None, node.value))
        elif isinstance(node, Op):
            records.append(SharedNodeRecord(
                identifier, node.op, tuple(remap[child] for child in node.args)
            ))
        else:  # pragma: no cover - Work-74 validator closes the union
            raise TypeError("unknown circuit node type")
    return SharedCircuitDAG(domain, names, tuple(records), remap[circuit.outputs[0]])


@dataclass(frozen=True)
class CircuitMacroball:
    """Shared-DAG semantic enrichment, with no declared geometric moves.

    ``atom_map`` identifies source variables with Work-80 atomic labels.  The
    object is intentionally not a subclass of :class:`AM.Macroball`: ordinary
    macroballs carry a literal polygonal semantic sphere, while this prototype
    carries one shared circuit.
    """

    semantic_dag: SharedCircuitDAG
    atom_map: tuple[tuple[str, int], ...]
    semantic_type: str = CIRCUIT_MACROBALL_TYPE

    def __post_init__(self) -> None:
        if type(self.semantic_dag) is not SharedCircuitDAG:
            raise TypeError("CircuitMacroball requires one exact shared DAG")
        if type(self.atom_map) is not tuple or any(
            type(row) is not tuple or len(row) != 2 for row in self.atom_map
        ):
            raise TypeError("atom_map must be an immutable tuple of pairs")
        names: list[str] = []
        atoms: list[int] = []
        for name, atom in self.atom_map:
            if type(name) is not str or not name:
                raise ValueError("atom-map variable names must be nonempty strings")
            names.append(name)
            atoms.append(_exact_nat(atom, "atom code"))
        if tuple(names) != self.semantic_dag.variable_names:
            raise ValueError("atom_map must follow the circuit variable order exactly")
        if len(set(atoms)) != len(atoms):
            raise ValueError("different circuit variables need different atomic labels")
        if self.semantic_type != CIRCUIT_MACROBALL_TYPE:
            raise ValueError("unknown CircuitMacroball semantic type")

    @property
    def circuit_polynomial(self) -> sp.Expr:
        return self.semantic_dag.polynomial

    @property
    def semantic_polynomial(self) -> sp.Expr:
        substitutions = {
            sp.Symbol(name, integer=True): AM.AtomicLabel.atom(atom).polynomial()
            for name, atom in self.atom_map
        }
        return sp.expand(self.circuit_polynomial.xreplace(substitutions))

    @property
    def operation_size(self) -> int:
        return self.semantic_dag.operation_nodes

    @property
    def encoded_size(self) -> int:
        return self.semantic_dag.reachable_node_records

    def verifies(self) -> bool:
        try:
            return (
                self.semantic_dag.verifies()
                and circuit_macroball(
                    self.semantic_dag.to_circuit(),
                    self.semantic_dag.variable_names,
                    tuple(atom for _, atom in self.atom_map),
                    self.semantic_dag.domain,
                ) == self
            )
        except (ArithmeticError, TypeError, ValueError):
            return False


def circuit_macroball(
    circuit: Circuit,
    variable_names: Sequence[str],
    atom_codes: Sequence[int] | None = None,
    domain: CircuitDomain = CircuitDomain.POSITIVE,
) -> CircuitMacroball:
    """Build the separately typed shared-DAG prototype."""

    if isinstance(variable_names, (str, bytes)):
        raise TypeError("variable_names must be a coordinate sequence")
    names = tuple(variable_names)
    _text_tuple(names, "variable names")
    if atom_codes is None:
        atoms = tuple(range(len(names)))
    else:
        if isinstance(atom_codes, (str, bytes)):
            raise TypeError("atom_codes must be a coordinate sequence")
        atoms = tuple(_exact_nat(atom, "atom code") for atom in atom_codes)
        if len(atoms) != len(names):
            raise ValueError("atom_codes must have one entry per variable")
    return CircuitMacroball(
        shared_circuit_dag(circuit, names, domain), tuple(zip(names, atoms))
    )


@dataclass(frozen=True)
class FlatOccurrencePresentation:
    """Literal signed-monomial semantic-face presentation.

    One occurrence is charged as one active semantic macroface.  This is the
    exact Work-80 ``U`` payload and the exact target of coefficient expansion;
    it does not hide the subsequent geometric size of ``G``.
    """

    occurrences: tuple[AM.SignedOccurrence, ...]
    target_type: str = FLAT_TARGET_TYPE
    size_measure: str = FLAT_SIZE_MEASURE

    def __post_init__(self) -> None:
        if type(self.occurrences) is not tuple or any(
            type(item) is not AM.SignedOccurrence for item in self.occurrences
        ):
            raise TypeError("flat occurrences must be exact immutable values")
        canonical = AM.raw_occurrence_bag(self.occurrences).occurrences
        object.__setattr__(self, "occurrences", canonical)
        if self.target_type != FLAT_TARGET_TYPE or self.size_measure != FLAT_SIZE_MEASURE:
            raise ValueError("unknown flat target type or size measure")

    @property
    def active_faces(self) -> int:
        return len(self.occurrences)

    @property
    def polynomial(self) -> sp.Expr:
        return AM.collect_occurrences(self.occurrences)


def expand_circuit_occurrences(value: CircuitMacroball) -> FlatOccurrencePresentation:
    """Exact coefficient expansion; every unit coefficient is charged."""

    if type(value) is not CircuitMacroball:
        raise TypeError("forgetful expansion requires an exact CircuitMacroball")
    names = value.semantic_dag.variable_names
    symbols = tuple(sp.Symbol(name, integer=True) for name in names)
    expression = value.circuit_polynomial
    if names:
        try:
            polynomial = sp.Poly(expression, *symbols, domain=sp.ZZ)
        except (sp.PolynomialError, TypeError, ValueError) as exc:
            raise ValueError("circuit evaluation is not an integer polynomial") from exc
        terms = polynomial.terms()
    else:
        if expression.is_Integer is not True:
            raise ValueError("zero-input circuit did not evaluate to an integer")
        terms = ((((), int(expression))),)
    atom_by_name = dict(value.atom_map)
    occurrences: list[AM.SignedOccurrence] = []
    for exponents, raw_coefficient in terms:
        coefficient = int(raw_coefficient)
        if coefficient == 0:
            continue
        atoms = tuple(
            atom_by_name[name]
            for name, exponent in zip(names, exponents)
            for _ in range(int(exponent))
        )
        occurrences.extend(
            AM.SignedOccurrence(1 if coefficient > 0 else -1, atoms)
            for _ in range(abs(coefficient))
        )
    result = FlatOccurrencePresentation(tuple(occurrences))
    if sp.expand(result.polynomial - value.semantic_polynomial) != 0:
        raise AssertionError("forgetful coefficient expansion changed evaluation")
    return result


@dataclass(frozen=True)
class FlatMacroballSizeMap:
    semantic_faces: int
    active_semantic_faces: int
    inactive_semantic_faces: int
    boundary_mesh_triangles: int
    carrier_tetrahedra: int
    target_type: str
    primary_measure: str

    def __post_init__(self) -> None:
        for role in (
            "semantic_faces", "active_semantic_faces", "inactive_semantic_faces",
            "boundary_mesh_triangles", "carrier_tetrahedra",
        ):
            _exact_nat(getattr(self, role), role)
        if self.semantic_faces != self.active_semantic_faces + self.inactive_semantic_faces:
            raise ValueError("active/inactive semantic faces do not partition the sphere")
        if self.target_type != FLAT_TARGET_TYPE or self.primary_measure != FLAT_SIZE_MEASURE:
            raise ValueError("flat macroball size map uses an unknown convention")


def flat_macroball_size(value: AM.Macroball) -> FlatMacroballSizeMap:
    if type(value) is not AM.Macroball:
        raise TypeError("flat size map requires an exact Work-80 Macroball")
    active = len(AM.u_occurrences(value))
    total = len(value.semantic.faces)
    return FlatMacroballSizeMap(
        total, active, total - active, len(AM.tau(value.semantic).triangles),
        len(value.carrier.tetrahedra), FLAT_TARGET_TYPE, FLAT_SIZE_MEASURE,
    )


@dataclass(frozen=True)
class ForgetfulMacroballCertificate:
    source: CircuitMacroball
    expanded: FlatOccurrencePresentation
    target: AM.Macroball
    source_operation_size: int
    source_encoded_size: int
    expansion_active_faces: int
    target_size: FlatMacroballSizeMap
    evaluator_commutes: bool
    occurrence_section_commutes: bool
    map_identifier: str

    def verify(self) -> bool:
        if type(self.source) is not CircuitMacroball \
                or type(self.expanded) is not FlatOccurrencePresentation \
                or type(self.target) is not AM.Macroball:
            return False
        try:
            expansion = expand_circuit_occurrences(self.source)
            target = AM.G(expansion.occurrences)
            size = flat_macroball_size(target)
        except (ArithmeticError, TypeError, ValueError):
            return False
        return (
            expansion == self.expanded
            and target == self.target
            and self.source_operation_size == self.source.operation_size
            and self.source_encoded_size == self.source.encoded_size
            and self.expansion_active_faces == expansion.active_faces
            and self.target_size == size
            and self.target_size.active_semantic_faces == expansion.active_faces
            and self.evaluator_commutes
            == (sp.expand(AM.phi_semantic(target) - self.source.semantic_polynomial) == 0)
            and self.occurrence_section_commutes
            == (AM.raw_occurrence_bag(AM.u_occurrences(target))
                == AM.raw_occurrence_bag(expansion.occurrences))
            and self.evaluator_commutes and self.occurrence_section_commutes
            and self.map_identifier == FORGETFUL_MAP_ID
        )


def forget_to_macroball(value: CircuitMacroball) -> ForgetfulMacroballCertificate:
    """Materialize the exact (possibly exponentially large) ordinary target."""

    if type(value) is not CircuitMacroball:
        raise TypeError("forgetful map requires an exact CircuitMacroball")
    expanded = expand_circuit_occurrences(value)
    target = AM.G(expanded.occurrences)
    result = ForgetfulMacroballCertificate(
        value, expanded, target, value.operation_size, value.encoded_size,
        expanded.active_faces, flat_macroball_size(target),
        sp.expand(AM.phi_semantic(target) - value.semantic_polynomial) == 0,
        AM.raw_occurrence_bag(AM.u_occurrences(target))
        == AM.raw_occurrence_bag(expanded.occurrences),
        FORGETFUL_MAP_ID,
    )
    if not result.verify():
        raise AssertionError("forgetful CircuitMacroball expansion failed replay")
    return result


@dataclass(frozen=True)
class FlatCubeLowerBoundCertificate:
    """Per-object replay of the universal Lean coefficient-l1 theorem."""

    macroball: AM.Macroball
    n: int
    macroball_digest: str
    phi_srepr: str
    coefficient_l1: int
    active_faces: int
    required_lower_bound: int
    theorem_identifier: str

    def verify(self) -> bool:
        if type(self.macroball) is not AM.Macroball:
            return False
        try:
            replay = certify_flat_cube_lower_bound(self.macroball, self.n)
        except (ArithmeticError, TypeError, ValueError):
            return False
        return (
            self.macroball == replay.macroball
            and self.n == replay.n
            and self.macroball_digest == replay.macroball_digest
            and self.phi_srepr == replay.phi_srepr
            and self.coefficient_l1 == replay.coefficient_l1
            and self.active_faces == replay.active_faces
            and self.required_lower_bound == replay.required_lower_bound
            and self.theorem_identifier == replay.theorem_identifier
        )


def certify_flat_cube_lower_bound(
    macroball: AM.Macroball, n: int
) -> FlatCubeLowerBoundCertificate:
    if type(macroball) is not AM.Macroball:
        raise TypeError("flat lower bound requires an exact Work-80 Macroball")
    dimension = _exact_nat(n, "cube dimension")
    # Work 80 numbers its public atom symbols from one (`x_1`, `x_2`, ...),
    # while the source circuit uses zero-based payload names.  The explicit
    # CircuitMacroball atom map is the only bridge between those namespaces.
    target, variables = CX.product_one_plus(
        dimension, names=tuple(f"x_{index + 1}" for index in range(dimension))
    )
    phi = AM.phi_semantic(macroball)
    if sp.expand(phi - target) != 0:
        raise ValueError("macroball does not evaluate to the declared p_n")
    l1 = CX.coefficient_l1(phi, variables)
    active = len(AM.u_occurrences(macroball))
    if l1 != 2 ** dimension or active < l1:
        raise ArithmeticError("literal occurrence triangle inequality failed")
    return FlatCubeLowerBoundCertificate(
        macroball, dimension, macroball.canonical_digest(), sp.srepr(phi), l1,
        active, 2 ** dimension,
        "EnvLean.CarrierSignature.cube_activeFaces_lower_bound",
    )


@dataclass(frozen=True)
class SizeMapValue:
    object_type: str
    measure: str
    value: int

    def __post_init__(self) -> None:
        if type(self.object_type) is not str or not self.object_type:
            raise ValueError("size-map object type must be named")
        if type(self.measure) is not str or not self.measure:
            raise ValueError("size-map measure must be named")
        _exact_nat(self.value, "size-map value")


@dataclass(frozen=True)
class CubeEncodingRow:
    """Exact Work-66/74/91 size maps for one displayed family member."""

    n: int
    circuit_macroball: CircuitMacroball
    expanded: FlatOccurrencePresentation
    circuit_operations: SizeMapValue
    circuit_node_records: SizeMapValue
    flat_active_faces: SizeMapValue
    direct_ef_inequalities: SizeMapValue
    recursive_ef_inequalities: SizeMapValue
    recursive_ef_equations: SizeMapValue
    evaluator_commutes: bool
    strict_flat_gap: bool
    source_work66_replayed: bool
    source_work74_replayed: bool

    def verify(self) -> bool:
        try:
            return self == cube_encoding_row(self.n)
        except (ArithmeticError, TypeError, ValueError):
            return False


def cube_encoding_row(n: int) -> CubeEncodingRow:
    dimension = _exact_nat(n, "cube dimension")
    names = tuple(f"x{index}" for index in range(dimension))
    work66 = CX.cube_family_report(dimension)
    work74 = CP.cube_circuit_ef_report(dimension)
    source = circuit_macroball(
        CX.factored_cube_dag(dimension), names, tuple(range(dimension)),
        CircuitDomain.POSITIVE,
    )
    expanded = expand_circuit_occurrences(source)
    expected_operations = 0 if dimension == 0 else 2 * dimension - 1
    expected_nodes = 1 if dimension == 0 else 3 * dimension
    if not (
        work66.verifies() and work74.verify()
        and source.operation_size == expected_operations
        and source.encoded_size == expected_nodes
        and expanded.active_faces == work66.coefficient_l1 == 2 ** dimension
        and sp.expand(expanded.polynomial - source.semantic_polynomial) == 0
    ):
        raise ArithmeticError("Work-66/74 cube data failed exact reuse")
    return CubeEncodingRow(
        dimension, source, expanded,
        SizeMapValue(CIRCUIT_SOURCE_TYPE, CIRCUIT_OPERATION_MEASURE,
                     source.operation_size),
        SizeMapValue(CIRCUIT_SOURCE_TYPE, CIRCUIT_ENCODING_MEASURE,
                     source.encoded_size),
        SizeMapValue(FLAT_TARGET_TYPE, FLAT_SIZE_MEASURE,
                     expanded.active_faces),
        SizeMapValue("Work74.direct-cube-H-form",
                     CP.INEQUALITY_ONLY_CONVENTION,
                     work74.direct_cube_inequalities),
        SizeMapValue("Work74.recursive-unrolled-EF",
                     CP.INEQUALITY_ONLY_CONVENTION,
                     work74.recursive_ef_inequalities),
        SizeMapValue("Work74.recursive-unrolled-EF",
                     "displayed affine equations",
                     work74.recursive_ef_equations),
        sp.expand(expanded.polynomial - source.semantic_polynomial) == 0,
        source.operation_size < expanded.active_faces if dimension >= 3 else False,
        work66.verifies(), work74.verify(),
    )


@dataclass(frozen=True)
class PolynomialSizeContract:
    """The exact target-output convention used in the no-encoder theorem."""

    coefficient: int
    degree: int
    source_measure: str = CIRCUIT_ENCODING_MEASURE
    target_measure: str = FLAT_SIZE_MEASURE
    formula: str = "coefficient * source_size ** degree"

    def __post_init__(self) -> None:
        coefficient = _exact_nat(self.coefficient, "polynomial coefficient")
        _exact_nat(self.degree, "polynomial degree")
        if coefficient == 0:
            raise ValueError("the polynomial output coefficient must be positive")
        if (self.source_measure != CIRCUIT_ENCODING_MEASURE
                or self.target_measure != FLAT_SIZE_MEASURE
                or self.formula != "coefficient * source_size ** degree"):
            raise ValueError("unknown polynomial size convention")

    def bound(self, source_size: int) -> int:
        size = _exact_nat(source_size, "source size")
        return self.coefficient * size ** self.degree


@dataclass(frozen=True)
class GrowthWitness:
    contract: PolynomialSizeContract
    n: int
    source_nodes: int
    flat_lower_bound: int
    claimed_polynomial_bound: int

    def verify(self) -> bool:
        try:
            row = cube_encoding_row(self.n)
        except (ArithmeticError, TypeError, ValueError):
            return False
        return (
            self.n > 0
            and self.source_nodes == row.circuit_node_records.value == 3 * self.n
            and self.flat_lower_bound == row.flat_active_faces.value == 2 ** self.n
            and self.claimed_polynomial_bound
            == self.contract.bound(self.source_nodes)
            and self.claimed_polynomial_bound < self.flat_lower_bound
        )


@dataclass(frozen=True)
class GrowthSearchUnknown:
    contract: PolynomialSizeContract
    searched_through: int
    reason: str

    def __post_init__(self) -> None:
        _exact_nat(self.searched_through, "search cutoff")
        if self.reason != "finite cutoff reached; this is not a polynomial bound":
            raise ValueError("unknown growth result needs the exact cutoff reason")


def search_growth_witness(
    contract: PolynomialSizeContract, max_n: int
) -> GrowthWitness | GrowthSearchUnknown:
    """Finite diagnostic only; the universal theorem is Lean's asymptotic proof."""

    if type(contract) is not PolynomialSizeContract:
        raise TypeError("growth search requires a PolynomialSizeContract")
    cutoff = _exact_nat(max_n, "search cutoff")
    for dimension in range(1, cutoff + 1):
        source_nodes = 3 * dimension
        lower = 2 ** dimension
        candidate = contract.bound(source_nodes)
        if candidate < lower:
            return GrowthWitness(contract, dimension, source_nodes, lower, candidate)
    return GrowthSearchUnknown(
        contract, cutoff, "finite cutoff reached; this is not a polynomial bound"
    )


@dataclass(frozen=True, order=True)
class EncoderRequirementSpec:
    """One typed obligation; prose alone is not accepted as an encoder."""

    identifier: str
    source_type: str
    target_type: str
    obligation: str
    source_measure: str | None = None
    target_measure: str | None = None

    def __post_init__(self) -> None:
        if type(self.identifier) is not str or not self.identifier:
            raise ValueError("encoder requirement needs an identifier")
        if self.source_type != CIRCUIT_SOURCE_TYPE or self.target_type != FLAT_TARGET_TYPE:
            raise ValueError("encoder requirement crosses an undeclared type boundary")
        if type(self.obligation) is not str or not self.obligation:
            raise ValueError("encoder requirement needs a proposition")
        if self.source_measure not in (None, CIRCUIT_ENCODING_MEASURE):
            raise ValueError("encoder requirement uses an undeclared source measure")
        if self.target_measure not in (None, FLAT_SIZE_MEASURE):
            raise ValueError("encoder requirement uses an undeclared target measure")


def encoder_requirement_specs() -> tuple[EncoderRequirementSpec, ...]:
    return (
        EncoderRequirementSpec(
            "typed-totality", CIRCUIT_SOURCE_TYPE, FLAT_TARGET_TYPE,
            "a total function is defined on every validated positive source circuit",
        ),
        EncoderRequirementSpec(
            "polynomial-construction-time", CIRCUIT_SOURCE_TYPE, FLAT_TARGET_TYPE,
            "construction steps are polynomial in reachable typed node records",
            CIRCUIT_ENCODING_MEASURE,
        ),
        EncoderRequirementSpec(
            "polynomial-output-size", CIRCUIT_SOURCE_TYPE, FLAT_TARGET_TYPE,
            "active semantic macrofaces are polynomial in source node records",
            CIRCUIT_ENCODING_MEASURE, FLAT_SIZE_MEASURE,
        ),
        EncoderRequirementSpec(
            "evaluator-commutation", CIRCUIT_SOURCE_TYPE, FLAT_TARGET_TYPE,
            "target Phi equals exact source evaluation in ZZ[X]",
        ),
        EncoderRequirementSpec(
            "move-compatibility", CIRCUIT_SOURCE_TYPE, FLAT_TARGET_TYPE,
            "a named source move maps to a path in one declared target move relation",
        ),
    )


_ENCODER_REQUIREMENTS = encoder_requirement_specs()


@dataclass(frozen=True)
class FlatEncoderBoundary:
    source_type: str
    target_type: str
    source_size_measure: str
    target_size_measure: str
    requirements: tuple[EncoderRequirementSpec, ...]
    family: str
    source_operation_formula: str
    source_encoding_formula: str
    target_lower_formula: str
    asymptotic_theorem: str
    polynomial_output_encoder_exists: bool
    construction_time_used_in_contradiction: bool
    move_compatibility_used_in_contradiction: bool
    conclusion: str

    def verify(self) -> bool:
        return (
            self.source_type == CIRCUIT_SOURCE_TYPE
            and self.target_type == FLAT_TARGET_TYPE
            and self.source_size_measure == CIRCUIT_ENCODING_MEASURE
            and self.target_size_measure == FLAT_SIZE_MEASURE
            and self.requirements == _ENCODER_REQUIREMENTS
            and self.family == "p_n=product_i(1+x_i)"
            and self.source_operation_formula == "2*n-1 for n>0; 0 for n=0"
            and self.source_encoding_formula == "3*n for n>0; 1 for n=0"
            and self.target_lower_formula == "active semantic faces >= 2**n"
            and self.asymptotic_theorem == LEAN_NO_ENCODER_THEOREM
            and not self.polynomial_output_encoder_exists
            and not self.construction_time_used_in_contradiction
            and not self.move_compatibility_used_in_contradiction
            and self.conclusion == (
                "no encoder satisfying all five requirements exists for the "
                "unchanged flat target under the declared size measures"
            )
        )


def flat_encoder_boundary() -> FlatEncoderBoundary:
    result = FlatEncoderBoundary(
        CIRCUIT_SOURCE_TYPE, FLAT_TARGET_TYPE, CIRCUIT_ENCODING_MEASURE,
        FLAT_SIZE_MEASURE, _ENCODER_REQUIREMENTS,
        "p_n=product_i(1+x_i)", "2*n-1 for n>0; 0 for n=0",
        "3*n for n>0; 1 for n=0", "active semantic faces >= 2**n",
        LEAN_NO_ENCODER_THEOREM, False, False, False,
        "no encoder satisfying all five requirements exists for the unchanged "
        "flat target under the declared size measures",
    )
    if not result.verify():
        raise AssertionError("flat encoder boundary failed replay")
    return result


@dataclass(frozen=True)
class SharingMapBoundary:
    n: int
    circuit_to_flat_map: str
    circuit_operations: int
    expanded_active_faces: int
    positive_circuit_to_recursive_ef_map: str
    recursive_ef_inequalities: int
    recursive_ef_equations: int
    proof_dag_map_constructed: bool
    proof_dag_size_comparison_available: bool
    naive_shared_minkowski_projection_exact: bool
    lost_newton_vertices: int
    general_size_identification_claimed: bool

    def verify(self) -> bool:
        try:
            row = cube_encoding_row(self.n)
            control = CP.fanout_sharing_control()
        except (ArithmeticError, TypeError, ValueError):
            return False
        return (
            self.circuit_to_flat_map == FORGETFUL_MAP_ID
            and self.circuit_operations == row.circuit_operations.value
            and self.expanded_active_faces == row.flat_active_faces.value
            and self.positive_circuit_to_recursive_ef_map
            == "Work74.unrolled-positive-circuit-EF"
            and self.recursive_ef_inequalities
            == row.recursive_ef_inequalities.value
            and self.recursive_ef_equations == row.recursive_ef_equations.value
            and not self.proof_dag_map_constructed
            and not self.proof_dag_size_comparison_available
            and self.naive_shared_minkowski_projection_exact
            is control.failure_shared_projection_exact is False
            and self.lost_newton_vertices
            == len(set(control.failure_true_vertices)
                   - set(control.failure_shared_vertices)) == 4
            and not self.general_size_identification_claimed
        )


def sharing_map_boundary(n: int = 3) -> SharingMapBoundary:
    row = cube_encoding_row(n)
    control = CP.fanout_sharing_control()
    result = SharingMapBoundary(
        row.n, FORGETFUL_MAP_ID, row.circuit_operations.value,
        row.flat_active_faces.value, "Work74.unrolled-positive-circuit-EF",
        row.recursive_ef_inequalities.value, row.recursive_ef_equations.value,
        False, False, control.failure_shared_projection_exact,
        len(set(control.failure_true_vertices)
            - set(control.failure_shared_vertices)), False,
    )
    if not result.verify():
        raise AssertionError("sharing-map boundary failed replay")
    return result


_PIT_PREMISES = (
    "typed polynomial-size encoder for integer PIT circuits",
    "exact evaluator commutation",
    "sound lifted target moves",
    "kernel completeness of target connectivity",
    "polynomial encoded-object bound",
    "polynomial connectivity-certificate bound with polynomial verification",
)


@dataclass(frozen=True)
class PITConnectivityEvidence:
    typed_polynomial_encoder: bool
    evaluator_commutation: bool
    sound_lifted_moves: bool
    kernel_completeness: bool
    polynomial_object_bound: bool
    polynomial_certificate_bound: bool

    def __post_init__(self) -> None:
        if any(type(getattr(self, field.name)) is not bool for field in fields(self)):
            raise TypeError("PIT implication evidence fields must be exact Booleans")

    @property
    def all_discharged(self) -> bool:
        return all(getattr(self, field.name) for field in fields(self))


@dataclass(frozen=True)
class PITConnectivityBoundary:
    premises: tuple[str, ...]
    evidence: PITConnectivityEvidence
    scalar_pit_equivalence_reused: bool
    implication_active: bool
    unconditional_reduction_claimed: bool
    consequence: str

    def verify(self) -> bool:
        return (
            self.premises == _PIT_PREMISES
            and type(self.evidence) is PITConnectivityEvidence
            and self.scalar_pit_equivalence_reused
            and self.implication_active is self.evidence.all_discharged
            and not self.unconditional_reduction_claimed
            and self.consequence == (
                "if all premises hold, PIT maps to geometric connectivity and "
                "yes-instances have polynomially bounded verifiable paths"
            )
        )


def pit_connectivity_boundary(
    evidence: PITConnectivityEvidence | None = None,
) -> PITConnectivityBoundary:
    if evidence is None:
        evidence = PITConnectivityEvidence(False, False, False, False, False, False)
    if type(evidence) is not PITConnectivityEvidence:
        raise TypeError("PIT boundary requires exact premise evidence")
    result = PITConnectivityBoundary(
        _PIT_PREMISES, evidence, True, evidence.all_discharged, False,
        "if all premises hold, PIT maps to geometric connectivity and "
        "yes-instances have polynomially bounded verifiable paths",
    )
    if not result.verify():
        raise AssertionError("PIT conditional boundary failed replay")
    return result


@dataclass(frozen=True)
class EnrichedSyntaxBoundary:
    object_type: str
    exact_evaluator: bool
    exact_forgetful_expansion: bool
    expansion_size_charged: bool
    declared_local_circuit_moves: tuple[str, ...]
    sound_geometric_lifts: tuple[str, ...]
    connectivity_status: str
    uapoly_status: str
    carrier_move_status: str

    def verify(self) -> bool:
        return (
            self.object_type == CIRCUIT_MACROBALL_TYPE
            and self.exact_evaluator and self.exact_forgetful_expansion
            and self.expansion_size_charged
            and self.declared_local_circuit_moves == ()
            and self.sound_geometric_lifts == ()
            and self.connectivity_status == "conditional/unavailable"
            and self.uapoly_status == "conditional/unavailable"
            and self.carrier_move_status == "conditional/unavailable"
        )


def enriched_syntax_boundary() -> EnrichedSyntaxBoundary:
    result = EnrichedSyntaxBoundary(
        CIRCUIT_MACROBALL_TYPE, True, True, True, (), (),
        "conditional/unavailable", "conditional/unavailable",
        "conditional/unavailable",
    )
    if not result.verify():
        raise AssertionError("enriched syntax boundary failed replay")
    return result


NONCLAIMS = (
    "the flat-face lower bound is not a lower bound for general arithmetic circuits",
    "the supplied 2*n-1 operation circuit is not proved operation-minimal",
    "no extension-complexity lower bound follows from the flat-face theorem",
    "recursive EF inequalities are not identified with circuit or face sizes",
    "no proof-DAG size map from CircuitMacroball has been constructed",
    "CircuitMacroball has no declared sound local move or geometric lift",
    "connectivity, carrier moves, and UAPoly remain conditional for the enrichment",
    "PIT does not unconditionally reduce to geometric move connectivity here",
    "no deterministic polynomial-time algorithm or hardness result for PIT is claimed",
)


__all__ = [
    "FLAT_TARGET_TYPE", "FLAT_SIZE_MEASURE", "CIRCUIT_SOURCE_TYPE",
    "CIRCUIT_OPERATION_MEASURE", "CIRCUIT_ENCODING_MEASURE",
    "CIRCUIT_MACROBALL_TYPE", "FORGETFUL_MAP_ID", "LEAN_NO_ENCODER_THEOREM",
    "CircuitDomain", "SharedNodeRecord", "SharedCircuitDAG", "CircuitMacroball",
    "FlatOccurrencePresentation", "FlatMacroballSizeMap",
    "ForgetfulMacroballCertificate", "FlatCubeLowerBoundCertificate",
    "SizeMapValue", "CubeEncodingRow", "PolynomialSizeContract",
    "GrowthWitness", "GrowthSearchUnknown", "EncoderRequirementSpec",
    "FlatEncoderBoundary",
    "SharingMapBoundary", "PITConnectivityEvidence", "PITConnectivityBoundary",
    "EnrichedSyntaxBoundary", "NONCLAIMS", "canonical_digest",
    "shared_circuit_dag", "circuit_macroball", "expand_circuit_occurrences",
    "flat_macroball_size", "forget_to_macroball",
    "certify_flat_cube_lower_bound", "cube_encoding_row",
    "search_growth_witness", "encoder_requirement_specs",
    "flat_encoder_boundary", "sharing_map_boundary",
    "pit_connectivity_boundary", "enriched_syntax_boundary",
]
