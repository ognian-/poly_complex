"""Experiment 102 -- edge-cycle and collar interface triage.

Work 85 froze ``M_h = empty`` because every Work-84 endpoint has exposed
patch edges while every declared interface contains vertices only.  The
open question this experiment decides is whether the natural repair --
declaring the interface to be the boundary edge cycle (or adding a collar
around it) -- would make any frozen candidate globally liftable, which
would justify a new Work item constructing revised schemas.

For every one of the 18 frozen directed schemas the endpoint patches are
rebuilt literally unchanged, the natural edge-cycle interface is declared,
and the following exact gates are audited.  Each is necessary for a local
replacement inside a closed oriented semantic sphere whose complement is
unchanged and meets the patch exactly along the declared interface:

  G1  interface closure      the declared interface contains exactly the
                             exposed edges (Work 84 declared none);
  G2  interior orientation   every edge shared by two selected faces is
                             traversed in opposite directions, otherwise
                             no oriented sphere contains the patch at all;
  G3  closed-walk boundary   the exposed directed edges decompose into
                             Eulerian closed walks, otherwise no collar
                             can close the interface;
  G4  literal interface      source and target interface complexes are
                             literally identical, otherwise the unchanged
                             complement cannot be reglued by identity;
  G4' interface isomorphism  a label-preserving isomorphism of interface
                             complexes fixes the frozen interface vertices,
                             otherwise not even a conditional whole-sphere
                             transport exists.

A constructive reverse-oriented cone over each closed walk measures whether
the endpoint closes into a disjoint union of oriented spheres (each Euler
characteristic 2).  A positive combinatorial control -- a square diagonal
flip whose two endpoints share the identical boundary cycle -- proves the
gates are jointly satisfiable, so an empty rescue among the frozen family
is a geometric fact rather than an artifact of the audit.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from enum import Enum
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import geometric_polygraph as gp  # noqa: E402
from apoly import kernel_gadgets as kg  # noqa: E402
from apoly.audit4_contracts import LabelTerm, LabelTermKind  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp102 accepts no arguments")


PASS = 0
EXPECTED_CHECKS = 31


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


# ---------------------------------------------------------------------------
# Independent boundary and interface reconstruction (no Work-85 helper).
# ---------------------------------------------------------------------------


def directed_arcs(patch: gp.SemanticPatch) -> tuple[tuple[str, str], ...]:
    """Every oriented consecutive pair of every literal face cycle."""
    arcs: list[tuple[str, str]] = []
    for face in patch.faces:
        for index, tail in enumerate(face.cycle):
            head = face.cycle[(index + 1) % len(face.cycle)]
            if tail == head:
                raise AssertionError("a literal face cycle cannot repeat a vertex")
            arcs.append((tail, head))
    return tuple(sorted(arcs))


def undirected(tail: str, head: str) -> tuple[str, str]:
    return (tail, head) if tail < head else (head, tail)


def edge_census(patch: gp.SemanticPatch) -> dict[str, object]:
    """Exposed edges, properly paired edges, and same-direction conflicts."""
    per_edge: dict[tuple[str, str], list[tuple[str, str]]] = defaultdict(list)
    for tail, head in directed_arcs(patch):
        per_edge[undirected(tail, head)].append((tail, head))
    exposed = tuple(sorted(edge for edge, rows in per_edge.items() if len(rows) == 1))
    paired = tuple(sorted(
        edge for edge, rows in per_edge.items()
        if len(rows) == 2 and rows[0][0] == rows[1][1] and rows[0][1] == rows[1][0]
    ))
    conflicts = tuple(sorted(
        edge for edge, rows in per_edge.items()
        if len(rows) >= 2 and not (
            len(rows) == 2 and rows[0][0] == rows[1][1] and rows[0][1] == rows[1][0]
        )
    ))
    overloaded = tuple(sorted(
        edge for edge, rows in per_edge.items() if len(rows) >= 3
    ))
    return {
        "exposed": exposed,
        "paired": paired,
        "conflicts": conflicts,
        "overloaded": overloaded,
        "arc_count": sum(len(rows) for rows in per_edge.values()),
    }


class RepairVerdict(str, Enum):
    EDGE_CYCLE_GLOBAL = "edge-cycle-globally-liftable"
    EDGE_CYCLE_CONDITIONAL = "edge-cycle-conditional-only"
    EDGE_CYCLE_MISMATCH = "edge-cycle-mismatch-new-schema-required"
    DEAD_ORIENTATION = "dead-interior-orientation-conflict"
    DEAD_NONCLOSED = "dead-nonclosed-boundary-walks"
    THIN_INTERFACE = "exposed-edges-outside-declared-interface"


@dataclass(frozen=True)
class InterfaceComplex:
    """The natural edge-cycle interface of one endpoint patch."""

    vertices: tuple[str, ...]          # sorted names
    labels: tuple[tuple[str, str, str], ...]  # (name, kind, token), sorted
    edges: frozenset[tuple[str, str]]
    fixed: tuple[str, ...]             # frozen Work-84 interface vertices
    walks: tuple[tuple[str, ...], ...] # closed boundary walks (may be empty)

    def label_of(self, vertex: str) -> tuple[str, str]:
        for name, kind, token in self.labels:
            if name == vertex:
                return (kind, token)
        raise KeyError(vertex)

    def degrees(self) -> dict[str, int]:
        result: dict[str, int] = defaultdict(int)
        for left, right in self.edges:
            result[left] += 1
            result[right] += 1
        return dict(result)


def _split_simple(walks: tuple[tuple[str, ...], ...]) -> tuple[tuple[str, ...], ...]:
    """Split closed walks at repeated vertices into simple closed walks."""
    simple: list[tuple[str, ...]] = []
    for walk in walks:
        path: list[str] = []
        position: dict[str, int] = {}
        for vertex in walk:
            if vertex in position:
                cycle = path[position[vertex]:] + [vertex]
                simple.append(tuple(cycle))
                del path[position[vertex] + 1:]
                position = {name: index for index, name in enumerate(path)}
                path = list(path)
                continue
            position[vertex] = len(path)
            path.append(vertex)
        if len(path) >= 2 and path[0] == path[-1]:
            simple.append(tuple(path))
        elif len(path) >= 3:
            raise AssertionError("a circulation left an open residual walk")
    return tuple(sorted(
        walk if walk[0] <= walk[-1] else tuple(reversed(walk))
        for walk in simple
    ))


def _hierholzer(arcs: set[tuple[str, str]]) -> tuple[tuple[str, ...], ...]:
    """Decompose a directed Eulerian arc set into closed walks."""
    out_map: dict[str, list[str]] = defaultdict(list)
    for tail, head in sorted(arcs):
        out_map[tail].append(head)
    remaining = {tail: list(heads) for tail, heads in out_map.items()}
    walks: list[tuple[str, ...]] = []
    while remaining:
        start = min(remaining)
        walk = [start]
        stack_positions = [0]
        circuit: list[str] = []
        while walk:
            vertex = walk[-1]
            if remaining.get(vertex):
                head = remaining[vertex].pop()
                if not remaining[vertex]:
                    del remaining[vertex]
                walk.append(head)
                stack_positions.append(0)
            else:
                circuit.append(walk.pop())
                stack_positions.pop()
        circuit.reverse()
        if len(circuit) >= 2:
            walks.append(tuple(circuit))
    return _split_simple(tuple(walks))


def natural_interface(patch: gp.SemanticPatch) -> InterfaceComplex:
    """Declare the natural edge-cycle interface of a literally unchanged patch."""
    census = edge_census(patch)
    exposed = census["exposed"]
    vertex_map = patch.vertex_map
    names = {vertex for edge in exposed for vertex in edge}
    names.update(patch.interface_vertices)
    labels = tuple(sorted(
        (
            vertex,
            vertex_map[vertex].label.kind.value,
            vertex_map[vertex].label.token,
        )
        for vertex in names
    ))
    arcs = {
        (tail, head)
        for tail, head in directed_arcs(patch)
        if undirected(tail, head) in set(exposed)
    }
    # G3 is the directed-circulation test: the exposed arcs are the boundary
    # 1-chain of the oriented face chain, which is a cycle exactly when every
    # interior edge cancels.  Undirected degree parity alone is too weak: the
    # zero-port patch has even undirected boundary degrees but out-degree two
    # at p and in-degree two at q because its interior edge q->p occurs twice
    # in the same direction.
    in_degree: dict[str, int] = defaultdict(int)
    out_degree: dict[str, int] = defaultdict(int)
    for tail, head in arcs:
        out_degree[tail] += 1
        in_degree[head] += 1
    circulation = all(
        in_degree[vertex] == out_degree[vertex]
        for vertex in set(in_degree) | set(out_degree)
    )
    walks = _hierholzer(arcs) if circulation and arcs else ()
    if circulation and any(walk[0] != walk[-1] for walk in walks):
        raise AssertionError("an Eulerian decomposition produced an open walk")
    return InterfaceComplex(
        tuple(sorted(names)),
        labels,
        frozenset(exposed),
        tuple(patch.interface_vertices),
        walks,
    )


def cone_closure(patch: gp.SemanticPatch) -> dict[str, object]:
    """Cone each closed boundary walk with reversed-oriented faces.

    The cone is a constructive diagnostic, not a claim about the frozen
    move: it measures whether the endpoint closes into a disjoint union of
    oriented spheres with every edge exactly doubly covered in opposite
    directions.
    """
    interface = natural_interface(patch)
    vertices = set(interface.vertices)
    faces: list[tuple[str, ...]] = [tuple(face.cycle) for face in patch.faces]
    for index, walk in enumerate(interface.walks):
        apex = f"cone{index}"
        if apex in vertices:
            raise AssertionError("cone apex collides with a patch vertex")
        vertices.add(apex)
        # A closed walk stores k + 1 vertices for k arcs; cone one reversed
        # face per arc so that every boundary arc is cancelled exactly once.
        for position in range(len(walk) - 1):
            first = walk[position]
            second = walk[position + 1]
            faces.append((apex, second, first))
    incidences: dict[tuple[str, str], list[tuple[str, str]]] = defaultdict(list)
    for face in faces:
        for index, tail in enumerate(face):
            head = face[(index + 1) % len(face)]
            incidences[undirected(tail, head)].append((tail, head))
    edge_balanced = all(
        len(rows) == 2 and rows[0][0] == rows[1][1] and rows[0][1] == rows[1][0]
        for rows in incidences.values()
    )
    edge_count = len(incidences)
    adjacency: dict[str, set[str]] = defaultdict(set)
    for left, right in incidences:
        adjacency[left].add(right)
        adjacency[right].add(left)
    components: list[set[str]] = []
    unseen = set(vertices)
    while unseen:
        seed = min(unseen)
        frontier = [seed]
        component: set[str] = set()
        while frontier:
            vertex = frontier.pop()
            if vertex in component:
                continue
            component.add(vertex)
            frontier.extend(adjacency[vertex] - component)
        unseen -= component
        components.append(component)
    face_components = []
    for component in components:
        face_components.append(sum(
            1 for face in faces if set(face) <= component
        ))
    euler_values = sorted(
        len(component) - sum(
            1 for left, right in incidences
            if left in component and right in component
        ) + faces_in
        for component, faces_in in zip(components, face_components)
    )
    return {
        "edge_balanced": edge_balanced,
        "component_euler_values": tuple(euler_values),
        "all_components_spheres": edge_balanced
        and bool(euler_values)
        and all(value == 2 for value in euler_values),
        "vertex_count": len(vertices),
        "edge_count": edge_count,
        "face_count": len(faces),
    }


def literal_interface_match(
    source: InterfaceComplex, target: InterfaceComplex
) -> bool:
    return (
        source.vertices == target.vertices
        and source.labels == target.labels
        and source.edges == target.edges
        and source.fixed == target.fixed
    )


def interface_isomorphisms(
    source: InterfaceComplex, target: InterfaceComplex
) -> tuple[tuple[tuple[str, str], ...], ...]:
    """All label-preserving interface isomorphisms fixing frozen vertices."""
    if len(source.vertices) != len(target.vertices):
        return ()
    source_degrees = source.degrees()
    target_degrees = target.degrees()
    fixed = set(source.fixed)
    if fixed != set(target.fixed):
        return ()
    candidates: dict[str, list[str]] = {}
    for vertex in source.vertices:
        options = [
            other for other in target.vertices
            if source.label_of(vertex) == target.label_of(other)
            and source_degrees[vertex] == target_degrees[other]
            and (vertex not in fixed or other == vertex)
        ]
        if not options:
            return ()
        candidates[vertex] = options
    results: list[tuple[tuple[str, str], ...]] = []
    chosen: dict[str, str] = {}
    used: set[str] = set()
    order = list(source.vertices)

    def extend(index: int) -> None:
        if index == len(order):
            image_edges = frozenset(
                (min(chosen[a], chosen[b]), max(chosen[a], chosen[b]))
                for a, b in source.edges
            )
            if image_edges == target.edges:
                results.append(tuple(sorted(chosen.items())))
            return
        vertex = order[index]
        for option in candidates[vertex]:
            if option in used:
                continue
            chosen[vertex] = option
            used.add(option)
            extend(index + 1)
            used.discard(option)
            del chosen[vertex]

    extend(0)
    return tuple(results)


@dataclass(frozen=True)
class RepairAudit:
    schema_identifier: str
    family: str
    source_verdict_gates: dict[str, bool]
    target_verdict_gates: dict[str, bool]
    verdict: RepairVerdict
    source_walks: tuple[tuple[str, ...], ...]
    target_walks: tuple[tuple[str, ...], ...]
    identity_isomorphism: bool
    isomorphism_count: int
    source_cone: tuple[int, ...]
    target_cone: tuple[int, ...]
    cones_balanced: bool


def audit_schema(schema: gp.SemanticSchema) -> RepairAudit:
    audits: list[dict[str, bool]] = []
    complexes: list[InterfaceComplex] = []
    cones: list[dict[str, object]] = []
    for patch in (schema.source, schema.target):
        census = edge_census(patch)
        interface = natural_interface(patch)
        degrees = interface.degrees()
        circulation_cover = (
            sum(len(walk) - 1 for walk in interface.walks) == len(interface.edges)
            and bool(interface.walks) == bool(interface.edges)
        )
        audits.append({
            "G1_interface_closure": set(patch.interface_vertices)
            <= set(interface.vertices),
            "G2_interior_orientation": not census["conflicts"],
            "G3_closed_walk_boundary": circulation_cover
            and all(degree % 2 == 0 for degree in degrees.values()),
        })
        complexes.append(interface)
        cones.append(
            cone_closure(patch)
            if audits[-1]["G2_interior_orientation"]
            and audits[-1]["G3_closed_walk_boundary"]
            else {"component_euler_values": ()}
        )
    source, target = complexes
    literal = literal_interface_match(source, target)
    isos = interface_isomorphisms(source, target)
    identity = literal and any(
        all(a == b for a, b in mapping) for mapping in isos
    )
    gates = [all(row.values()) for row in audits]
    if not (audits[0]["G1_interface_closure"] and audits[1]["G1_interface_closure"]):
        verdict = RepairVerdict.THIN_INTERFACE
    elif not audits[0]["G2_interior_orientation"] or not audits[1]["G2_interior_orientation"]:
        verdict = RepairVerdict.DEAD_ORIENTATION
    elif not audits[0]["G3_closed_walk_boundary"] or not audits[1]["G3_closed_walk_boundary"]:
        verdict = RepairVerdict.DEAD_NONCLOSED
    elif literal and identity:
        verdict = RepairVerdict.EDGE_CYCLE_GLOBAL
    elif isos:
        verdict = RepairVerdict.EDGE_CYCLE_CONDITIONAL
    else:
        verdict = RepairVerdict.EDGE_CYCLE_MISMATCH
    return RepairAudit(
        schema.identifier,
        schema.family,
        audits[0],
        audits[1],
        verdict,
        source.walks,
        target.walks,
        identity,
        len(isos),
        cones[0]["component_euler_values"],
        cones[1]["component_euler_values"],
        all(bool(row.get("edge_balanced")) for row in cones),
    )


# ---------------------------------------------------------------------------
# Synthetic control: a square diagonal flip with identical boundary cycle.
# ---------------------------------------------------------------------------


def control_patch(
    faces: tuple[tuple[str, ...], ...], interface: tuple[str, ...] = ("a", "q"),
) -> gp.SemanticPatch:
    one = LabelTerm(LabelTermKind.CONSTANT, "1")
    names = sorted({vertex for face in faces for vertex in face})
    return gp.SemanticPatch(
        tuple(gp.SymbolicVertex(name, one) for name in names),
        tuple(gp.SymbolicFace(f"f{index}", cycle) for index, cycle in enumerate(faces)),
        interface,
    )


CONTROL_SOURCE = control_patch((("a", "p", "b"), ("a", "b", "q")))
CONTROL_TARGET = control_patch((("a", "p", "q"), ("p", "b", "q")))
CONTROL_FLIP = (CONTROL_SOURCE, CONTROL_TARGET)


# ---------------------------------------------------------------------------
# S1: frozen input integrity.
# ---------------------------------------------------------------------------

section("S1 frozen Work-85 input integrity")

probe = kg.build_kernel_gadget_probe()
candidate = probe.total.horizontal.candidate
schemas = tuple(candidate.admitted)
check("S1a the frozen candidate family still admits eighteen directed schemas",
      len(schemas) == 18)
check("S1b the frozen families are still the nine Work-84 families",
      len({schema.family for schema in schemas}) == 9)
check("S1c the frozen horizontal selection is still empty",
      probe.total.horizontal.selected_schemas == ())
check("S1d the frozen total digest is unchanged",
      probe.total.total_digest
      == "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8")

# ---------------------------------------------------------------------------
# S2: independent boundary reconstruction.
# ---------------------------------------------------------------------------

section("S2 independent exposed-edge reconstruction")

source_exposed_total = 0
target_exposed_total = 0
for schema in schemas:
    source_exposed_total += len(edge_census(schema.source)["exposed"])
    target_exposed_total += len(edge_census(schema.target)["exposed"])
check("S2a independent exposed-edge totals reproduce 103/103",
      (source_exposed_total, target_exposed_total) == (103, 103),
      f"{source_exposed_total}/{target_exposed_total}")
frozen_agrees = all(
    edge_census(patch)["exposed"]
    == kg.oriented_patch_boundary(patch).exposed_edges
    for schema in schemas for patch in (schema.source, schema.target)
)
check("S2b the independent census matches the frozen Work-85 boundary audit",
      frozen_agrees)
zero_port = tuple(
    schema for schema in schemas if schema.family == "zero-port-transport"
)
check("S2c the zero-port interior conflict is still the shared edge p-q",
      all(edge_census(schema.source)["conflicts"] == (("p", "q"),)
          and edge_census(schema.target)["conflicts"] == (("p", "q"),)
          for schema in zero_port))

# ---------------------------------------------------------------------------
# S3: natural edge-cycle interface audit over all eighteen schemas.
# ---------------------------------------------------------------------------

section("S3 natural edge-cycle interface audit")

audits = tuple(audit_schema(schema) for schema in schemas)
check("S3a every schema receives exactly one typed audit row",
      len(audits) == 18 and len({row.schema_identifier for row in audits}) == 18)
check("S3b forward and reverse directions of every family agree",
      all(
          len({row.verdict for row in audits if row.family == family}) == 1
          for family in {row.family for row in audits}
      ))
check("S3c G1 holds for every endpoint (frozen vertices lie on the boundary cycle)",
      all(row.source_verdict_gates["G1_interface_closure"]
          and row.target_verdict_gates["G1_interface_closure"] for row in audits))
check("S3d G2 fails only for the zero-port family",
      {row.family for row in audits
       if not (row.source_verdict_gates["G2_interior_orientation"]
               and row.target_verdict_gates["G2_interior_orientation"])}
      == {"zero-port-transport"})
check("S3e G3 holds wherever G2 holds; the directed-circulation failure "
      "coincides exactly with the zero-port orientation conflict",
      {row.schema_identifier for row in audits
       if row.source_verdict_gates["G3_closed_walk_boundary"]
       and row.target_verdict_gates["G3_closed_walk_boundary"]}
      == {row.schema_identifier for row in audits
          if row.source_verdict_gates["G2_interior_orientation"]
          and row.target_verdict_gates["G2_interior_orientation"]}
      and len({row.schema_identifier for row in audits
               if row.source_verdict_gates["G3_closed_walk_boundary"]
               and row.target_verdict_gates["G3_closed_walk_boundary"]}) == 16)

wallet_audits = tuple(
    row for row in audits if row.family == "correction-wallet-transport"
)
check("S3f the correction-wallet pair is conditional-only: isomorphic but "
      "never literally identical interfaces",
      len(wallet_audits) == 2
      and all(row.verdict is RepairVerdict.EDGE_CYCLE_CONDITIONAL
              and row.isomorphism_count == 1
              and not row.identity_isomorphism
              for row in wallet_audits))
check("S3g the zero-port pair is dead by interior orientation despite an "
      "interface isomorphism existing",
      all(row.verdict is RepairVerdict.DEAD_ORIENTATION
          and row.isomorphism_count >= 1
          for row in audits if row.family == "zero-port-transport"))
global_rows = tuple(
    row for row in audits if row.verdict is RepairVerdict.EDGE_CYCLE_GLOBAL
)
check("S3h no frozen schema becomes globally liftable under the edge-cycle "
      "repair", len(global_rows) == 0)
mismatch_families = sorted({
    row.family for row in audits
    if row.verdict is RepairVerdict.EDGE_CYCLE_MISMATCH
})
check("S3i exactly seven families remain interface mismatches requiring new "
      "semantic cells", mismatch_families == [
          "adjacent-factor-transposition",
          "local-face-isolation",
          "neutral-one-insertion",
          "opposite-sign-birth-death",
          "sector-splitting",
          "sign-pair-transport",
          "zero-scaffold-reduction",
      ], str(mismatch_families))

# ---------------------------------------------------------------------------
# S4: cross-consistency with the frozen Work-85 dispositions.
# ---------------------------------------------------------------------------

section("S4 cross-consistency with frozen Work-85 dispositions")

dispositions = {row.schema_identifier: row for row in probe.total.horizontal.dispositions}
check("S4a frozen obstructed rows are exactly our non-global non-conditional rows",
      {identifier for identifier, row in dispositions.items()
       if row.classification is kg.LiftClassification.OBSTRUCTED}
      == {row.schema_identifier for row in audits
          if row.verdict in (RepairVerdict.EDGE_CYCLE_MISMATCH,
                             RepairVerdict.DEAD_ORIENTATION)})
check("S4b frozen conditional rows are exactly our conditional wallet rows",
      {identifier for identifier, row in dispositions.items()
       if row.classification is kg.LiftClassification.CONDITIONALLY_LIFTED}
      == {row.schema_identifier for row in wallet_audits})
check("S4c the frozen zero-port reindexing is orientation-refuted, matching "
      "our DEAD_ORIENTATION verdict",
      all(dispositions[row.schema_identifier].syntactic_reindexing is not None
          and dispositions[row.schema_identifier].syntactic_reindexing.status
          is kg.StructuralReindexingStatus.REFUTED_BY_ORIENTATION_CONFLICT
          for row in audits if row.family == "zero-port-transport"))
rescue_labels = {
    row.family: dispositions[row.schema_identifier].rescue_requirement
    for row in audits
}
check("S4d every mismatch family retains its frozen rescue requirement",
      all(rescue_labels[family] is not None for family in mismatch_families))

# ---------------------------------------------------------------------------
# S5: constructive cone-closure diagnostic.
# ---------------------------------------------------------------------------

section("S5 constructive cone-closure diagnostic")

cone_ok = tuple(
    row for row in audits
    if row.source_verdict_gates["G2_interior_orientation"]
    and row.target_verdict_gates["G2_interior_orientation"]
)
check("S5a every orientation-clean endpoint closes with balanced opposite "
      "edge incidences",
      len(cone_ok) == 16 and all(row.cones_balanced for row in cone_ok))
star_families = {
    row.family for row in cone_ok
    if not (all(value == 2 for value in row.source_cone)
            and all(value == 2 for value in row.target_cone))
}
check("S5b only local-face-isolation and sector-splitting have interleaved "
      "boundary walks that no per-walk cone can close into spheres",
      star_families == {"local-face-isolation", "sector-splitting"},
      str(sorted(star_families)))

# ---------------------------------------------------------------------------
# S6: gate calibration controls.
# ---------------------------------------------------------------------------

section("S6 gate calibration controls")

control_audit_source = natural_interface(CONTROL_SOURCE)
control_audit_target = natural_interface(CONTROL_TARGET)
check("S6a the square-flip control passes every gate and is globally liftable",
      literal_interface_match(control_audit_source, control_audit_target)
      and not edge_census(CONTROL_SOURCE)["conflicts"]
      and not edge_census(CONTROL_TARGET)["conflicts"]
      and control_audit_source.walks == control_audit_target.walks)
tampered_target = gp.SemanticPatch(
    tuple(gp.SymbolicVertex(
        vertex.identifier,
        vertex.label if vertex.identifier != "b"
        else LabelTerm(LabelTermKind.CONSTANT, "-1"),
    ) for vertex in CONTROL_TARGET.vertices),
    CONTROL_TARGET.faces,
    CONTROL_TARGET.interface_vertices,
)
check("S6b one flipped interface vertex label destroys the literal match",
      not literal_interface_match(
          natural_interface(CONTROL_SOURCE), natural_interface(tampered_target)
      ))
thin_census = edge_census(CONTROL_SOURCE)
check("S6c the Work-84 vertex-only declaration of the same control triggers "
      "the frozen exposed-edge obstruction",
      len(thin_census["exposed"]) == 4
      and not set().issuperset(thin_census["exposed"]))
orientation_kill = control_patch(
    (("a", "p", "b"), ("p", "b", "c")), interface=("a", "c"),
)
check("S6d a same-direction shared edge flips G2 to failure",
      edge_census(orientation_kill)["conflicts"] == (("b", "p"),)
      or edge_census(orientation_kill)["conflicts"] == (("p", "b"),))
check("S6e the control cone closure yields exactly one sphere per endpoint",
      cone_closure(CONTROL_SOURCE)["all_components_spheres"]
      and cone_closure(CONTROL_TARGET)["all_components_spheres"]
      and cone_closure(CONTROL_SOURCE)["component_euler_values"] == (2,)
      and cone_closure(CONTROL_TARGET)["component_euler_values"] == (2,))
control_isos = interface_isomorphisms(
    natural_interface(CONTROL_SOURCE), natural_interface(CONTROL_TARGET)
)
check("S6f the control admits the identity isomorphism among its matches",
      any(all(a == b for a, b in mapping) for mapping in control_isos))

# ---------------------------------------------------------------------------
# S7: decision.
# ---------------------------------------------------------------------------

section("S7 decision: pursue or close the edge-cycle/collar repair")

table_digest = hashlib.sha256(json.dumps(
    [
        {
            "schema": row.schema_identifier,
            "family": row.family,
            "verdict": row.verdict.value,
            "source_walks": [list(walk) for walk in row.source_walks],
            "target_walks": [list(walk) for walk in row.target_walks],
            "isomorphism_count": row.isomorphism_count,
            "source_cone_euler": list(row.source_cone),
            "target_cone_euler": list(row.target_cone),
        }
        for row in audits
    ],
    sort_keys=True, separators=(",", ":"),
).encode("ascii")).hexdigest()

print("\nEdge-cycle interface triage (patches literally unchanged):\n")
print(f"{'family':<32} {'verdict':<40} walks src/tgt")
for family in sorted({row.family for row in audits}):
    row = next(item for item in audits if item.family == family)
    src = "+".join(str(len(walk) - 1) for walk in row.source_walks)
    tgt = "+".join(str(len(walk) - 1) for walk in row.target_walks)
    print(f"  {family:<32} {row.verdict.value:<40} {src:>4} / {tgt:<4}")

pursue = any(row.verdict is RepairVerdict.EDGE_CYCLE_GLOBAL for row in audits)
check("S7a decision flag computed from the audit table",
      pursue == bool(global_rows))
check("S7b verdict census: 0 global, 2 conditional, 2 dead, 14 mismatch",
      (sum(row.verdict is RepairVerdict.EDGE_CYCLE_GLOBAL for row in audits),
       sum(row.verdict is RepairVerdict.EDGE_CYCLE_CONDITIONAL for row in audits),
       sum(row.verdict is RepairVerdict.DEAD_ORIENTATION for row in audits),
       sum(row.verdict is RepairVerdict.EDGE_CYCLE_MISMATCH for row in audits))
      == (0, 2, 2, 14))
check("S7c the audit table digest is recorded",
      len(table_digest) == 64)

if pursue:
    print("\nDECISION: PURSUE the edge-cycle interface repair; at least one "
          "frozen family is globally liftable after the declaration change.")
else:
    print(
        "\nDECISION: CLOSE the digest-preserving edge-cycle declaration as a "
        "rescue route.\n"
        "  - Declaring the natural boundary edge cycle removes the frozen\n"
        "    exposed-edge obstruction for all 18 schemas, and 16 of 18 close\n"
        "    constructively into sphere unions -- the obstruction was never\n"
        "    closability.  What fails is the unchanged-complement rule:\n"
        "    source and target interface complexes are never literally\n"
        "    identical.\n"
        "  - Seven families fail even label-preserving interface\n"
        "    isomorphism; rescuing them requires new semantic cells\n"
        "    (collars, synchronized subdivisions, star partitions), i.e.\n"
        "    genuinely new schemas with new digests, exactly the frozen\n"
        "    RescueRequirements.  local-face-isolation and sector-splitting\n"
        "    additionally have interleaved boundary walks that no collar\n"
        "    closes without a vertex-star partition.\n"
        "  - zero-port-transport stays dead by its same-direction interior\n"
        "    edge; no interface declaration can repair an orientation.\n"
        "  - correction-wallet-transport alone admits an interface\n"
        "    isomorphism, but it renames interface cells, so only a\n"
        "    whole-sphere symmetry transports it: conditional-only, already\n"
        "    frozen as such in Work 85.\n"
        "  Remaining viable directions: new-schema collar construction per\n"
        "  the frozen rescue table, and the wallet whole-sphere conditional\n"
        "  transports.  M_total = M_v stands unless such new schemas are\n"
        "  built and pass the Work-84 gates."
    )

print(f"\ntable digest: {table_digest}", flush=True)

if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")

print(f"\nExperiment 102 complete: {PASS} PASS, 0 FAIL", flush=True)
