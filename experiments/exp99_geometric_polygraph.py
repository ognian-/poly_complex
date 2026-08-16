"""Experiment 99 -- finite schematic geometric presentation.

This no-argument Work-84 gate treats the production presentation as hostile
serialized input.  It independently evaluates every literal semantic patch,
reconstructs locality and ground occurrences, and re-encodes the frozen
presentation digest before accepting any exact schema.  In particular, an
evidence digest is never used as a substitute for a zero defect.

The gate also keeps four boundaries explicit: structural isomorphisms are not
move generators, semantic inverses are not geometric lifts, a finite schema
tuple is not automatically a finite computad, and the signed-occurrence
presentation has no comparison map without literal endpoint data.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import FrozenInstanceError, asdict, fields, is_dataclass, replace
from enum import Enum
import hashlib
import inspect
import itertools
import json
from pathlib import Path
import re
import sys
from typing import Iterable, Mapping, Sequence
from unittest import mock

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import audit4_contracts as ac  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_polygraph as gp  # noqa: E402
from apoly import kernel_gap as kg  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp99 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def rejects_either(thunk, text: str = "") -> bool:
    try:
        thunk()
    except (TypeError, ValueError, ArithmeticError) as error:
        return not text or text in str(error)
    return False


def canonical_data(value: object) -> object:
    """Independent immutable JSON encoding, including enum type names."""

    if isinstance(value, sp.Basic):
        return {"sympy-srepr": sp.srepr(value)}
    if isinstance(value, Enum):
        return value.value
    if is_dataclass(value) and not isinstance(value, type):
        return {
            field.name: canonical_data(getattr(value, field.name))
            for field in fields(value)
        }
    if type(value) is tuple:
        return [canonical_data(item) for item in value]
    if type(value) is frozenset:
        return sorted(
            (canonical_data(item) for item in value),
            key=lambda item: json.dumps(item, sort_keys=True),
        )
    if type(value) is dict:
        return {
            str(key): canonical_data(item)
            for key, item in sorted(value.items(), key=lambda pair: repr(pair[0]))
        }
    if value is None or type(value) in (bool, int, str):
        return value
    raise TypeError(f"independent encoder refuses {type(value).__name__}")


def independent_digest(value: object) -> str:
    payload = json.dumps(
        canonical_data(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def all_frozen(value: object, seen: set[int] | None = None) -> bool:
    """Reject mutable containers recursively on a certificate surface."""

    visited = set() if seen is None else seen
    marker = id(value)
    if marker in visited:
        return True
    visited.add(marker)
    if type(value) in (list, dict, set, bytearray):
        return False
    if type(value) is tuple or type(value) is frozenset:
        return all(all_frozen(item, visited) for item in value)
    if is_dataclass(value) and not isinstance(value, type):
        params = getattr(type(value), "__dataclass_params__", None)
        return bool(params and params.frozen) and all(
            all_frozen(getattr(value, field.name), visited)
            for field in fields(value)
        )
    return True


def strict_tuple(value: object, role: str) -> tuple:
    if type(value) is not tuple:
        raise TypeError(f"{role} must be one exact tuple")
    return value


def independent_atomic_polynomial(label: am.AtomicLabel) -> sp.Expr:
    """Work-80 atomic semantics without calling ``AtomicLabel.polynomial``."""

    if type(label) is not am.AtomicLabel:
        raise TypeError("independent semantic evaluation needs AtomicLabel")
    if label.kind is am.LabelKind.ZERO:
        return sp.Integer(0)
    if label.kind is am.LabelKind.ONE:
        return sp.Integer(1)
    if label.kind is am.LabelKind.NEG_ONE:
        return sp.Integer(-1)
    if label.kind is not am.LabelKind.ATOM or type(label.atom_code) is not int:
        raise ValueError("malformed Work-80 atomic label")
    return sp.Symbol(f"x_{label.atom_code + 1}", integer=True)


def expanded_equal(left: sp.Expr, right: sp.Expr) -> bool:
    return sp.expand(left - right) == sp.Integer(0)


def independent_work79_bound(schema: ac.LocalSchema) -> tuple[int, int]:
    """Recompute the two Work-79 AST bounds without using ``schema.bound``."""

    if type(schema) is not ac.LocalSchema:
        raise TypeError("locality replay needs an exact Work-79 LocalSchema")
    if schema.level is not ac.GeneratorLevel.SCHEMA:
        raise ValueError("locality replay is defined at schema level")
    if schema.bound_policy is not ac.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE:
        raise ValueError("locality replay refuses a nonuniform bound policy")
    before = schema.before
    after = schema.after
    if type(before) is not ac.FinitePatchPattern \
            or type(after) is not ac.FinitePatchPattern:
        raise TypeError("locality replay needs closed finite patch ASTs")
    if before.interface_nodes != after.interface_nodes:
        raise ValueError("literal interfaces differ")
    before_size = len(before.nodes) + len(before.incidences) + len(before.guards)
    after_size = len(after.nodes) + len(after.incidences) + len(after.guards)
    return max(before_size, after_size), len(before.interface_nodes)


def independent_work79_schema_ok(schema: ac.LocalSchema) -> bool:
    """Inspect the closed AST rather than trusting its cached locality record."""

    try:
        changed, interface = independent_work79_bound(schema)
    except (TypeError, ValueError):
        return False
    nodes_before = {node.identifier: node for node in schema.before.nodes}
    nodes_after = {node.identifier: node for node in schema.after.nodes}
    if len(nodes_before) != len(schema.before.nodes) \
            or len(nodes_after) != len(schema.after.nodes):
        return False
    if any(type(guard) is not ac.StructuralGuard
           for guard in schema.before.guards + schema.after.guards):
        return False
    if any(node.label is not None
           and node.label.kind is ac.LabelTermKind.ATOM_VARIABLE
           and not re.fullmatch(r"[A-Za-z][A-Za-z0-9_.:-]*", node.label.token)
           for node in schema.before.nodes + schema.after.nodes):
        return False
    bound = schema.bound
    return (
        bound.policy is ac.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE
        and bound.changed_incidence_bound == changed
        and bound.outer_interface_bound == interface
        and "closed finite AST family" in bound.derived_from
    )


def independent_work79_pattern(patch: "gp.SemanticPatch") -> ac.FinitePatchPattern:
    """Encode oriented face cycles into a closed Work-79 incidence AST."""

    if type(patch) is not gp.SemanticPatch:
        raise TypeError("cyclic locality needs one literal SemanticPatch")
    vertex_nodes = tuple(
        ac.PatchNode(
            vertex.identifier, ac.PatchNodeSort.SEMANTIC_VERTEX, vertex.label,
        )
        for vertex in patch.vertices
    )
    face_nodes = tuple(
        ac.PatchNode(
            f"face_{face.identifier}", ac.PatchNodeSort.FACE, None,
        )
        for face in patch.faces
    )
    cyclic_nodes: list[ac.PatchNode] = []
    directed_incidences: list[ac.PatchIncidence] = []
    for face in patch.faces:
        face_key = f"face_{face.identifier}"
        for index, vertex in enumerate(face.cycle):
            following = face.cycle[(index + 1) % len(face.cycle)]
            previous = face.cycle[(index - 1) % len(face.cycle)]
            edge_key = (
                f"edge_{face.identifier}_{index}_"
                f"s{len(vertex)}_{vertex}_t{len(following)}_{following}"
            )
            corner_key = (
                f"corner_{face.identifier}_{index}_"
                f"p{len(previous)}_{previous}_v{len(vertex)}_{vertex}_"
                f"n{len(following)}_{following}"
            )
            cyclic_nodes.extend((
                ac.PatchNode(edge_key, ac.PatchNodeSort.EDGE, None),
                ac.PatchNode(corner_key, ac.PatchNodeSort.EDGE, None),
            ))
            directed_incidences.extend((
                ac.PatchIncidence(vertex, edge_key),
                ac.PatchIncidence(following, edge_key),
                ac.PatchIncidence(edge_key, face_key),
                ac.PatchIncidence(vertex, corner_key),
                ac.PatchIncidence(corner_key, face_key),
            ))
    return ac.FinitePatchPattern(
        vertex_nodes + face_nodes + tuple(cyclic_nodes),
        tuple(sorted(
            directed_incidences, key=lambda row: (row.lower, row.upper),
        )),
        patch.interface_vertices,
    )


def independent_directed_incidence_delta(
    source: "gp.SemanticPatch",
    target: "gp.SemanticPatch",
) -> tuple[int, int, int]:
    """Return source-only, target-only, and symmetric bounded delta counts."""

    before = {
        (row.lower, row.upper)
        for row in independent_work79_pattern(source).incidences
    }
    after = {
        (row.lower, row.upper)
        for row in independent_work79_pattern(target).incidences
    }
    source_only = len(before - after)
    target_only = len(after - before)
    return source_only, target_only, max(source_only, target_only)


def independent_substitution_map(substitution: "gp.Substitution") \
        -> dict[str, am.AtomicLabel]:
    if type(substitution) is not gp.Substitution:
        raise TypeError("semantic substitution must be an exact Substitution")
    images = strict_tuple(substitution.images, "substitution images")
    answer: dict[str, am.AtomicLabel] = {}
    for item in images:
        if type(item) is not tuple or len(item) != 2:
            raise TypeError("substitution images are exact pairs")
        variable, label = item
        if type(variable) is not str or not variable:
            raise TypeError("substitution variables are nonempty strings")
        if variable in answer:
            raise ValueError("substitution variables cannot repeat")
        if type(label) is not am.AtomicLabel:
            raise TypeError("substitution images use Work-80 AtomicLabel values")
        answer[variable] = label
    return answer


def independent_label_term(
    term: ac.LabelTerm,
    substitution: Mapping[str, am.AtomicLabel],
) -> sp.Expr:
    if type(term) is not ac.LabelTerm:
        raise TypeError("symbolic vertices need exact Work-79 LabelTerm values")
    if term.kind is ac.LabelTermKind.CONSTANT:
        return {"-1": sp.Integer(-1), "0": sp.Integer(0),
                "1": sp.Integer(1)}[term.token]
    if term.kind is ac.LabelTermKind.ATOM_VARIABLE:
        if term.token not in substitution:
            raise ValueError("substitution is not total on endpoint variables")
        return independent_atomic_polynomial(substitution[term.token])
    raise ValueError("inert labels cannot decorate semantic patch vertices")


def independent_symbolic_term(term: ac.LabelTerm) -> sp.Expr:
    if type(term) is not ac.LabelTerm:
        raise TypeError("symbolic evaluation needs one Work-79 LabelTerm")
    if term.kind is ac.LabelTermKind.CONSTANT:
        return {"-1": sp.Integer(-1), "0": sp.Integer(0),
                "1": sp.Integer(1)}[term.token]
    if term.kind is ac.LabelTermKind.ATOM_VARIABLE:
        return sp.Symbol(term.token, integer=True)
    raise ValueError("inert labels cannot enter semantic Phi")


def independent_symbolic_patch_expression(patch: "gp.SemanticPatch") -> sp.Expr:
    if type(patch) is not gp.SemanticPatch:
        raise TypeError("symbolic evaluation needs one SemanticPatch")
    labels = {
        vertex.identifier: independent_symbolic_term(vertex.label)
        for vertex in strict_tuple(patch.vertices, "symbolic vertices")
    }
    if len(labels) != len(patch.vertices):
        raise ValueError("symbolic vertex identifiers repeat")
    total: sp.Expr = sp.Integer(0)
    seen: set[str] = set()
    for face in strict_tuple(patch.faces, "symbolic faces"):
        if type(face) is not gp.SymbolicFace or face.identifier in seen:
            raise ValueError("symbolic faces are malformed or repeated")
        seen.add(face.identifier)
        product: sp.Expr = sp.Integer(1)
        for vertex_key in strict_tuple(face.cycle, "symbolic face cycle"):
            if vertex_key not in labels:
                raise ValueError("symbolic face uses an undeclared vertex")
            product *= labels[vertex_key]
        total += product
    return sp.expand(total)


def independent_patch_polynomial(
    patch: "gp.SemanticPatch",
    substitution: "gp.Substitution",
) -> sp.Expr:
    """Literal Work-80 macroface sum on a symbolic local endpoint."""

    if type(patch) is not gp.SemanticPatch:
        raise TypeError("independent endpoint evaluation needs SemanticPatch")
    submap = independent_substitution_map(substitution)
    vertices = strict_tuple(patch.vertices, "symbolic vertices")
    faces_ = strict_tuple(patch.faces, "symbolic faces")
    labels: dict[str, sp.Expr] = {}
    for vertex in vertices:
        if type(vertex) is not gp.SymbolicVertex:
            raise TypeError("symbolic patch contains a foreign vertex")
        if vertex.identifier in labels:
            raise ValueError("symbolic vertex identifiers repeat")
        labels[vertex.identifier] = independent_label_term(vertex.label, submap)
    total: sp.Expr = sp.Integer(0)
    for face in faces_:
        if type(face) is not gp.SymbolicFace:
            raise TypeError("symbolic patch contains a foreign face")
        product: sp.Expr = sp.Integer(1)
        for vertex_key in strict_tuple(face.cycle, "symbolic face cycle"):
            if vertex_key not in labels:
                raise ValueError("symbolic face uses an undeclared vertex")
            product *= labels[vertex_key]
        total += product
    return sp.expand(total)


def independent_ground_patch(
    patch: "gp.SemanticPatch",
    substitution: "gp.Substitution",
) -> "gp.GroundSemanticPatch":
    """Instantiate literal syntax without the production grounding helper."""

    if type(patch) is not gp.SemanticPatch:
        raise TypeError("independent grounding needs one SemanticPatch")
    submap = independent_substitution_map(substitution)
    if set(submap) != set(patch.label_variables):
        raise ValueError("independent grounding requires a total exact substitution")
    labels = tuple(
        (
            vertex.identifier,
            submap[vertex.label.token]
            if vertex.label.kind is ac.LabelTermKind.ATOM_VARIABLE
            else {
                "-1": am.AtomicLabel.neg_one(),
                "0": am.AtomicLabel.zero(),
                "1": am.AtomicLabel.one(),
            }[vertex.label.token],
        )
        for vertex in patch.vertices
    )
    faces_ = tuple(
        gp.GroundFace(face.identifier, face.cycle) for face in patch.faces
    )
    return gp.GroundSemanticPatch(
        labels, faces_, patch.interface_vertices, patch.fine_cells,
    )


def independent_symbolic_defect(
    source: "gp.SemanticPatch",
    target: "gp.SemanticPatch",
    substitution: "gp.Substitution",
) -> sp.Expr:
    """The literal source-minus-target defect in ``ZZ[X]``."""

    return sp.expand(
        independent_patch_polynomial(source, substitution)
        - independent_patch_polynomial(target, substitution)
    )


def independent_ground_polynomial(patch: "gp.GroundSemanticPatch") -> sp.Expr:
    if type(patch) is not gp.GroundSemanticPatch:
        raise TypeError("ground evaluation needs an exact GroundSemanticPatch")
    labels = dict(strict_tuple(patch.vertex_labels, "ground vertex labels"))
    if len(labels) != len(patch.vertex_labels):
        raise ValueError("ground vertex identifiers repeat")
    total: sp.Expr = sp.Integer(0)
    for face in strict_tuple(patch.faces, "ground faces"):
        if type(face) is not gp.GroundFace:
            raise TypeError("ground patch contains a foreign face")
        product: sp.Expr = sp.Integer(1)
        for vertex_key in strict_tuple(face.cycle, "ground face cycle"):
            if vertex_key not in labels:
                raise ValueError("ground face uses an undeclared vertex")
            product *= independent_atomic_polynomial(labels[vertex_key])
        total += product
    return sp.expand(total)


def independent_occurrence_counter(
    patch: "gp.GroundSemanticPatch",
) -> Counter[tuple[int, tuple[int, ...]]]:
    if type(patch) is not gp.GroundSemanticPatch:
        raise TypeError("occurrence extraction needs GroundSemanticPatch")
    labels = dict(patch.vertex_labels)
    answer: Counter[tuple[int, tuple[int, ...]]] = Counter()
    for face in patch.faces:
        row = tuple(labels[vertex] for vertex in face.cycle)
        if any(label.kind is am.LabelKind.ZERO for label in row):
            continue
        sign = -1 if sum(
            label.kind is am.LabelKind.NEG_ONE for label in row
        ) % 2 else 1
        atoms = tuple(sorted(
            int(label.atom_code) for label in row
            if label.kind is am.LabelKind.ATOM and label.atom_code is not None
        ))
        answer[(sign, atoms)] += 1
    return answer


def independent_occurrence_polynomial(bag: am.OccurrenceBag) -> sp.Expr:
    """Evaluate a signed bag without its production polynomial methods."""

    if type(bag) is not am.OccurrenceBag:
        raise TypeError("signed evaluation needs an exact OccurrenceBag")
    total: sp.Expr = sp.Integer(0)
    for occurrence in strict_tuple(bag.occurrences, "signed occurrences"):
        if type(occurrence) is not am.SignedOccurrence:
            raise TypeError("signed bags contain exact SignedOccurrence rows")
        term: sp.Expr = sp.Integer(occurrence.sign)
        for atom in strict_tuple(occurrence.atoms, "signed occurrence atoms"):
            if type(atom) is not int or atom < 0:
                raise TypeError("signed occurrence atoms are exact nonnegative codes")
            term *= sp.Symbol(f"x_{atom + 1}", integer=True)
        total += term
    return sp.expand(total)


def independent_ground_stabilizer(
    patch: "gp.GroundSemanticPatch",
) -> tuple[kg.FinitePermutation, ...]:
    """Exhaust every boundary-fixed label-preserving vertex permutation."""

    if type(patch) is not gp.GroundSemanticPatch:
        raise TypeError("stabilizer oracle needs GroundSemanticPatch")
    order = tuple(vertex for vertex, _ in patch.vertex_labels)
    labels = dict(patch.vertex_labels)
    position = {vertex: index for index, vertex in enumerate(order)}
    boundary = set(patch.interface_vertices)
    original_cycles = tuple(sorted(face.cycle for face in patch.faces))
    answer = []
    free_groups: dict[am.AtomicLabel, list[int]] = {}
    for index, vertex in enumerate(order):
        if vertex not in boundary:
            free_groups.setdefault(labels[vertex], []).append(index)
    groups = tuple(
        tuple(indices)
        for _, indices in sorted(free_groups.items(), key=lambda row: row[0])
    )
    choices = tuple(tuple(itertools.permutations(group)) for group in groups)
    for group_images in itertools.product(*choices) if choices else ((),):
        images_list = list(range(len(order)))
        for group, permuted in zip(groups, group_images):
            for source_index, target_index in zip(group, permuted):
                images_list[source_index] = target_index
        images = tuple(images_list)
        rename = {
            order[index]: order[images[index]] for index in range(len(order))
        }
        transported = tuple(sorted(
            min(
                tuple(rename[vertex] for vertex in face.cycle)[offset:]
                + tuple(rename[vertex] for vertex in face.cycle)[:offset]
                for offset in range(len(face.cycle))
            )
            for face in patch.faces
        ))
        if transported == original_cycles:
            answer.append(kg.FinitePermutation(tuple(images)))
    return tuple(sorted(answer))


def primitive_semantic_panel() -> dict[str, object]:
    section("A. Independent literal semantic and locality oracles")
    atom = ac.LabelTerm(ac.LabelTermKind.ATOM_VARIABLE, "a")
    one = ac.LabelTerm(ac.LabelTermKind.CONSTANT, "1")
    zero = ac.LabelTerm(ac.LabelTermKind.CONSTANT, "0")
    vertices = (
        gp.SymbolicVertex("p", atom),
        gp.SymbolicVertex("q", one),
        gp.SymbolicVertex("r", one),
    )
    source = gp.SemanticPatch(
        vertices, (gp.SymbolicFace("f", ("p", "q", "r")),),
        ("p", "q"), ("fine0",),
    )
    rotated = gp.SemanticPatch(
        vertices, (gp.SymbolicFace("f", ("q", "r", "p")),),
        ("p", "q"), ("fine0",),
    )
    substitution = gp.Substitution(
        "a-to-x1", (("a", am.AtomicLabel.atom(0)),),
    )
    ground = gp.GroundSemanticPatch(
        (
            ("p", am.AtomicLabel.atom(0)),
            ("q", am.AtomicLabel.one()),
            ("r", am.AtomicLabel.one()),
        ),
        (gp.GroundFace("f", ("p", "q", "r")),),
        ("p", "q"), ("fine0",),
    )
    x1 = sp.Symbol("x_1", integer=True)
    check("A1 symbolic endpoint syntax retains exact Work-79 label terms",
          all(type(vertex.label) is ac.LabelTerm for vertex in source.vertices)
          and source.label_variables == ("a",))
    check("A2 cyclic rotation is canonical but literal orientation is retained",
          source == rotated
          and gp.SymbolicFace("f", ("p", "r", "q"))
          != gp.SymbolicFace("f", ("p", "q", "r")))
    check("A3 the independent symbolic evaluator reconstructs the literal monomial",
          expanded_equal(independent_symbolic_patch_expression(source),
                         sp.Symbol("a", integer=True)))
    check("A4 production symbolic evaluation agrees with the independent evaluator",
          expanded_equal(source.expression,
                         independent_symbolic_patch_expression(source)))
    check("A5 total substitution uses an actual Work-80 atomic label",
          independent_substitution_map(substitution)
          == {"a": am.AtomicLabel.atom(0)})
    check("A6 independent grounding evaluates through Work-80 atom conventions",
          expanded_equal(independent_patch_polynomial(source, substitution), x1))
    check("A7 an independently formed ground patch has the same polynomial",
          expanded_equal(independent_ground_polynomial(ground), x1)
          and expanded_equal(ground.polynomial, x1))
    check("A8 signed occurrence extraction is independently literal",
          independent_occurrence_counter(ground) == Counter({(1, (0,)): 1})
          and Counter(
              (row.sign, row.atoms) for row in ground.occurrence_bag.occurrences
          ) == Counter({(1, (0,)): 1}))
    zero_patch = gp.SemanticPatch(
        (
            gp.SymbolicVertex("p", atom),
            gp.SymbolicVertex("q", one),
            gp.SymbolicVertex("r", zero),
        ),
        (gp.SymbolicFace("f", ("p", "q", "r")),),
        ("p", "q"),
    )
    check("A9 an original semantic zero kills a face syntactically and algebraically",
          expanded_equal(independent_patch_polynomial(zero_patch, substitution), 0))
    check("A10 mutable patch, face, and substitution tables fail closed",
          rejects(lambda: gp.SemanticPatch(
              list(vertices), source.faces, source.interface_vertices,  # type: ignore[arg-type]
          ), TypeError, "tuple")
          and rejects(lambda: gp.SymbolicFace(
              "f", ["p", "q", "r"],  # type: ignore[arg-type]
          ), TypeError, "immutable")
          and rejects(lambda: gp.Substitution(
              "bad", [("a", am.AtomicLabel.atom(0))],  # type: ignore[arg-type]
          ), TypeError, "immutable"))
    check("A11 regular faces reject repeated or undeclared vertices",
          rejects(lambda: gp.SymbolicFace("f", ("p", "q", "p")),
                  ValueError, "repeat")
          and rejects(lambda: gp.SemanticPatch(
              vertices, (gp.SymbolicFace("f", ("p", "q", "s")),),
              ("p",),
          ), ValueError, "undeclared"))
    check("A12 hidden fresh atom variables require a total substitution",
          rejects(lambda: independent_patch_polynomial(
              source, gp.Substitution("empty", ()),
          ), ValueError, "not total"))
    check("A13 Boolean atom codes cannot cross the Work-80 label boundary",
          rejects(lambda: am.AtomicLabel.atom(True), ValueError, "exact"))
    check("A14 the independent Work-79 oracle rejects nonuniform policies",
          rejects(lambda: independent_work79_bound("toy"), TypeError,
                  "Work-79 LocalSchema"))
    check("A15 every primitive fixture is recursively immutable",
          all(all_frozen(value) for value in (
              source, rotated, substitution, ground, zero_patch,
          )))
    return {
        "source": source,
        "substitution": substitution,
        "ground": ground,
    }


def evidence_and_matcher_attack_panel(primitives: dict[str, object]) -> None:
    section("B. Evidence, matcher, context, and rejection type attacks")
    source = primitives["source"]
    substitution = primitives["substitution"]
    assert type(source) is gp.SemanticPatch
    assert type(substitution) is gp.Substitution
    defect = gp.symbolic_defect(source, source)
    independent = sp.expand(
        independent_symbolic_patch_expression(source)
        - independent_symbolic_patch_expression(source)
    )
    check("B1 exact, quotient, debt, and rejected evidence are disjoint nominal cases",
          tuple(gp.SemanticEvidenceKind) == (
              gp.SemanticEvidenceKind.EXACT,
              gp.SemanticEvidenceKind.QUOTIENT,
              gp.SemanticEvidenceKind.DEBT,
              gp.SemanticEvidenceKind.REJECTED,
          ) and len({row.value for row in gp.SemanticEvidenceKind}) == 4)
    check("B2 symbolic defect is recomputed from endpoints rather than its digest",
          defect.verifies(source, source)
          and expanded_equal(defect.expanded_defect, independent)
          and expanded_equal(defect.source_expression,
                             independent_symbolic_patch_expression(source)))
    check("B3 changing the retained expression invalidates the defect certificate",
          not replace(defect, expanded_defect=sp.Integer(1)).verifies(source, source)
          and not replace(
              defect, source_expression=defect.source_expression + 1,
          ).verifies(source, source))
    finite = gp.ContextWindow(
        4, 3, ("left_whisker", "right_whisker"),
        ("empty", "one_face"), gp.ContextIndexKind.BOUNDED_TABLE,
    )
    unbounded = replace(
        finite,
        index_kind=gp.ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE,
    )
    whole = replace(finite, rewrites_whole_context=True)
    check("B4 a bounded context transports an unchanged word through finite generators",
          finite.locally_admissible
          and finite.changed_incidence_bound == 4
          and finite.inspected_incidence_bound == 3)
    check("B5 an unbounded list metavariable is never a bounded context window",
          not unbounded.locally_admissible
          and unbounded.index_kind
          is gp.ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE)
    check("B6 rewriting the whole context is rejected independently of finite tuple size",
          not whole.locally_admissible and whole.rewrites_whole_context)
    check("B7 target-aware, Phi-oracle, and global-search matchers are explicit failures",
          set(gp.MatcherKind) == {
              gp.MatcherKind.SOURCE_STRUCTURAL,
              gp.MatcherKind.TARGET_AWARE,
              gp.MatcherKind.PHI_ORACLE,
              gp.MatcherKind.GLOBAL_SEARCH,
          })
    check("B8 matcher and context enums reject callable or string aliases",
          rejects(lambda: gp.ContextWindow(
              2, 2, ("c",), ("g",), "finite-context-generators",  # type: ignore[arg-type]
          ), TypeError, "typed")
          and rejects(lambda: gp.ContextWindow(
              2, 2, ("c",), ("g",), gp.ContextIndexKind.BOUNDED_TABLE,
              1,  # type: ignore[arg-type]
          ), TypeError, "bool"))
    check("B9 Boolean and zero bounds cannot exploit integer truthiness",
          rejects(lambda: gp.ContextWindow(
              True, 2, ("c",), ("g",), gp.ContextIndexKind.BOUNDED_TABLE,
          ), TypeError, "exact positive")
          and rejects(lambda: gp.ContextWindow(
              2, 0, ("c",), ("g",), gp.ContextIndexKind.BOUNDED_TABLE,
          ), TypeError, "positive"))
    check("B10 mutable or duplicate context indexes fail closed",
          rejects(lambda: gp.ContextWindow(
              2, 2, ["c"], ("g",), gp.ContextIndexKind.BOUNDED_TABLE,  # type: ignore[arg-type]
          ), TypeError, "tuple")
          and rejects(lambda: gp.ContextWindow(
              2, 2, ("c", "c"), ("g",),
              gp.ContextIndexKind.BOUNDED_TABLE,
          ), ValueError, "repeat"))
    evaluator = gp.Work80EvaluatorAdapter(
        "adapter.work80.atomic-macroface-Phi-v1",
        "ZZ[X]",
        "AtomicLabel.polynomial followed by literal semantic macroface product-sum",
    )
    check("B11 the concrete Work-80 adapter agrees with independent grounded evaluation",
          expanded_equal(
              evaluator.evaluate(source, substitution),
              independent_patch_polynomial(source, substitution),
          ))
    check("B12 a forged Work-80 adapter identifier fails before evaluation",
          rejects(lambda: replace(
              evaluator, identifier="adapter.detached-toy",
          ).evaluate(source, substitution), ValueError, "unknown"))
    check("B13 semantic admission retains an unresolved Work-85 lift obligation",
          tuple(gp.LiftObligationStatus) == (
              gp.LiftObligationStatus.UNRESOLVED_WORK85,
              gp.LiftObligationStatus.DISCHARGED,
              gp.LiftObligationStatus.REFUTED,
          ))
    check("B14 Boolean lift status cannot impersonate nominal evidence",
          type(True) is not gp.LiftObligationStatus
          and not isinstance(True, gp.LiftObligationStatus))
    rejected = gp.RejectedSchema(
        "candidate.rejected", "test-family", source, source,
        gp.SemanticEvidenceKind.REJECTED,
        gp.FailureGate.SEMANTIC_SOUNDNESS,
        (gp.FailureGate.SEMANTIC_SOUNDNESS, gp.FailureGate.LOCALITY),
        "literal defect is nonzero before locality is considered",
    )
    check("B15 a rejection retains the first failure in the frozen gate order",
          rejected.first_failed_gate is gp.FailureGate.SEMANTIC_SOUNDNESS
          and rejected.failed_gates[0] is gp.FailureGate.SEMANTIC_SOUNDNESS)
    check("B16 a later failure cannot overwrite the first failed gate",
          rejects(lambda: replace(
              rejected, first_failed_gate=gp.FailureGate.LOCALITY,
          ), ValueError, "first failed"))
    check("B17 mutable rejected-gate data cannot cross the evidence boundary",
          rejects(lambda: gp.RejectedSchema(
              "candidate.mutable", "test-family", source, source,
              gp.SemanticEvidenceKind.REJECTED,
              gp.FailureGate.LOCALITY,
              [gp.FailureGate.LOCALITY],  # type: ignore[arg-type]
              "mutable failure record",
          ), TypeError, "tuple"))
    check("B18 all primitive attack records remain recursively immutable",
          all(all_frozen(value) for value in (
              defect, finite, unbounded, whole, evaluator, rejected,
          )))
    check("B19 a hidden list token cannot masquerade as a label variable",
          rejects(lambda: gp.Substitution(
              "hidden", (("*rest", am.AtomicLabel.atom(0)),),
          ), TypeError, "AtomicLabel"))
    check("B20 hidden whole-input tokens cannot enter ground face cycles",
          rejects(lambda: gp.GroundFace(
              "f", ("p", "q", "*rest"),
          ), ValueError, "regular"))
    ground = primitives["ground"]
    assert type(ground) is gp.GroundSemanticPatch
    check("B21 duplicate ground interfaces and faces fail nominal construction",
          rejects(lambda: replace(
              ground, interface_vertices=("p", "p"),
          ), ValueError, "repeat")
          and rejects(lambda: replace(
              ground, faces=ground.faces + ground.faces,
          ), ValueError))
    check("B22 ground fine-cell indexes are finite, unique, and canonical",
          rejects(lambda: replace(
              ground, fine_cells=("z", "a"),
          ), ValueError, "canonical")
          and rejects(lambda: replace(
              ground, fine_cells=("a", "a"),
          ), ValueError, "unique"))


def presentation_panel(probe: "gp.SemanticPresentationProbe") -> None:
    section("C. Frozen semantic presentation, adapters, and digest")
    presentation = probe.presentation
    schemas = presentation.schemas
    expected_families = (
        "zero-port-transport",
        "local-face-isolation",
        "neutral-one-insertion",
        "adjacent-factor-transposition",
        "sign-pair-transport",
        "zero-scaffold-reduction",
        "sector-splitting",
        "opposite-sign-birth-death",
        "correction-wallet-transport",
    )
    check("C1 the canonical M_h^sem presentation replays in full",
          type(presentation) is gp.SemanticCandidatePresentation
          and presentation.verifies()
          and presentation.name == "M_h^sem")
    check("C2 all nine requested candidate families receive two directed schemata",
          tuple(row[0] for row in presentation.candidate_census) == expected_families
          and all(row[1:] == (2, "admitted-exact-with-unresolved-Work85-lifts")
                  for row in presentation.candidate_census)
          and Counter(schema.family for schema in schemas)
          == Counter({family: 2 for family in expected_families}))
    check("C3 exactly eighteen semantically exact forward/reverse schemata are admitted",
          len(schemas) == 18
          and all(schema.evidence_kind is gp.SemanticEvidenceKind.EXACT
                  and schema.semantically_exact and schema.verifies()
                  for schema in schemas))
    check("C4 quotient and balanced-debt controls remain outside exact admission",
          len(presentation.quotient_schemas) == 2
          and len(presentation.debt_schemas) == 2
          and all(row.evidence_kind is gp.SemanticEvidenceKind.QUOTIENT
                  for row in presentation.quotient_schemas)
          and all(row.evidence_kind is gp.SemanticEvidenceKind.DEBT
                  for row in presentation.debt_schemas)
          and not set(presentation.quotient_schemas + presentation.debt_schemas) & set(schemas))
    check("C5 every symbolic defect is independently rebuilt from literal endpoints",
          all(
              expanded_equal(
                  schema.defect.source_expression,
                  independent_symbolic_patch_expression(schema.source),
              )
              and expanded_equal(
                  schema.defect.target_expression,
                  independent_symbolic_patch_expression(schema.target),
              )
              and expanded_equal(
                  schema.defect.expanded_defect,
                  independent_symbolic_patch_expression(schema.source)
                  - independent_symbolic_patch_expression(schema.target),
              )
              for schema in (
                  schemas + presentation.quotient_schemas
                  + presentation.debt_schemas
              )
          ))
    check("C6 every admitted defect vanishes symbolically before any evidence digest",
          all(expanded_equal(
              independent_symbolic_patch_expression(schema.source),
              independent_symbolic_patch_expression(schema.target),
          ) for schema in schemas))
    check("C7 every allowed substitution independently preserves Work-80 Phi",
          all(
              expanded_equal(
                  independent_patch_polynomial(schema.source, substitution),
                  independent_patch_polynomial(schema.target, substitution),
              )
              for schema in schemas for substitution in schema.substitutions
          ))
    check("C8 each exact schema carries a concrete replayable Work-80 evaluator adapter",
          all(
              schema.work80_adapter.identifier
              == "adapter.work80.atomic-macroface-Phi-v1"
              and schema.work80_adapter.coefficient_ring == "ZZ[X]"
              and schema.work80_adapter.verifies(schema)
              for schema in schemas
          ))
    check("C9 each schema's Work-79 AST and finite bound are independently reconstructed",
          all(
              independent_work79_schema_ok(schema.work79_adapter.local_schema)
              and independent_work79_bound(schema.work79_adapter.local_schema)
              == (
                  schema.work79_adapter.finite_bound.changed_incidence_bound,
                  schema.work79_adapter.finite_bound.outer_interface_bound,
              )
              and schema.work79_adapter.verifies(schema)
              for schema in schemas
          ))
    check("C10 source-only matching and uniformly bounded context are literal on every schema",
          all(schema.matcher is gp.MatcherKind.SOURCE_STRUCTURAL
                  and schema.context.locally_admissible
                  and schema.changed_incidences
                  <= schema.context.changed_incidence_bound
              for schema in schemas))
    lookup = {schema.identifier: schema for schema in schemas}
    check("C11 every semantic inverse literally swaps endpoints and points back",
          all(
              schema.inverse_schema_key in lookup
              and lookup[schema.inverse_schema_key].source == schema.target
              and lookup[schema.inverse_schema_key].target == schema.source
              and lookup[schema.inverse_schema_key].inverse_schema_key
              == schema.identifier
              for schema in schemas
          ))
    check("C12 semantic inverses retain unresolved geometric lift obligations",
          all(schema.lift_obligation.status
                  is gp.LiftObligationStatus.UNRESOLVED_WORK85
              for schema in schemas)
          and all("Work 85" in schema.lift_obligation.statement
                  for schema in schemas))
    check("C13 all six ordered rejection gates have a retained first witness",
          set(row.first_failed_gate for row in presentation.rejected)
          == set(gp.FailureGate)
          and len(presentation.rejected) == 6
          and all(row.evidence_kind is gp.SemanticEvidenceKind.REJECTED
                  for row in presentation.rejected))
    check("C14 the presentation digest equals an independent full-payload encoding",
          presentation.semantic_locality_digest
          == independent_digest(presentation.canonical_payload))
    mutated_census = (
        (presentation.candidate_census[0][0], 1, "forged"),
    ) + presentation.candidate_census[1:]
    forged_presentation = replace(
        presentation,
        candidate_census=mutated_census,
        semantic_locality_digest=presentation.semantic_locality_digest,
    )
    check("C15 a post-freeze census mutation is detected despite retaining the digest",
          independent_digest(forged_presentation.canonical_payload)
          != presentation.semantic_locality_digest
          and not forged_presentation.verifies())
    forged_nonclaims = replace(
        presentation,
        nonclaims=presentation.nonclaims + ("completeness",),
        semantic_locality_digest=presentation.semantic_locality_digest,
    )
    check("C16 the digest binds nonclaims and the complete presentation payload",
          independent_digest(forged_nonclaims.canonical_payload)
          != presentation.semantic_locality_digest
          and not forged_nonclaims.verifies())
    target_aware = replace(schemas[0], matcher=gp.MatcherKind.TARGET_AWARE)
    oracle_aware = replace(schemas[0], matcher=gp.MatcherKind.PHI_ORACLE)
    check("C17 target-aware and Phi-oracle matchers cannot enter exact admission",
          not target_aware.verifies() and not oracle_aware.verifies())
    whole_context = replace(
        schemas[0], context=replace(
            schemas[0].context, rewrites_whole_context=True,
        ),
    )
    unbounded_context = replace(
        schemas[0], context=replace(
            schemas[0].context,
            index_kind=gp.ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE,
        ),
    )
    check("C18 whole-input and unbounded list contexts fail schema replay",
          not whole_context.verifies() and not unbounded_context.verifies())
    quotient_as_exact = replace(
        presentation.quotient_schemas[0],
        evidence_kind=gp.SemanticEvidenceKind.EXACT,
    )
    debt_as_exact = replace(
        presentation.debt_schemas[0],
        evidence_kind=gp.SemanticEvidenceKind.EXACT,
    )
    check("C19 quotient and balanced-debt evidence cannot be relabelled exact",
          not quotient_as_exact.verifies() and not debt_as_exact.verifies())
    wrong_inverse = replace(schemas[0], inverse_schema_key=schemas[0].identifier)
    discharged_lift = replace(
        schemas[0], lift_obligation=replace(
            schemas[0].lift_obligation,
            status=gp.LiftObligationStatus.DISCHARGED,
        ),
    )
    check("C20 a mismatched inverse and premature geometric lift fail admission",
          not replace(
              presentation,
              admitted=(wrong_inverse,) + schemas[1:],
          ).verifies()
          and not discharged_lift.verifies())
    detached_work79 = replace(
        schemas[0], work79_adapter=replace(
            schemas[0].work79_adapter,
            identifier="adapter.detached-toy",
        ),
    )
    detached_work80 = replace(
        schemas[0], work80_adapter=replace(
            schemas[0].work80_adapter,
            identifier="adapter.detached-toy",
        ),
    )
    check("C21 detached toy locality/evaluator adapters cannot certify a schema",
          not detached_work79.verifies() and not detached_work80.verifies())
    check("C22 structural reindexings are separate from the admitted move registry",
          all(type(row) is gp.StructuralIsomorphism and row.verifies()
              for row in presentation.structural_isomorphisms)
          and not any(isinstance(row, gp.StructuralIsomorphism) for row in schemas))
    check("C23 every presentation component is recursively immutable",
          all_frozen(presentation))
    check("C24 every schema declares the same explicit finite atomic alphabet",
          all(schema.label_alphabet.atoms == (
              am.AtomicLabel.atom(0), am.AtomicLabel.atom(1),
          ) for schema in schemas)
          and all(schema.label_alphabet.constant_policy.startswith(
              "the constants -1, 0, and 1 are fixed",
          ) for schema in schemas))
    check("C25 every allowed substitution table is the independent full Cartesian action",
          all(
              tuple(row.images for row in schema.substitutions)
              == tuple(
                  tuple(zip(schema.variables, images))
                  for images in itertools.product(
                      schema.label_alphabet.atoms,
                      repeat=len(schema.variables),
                  )
              )
              for schema in schemas
          ))
    two_variable = next(schema for schema in schemas if len(schema.variables) == 2)
    check("C26 two ad hoc samples cannot masquerade as the complete label action",
          len(two_variable.substitutions) == 4
          and not replace(
              two_variable, substitutions=two_variable.substitutions[:2],
          ).verifies())
    undeclared = replace(
        two_variable.substitutions[0],
        images=tuple(
            (variable, am.AtomicLabel.atom(31) if index == 0 else label)
            for index, (variable, label)
            in enumerate(two_variable.substitutions[0].images)
        ),
    )
    check("C27 undeclared atom 31 cannot enter an otherwise total substitution",
          not replace(
              two_variable,
              substitutions=(undeclared,) + two_variable.substitutions[1:],
          ).verifies())
    registry = presentation.work79_forward_registry
    declaration_by_schema = {
        declaration.schema.identifier: declaration
        for declaration in registry.declarations
    }
    check("C28 exact admission is tied to one actual Work-79 forward registry",
          registry.registry_id == "work84.M_h_sem.forward-registry-v1"
          and registry.presentation_version == "M_h^sem/v1"
          and set(declaration_by_schema) == set(lookup)
          and all(
              registry.admits(declaration_by_schema[schema.identifier])
              and declaration_by_schema[schema.identifier].schema
              == schema.work79_adapter.local_schema
              and declaration_by_schema[schema.identifier].origin_work == 84
              for schema in schemas
          ))
    detached_registry = replace(registry, registry_id="detached.toy.registry")
    detached_presentation = replace(
        presentation,
        work79_forward_registry=detached_registry,
    )
    detached_presentation = replace(
        detached_presentation,
        semantic_locality_digest=independent_digest(
            detached_presentation.canonical_payload,
        ),
    )
    check("C29 a detached self-consistent Work-79 registry cannot certify M_h^sem",
          detached_registry.admits(detached_registry.declarations[0])
          and not detached_presentation.verifies())
    schema = schemas[0]
    inverse = lookup[schema.inverse_schema_key]
    swapped_lift = replace(
        schema.lift_obligation,
        source=inverse.source,
        target=inverse.target,
        oriented_interface=tuple(
            inverse.source.vertex_map[key]
            for key in inverse.source.interface_vertices
        ),
        local_schema=inverse.work79_adapter.local_schema,
        context=inverse.context,
        locality_coordinates=(
            inverse.changed_semantic_cells,
            inverse.changed_fine_cells,
            inverse.changed_incidences,
        ),
        source_digest="0" * 64,
        target_digest="0" * 64,
        interface_digest="0" * 64,
        locality_digest="0" * 64,
    )
    with mock.patch.object(gp, "_digest", return_value="0" * 64):
        swapped_replays_under_collision = swapped_lift.verifies(schema)
    check("C30 forced digest collisions cannot swap literal carrier-lift obligations",
          not swapped_replays_under_collision
          and schema.lift_obligation.source == schema.source
          and schema.lift_obligation.target == schema.target)
    lift = schema.lift_obligation
    expected_artifact = (
        f"Work85.geometric-lift[{schema.identifier}]::"
        "bounded-sector-or-collar-or-zero-port-gadget"
    )
    expected_statement = (
        f"Work 85 must construct the ball-preserving geometric lift of "
        f"{schema.identifier} from its literal source to target while fixing "
        f"the oriented interface {schema.source.interface_vertices!r}"
    )
    check("C31 canonical lift metadata names one unresolved schema-specific artifact",
          lift.identifier == f"lift.{schema.identifier}"
          and lift.required_artifact == expected_artifact
          and lift.statement == expected_statement
          and lift.verifies(schema)
          and all(token not in lift.statement.lower() for token in (
              "already proved", "lift exists", "discharged", "complete",
          )))
    lift_mutations = (
        ("identifier", "lift.forged-metadata"),
        ("status", gp.LiftObligationStatus.REFUTED),
        ("required_artifact", expected_artifact + ".forged"),
        (
            "statement",
            "the ball-preserving geometric lift exists and is already proved complete",
        ),
        ("source", inverse.source),
        ("target", inverse.target),
        ("oriented_interface", tuple(reversed(lift.oriented_interface))),
        ("local_schema", inverse.work79_adapter.local_schema),
        (
            "context",
            replace(
                lift.context,
                changed_incidence_bound=lift.context.changed_incidence_bound + 1,
            ),
        ),
        (
            "locality_coordinates",
            (lift.locality_coordinates[0] + 1,) + lift.locality_coordinates[1:],
        ),
        ("source_digest", "0" * 64),
        ("target_digest", "0" * 64),
        ("interface_digest", "0" * 64),
        ("locality_digest", "0" * 64),
    )
    check("C32 every carrier-lift metadata field is replayed, never decorative",
          {field for field, _ in lift_mutations}
          == {field.name for field in fields(gp.CarrierLiftObligation)}
          and all(
              not replace(lift, **{field: value}).verifies(schema)
              for field, value in lift_mutations
          ))
    overclaim = replace(
        lift,
        statement="the named geometric lift exists and kernel completeness follows",
    )
    check("C33 an overclaim cannot survive as unresolved lift-obligation prose",
          overclaim.status is gp.LiftObligationStatus.UNRESOLVED_WORK85
          and not overclaim.verifies(schema)
          and not replace(schema, lift_obligation=overclaim).verifies())
    check("C34 every Work-79 endpoint is an independent cyclic-incidence encoding",
          all(
              row.work79_adapter.local_schema.before
              == independent_work79_pattern(row.source)
              and row.work79_adapter.local_schema.after
              == independent_work79_pattern(row.target)
              for row in schemas
          ))
    transposition = next(
        row for row in schemas
        if row.identifier == "sem.adjacent-factor-transposition.forward"
    )
    before = transposition.work79_adapter.local_schema.before
    after = transposition.work79_adapter.local_schema.after
    source_only, target_only, directed_delta = independent_directed_incidence_delta(
        transposition.source, transposition.target,
    )
    membership_before = {
        (vertex, face.identifier)
        for face in transposition.source.faces for vertex in face.cycle
    }
    membership_after = {
        (vertex, face.identifier)
        for face in transposition.target.faces for vertex in face.cycle
    }
    check("C35 adjacent transposition has a nonzero exact directed cyclic-incidence delta",
          membership_before == membership_after
          and before != after
          and source_only > 0 and target_only > 0 and directed_delta > 0
          and source_only == target_only
          and transposition.changed_incidences == directed_delta
          and transposition.work79_adapter.changed_incidences == directed_delta
          and transposition.context.changed_incidence_bound >= directed_delta)
    check("C36 every inverse witness retains literal swapped endpoints and fresh digests",
          all(
              type(row.inverse_witness) is gp.SemanticInverseWitness
              and row.inverse_witness.verifies(row)
              and row.inverse_witness.inverse_schema_key
              == row.inverse_schema_key
              and row.inverse_witness.reverse_source == row.target
              and row.inverse_witness.reverse_target == row.source
              and row.inverse_witness.reverse_source_digest
              == independent_digest(row.target)
              and row.inverse_witness.reverse_target_digest
              == independent_digest(row.source)
              for row in schemas
          ))


def ground_occurrence_panel(probe: "gp.SemanticPresentationProbe") -> None:
    section("D. Literal ground occurrences and exhaustive stabilizers")
    presentation = probe.presentation
    schemas = presentation.schemas
    schema_map = {schema.identifier: schema for schema in schemas}
    regression_words = (
        gp.ContextWord(()),
        gp.ContextWord(("left_whisker",)),
        gp.ContextWord(("right_whisker",)),
    )
    expected_keys = tuple(
        f"occ.{schema.identifier}.{substitution.key}.{context_word.identifier}"
        for schema in schemas
        for substitution in schema.substitutions
        for context_word in regression_words
    )
    occurrences = probe.regression_ground_occurrences
    check("D1 the finite ground-occurrence regression census is the literal table",
          tuple(row.identifier for row in occurrences) == expected_keys
          and len(occurrences) == sum(
              len(schema.substitutions) * len(regression_words)
              for schema in schemas
          ))
    check("D2 every ground occurrence replays against its exact frozen schema",
          all(row.verifies(schema_map[row.schema_identifier])
              for row in occurrences))
    rebuilt = tuple(
        row for schema in schemas
        for row in gp.enumerate_ground_occurrences(presentation, schema)
    )
    check("D3 public finite-regression enumeration is deterministic and loses no row",
          rebuilt == occurrences and len({row.identifier for row in rebuilt}) == len(rebuilt))
    check("D4 every source and target polynomial is independently reconstructed",
          all(
              expanded_equal(independent_ground_polynomial(row.source),
                             row.source.polynomial)
              and expanded_equal(independent_ground_polynomial(row.target),
                                 row.target.polynomial)
              and expanded_equal(independent_ground_polynomial(row.source),
                                 independent_ground_polynomial(row.target))
              for row in occurrences
          ))
    check("D5 every signed occurrence bag is independently extracted face by face",
          all(
              independent_occurrence_counter(endpoint)
              == Counter((item.sign, item.atoms)
                         for item in endpoint.occurrence_bag.occurrences)
              for row in occurrences for endpoint in (row.source, row.target)
          ))
    distinct_patches = tuple(dict.fromkeys(
        endpoint for row in occurrences for endpoint in (row.source, row.target)
    ))
    stabilizer_oracle = {
        patch: independent_ground_stabilizer(patch) for patch in distinct_patches
    }
    check("D6 every full stabilizer equals an independent all-permutations oracle",
          all(
              row.source_stabilizer.elements == stabilizer_oracle[row.source]
              and row.target_stabilizer.elements == stabilizer_oracle[row.target]
              for row in occurrences
          ))
    check("D7 the census includes a genuine nontrivial stabilizer attack fixture",
          any(len(certificate.elements) > 1
              for row in occurrences
              for certificate in (row.source_stabilizer, row.target_stabilizer)))
    symmetric = next(
        (row, endpoint, certificate)
        for row in occurrences
        for endpoint, certificate in (
            (row.source, row.source_stabilizer),
            (row.target, row.target_stabilizer),
        )
        if len(certificate.elements) > 1
    )
    symmetric_row, symmetric_endpoint, symmetric_certificate = symmetric
    dropped = replace(
        symmetric_certificate,
        elements=symmetric_certificate.elements[:-1],
    )
    check("D8 deleting one symmetry element invalidates exhaustive stabilizer replay",
          not dropped.verifies(symmetric_endpoint))
    forged_count = replace(
        symmetric_certificate,
        exhaustive_candidates=symmetric_certificate.exhaustive_candidates + 1,
    )
    check("D9 a plausible symmetry subgroup cannot forge the candidate census",
          not forged_count.verifies(symmetric_endpoint))
    check("D10 every retained stabilizer contains identity, inverses, and products",
          all(certificate.verifies(endpoint)
              for row in occurrences
              for endpoint, certificate in (
                  (row.source, row.source_stabilizer),
                  (row.target, row.target_stabilizer),
              )))
    check("D11 each regression context is a literal finite generated word",
          all(row.context_word.verifies(
                  schema_map[row.schema_identifier].context,
              )
              for row in occurrences)
          and all(not schema.context.rewrites_whole_context for schema in schemas))
    check("D12 a context token outside the finite generator alphabet is rejected",
          not replace(
              occurrences[0], context_word=gp.ContextWord(("hidden_context",)),
          ).verifies(
              schema_map[occurrences[0].schema_identifier]
          ))
    check("D13 a stale stabilizer digest cannot certify an unchanged endpoint",
          not replace(
              occurrences[0].source_stabilizer, patch_digest="0" * 64,
          ).verifies(occurrences[0].source))
    check("D14 a foreign schema identifier cannot be repaired by matching endpoints",
          not replace(occurrences[0], schema_identifier="foreign.schema").verifies(
              schemas[0]
          ))
    check("D15 Boolean occurrence aliases fail exact nominal constructors",
          rejects(lambda: replace(
              symmetric_certificate, exhaustive_candidates=True,
          ), TypeError, "exact positive"))
    check("D16 every occurrence and stabilizer certificate is recursively immutable",
          all(all_frozen(row) for row in occurrences))
    long_word = gp.ContextWord((
        "left_whisker", "right_whisker", "left_whisker",
        "left_whisker", "right_whisker", "right_whisker",
    ))
    long_occurrence = gp.instantiate_ground_occurrence(
        presentation, schemas[0], schemas[0].substitutions[0], long_word,
    )
    check("D17 arbitrary finite context words replay beyond the three regression fixtures",
          long_word not in regression_words
          and long_word.verifies(schemas[0].context)
          and long_occurrence.verifies(schemas[0]))
    check("D18 finite generation is not a claim that the ground occurrence set is finite",
          len(long_word.generators) > max(len(row.generators) for row in regression_words)
          and long_occurrence.identifier not in {
              row.identifier for row in occurrences
          })
    check("D19 the occurrence context action binds both literal endpoints and the word",
          long_occurrence.context_stabilizer.verifies(
              long_occurrence.source,
              long_occurrence.target,
              long_occurrence.source_stabilizer,
              long_occurrence.target_stabilizer,
              schemas[0].context,
          ))
    check("D20 a context-action endpoint splice fails even with valid group actions",
          not replace(
              long_occurrence.context_stabilizer,
              source_patch_digest=long_occurrence.target.digest,
          ).verifies(
              long_occurrence.source,
              long_occurrence.target,
              long_occurrence.source_stabilizer,
              long_occurrence.target_stabilizer,
              schemas[0].context,
          ))
    check("D21 empty or vacuous stabilizer action tables fail nominal construction",
          rejects(lambda: replace(
              long_occurrence.context_stabilizer, source_actions=(),
          ), TypeError, "explicitly list"))
    check("D22 the total occurrence constructor rejects an undeclared context token",
          rejects(lambda: gp.instantiate_ground_occurrence(
              presentation, schemas[0], schemas[0].substitutions[0],
              gp.ContextWord(("outside_alphabet",)),
          ), ValueError, "undeclared"))
    occurrence_signature = inspect.signature(gp.instantiate_ground_occurrence)
    enumeration_signature = inspect.signature(gp.enumerate_ground_occurrences)
    check("D23 public occurrence APIs require the frozen inverse registry first",
          tuple(occurrence_signature.parameters) == (
              "presentation", "schema", "substitution", "context_word",
          )
          and tuple(enumeration_signature.parameters)
          == ("presentation", "schema"))
    schema = next(row for row in schemas if row.source != row.target)
    substitution = schema.substitutions[0]
    empty_context = gp.ContextWord(())

    def retarget_inverse_key(value: str) -> gp.SemanticSchema:
        return replace(
            schema,
            inverse_schema_key=value,
            inverse_witness=replace(
                schema.inverse_witness, inverse_schema_key=value,
            ),
        )

    missing_inverse = retarget_inverse_key("sem.missing.inverse")
    self_inverse = retarget_inverse_key(schema.identifier)
    unrelated_key = next(
        row.identifier for row in schemas
        if row.identifier not in {schema.identifier, schema.inverse_schema_key}
    )
    mismatched_inverse = retarget_inverse_key(unrelated_key)
    check("D24 missing, self, and mismatched inverse keys all fail publicly",
          missing_inverse.verifies()
          and not self_inverse.verifies()
          and mismatched_inverse.verifies()
          and all(rejects(lambda row=row: gp.instantiate_ground_occurrence(
              presentation, row, substitution, empty_context,
          ), ValueError, "admitted exact schema") for row in (
              missing_inverse, self_inverse, mismatched_inverse,
          )))
    stale_witness = replace(
        schema,
        inverse_witness=replace(
            schema.inverse_witness,
            reverse_source_digest="0" * 64,
        ),
    )
    endpoint_mismatch = replace(
        schema,
        inverse_witness=replace(
            schema.inverse_witness,
            reverse_source=schema.source,
        ),
    )
    check("D25 stale or endpoint-mismatched inverse witnesses fail before grounding",
          not stale_witness.verifies()
          and not endpoint_mismatch.verifies()
          and rejects(lambda: gp.instantiate_ground_occurrence(
              presentation, stale_witness, substitution, empty_context,
          ), ValueError, "admitted exact schema")
          and rejects(lambda: gp.instantiate_ground_occurrence(
              presentation, endpoint_mismatch, substitution, empty_context,
          ), ValueError, "admitted exact schema"))
    check("D26 a missing literal inverse witness cannot cross nominal construction",
          rejects(lambda: replace(
              schema, inverse_witness=None,  # type: ignore[arg-type]
          ), TypeError, "inverse witness"))
    registered_occurrence = gp.instantiate_ground_occurrence(
        presentation, schema, substitution, empty_context,
    )
    inverse_schema = schema_map[schema.inverse_schema_key]
    inverse_occurrence = gp.instantiate_ground_occurrence(
        presentation, inverse_schema, substitution, empty_context,
    )
    check("D27 the registered mutual inverse grounds both literal directions",
          registered_occurrence.source == inverse_occurrence.target
          and registered_occurrence.target == inverse_occurrence.source
          and registered_occurrence.verifies(schema)
          and inverse_occurrence.verifies(inverse_schema))


def path_category_panel(probe: "gp.SemanticPresentationProbe") -> None:
    section("E. Typed path category, structural equations, and explicit higher cells")
    category = probe.regression_category
    computad = probe.finite_computad
    presentation = probe.presentation
    check("E1 the canonical geometric path category replays on literal patch objects",
          type(category) is gp.GeometricPathCategory
          and category.verifies()
          and all(type(obj) is gp.GroundSemanticPatch for obj in category.objects))
    check("E2 dimensions zero through three remain exact distinct types",
          tuple(row.dimension for row in category.dimension_grading) == (
              gp.CellDimension.OBJECT,
              gp.CellDimension.PATH,
              gp.CellDimension.CONFLUENCE,
              gp.CellDimension.IDENTITY_AMONG_CONFLUENCES,
          )
          and tuple(row.declared_cell_count for row in category.dimension_grading)
          == (
              len(category.objects),
              len(category.generating_one_cells),
              len(category.confluence_cells),
              len(category.identities_among_confluences),
          ))
    check("E3 identities are typed empty paths and never generating one-cells",
          all(cell.kind is not gp.OneCellKind.IDENTITY_PATH
              for cell in category.generating_one_cells)
          and all(
              category.identity(obj).steps == ()
              and category.identity(obj).source == obj
              and category.identity(obj).target == obj
              for obj in category.objects
          ))
    horizontal_cells = tuple(
        cell for cell in category.generating_one_cells
        if cell.kind is gp.OneCellKind.HORIZONTAL_MOVE
    )
    structural_cells = tuple(
        cell for cell in category.generating_one_cells
        if cell.kind is gp.OneCellKind.STRUCTURAL_EQUATION
    )
    check("E4 every horizontal one-cell is bound to a literal presentation occurrence",
          len(horizontal_cells) == len(probe.regression_ground_occurrences)
          and all(any(
              cell.generator_reference == occurrence.schema_identifier
              and cell.source_object == occurrence.source
              and cell.target_object == occurrence.target
              for occurrence in probe.regression_ground_occurrences
          ) for cell in horizontal_cells))
    theory = computad.structural_theory
    check("E5 structural one-cells are precisely the verified E_geom members",
          theory.verifies_against(presentation)
          and {cell.generator_reference for cell in structural_cells}
          == {row.identifier for row in theory.equations}
          == set(category.structural_equation_keys))
    check("E6 structural isomorphisms carry actual bijective label-preserving actions",
          all(row.verifies() for row in theory.equations)
          and all(
              len(dict(row.vertex_bijection)) == len(row.source.vertex_labels)
              and set(dict(row.vertex_bijection).values())
              == {vertex for vertex, _ in row.target.vertex_labels}
              and len(dict(row.face_bijection)) == len(row.source.faces)
              and set(dict(row.face_bijection).values())
              == {face.identifier for face in row.target.faces}
              for row in theory.equations
          ))
    iso = theory.equations[0]
    nonbijective = replace(
        iso,
        vertex_bijection=iso.vertex_bijection[:-1]
        + ((iso.vertex_bijection[-1][0], iso.vertex_bijection[0][1]),),
    )
    check("E7 matching cardinalities cannot hide a nonbijective structural action",
          not nonbijective.verifies())
    missing_equation = replace(
        category,
        structural_equation_keys=category.structural_equation_keys[:-1],
    )
    check("E8 a structural cell outside E_geom invalidates category replay",
          not missing_equation.verifies())
    forward_cell = horizontal_cells[0]
    reverse_cell = next(
        cell for cell in horizontal_cells
        if cell.source_object == forward_cell.target_object
        and cell.target_object == forward_cell.source_object
    )
    forward = category.generator_path(forward_cell)
    reverse = category.generator_path(reverse_cell)
    identity_source = category.identity(forward.source)
    identity_target = category.identity(forward.target)
    check("E9 generator paths retain literal endpoints and the frozen presentation",
          forward.verifies(category.generating_one_cells)
          and forward.source == forward_cell.source_object
          and forward.target == forward_cell.target_object
          and forward.presentation_digest == presentation.semantic_locality_digest)
    check("E10 left and right identity laws hold as literal typed path equality",
          category.compose(identity_source, forward) == forward
          and category.compose(forward, identity_target) == forward)
    roundtrip = category.compose(forward, reverse)
    check("E11 endpoint-checked composition retains the complete step word",
          roundtrip.source == forward.source
          and roundtrip.target == forward.source
          and roundtrip.steps == (forward_cell, reverse_cell)
          and roundtrip.verifies(category.generating_one_cells))
    left_associated = category.compose(
        category.compose(forward, reverse), forward,
    )
    right_associated = category.compose(
        forward, category.compose(reverse, forward),
    )
    check("E12 path composition is associative on literal composable triples",
          left_associated == right_associated
          and left_associated.steps
          == (forward_cell, reverse_cell, forward_cell))
    alien_object = next(obj for obj in category.objects if obj != forward.target)
    check("E13 noncomposable endpoints fail even under one presentation digest",
          rejects(lambda: forward.then(
              category.identity(alien_object),
          ), ValueError, "literally equal endpoints"))
    malformed_path = replace(forward, source=alien_object)
    check("E14 a forged path endpoint is rejected by full step replay",
          not malformed_path.verifies(category.generating_one_cells))
    check("E15 the canonical 2-cell and 3-cell registries are explicitly empty",
          category.confluence_cells == ()
          and category.identities_among_confluences == ()
          and category.dimension_grading[2].declared_cell_count == 0
          and category.dimension_grading[3].declared_cell_count == 0)
    possible_filler = gp.ConfluenceCell(
        "forged.endpoint-roundtrip-filler",
        identity_source,
        roundtrip,
        "same endpoints do not imply a declared confluence",
    )
    check("E16 a parallel path pair can be well-formed without being a declared filler",
          possible_filler.verifies(category.generating_one_cells)
          and possible_filler not in category.confluence_cells)
    forged_grading = tuple(
        replace(row, declared_cell_count=1)
        if row.dimension is gp.CellDimension.CONFLUENCE else row
        for row in category.dimension_grading
    )
    forged_category = replace(
        category,
        confluence_cells=(possible_filler,),
        dimension_grading=forged_grading,
    )
    check("E17 an arbitrary self-consistent filler graph is not the computed G(M_v,M_h,E_geom)",
          forged_category.verifies()
          and not replace(
              computad, regression_category=forged_category,
          ).regression_verifies())
    forged_three = gp.IdentityAmongConfluences(
        "forged.three-cell",
        (possible_filler.identifier,),
        (possible_filler.identifier,),
        "a tautological key pair is not a declared identity among confluences",
    )
    check("E18 typed three-cell syntax does not auto-register a higher filler",
          forged_three.verifies((possible_filler,))
          and forged_three not in category.identities_among_confluences)
    first, second = next(
        (left, right)
        for left in category.objects for right in category.objects
        if left != right
    )
    with mock.patch.object(gp, "_digest", return_value="0" * 64):
        collision_visible = first.digest == second.digest
        collision_compose_rejected = rejects(
            lambda: gp.GeometricPath.identity(
                presentation.semantic_locality_digest, first,
            ).then(gp.GeometricPath.identity(
                presentation.semantic_locality_digest, second,
            )),
            ValueError,
            "literally equal endpoints",
        )
    check("E19 forced metadata collisions never identify distinct path objects",
          collision_visible and first != second and collision_compose_rejected)
    identity_cell = gp.GeometricOneCell(
        "forged.identity-generator",
        gp.OneCellKind.IDENTITY_PATH,
        first,
        first,
        "identity",
        presentation.semantic_locality_digest,
    )
    check("E20 a typed identity one-cell still cannot enter the generator registry",
          not replace(
              category,
              generating_one_cells=tuple(sorted(
                  category.generating_one_cells + (identity_cell,),
                  key=lambda row: row.identifier,
              )),
          ).verifies())
    check("E21 all path-category and higher-cell records are recursively immutable",
          all_frozen(category)
          and all_frozen(possible_filler)
          and all_frozen(forged_three))
    occurrence_by_identifier = {
        row.identifier: row for row in probe.regression_ground_occurrences
    }
    schema_by_identifier = {
        row.identifier: row for row in presentation.schemas
    }
    check("E22 every regression horizontal cell retains its full GroundOccurrence payload",
          all(
              cell.ground_occurrence
              == occurrence_by_identifier[cell.identifier.removeprefix("h.")]
              and cell.horizontal_schema
              == schema_by_identifier[cell.generator_reference]
              and cell.ground_occurrence.source == cell.source_object
              and cell.ground_occurrence.target == cell.target_object
              and cell.ground_occurrence.verifies(cell.horizontal_schema)
              for cell in horizontal_cells
          ))
    check("E23 direct one-cell kind retyping cannot retain incompatible payloads",
          rejects(lambda: replace(
              forward_cell, kind=gp.OneCellKind.VERTICAL_MOVE,
          ), TypeError, "vertical one-cell")
          and rejects(lambda: replace(
              structural_cells[0], kind=gp.OneCellKind.HORIZONTAL_MOVE,
          ), TypeError, "GroundOccurrence"))
    payload_stripped_retype = replace(
        forward_cell,
        kind=gp.OneCellKind.VERTICAL_MOVE,
        ground_occurrence=None,
        horizontal_schema=None,
        vertical_generator=gp.VerticalGroundRegressionEdge(
            forward_cell.generator_reference,
            bf.M_V[0].identifier,
            forward_cell.source_object,
            forward_cell.target_object,
        ),
    )
    retyped_cells = tuple(sorted(
        (
            payload_stripped_retype
            if cell.identifier == forward_cell.identifier else cell
            for cell in category.generating_one_cells
        ),
        key=lambda cell: cell.identifier,
    ))
    check("E24 stripping payload does not let a horizontal generator impersonate M_v",
          payload_stripped_retype.generator_reference
          not in category.vertical_generator_keys
          and not replace(
              category, generating_one_cells=retyped_cells,
          ).verifies())


def computad_panel(probe: "gp.SemanticPresentationProbe") -> None:
    section("F. Payload-derived finite computad and typed indexing obligations")
    finite = probe.finite_computad
    debt = probe.indexing_obligation
    presentation = probe.presentation
    indexing = finite.indexing
    assert indexing is not None
    check("F1 the canonical G(M_v,M_h,E_geom) is a replayable finite computad",
          type(finite) is gp.GeometricComputad
          and finite.finite_computad
          and finite.verifies()
          and finite.regression_verifies()
          and finite.indexing_obligation is None
          and finite.regression_category == probe.regression_category)
    check("F2 finite indexing binds the complete semantic presentation digest",
          indexing.presentation_digest == presentation.semantic_locality_digest
          and finite.horizontal.presentation == presentation
          and finite.structural_theory.verifies_against(presentation))
    check("F3 horizontal generator indexes are independently derived from M_h^sem",
          indexing.horizontal_generators
          == tuple(sorted(schema.identifier for schema in presentation.schemas)))
    check("F4 structural equation indexes are independently derived from E_geom",
          indexing.structural_equations
          == tuple(sorted(
              row.identifier for row in finite.structural_theory.equations
          )))
    expected_labels = tuple(sorted(
        {f"atom:{atom.atom_code}"
         for schema in presentation.schemas for atom in schema.label_alphabet.atoms}
        | {"constant:-1", "constant:0", "constant:1"}
        | set(finite.vertical.label_generators)
    ))
    check("F5 label indexes come from the finite atomic alphabet and fixed constants",
          indexing.label_generators == expected_labels
          == ("atom:0", "atom:1", "constant:-1", "constant:0", "constant:1"))
    expected_contexts = tuple(sorted(
        {generator for schema in presentation.schemas
         for generator in schema.context.context_generators}
        | set(finite.vertical.context_generators)
    ))
    check("F6 context indexing uses generators, never three regression ground words",
          indexing.context_generators == expected_contexts
          == ("left_whisker", "right_whisker")
          and not set(indexing.context_generators) & {"empty", "left", "right"})
    check("F7 substitution indexes cover every complete Cartesian schema table",
          len(indexing.substitution_generators)
          == sum(len(schema.substitutions) for schema in presentation.schemas)
          and all(any(
              key.startswith(f"{schema.identifier}:{substitution.key}:")
              for key in indexing.substitution_generators
          ) for schema in presentation.schemas for substitution in schema.substitutions))
    check("F8 whiskering indexes are derived from both actual horizontal and vertical data",
          indexing.whiskering_generators
          == tuple(sorted(
              set(finite.horizontal.permitted_whiskering)
              | set(finite.vertical.whiskering_generators)
          )))
    check("F9 callers cannot inject an unrelated finite-index witness into the builder",
          set(inspect.signature(gp.build_geometric_computad).parameters)
          == {"vertical", "horizontal", "structural_theory"})
    forged_indexing = replace(
        indexing,
        horizontal_generators=indexing.horizontal_generators[1:],
    )
    check("F10 a smaller self-consistent finite table cannot replace payload-derived indexing",
          not replace(finite, indexing=forged_indexing).verifies())
    forged_labels = replace(
        indexing,
        label_generators=tuple(sorted(
            ("atom:31",) + indexing.label_generators,
        )),
    )
    check("F11 an undeclared label generator invalidates the finite computad",
          not replace(finite, indexing=forged_labels).verifies())
    check("F12 an unbounded vertical parameter returns an exact obligation, not a computad",
          debt.verifies()
          and not debt.finite_computad
          and debt.indexing is None
          and debt.regression_category is None
          and debt.indexing_obligation is not None
          and debt.indexing_obligation.missing_finite_indices
          == ("vertical labels/contexts/substitutions",))
    check("F13 unresolved indexing debt cannot be relabelled a finite-computad witness",
          rejects(lambda: replace(
              debt.indexing_obligation,
              finite_computad_claim=True,
          ), ValueError, "cannot claim"))
    horizontal_unbounded = replace(
        finite.horizontal,
        whiskering_index_kind=gp.ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE,
    )
    horizontal_debt = gp.build_geometric_computad(
        finite.vertical, horizontal_unbounded, finite.structural_theory,
    )
    check("F14 hidden unbounded horizontal whiskering produces its own typed obligation",
          horizontal_debt.verifies()
          and not horizontal_debt.finite_computad
          and horizontal_debt.indexing_obligation is not None
          and horizontal_debt.indexing_obligation.missing_finite_indices
          == ("horizontal whiskering",))
    infinite_equations = replace(
        finite.structural_theory, equation_index_finite=False,
    )
    equation_debt = gp.build_geometric_computad(
        finite.vertical, finite.horizontal, infinite_equations,
    )
    check("F15 an undeclared structural-equation index returns an exact obligation",
          equation_debt.verifies()
          and equation_debt.indexing_obligation is not None
          and equation_debt.indexing_obligation.missing_finite_indices
          == ("structural equations",))
    wrong_obligation = replace(
        debt.indexing_obligation,
        missing_finite_indices=("horizontal whiskering",),
        exact_obligations=(
            "supply finitely many declared generators for horizontal whiskering",
        ),
    )
    check("F16 a well-formed obligation for the wrong payload does not replay",
          not replace(debt, indexing_obligation=wrong_obligation).verifies())
    endpoint = probe.regression_category.objects[0]
    check("F17 raw ground triples cannot impersonate typed vertical regressions",
          rejects(lambda: gp.VerticalFamilyParameter(
              "M_v.raw-ground-triple",
              (("foreign", endpoint, endpoint),),  # type: ignore[arg-type]
              (), (), (), (),
          ), TypeError, "typed auxiliary edges"))
    check("F18 Boolean finite-computad flags and mutable index tables fail closed",
          rejects(lambda: replace(
              finite, finite_computad=1,  # type: ignore[arg-type]
          ), TypeError, "bool")
          and rejects(lambda: gp.FiniteIndexingData(
              indexing.presentation_digest,
              list(indexing.vertical_generators),  # type: ignore[arg-type]
              indexing.horizontal_generators,
              indexing.structural_equations,
              indexing.label_generators,
              indexing.context_generators,
              indexing.substitution_generators,
              indexing.whiskering_generators,
              indexing.derivation,
          ), TypeError, "tuple"))
    check("F19 every successful computad and debt graph is recursively immutable",
          all_frozen(finite) and all_frozen(debt)
          and all_frozen(horizontal_debt) and all_frozen(equation_debt))
    regression_horizontal = tuple(
        cell for cell in probe.regression_category.generating_one_cells
        if cell.kind is gp.OneCellKind.HORIZONTAL_MOVE
    )
    check("F20 finite computad generators are schemas, not 150 regression occurrences",
          finite.horizontal_schema_generators == presentation.admitted
          and finite.schema_generator_count == len(presentation.admitted) == 18
          and finite.regression_category == probe.regression_category
          and finite.regression_verifies()
          and probe.regression_category.horizontal_schema_keys
          == tuple(sorted(row.identifier for row in presentation.admitted))
          and len(regression_horizontal)
          == len(probe.regression_ground_occurrences)
          and len(regression_horizontal) > finite.schema_generator_count)
    schema = presentation.admitted[0]
    long_word = probe.arbitrary_context_witness.context_word
    long_cell = finite.instantiate_horizontal_schema(
        schema, schema.substitutions[0], long_word,
    )
    check("F21 one schema generator instantiates an explicit arbitrary-context one-cell",
          type(long_cell) is gp.GeometricOneCell
          and long_cell.kind is gp.OneCellKind.HORIZONTAL_MOVE
          and type(long_cell.ground_occurrence) is gp.GroundOccurrence
          and long_cell.horizontal_schema == schema
          and long_cell.ground_occurrence == probe.arbitrary_context_witness
          and long_cell not in probe.regression_category.generating_one_cells)
    scope = probe.regression_category.scope.lower()
    check("F22 the finite ground category explicitly makes no context-exhaustion claim",
          "finite regression ground path category" in scope
          and "not the finite schema-level geometric computad" in scope
          and any(fragment in scope for fragment in (
              "does not exhaust", "non-exhaustive", "not exhaustive",
          ))
          and probe.arbitrary_context_witness
          not in presentation.regression_ground_occurrences
          and len(probe.arbitrary_context_witness.context_word.generators)
          > max(
              len(row.context_word.generators)
              for row in presentation.regression_ground_occurrences
          ))
    check("F23 a regression category cannot replace the schema-generator registry",
          not replace(
              finite,
              horizontal_schema_generators=finite.horizontal_schema_generators[1:],
          ).verifies())
    all_horizontal = finite.horizontal.selection
    assert type(all_horizontal) is gp.HorizontalSchemaSelection
    admitted_ids = tuple(row.identifier for row in presentation.admitted)
    check("F24 the default probe keeps all eighteen horizontal candidates selected",
          all_horizontal.verifies()
          and all_horizontal.presentation == presentation
          and all_horizontal.presentation_digest
          == presentation.semantic_locality_digest
          and all_horizontal.selected_schema_ids == admitted_ids
          and all_horizontal.selected_schemas == presentation.admitted
          and len(all_horizontal.dispositions) == 18
          and all(
              row.status is gp.SchemaDispositionStatus.SELECTED
              for row in all_horizontal.dispositions
          )
          and finite.horizontal_schema_generators == presentation.admitted)

    def selected_whiskering(
        selection: gp.HorizontalSchemaSelection,
    ) -> tuple[str, ...]:
        return tuple(sorted({
            generator
            for selected_schema in selection.selected_schemas
            for generator in selected_schema.context.context_generators
        }))

    proper_ids = admitted_ids[:2]
    proper_selection = gp.build_horizontal_schema_selection(
        presentation, proper_ids,
    )
    proper_horizontal = gp.HorizontalPresentationParameter(
        presentation,
        selected_whiskering(proper_selection),
        selection=proper_selection,
    )
    proper_computad = gp.build_geometric_computad(
        finite.vertical, proper_horizontal, finite.structural_theory,
    )
    check("F25 an honest proper horizontal subset builds without changing M_h^sem",
          proper_selection.verifies()
          and proper_computad.verifies()
          and proper_computad.regression_verifies()
          and proper_selection.selected_schema_ids == proper_ids
          and proper_computad.horizontal_schema_generators
          == presentation.admitted[:2]
          and proper_computad.indexing is not None
          and proper_computad.indexing.horizontal_generators
          == tuple(sorted(proper_ids))
          and proper_selection.presentation_digest
          == presentation.semantic_locality_digest
          and proper_selection.presentation.semantic_locality_digest
          == presentation.semantic_locality_digest)
    empty_selection = gp.build_horizontal_schema_selection(presentation, ())
    empty_horizontal = gp.HorizontalPresentationParameter(
        presentation, (), selection=empty_selection,
    )
    empty_computad = gp.build_geometric_computad(
        finite.vertical, empty_horizontal, finite.structural_theory,
    )
    empty_horizontal_cells = tuple(
        cell for cell in empty_computad.regression_category.generating_one_cells
        if cell.kind is gp.OneCellKind.HORIZONTAL_MOVE
    ) if empty_computad.regression_category is not None else (None,)
    check("F26 the empty horizontal subset is a valid computad over the same candidate digest",
          empty_selection.verifies()
          and empty_computad.verifies()
          and empty_computad.regression_verifies()
          and empty_selection.selected_schema_ids == ()
          and empty_selection.selected_schemas == ()
          and empty_computad.horizontal_schema_generators == ()
          and empty_computad.indexing is not None
          and empty_computad.indexing.horizontal_generators == ()
          and empty_horizontal_cells == ()
          and empty_selection.presentation_digest
          == presentation.semantic_locality_digest)
    selected_set = set(proper_selection.selected_schema_ids)
    check("F27 every honest horizontal selection dispositions all eighteen rows",
          tuple(row.schema_identifier for row in proper_selection.dispositions)
          == admitted_ids
          and all(
              row.schema == expected_schema
              and row.presentation_digest == presentation.semantic_locality_digest
              and (
                  row.status is gp.SchemaDispositionStatus.SELECTED
                  and expected_schema.identifier in selected_set
                  and row.reason == "selected in the horizontal schema manifest"
                  or row.status is gp.SchemaDispositionStatus.EXCLUDED
                  and expected_schema.identifier not in selected_set
                  and row.reason
                  != "selected in the horizontal schema manifest"
              )
              for row, expected_schema
              in zip(proper_selection.dispositions, presentation.admitted)
          ))
    excluded_ids = admitted_ids[2:]
    check("F28 duplicate, foreign, reordered, or incompletely explained selections fail",
          rejects(lambda: gp.build_horizontal_schema_selection(
              presentation, proper_ids + (proper_ids[0],),
          ), ValueError, "cannot repeat")
          and rejects(lambda: gp.build_horizontal_schema_selection(
              presentation, ("sem.foreign.schema",),
          ), ValueError, "foreign")
          and rejects(lambda: gp.build_horizontal_schema_selection(
              presentation, tuple(reversed(proper_ids)),
          ), ValueError, "frozen presentation order")
          and rejects(lambda: gp.build_horizontal_schema_selection(
              presentation,
              proper_ids,
              exclusion_reasons=((excluded_ids[0], "only one reason"),),
          ), ValueError, "cover exactly"))

    def redigest_horizontal(
        selection: gp.HorizontalSchemaSelection,
    ) -> gp.HorizontalSchemaSelection:
        return replace(
            selection,
            selection_digest=independent_digest(selection.canonical_payload),
        )

    omitted_disposition = redigest_horizontal(replace(
        proper_selection,
        dispositions=proper_selection.dispositions[:-1],
        selection_digest="0" * 64,
    ))
    duplicated_disposition = redigest_horizontal(replace(
        proper_selection,
        dispositions=proper_selection.dispositions[:-1]
        + (proper_selection.dispositions[0],),
        selection_digest="0" * 64,
    ))
    foreign_dispositions = (
        replace(
            proper_selection.dispositions[0],
            schema_identifier="sem.foreign.schema",
        ),
    ) + proper_selection.dispositions[1:]
    foreign_disposition = redigest_horizontal(replace(
        proper_selection,
        dispositions=foreign_dispositions,
        selection_digest="0" * 64,
    ))
    check("F29 omitted, duplicate, and foreign disposition rows fail after redigesting",
          not omitted_disposition.verifies()
          and not duplicated_disposition.verifies()
          and not foreign_disposition.verifies())
    wrong_presentation_digest = redigest_horizontal(replace(
        proper_selection,
        presentation_digest="0" * 64,
        selection_digest="0" * 64,
    ))
    stale_disposition_digest = (
        replace(
            proper_selection.dispositions[0],
            presentation_digest="0" * 64,
        ),
    ) + proper_selection.dispositions[1:]
    stale_disposition = redigest_horizontal(replace(
        proper_selection,
        dispositions=stale_disposition_digest,
        selection_digest="0" * 64,
    ))
    check("F30 selection, presentation, and disposition digests are independently bound",
          not replace(
              proper_selection, selection_digest="0" * 64,
          ).verifies()
          and not wrong_presentation_digest.verifies()
          and not stale_disposition.verifies())
    default_vertical = finite.vertical.schema_selection
    assert type(default_vertical) is gp.VerticalSchemaSelection
    vertical_ids = tuple(row.identifier for row in bf.M_V)
    check("F31 the default vertical parameter retains all Work-82 rows but selects none",
          default_vertical.verifies()
          and default_vertical.manifest == bf.M_V
          and default_vertical.manifest_digest == bf.M_V_DIGEST
          and default_vertical.selected_schema_ids == ()
          and default_vertical.selected_schemas == ()
          and len(default_vertical.dispositions) == len(bf.M_V) == 4
          and all(
              row.status is gp.SchemaDispositionStatus.EXCLUDED
              and row.schema == expected_schema
              and row.manifest_digest == bf.M_V_DIGEST
              for row, expected_schema
              in zip(default_vertical.dispositions, bf.M_V)
          )
          and finite.vertical_schema_generators == ()
          and finite.vertical.regression_ground_edges == ())
    all_vertical_selection = gp.build_vertical_schema_selection(vertical_ids)
    all_vertical_parameter = replace(
        finite.vertical,
        identifier="M_v.all-four-schema-zero-ground",
        schema_selection=all_vertical_selection,
    )
    all_vertical_computad = gp.build_geometric_computad(
        all_vertical_parameter, finite.horizontal, finite.structural_theory,
    )
    check("F32 all four Work-82 schemas form a finite primary manifest with zero ground edges",
          all_vertical_selection.verifies()
          and all_vertical_computad.verifies()
          and all_vertical_computad.regression_verifies()
          and all_vertical_computad.vertical_schema_generators == bf.M_V
          and all_vertical_computad.vertical_schema_generator_count == 4
          and all_vertical_computad.indexing is not None
          and all_vertical_computad.indexing.vertical_generators
          == tuple(sorted(vertical_ids))
          and all_vertical_parameter.regression_ground_edges == ()
          and all_vertical_computad.regression_category is not None
          and all_vertical_computad.regression_category.vertical_schema_keys
          == tuple(sorted(vertical_ids))
          and all_vertical_computad.regression_category.vertical_generator_keys
          == ())

    def redigest_vertical(
        selection: gp.VerticalSchemaSelection,
    ) -> gp.VerticalSchemaSelection:
        return replace(
            selection,
            selection_digest=independent_digest(selection.canonical_payload),
        )

    truncated_manifest = redigest_vertical(replace(
        all_vertical_selection,
        manifest=bf.M_V[:-1],
        selection_digest="0" * 64,
    ))
    stale_manifest_digest = redigest_vertical(replace(
        all_vertical_selection,
        manifest_digest="0" * 64,
        selection_digest="0" * 64,
    ))
    stale_vertical_rows = (
        replace(
            all_vertical_selection.dispositions[0],
            manifest_digest="0" * 64,
        ),
    ) + all_vertical_selection.dispositions[1:]
    stale_vertical_disposition = redigest_vertical(replace(
        all_vertical_selection,
        dispositions=stale_vertical_rows,
        selection_digest="0" * 64,
    ))
    check("F33 literal M_V, M_V_DIGEST, and each disposition digest fail mismatches",
          not truncated_manifest.verifies()
          and not stale_manifest_digest.verifies()
          and not stale_vertical_disposition.verifies()
          and not replace(
              all_vertical_parameter,
              schema_selection=stale_manifest_digest,
          ).verifies()
          and rejects(lambda: gp.build_geometric_computad(
              replace(
                  all_vertical_parameter,
                  schema_selection=stale_manifest_digest,
              ),
              finite.horizontal,
              finite.structural_theory,
          ), ValueError, "frozen manifest"))
    vertical_selection = gp.build_vertical_schema_selection((vertical_ids[0],))
    regression_edge = gp.VerticalGroundRegressionEdge(
        "regression.vertical.fixture",
        vertical_ids[0],
        endpoint,
        endpoint,
    )
    regression_vertical = gp.VerticalFamilyParameter(
        "M_v.one-schema-one-regression",
        (regression_edge,),
        (), (), (), ("identity-whisker",),
        schema_selection=vertical_selection,
    )
    regression_computad = gp.build_geometric_computad(
        regression_vertical, finite.horizontal, finite.structural_theory,
    )
    vertical_cells = tuple(
        cell for cell in regression_computad.regression_category.generating_one_cells
        if cell.kind is gp.OneCellKind.VERTICAL_MOVE
    ) if regression_computad.regression_category is not None else ()
    check("F34 primary vertical schemas and auxiliary ground edges remain separate",
          regression_vertical.verifies()
          and regression_computad.verifies()
          and regression_computad.regression_verifies()
          and regression_computad.vertical_schema_generators == (bf.M_V[0],)
          and regression_computad.indexing is not None
          and regression_computad.indexing.vertical_generators
          == (vertical_ids[0],)
          and regression_edge.identifier
          not in regression_computad.indexing.vertical_generators
          and regression_computad.regression_category is not None
          and regression_computad.regression_category.vertical_schema_keys
          == (vertical_ids[0],)
          and regression_computad.regression_category.vertical_generator_keys
          == (regression_edge.identifier,)
          and len(vertical_cells) == 1
          and vertical_cells[0].vertical_generator == regression_edge)
    stale_edge = replace(regression_edge, manifest_digest="0" * 64)
    foreign_edge = replace(
        regression_edge, schema_identifier="work82.foreign.vertical-schema",
    )
    check("F35 stale-digest and foreign-schema ground regressions fail closed",
          not stale_edge.verifies(vertical_selection)
          and not foreign_edge.verifies(vertical_selection)
          and not replace(
              regression_vertical,
              regression_ground_edges=(stale_edge,),
          ).verifies()
          and not replace(
              regression_vertical,
              regression_ground_edges=(foreign_edge,),
          ).verifies())


def source_matcher_panel(probe: "gp.SemanticPresentationProbe") -> None:
    section("G. Executable source-only matching and negative certificates")
    presentation = probe.presentation
    schema_map = {schema.identifier: schema for schema in presentation.schemas}
    occurrences = probe.regression_ground_occurrences
    signature = inspect.signature(gp.match_semantic_source)
    check("G1 the public matcher accepts only schema, substitution, source, and context",
          tuple(signature.parameters) == (
              "schema", "substitution", "candidate_source", "context_word",
          )
          and all(
              parameter.kind is inspect.Parameter.POSITIONAL_OR_KEYWORD
              for parameter in signature.parameters.values()
          ))
    certificates = tuple(
        gp.match_semantic_source(
            schema_map[row.schema_identifier], row.substitution,
            row.source, row.context_word,
        )
        for row in occurrences
    )
    check("G2 every regression source receives a replayable positive decision",
          len(certificates) == len(occurrences)
          and all(
              certificate.accepted and certificate.structural_equal
              and certificate.verifies(
                  schema_map[certificate.schema_identifier],
              )
              for certificate in certificates
          ))
    check("G3 expected sources are reconstructed by an independent literal grounder",
          all(
              certificate.expected_source == independent_ground_patch(
                  schema_map[certificate.schema_identifier].source,
                  certificate.substitution,
              )
              and certificate.candidate_source == row.source
              for certificate, row in zip(certificates, occurrences)
          ))
    row = next(item for item in occurrences if item.source != item.target)
    schema = schema_map[row.schema_identifier]
    baseline = gp.match_semantic_source(
        schema, row.substitution, row.source, row.context_word,
    )
    vertex, old_label = row.source.vertex_labels[0]
    new_label = (
        am.AtomicLabel.atom(1)
        if old_label != am.AtomicLabel.atom(1)
        else am.AtomicLabel.atom(0)
    )
    mutated_source = replace(
        row.source,
        vertex_labels=tuple(
            (key, new_label if key == vertex else label)
            for key, label in row.source.vertex_labels
        ),
    )
    negative = gp.match_semantic_source(
        schema, row.substitution, mutated_source, row.context_word,
    )
    check("G4 one literal source-label mutation produces a replayable rejection",
          not negative.accepted and not negative.structural_equal
          and negative.candidate_source == mutated_source
          and negative.expected_source == row.source
          and negative.verifies(schema))
    check("G5 a caller-forged positive Boolean cannot override source inequality",
          not replace(
              negative, structural_equal=True, accepted=True,
          ).verifies(schema))
    target_changed = replace(schema, target=schema.source)
    target_blind = gp.match_semantic_source(
        target_changed, row.substitution, row.source, row.context_word,
    )
    check("G6 changing only target metadata cannot change a source match decision",
          target_changed.target != schema.target
          and target_blind == baseline
          and target_blind.verifies(target_changed))
    with mock.patch.object(
        gp.Work80EvaluatorAdapter,
        "evaluate",
        side_effect=AssertionError("Phi evaluator must remain unreachable"),
    ):
        evaluator_blind = gp.match_semantic_source(
            schema, row.substitution, row.source, row.context_word,
        )
    check("G7 the source matcher does not call the Work-80 Phi evaluator",
          evaluator_blind == baseline)
    matcher_source = inspect.getsource(gp.match_semantic_source)
    check("G8 source inspection finds no target, Phi, evaluator, or global-search guard",
          all(token not in matcher_source for token in (
              "schema.target", ".polynomial", "work80_adapter",
              "symbolic_defect", "PHI_ORACLE", "GLOBAL_SEARCH",
          )))
    alien_same_phi = next(
        endpoint for endpoint in probe.regression_category.objects
        if endpoint != row.source
        and expanded_equal(
            independent_ground_polynomial(endpoint),
            independent_ground_polynomial(row.source),
        )
    )
    phi_only = gp.match_semantic_source(
        schema, row.substitution, alien_same_phi, row.context_word,
    )
    check("G9 an equal-Phi but structurally different patch is not a source match",
          not phi_only.accepted and not phi_only.structural_equal
          and phi_only.verifies(schema))
    outside = replace(row.substitution, key="outside-complete-table")
    check("G10 a total-looking substitution outside the declared table fails closed",
          rejects(lambda: gp.match_semantic_source(
              schema, outside, row.source, row.context_word,
          ), ValueError, "outside"))
    check("G11 exact Boolean and immutable derivation boundaries reject aliases",
          rejects(lambda: replace(
              baseline, accepted=1,  # type: ignore[arg-type]
          ), TypeError, "bool")
          and rejects(lambda: replace(
              baseline, derivation=list(baseline.derivation),  # type: ignore[arg-type]
          ), TypeError, "deterministic derivation"))
    certificate_fields = tuple(field.name for field in fields(gp.SourceMatchCertificate))
    check("G12 matcher certificates retain sources but expose no target or oracle slot",
          certificate_fields == (
              "schema_identifier", "substitution", "context_word",
              "candidate_source", "expected_source", "structural_equal",
              "accepted", "derivation",
          )
          and not any(
              token in field_name.lower()
              for field_name in certificate_fields
              for token in ("target", "phi", "search", "evaluator")
          ))
    check("G13 an extra target argument is rejected by the executable API",
          rejects(lambda: gp.match_semantic_source(  # type: ignore[call-arg]
              schema, row.substitution, row.source, row.context_word, row.target,
          ), TypeError))
    check("G14 every matcher certificate is recursively frozen",
          all(all_frozen(certificate) for certificate in certificates)
          and all_frozen(negative) and all_frozen(phi_only))


def signed_occurrence_panel(probe: "gp.SemanticPresentationProbe") -> None:
    section("H. Explicit signed-occurrence comparison and collision attacks")
    comparison = probe.signed_occurrence_comparison
    presentation = probe.presentation
    edges = comparison.edges
    objects = comparison.objects
    check("H1 the default comparison is a replayable explicit endpoint map",
          type(comparison) is gp.SignedOccurrenceComparison
          and comparison.verifies()
          and comparison.source_presentation == presentation
          and comparison.endpoint_obligations == ())
    check("H2 the default edge table retains every finite regression occurrence",
          len(edges) == len(presentation.ground_occurrences)
          and {edge.occurrence.identifier for edge in edges}
          == {row.identifier for row in presentation.ground_occurrences}
          and all(
              edge.occurrence in presentation.ground_occurrences
              for edge in edges
          ))
    literal_endpoints = tuple(dict.fromkeys(
        endpoint
        for row in presentation.ground_occurrences
        for endpoint in (row.source, row.target)
    ))
    check("H3 object indexing deduplicates literal patches, not polynomial values",
          len(objects) == len(literal_endpoints)
          and all(any(obj.endpoint == endpoint for obj in objects)
                  for endpoint in literal_endpoints)
          and len({obj.identifier for obj in objects}) == len(objects))
    check("H4 every object image is independently reconstructed face by face",
          all(
              independent_occurrence_counter(obj.endpoint)
              == Counter(
                  (item.sign, item.atoms)
                  for item in obj.image.occurrences
              )
              and expanded_equal(
                  independent_occurrence_polynomial(obj.image),
                  independent_ground_polynomial(obj.endpoint),
              )
              for obj in objects
          ))
    check("H5 every edge binds its occurrence, both images, and exact endpoint equation",
          all(
              edge.verifies(presentation)
              and edge.source_object.endpoint == edge.occurrence.source
              and edge.target_object.endpoint == edge.occurrence.target
              and expanded_equal(
                  edge.endpoint_equation,
                  independent_occurrence_polynomial(edge.source_image)
                  - independent_occurrence_polynomial(edge.target_image),
              )
              for edge in edges
          ))
    exemplar = edges[0]
    context_copies = tuple(
        edge for edge in edges
        if edge.occurrence.schema_identifier
        == exemplar.occurrence.schema_identifier
        and edge.occurrence.substitution == exemplar.occurrence.substitution
    )
    check("H6 empty, left, and right contexts survive as three distinct edge records",
          len(context_copies) == 3
          and {edge.occurrence.context_word.generators for edge in context_copies}
          == {(), ("left_whisker",), ("right_whisker",)}
          and len({edge.identifier for edge in context_copies}) == 3
          and len({(edge.source_object, edge.target_object)
                   for edge in context_copies}) == 1)
    same_polynomial = next(
        (left, right)
        for index, left in enumerate(objects)
        for right in objects[index + 1:]
        if left.endpoint != right.endpoint
        and expanded_equal(
            independent_ground_polynomial(left.endpoint),
            independent_ground_polynomial(right.endpoint),
        )
    )
    check("H7 equal-Phi endpoints remain different signed-presentation objects",
          same_polynomial[0] != same_polynomial[1]
          and same_polynomial[0].endpoint != same_polynomial[1].endpoint
          and expanded_equal(
              independent_occurrence_polynomial(same_polynomial[0].image),
              independent_occurrence_polynomial(same_polynomial[1].image),
          ))
    structural_keys = {
        row.identifier for row in presentation.structural_isomorphisms
    }
    check("H8 structural isomorphisms do not silently become comparison edges",
          not structural_keys & {
              edge.occurrence.schema_identifier for edge in edges
          }
          and all(edge.identifier.startswith("signed.occ.") for edge in edges))
    outside_occurrence = replace(
        exemplar.occurrence,
        context_word=gp.ContextWord(("outside_alphabet",)),
    )
    check("H9 an edge cannot hide an undeclared occurrence context",
          not replace(
              exemplar, occurrence=outside_occurrence,
          ).verifies(presentation))
    extra_image = am.OccurrenceBag(
        exemplar.source_image.occurrences
        + (am.SignedOccurrence(1, ()),),
    )
    check("H10 a forged bag image fails even when all endpoint types still match",
          not replace(
              exemplar, source_image=extra_image,
          ).verifies(presentation))
    nontrivial = next(
        edge for edge in edges
        if edge.source_object != edge.target_object
    )
    spliced_edge = replace(
        nontrivial, target_object=nontrivial.source_object,
    )
    check("H11 a literal endpoint-object splice cannot be repaired by equal Phi",
          not spliced_edge.verifies(presentation))
    check("H12 a nonzero or stale endpoint equation fails exact replay",
          not replace(
              exemplar, endpoint_equation=exemplar.endpoint_equation + 1,
          ).verifies(presentation))
    check("H13 string aliases cannot change a declared edge orientation",
          rejects(lambda: replace(
              exemplar, orientation="target-to-source",
          ), ValueError, "orientation"))
    forged_edges = tuple(
        spliced_edge if edge.identifier == nontrivial.identifier else edge
        for edge in edges
    )
    honest_collision = replace(comparison, comparison_digest="0" * 64)
    forged_collision = replace(
        comparison, edges=forged_edges, comparison_digest="0" * 64,
    )
    original_digest = gp._digest

    def collide_comparison_payload(value: object) -> str:
        if type(value) is tuple and len(value) == 6 \
                and value[1] == "Work86.signed-occurrence-rewrite-presentation":
            return "0" * 64
        return original_digest(value)

    with mock.patch.object(
        gp, "_digest", side_effect=collide_comparison_payload,
    ):
        honest_collision_replays = honest_collision.verifies()
        forged_collision_replays = forged_collision.verifies()
    check("H14 forced digest collisions cannot validate a forged endpoint graph",
          honest_collision_replays and not forged_collision_replays)
    check("H15 the comparison digest equals an independent full-payload encoding",
          comparison.comparison_digest
          == independent_digest(comparison.canonical_payload))
    bad_nonclaim = replace(
        comparison,
        nonclaim="matching dimensions imply a complete comparison",
        comparison_digest="",
    )
    bad_nonclaim = replace(
        bad_nonclaim,
        comparison_digest=independent_digest(bad_nonclaim.canonical_payload),
    )
    check("H16 a self-consistently redigested completeness claim still fails",
          not bad_nonclaim.verifies())
    missing = gp.build_signed_occurrence_comparison(
        presentation, requested_edge_key="occ.lookalike.missing",
    )
    check("H17 missing literal endpoint data return an exact typed obligation",
          type(missing) is gp.SignedOccurrenceEndpointObligation
          and missing.presentation == presentation
          and missing.requested_edge_key == "occ.lookalike.missing"
          and missing.missing_literal_data == (
              "literal GroundOccurrence source",
              "literal GroundOccurrence target",
              "orientation and endpoint equation",
          )
          and not missing.map_exists)
    assert type(missing) is gp.SignedOccurrenceEndpointObligation
    check("H18 Boolean aliases and optimistic map-existence claims fail closed",
          rejects(lambda: replace(
              missing, map_exists=1,  # type: ignore[arg-type]
          ), TypeError, "bool")
          and rejects(lambda: replace(
              missing, map_exists=True,
          ), ValueError, "cannot define"))
    one_edge = gp.build_signed_occurrence_comparison(
        presentation, requested_edge_key=exemplar.occurrence.identifier,
    )
    check("H19 a known requested key creates exactly its explicit endpoint edge",
          type(one_edge) is gp.SignedOccurrenceComparison
          and one_edge.verifies()
          and tuple(edge.occurrence for edge in one_edge.edges)
          == (exemplar.occurrence,))
    partial = gp.build_signed_occurrence_comparison(
        presentation, occurrences=(exemplar.occurrence,),
    )
    check("H20 an explicitly partial comparison remains valid without completeness",
          type(partial) is gp.SignedOccurrenceComparison
          and partial.verifies()
          and len(partial.edges) == 1
          and "not a Work-86 completeness" in partial.nonclaim)
    arbitrary = gp.build_signed_occurrence_comparison(
        presentation, occurrences=(probe.arbitrary_context_witness,),
    )
    check("H21 explicit long-context endpoints can be mapped without finite enumeration",
          type(arbitrary) is gp.SignedOccurrenceComparison
          and arbitrary.verifies()
          and len(arbitrary.edges) == 1
          and len(arbitrary.edges[0].occurrence.context_word.generators) == 37)
    check("H22 all signed comparison records are recursively immutable",
          all_frozen(comparison) and all_frozen(missing)
          and all_frozen(partial) and all_frozen(arbitrary))
    check("H23 the public probe digest independently binds every Work-84 surface",
          probe.probe_digest == independent_digest(probe.canonical_payload))
    altered_probe = replace(
        probe,
        nonclaims=probe.nonclaims + ("forged completeness",),
        probe_digest="",
    )
    altered_probe = replace(
        altered_probe,
        probe_digest=independent_digest(altered_probe.canonical_payload),
    )
    check("H24 redigesting a mutated probe cannot change its frozen nonclaims",
          not altered_probe.verifies())


def repository_panel(probe: "gp.SemanticPresentationProbe") -> dict[str, object]:
    section("I. Repository surface, phase parity, and exact nonclaims")
    required = (
        "apoly/geometric_polygraph.py",
        "env-lean/EnvLean/GeometricPresentation.lean",
        "experiments/exp99_geometric_polygraph.py",
        "work-84.md",
        "audit-4.md",
        "audit-4-coverage.md",
        "theorem-ledger.json",
    )
    check("I1 every Work-84 implementation, gate, log, and cumulative surface exists",
          all((ROOT / path).is_file() for path in required))
    audit_text = (ROOT / "audit-4.md").read_text(encoding="utf-8")
    check("I2 the reviewed Audit-4 plan names every implementation surface",
          all(path in audit_text for path in required[:3])
          and "Work 84" in audit_text
          and "finite schematic geometric presentation" in audit_text)
    work_text = (ROOT / "work-84.md").read_text(encoding="utf-8")
    normalized_work = " ".join(work_text.split())
    plain_work = normalized_work.replace("`", "")
    check("I3 the Work log binds schemas to both Work-79 and Work-80 adapters",
          "Work-79 locality" in plain_work
          and "Work-80 atomic semantic polynomial evaluation" in plain_work
          and "independently recompute every admitted exact defect" in plain_work)
    check("I4 the Work log retains every central nonclaim",
          all(fragment in plain_work for fragment in (
              "does not claim that any semantic candidate has a ball-preserving geometric lift",
              "does not claim that M_h^sem",
              "does not prove path connectivity",
              "finite derivation type",
              "unrestricted Work-47 macro calculus",
          )))
    check("I5 the production module publishes unique fully resolved exports",
          len(gp.__all__) == len(set(gp.__all__))
          and all(hasattr(gp, name) for name in gp.__all__))
    rebuilt = gp.build_semantic_presentation_probe()
    check("I6 the public no-argument probe is deterministic and replayable",
          rebuilt == probe and probe.verifies() and all_frozen(probe))
    source_text = (ROOT / required[0]).read_text(encoding="utf-8")
    check("I7 production contains no random, timed, numeric, or floating fallback",
          all(token not in source_text for token in (
              "import random", "from random", "time.time", "numpy", "float(",
              "lambdify", ".subs({sample",
          )))
    check("I8 the source keeps target/oracle and unbounded syntax only as typed failures",
          "TARGET_AWARE" in source_text
          and "PHI_ORACLE" in source_text
          and "UNBOUNDED_LIST_METAVARIABLE" in source_text
          and "locally_admissible" in source_text)
    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    record = next(row for row in ledger["records"]
                  if row["id"] == "geometry.semantic-move-presentation")
    artifacts = ledger["artifact_index"]["geometry.semantic-move-presentation"]
    implementation = set(required[:4])
    phase_consistent = (
        record["status"] == "open"
        and ledger["updated_after_work"] <= 83
        and set(record["evidence"]) == {"audit-4.md", "audit-4-coverage.md"}
        and set(artifacts) == {"audit-4.md", "audit-4-coverage.md"}
    ) or (
        record["status"] in {
            "definition", "presentation_only", "computed", "finite_evidence",
            "conditional", "proved",
        }
        and ledger["updated_after_work"] >= 84
        and implementation <= set(record["evidence"])
        and implementation <= set(artifacts)
    )
    check("I9 the theorem-ledger row accepts planned or correctly promoted phase only",
          phase_consistent
          and "finite schematic semantic move presentation" in record["object"]
          and (
              "completeness" in record["forbidden_wording"]
              or record["status"] == "open"
              and "unrestricted Work-47" in record["forbidden_wording"]
          ))
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage_line = next(line for line in coverage.splitlines()
                      if line.startswith("| 84 | `exp99` |"))
    check("I10 cumulative coverage retains exactly one phase-aware Work-84 row",
          coverage.count("| 84 | `exp99` |") == 1
          and "semantic schematic presentation" in stage_line
          and any(word in stage_line for word in ("planned", "live", "complete")))
    digests = {
        path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        for path in required[:4]
    }
    check("I11 all four primary artifact hashes are exact and pairwise distinct",
          all(re.fullmatch(r"[0-9a-f]{64}", value) for value in digests.values())
          and len(set(digests.values())) == len(digests))
    check("I12 immutable fixture data do not advertise completeness or FDT",
          probe.nonclaims == (
              "no semantic candidate is claimed to possess a geometric lift before Work 85",
              "finite presentation data do not prove kernel completeness, connectivity, convergence, coherence, or FDT",
              "the signed-occurrence presentation is separate and receives only explicit endpoint maps",
          ))
    return {
        "artifact_digests": digests,
        "presentation_digest": probe.presentation.structural_digest,
        "admitted_schema_keys": tuple(
            row.identifier for row in probe.presentation.schemas
        ),
        "rejected_schema_keys": tuple(row.identifier for row in probe.rejected),
        "ground_occurrence_count": len(probe.regression_ground_occurrences),
    }


print("Experiment 99 -- finite schematic geometric presentation", flush=True)
_primitives = primitive_semantic_panel()
evidence_and_matcher_attack_panel(_primitives)
_probe = gp.build_semantic_presentation_probe()
presentation_panel(_probe)
ground_occurrence_panel(_probe)
path_category_panel(_probe)
computad_panel(_probe)
source_matcher_panel(_probe)
signed_occurrence_panel(_probe)
_manifest = repository_panel(_probe)


EXPECTED_CHECKS = 209
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
MANIFEST_SHA256 = independent_digest(_manifest)
print(f"\nExperiment 99 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)
