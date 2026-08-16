"""Experiment 95 -- immutable arithmetic macroballs and occurrence section.

This no-argument Work-80 gate is pure Python, exact, deterministic, and
fail-fast.  It checks the oriented regular semantic-sphere syntax, the local
face-centre triangulation ``tau``, construction-scoped canonical cone, original
vertex-product semantics, raw signed-occurrence functor ``U``, connected
zero-port section ``G``, and the deliberately narrower ``pack``/``erase``
comparison scope.

Several headline equalities are recomputed independently below.  In
particular, the semantic evaluator, raw occurrence extraction, oriented
tetrahedral boundary counter, and tiny oriented-isomorphism canonical form do
not call their production counterparts.  This gate proves no recognition of
arbitrary triangulated balls, no geometric-kernel connectivity, and no inverse
from an arbitrary carrier to its re-coned section image.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import FrozenInstanceError, replace
import itertools
import json
from pathlib import Path
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly.construct import monomial_pyramid  # noqa: E402
from apoly.core import ArithComplex  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp95 accepts no arguments")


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
    except (TypeError, ValueError) as error:
        return not text or text in str(error)
    return False


# ---------------------------------------------------------------------------
# Independent exact arithmetic and incidence implementations
# ---------------------------------------------------------------------------


def independent_label_value(label: am.AtomicLabel) -> sp.Expr:
    if label.kind is am.LabelKind.ZERO:
        return sp.Integer(0)
    if label.kind is am.LabelKind.ONE:
        return sp.Integer(1)
    if label.kind is am.LabelKind.NEG_ONE:
        return sp.Integer(-1)
    if label.kind is am.LabelKind.ATOM and type(label.atom_code) is int:
        return sp.Symbol(f"x_{label.atom_code + 1}", integer=True)
    raise ValueError("independent evaluator received a malformed atomic label")


def independent_semantic_phi(sphere: am.SemanticSphere) -> sp.Expr:
    labels = {vertex.identifier: vertex.label for vertex in sphere.vertices}
    total = sp.Integer(0)
    for face in sphere.faces:
        product = sp.Integer(1)
        for vertex in face.cycle:
            product *= independent_label_value(labels[vertex])
        total += product
    return sp.expand(total)


def independent_occurrences(
    sphere: am.SemanticSphere,
) -> tuple[tuple[int, tuple[int, ...]], ...]:
    labels = {vertex.identifier: vertex.label for vertex in sphere.vertices}
    answer = []
    for face in sphere.faces:
        face_labels = tuple(labels[vertex] for vertex in face.cycle)
        if any(label.kind is am.LabelKind.ZERO for label in face_labels):
            continue
        sign = -1 if sum(
            label.kind is am.LabelKind.NEG_ONE for label in face_labels
        ) % 2 else 1
        atoms = tuple(sorted(
            int(label.atom_code)
            for label in face_labels
            if label.kind is am.LabelKind.ATOM
        ))
        answer.append((sign, atoms))
    return tuple(answer)


def independent_collect(
    occurrences: tuple[tuple[int, tuple[int, ...]], ...],
) -> sp.Expr:
    total = sp.Integer(0)
    for sign, atoms in occurrences:
        term = sp.Integer(sign)
        for atom in atoms:
            term *= sp.Symbol(f"x_{atom + 1}", integer=True)
        total += term
    return sp.expand(total)


def independent_ref_key(vertex) -> tuple[int, int]:
    if type(vertex) is am.SemanticBoundaryVertex:
        return (0, vertex.semantic_identifier)
    if type(vertex) is am.BoundaryMeshVertex:
        return (1, vertex.owner_face)
    if type(vertex) is am.InteriorVertex:
        return (2, vertex.identifier)
    raise TypeError("independent boundary counter saw an unknown vertex sort")


def independent_parity(indices: tuple[int, ...]) -> int:
    inversions = sum(
        indices[left] > indices[right]
        for left in range(len(indices))
        for right in range(left + 1, len(indices))
    )
    return -1 if inversions % 2 else 1


def independent_oriented_term(vertices: tuple) -> tuple[tuple, int]:
    support = tuple(sorted(vertices, key=independent_ref_key))
    positions = {vertex: index for index, vertex in enumerate(support)}
    return support, independent_parity(tuple(positions[v] for v in vertices))


def independent_carrier_boundary(
    carrier: am.TriangulatedCarrier,
) -> Counter[tuple]:
    boundary = Counter()
    for tetrahedron in carrier.tetrahedra:
        for index in range(4):
            face = tetrahedron.vertices[:index] + tetrahedron.vertices[index + 1:]
            support, orientation = independent_oriented_term(face)
            boundary[support] += (-1 if index % 2 else 1) * orientation
    return Counter({support: value for support, value in boundary.items() if value})


def independent_tau_chain(sphere: am.SemanticSphere) -> Counter[tuple]:
    answer = Counter()
    for face in sphere.faces:
        centre = am.BoundaryMeshVertex(face.identifier)
        for index, vertex in enumerate(face.cycle):
            following = face.cycle[(index + 1) % len(face.cycle)]
            triangle = (
                am.SemanticBoundaryVertex(vertex),
                am.SemanticBoundaryVertex(following),
                centre,
            )
            support, orientation = independent_oriented_term(triangle)
            answer[support] += orientation
    return Counter({support: value for support, value in answer.items() if value})


def independent_label_token(label: am.AtomicLabel) -> tuple[int, int]:
    ranks = {
        am.LabelKind.ZERO: 0,
        am.LabelKind.ONE: 1,
        am.LabelKind.NEG_ONE: 2,
        am.LabelKind.ATOM: 3,
    }
    return (ranks[label.kind], -1 if label.atom_code is None else label.atom_code)


def minimal_oriented_cycle(cycle: tuple[int, ...]) -> tuple[int, ...]:
    return min(cycle[index:] + cycle[:index] for index in range(len(cycle)))


def independent_unoriented_cycle(cycle: tuple[int, ...]) -> tuple[int, ...]:
    readings = []
    for source in (cycle, tuple(reversed(cycle))):
        readings.extend(
            source[index:] + source[:index] for index in range(len(source))
        )
    return min(readings)


def brute_oriented_key(sphere: am.SemanticSphere) -> tuple:
    """Complete tiny key by all vertex bijections; orientation is retained."""

    vertices = tuple(vertex.identifier for vertex in sphere.vertices)
    labels = {vertex.identifier: vertex.label for vertex in sphere.vertices}
    best = None
    for old_at_new in itertools.permutations(vertices):
        mapping = {old: new for new, old in enumerate(old_at_new)}
        label_vector = tuple(independent_label_token(labels[old]) for old in old_at_new)
        faces = tuple(sorted(
            minimal_oriented_cycle(tuple(mapping[v] for v in face.cycle))
            for face in sphere.faces
        ))
        candidate = (label_vector, faces)
        if best is None or candidate < best:
            best = candidate
    if best is None:
        raise AssertionError("tiny nonempty sphere had no vertex bijection")
    return best


def tetra_sphere(
    labels: tuple[am.AtomicLabel, am.AtomicLabel, am.AtomicLabel, am.AtomicLabel],
    name: str = "tetra-sphere",
) -> am.SemanticSphere:
    return am.SemanticSphere(
        tuple(am.SemanticVertex(index, label) for index, label in enumerate(labels)),
        (
            am.SemanticFace(0, (1, 2, 3)),
            am.SemanticFace(1, (0, 3, 2)),
            am.SemanticFace(2, (0, 1, 3)),
            am.SemanticFace(3, (0, 2, 1)),
        ),
        name,
    )


def stellar_subdivide_first_tet(
    carrier: am.TriangulatedCarrier,
) -> am.TriangulatedCarrier:
    """Independent oriented 1-to-4 subdivision preserving the boundary."""

    old = carrier.tetrahedra[0]
    next_id = 1 + max(vertex.identifier for vertex in carrier.interior_vertices)
    centre = am.InteriorVertex(next_id)
    children = []
    for index in range(4):
        face = old.vertices[:index] + old.vertices[index + 1:]
        if index % 2:
            face = (face[1], face[0], face[2])
        children.append(am.OrientedTetrahedron((centre,) + face))
    return am.TriangulatedCarrier(
        carrier.boundary_vertices,
        carrier.interior_vertices + (centre,),
        carrier.tetrahedra[1:] + tuple(children),
    )


print("Experiment 95 -- Audit-4 Work-80 arithmetic macroball gate")


section("A. Immutable oriented regular semantic spheres")

unique_tetra = tetra_sphere((
    am.AtomicLabel.zero(), am.AtomicLabel.one(), am.AtomicLabel.neg_one(),
    am.AtomicLabel.atom(0),
), "asymmetric tetra")
check("A1 a fully decorated oriented tetrahedral S2 passes the exact syntax",
      len(unique_tetra.vertices) == 4
      and len(unique_tetra.faces) == 4
      and unique_tetra.edge_count == 6)
check("A2 face cycles are canonical modulo rotation but not reversal",
      am.SemanticFace(7, (3, 5, 4)) == am.SemanticFace(7, (5, 4, 3))
      and am.SemanticFace(7, (3, 5, 4)) != am.SemanticFace(7, (3, 4, 5)))
check("A3 mutable attaching cycles fail closed",
      rejects(lambda: am.SemanticFace(0, [0, 1, 2]), TypeError, "tuple"))
check("A4 a nonregular attaching map with a repeated vertex fails closed",
      rejects(lambda: am.SemanticFace(0, (0, 1, 0)), ValueError, "repeat"))
intersection_vertices = tuple(
    am.SemanticVertex(index, am.AtomicLabel.one()) for index in range(5)
)
check("A5 two polygon closures sharing non-edge vertices fail the full intersection axiom",
      rejects(lambda: am.SemanticSphere(
          intersection_vertices,
          (am.SemanticFace(0, (0, 1, 2, 3)), am.SemanticFace(1, (0, 4, 2))),
      ), ValueError, "non-edge"))
open_faces = unique_tetra.faces[:-1]
check("A6 an open edge boundary is not accepted as a semantic sphere",
      rejects(lambda: am.SemanticSphere(unique_tetra.vertices, open_faces),
              ValueError, "once in each orientation"))
wrong_orientation = unique_tetra.faces[:-1] + (
    am.SemanticFace(3, tuple(reversed(unique_tetra.faces[-1].cycle))),
)
check("A7 same-direction edge incidence is rejected",
      rejects(lambda: am.SemanticSphere(unique_tetra.vertices, wrong_orientation),
              ValueError, "once in each orientation"))
other = am.reindex_semantic_sphere(
    unique_tetra,
    tuple((vertex.identifier, vertex.identifier + 10) for vertex in unique_tetra.vertices),
    tuple((face.identifier, face.identifier + 10) for face in unique_tetra.faces),
)
check("A8 a disconnected union of two closed spheres is rejected",
      rejects(lambda: am.SemanticSphere(
          unique_tetra.vertices + other.vertices,
          unique_tetra.faces + other.faces,
      ), ValueError, "connected"))
check("A9 every accepted semantic vertex link and global Euler test are reflected in counts",
      len(unique_tetra.vertices) - unique_tetra.edge_count + len(unique_tetra.faces) == 2)
check("A10 no independent face weight or visibility switch exists on accepted syntax",
      all(not hasattr(value, attribute)
          for value in (unique_tetra, unique_tetra.faces[0])
          for attribute in ("weight", "visible", "active_override")))


section("B. Local face-centre tau, equivariance, and context naturality")

square = am.monomial_semantic_sphere((), 1, "symmetric square pyramid")
square_tau = am.tau(square)
check("B1 tau creates exactly one tagged inert centre per semantic face",
      len([v for v in square_tau.vertices if type(v) is am.BoundaryMeshVertex])
      == len(square.faces)
      and {v.owner_face for v in square_tau.vertices
           if type(v) is am.BoundaryMeshVertex} == set(square.face_map))
check("B2 tau is the face-local star with triangle count equal to total face valence",
      len(square_tau.triangles) == sum(len(face.cycle) for face in square.faces)
      and all(len(am.face_star(square, face.identifier)) == len(face.cycle)
              for face in square.faces))
check("B3 every mesh centre has the sole inert-one diagnostic policy",
      all(v.policy is am.InertPolicy.INERT_ONE
          for v in square_tau.vertices if type(v) is am.BoundaryMeshVertex))
rotation_vertices = ((0, 0), (1, 2), (2, 3), (3, 4), (4, 1))
rotation_faces = ((0, 0), (1, 2), (2, 3), (3, 4), (4, 1))
square_rotation = am.OrientedCellularIsomorphism(rotation_vertices, rotation_faces)
check("B4 the symmetric-square quarter rotation is an oriented cellular isomorphism",
      square_rotation.verifies(square, square))
check("B5 face-centre tau is exactly equivariant under the square rotation",
      am.transport_tau(square, square, square_rotation) == square_tau)
renumber_vertices = tuple(
    (old, new) for old, new in zip(sorted(square.label_map), (51, 7, 43, 19, 31))
)
renumber_faces = tuple(
    (old, new) for old, new in zip(sorted(square.face_map), (88, 12, 76, 24, 64))
)
renumbered_square = am.reindex_semantic_sphere(
    square, renumber_vertices, renumber_faces, "renumbered context"
)
renumbering = am.OrientedCellularIsomorphism(renumber_vertices, renumber_faces)
check("B6 arbitrary context renumbering preserves the exact oriented object",
      renumbering.verifies(square, renumbered_square)
      and am.oriented_isomorphic(square, renumbered_square))
check("B7 tau transports literally under arbitrary context renumbering",
      am.transport_tau(square, renumbered_square, renumbering)
      == am.tau(renumbered_square))
left_context = am.monomial_semantic_sphere((0,), 1, "unchanged left context")
right_context = am.monomial_semantic_sphere((1, 2), -1, "inserted right context")
removed_left_port = am.zero_ports(left_context)[-1]
inserted = am.semantic_zero_port_sum(
    left_context, right_context, removed_left_port, am.zero_ports(right_context)[0]
)
unchanged_faces = tuple(
    face.identifier for face in left_context.faces
    if face.identifier != removed_left_port
)
check("B8 inserting a disjoint context leaves every unchanged local face star literal",
      all(am.face_star(left_context, face) == am.face_star(inserted, face)
          for face in unchanged_faces))
check("B9 tau has no selected polygon corner or diagonal field",
      not hasattr(square_tau, "root")
      and not hasattr(square_tau, "diagonal")
      and not hasattr(square.faces[0], "distinguished_vertex"))
sparse_scratch = am.freshen_disjoint(renumbered_square, right_context)
check("B10 sparse unchanged-context identifiers embed by the literal identity map",
      sparse_scratch.left is renumbered_square
      and sparse_scratch.left_vertex_map
      == tuple((identifier, identifier) for identifier in sorted(renumbered_square.label_map))
      and sparse_scratch.left_face_map
      == tuple((identifier, identifier) for identifier in sorted(renumbered_square.face_map))
      and not set(sparse_scratch.left.label_map) & set(sparse_scratch.right.label_map)
      and not set(sparse_scratch.left.face_map) & set(sparse_scratch.right.face_map))
sparse_removed_port = am.zero_ports(renumbered_square)[-1]
sparse_sum = am.semantic_zero_port_sum(
    renumbered_square, right_context,
    sparse_removed_port, am.zero_ports(right_context)[0],
)
sparse_unchanged_faces = tuple(
    face.identifier for face in renumbered_square.faces
    if face.identifier != sparse_removed_port
)
check("B11 sparse unchanged faces, cycles, and local stars survive zero-port insertion literally",
      all(
          face_identifier in sparse_sum.face_map
          and sparse_sum.face_map[face_identifier]
              == renumbered_square.face_map[face_identifier]
          and am.face_star(sparse_sum, face_identifier)
              == am.face_star(renumbered_square, face_identifier)
          for face_identifier in sparse_unchanged_faces
      ))


section("C. Literal oriented canonical-cone carrier")

degree_four = am.monomial_macroball((0, 1, 2, 3), 1, "degree four")
carrier = degree_four.carrier
check("C1 an independent tetrahedral boundary counter equals independent tau(S)",
      independent_carrier_boundary(carrier)
      == independent_tau_chain(degree_four.semantic))
check("C2 the production oriented chains agree with the independent boundary",
      carrier.oriented_boundary_chain() == independent_carrier_boundary(carrier)
      and am.tau(degree_four.semantic).oriented_chain()
      == independent_tau_chain(degree_four.semantic))
check("C3 the carrier boundary uses semantic and mesh sorts while its apex is interior",
      {type(vertex) for vertex in carrier.boundary_vertices}
      == {am.SemanticBoundaryVertex, am.BoundaryMeshVertex}
      and len(carrier.interior_vertices) == 1
      and type(carrier.interior_vertices[0]) is am.InteriorVertex)
check("C4 both mesh sorts retain the exact inert-one policy",
      all(vertex.policy is am.InertPolicy.INERT_ONE
          for vertex in carrier.boundary_vertices
          if type(vertex) is am.BoundaryMeshVertex)
      and all(vertex.policy is am.InertPolicy.INERT_ONE
              for vertex in carrier.interior_vertices))
sample_triangle = am.tau(degree_four.semantic).triangles[0]
a, b, c = sample_triangle.vertices
check("C5 cyclic/even triangle vertex order canonicalizes literally",
      am.OrientedTriangle((a, b, c)) == am.OrientedTriangle((b, c, a)))
check("C6 an odd triangle vertex permutation remains orientation-distinct",
      am.OrientedTriangle((a, b, c)) != am.OrientedTriangle((b, a, c)))
first_tet = carrier.tetrahedra[0]
flipped_tet = am.OrientedTetrahedron((
    first_tet.vertices[1], first_tet.vertices[0],
    first_tet.vertices[2], first_tet.vertices[3],
))
check("C7 one odd tetrahedron orientation corrupts internal cancellation and is rejected",
      rejects(lambda: am.TriangulatedCarrier(
          carrier.boundary_vertices, carrier.interior_vertices,
          (flipped_tet,) + carrier.tetrahedra[1:],
      ), ValueError, "cancel"))
subdivided_carrier = stellar_subdivide_first_tet(carrier)
check("C8 a genuine independently subdivided carrier retains the literal boundary",
      independent_carrier_boundary(subdivided_carrier)
      == independent_carrier_boundary(carrier)
      and len(subdivided_carrier.tetrahedra) == len(carrier.tetrahedra) + 3)
check("C9 Work 80 does not infer arbitrary-carrier ball admission from that boundary",
      rejects(lambda: am.Macroball(
          degree_four.semantic, subdivided_carrier,
          am.CanonicalConeEvidence(
              degree_four.semantic.canonical_digest(), am.ConeOrigin.DIRECT,
          ),
      ), ValueError, "canonical cone"))
check("C10 opaque Boolean recognition cannot inhabit construction evidence",
      rejects(lambda: am.Macroball(degree_four.semantic, carrier, True),
              TypeError, "evidence"))
check("C11 evidence for another semantic sphere fails closed",
      rejects(lambda: am.Macroball(
          degree_four.semantic, carrier,
          am.CanonicalConeEvidence("0" * 64, am.ConeOrigin.DIRECT),
      ), ValueError, "different semantic sphere"))
check("C12 an active decoration cannot be installed on a mesh-only vertex",
      rejects(lambda: am.BoundaryMeshVertex(0, am.AtomicLabel.one()),
              ValueError, "inert"))


section("D. Semantic Phi, typed mesh diagnostic, and geometric orientation")

semantic_panel = (
    am.canonical_zero_macroball(),
    am.monomial_macroball((), -1),
    am.monomial_macroball((0,), 1),
    am.monomial_macroball((0, 0, 2), -1),
    degree_four,
)
check("D1 production semantic Phi agrees with an independent face-product evaluator",
      all(am.phi_semantic(ball) == independent_semantic_phi(ball.semantic)
          for ball in semantic_panel))
check("D2 production U agrees occurrence-by-occurrence with an independent extractor",
      all(
          tuple((occ.sign, occ.atoms) for occ in am.U(ball))
          == independent_occurrences(ball.semantic)
          for ball in semantic_panel
      ))
check("D3 Phi equals independently collected raw U on every semantic fixture",
      all(am.phi_semantic(ball)
          == independent_collect(independent_occurrences(ball.semantic))
          for ball in semantic_panel))
mesh_diagnostic = am.phi_mesh(degree_four)
check("D4 fine-mesh evaluation has the exact typed diagnostic codomain",
      type(mesh_diagnostic) is am.MeshPhiDiagnostic
      and isinstance(mesh_diagnostic.value, sp.Expr)
      and mesh_diagnostic.policy is am.InertPolicy.INERT_ONE)
check("D5 the degree-four mesh diagnostic is not substituted for semantic Phi",
      mesh_diagnostic.value != am.phi_semantic(degree_four)
      and rejects(lambda: sp.expand(am.phi_semantic(degree_four) - mesh_diagnostic),
                  TypeError))
check("D6 a forged mesh diagnostic policy or raw scalar payload fails closed",
      rejects(lambda: am.MeshPhiDiagnostic(sp.Integer(0), "inert-one-diagnostic-only"),
              ValueError, "inert")
      and rejects(lambda: am.MeshPhiDiagnostic(0), TypeError, "SymPy"))
reversed_degree_four = am.reverse_orientation(degree_four.semantic)
check("D7 reversing geometric orientation leaves coefficient signs and Phi unchanged",
      am.phi_semantic(reversed_degree_four) == am.phi_semantic(degree_four)
      and am.raw_occurrence_bag(am.U(reversed_degree_four))
      == am.raw_occurrence_bag(am.U(degree_four)))
check("D8 syntactic activity is exactly absence of an original semantic zero",
      all(
          am.face_is_active(degree_four.semantic, face.identifier)
          == all(degree_four.semantic.label_map[v].kind is not am.LabelKind.ZERO
                 for v in face.cycle)
          for face in degree_four.semantic.faces
      ))
check("D9 a mesh centre cannot leak into a semantic macroface cycle",
      rejects(lambda: am.SemanticFace(
          99, (0, 1, am.BoundaryMeshVertex(0)),
      ), TypeError, "integers"))
check("D10 a degree-four SymPy expression cannot be forged into one triangle label",
      rejects(lambda: am.SemanticVertex(99, sp.Symbol("x") ** 4),
              TypeError, "AtomicLabel"))
check("D11 the independently subdivided fine carrier cannot alter semantic evaluation",
      independent_carrier_boundary(subdivided_carrier)
      == independent_tau_chain(degree_four.semantic)
      and am.phi_semantic(degree_four.semantic)
      == independent_semantic_phi(degree_four.semantic))


section("E. Exact oriented isomorphism and rooted-dart serialization")

vertex_relabel = ((0, 40), (1, 10), (2, 30), (3, 20))
face_relabel = ((0, 70), (1, 50), (2, 80), (3, 60))
relabelled_tetra = am.reindex_semantic_sphere(
    unique_tetra, vertex_relabel, face_relabel, "renamed copy"
)
explicit_tetra_iso = am.OrientedCellularIsomorphism(vertex_relabel, face_relabel)
check("E1 an explicit label-preserving oriented cellular map replays",
      explicit_tetra_iso.verifies(unique_tetra, relabelled_tetra))
check("E2 rooted-dart serialization ignores names and arbitrary cell identifiers",
      unique_tetra.canonical_key() == relabelled_tetra.canonical_key()
      and unique_tetra.canonical_serialization()
      == relabelled_tetra.canonical_serialization()
      and unique_tetra.canonical_digest() == relabelled_tetra.canonical_digest())
reversed_tetra = am.reverse_orientation(unique_tetra, "orientation reverse")
identity_tetra = am.OrientedCellularIsomorphism(
    tuple((v.identifier, v.identifier) for v in unique_tetra.vertices),
    tuple((f.identifier, f.identifier) for f in unique_tetra.faces),
)
check("E3 the identity map cannot certify an orientation reversal",
      not identity_tetra.verifies(unique_tetra, reversed_tetra))
changed_label_tetra = tetra_sphere((
    am.AtomicLabel.zero(), am.AtomicLabel.one(), am.AtomicLabel.neg_one(),
    am.AtomicLabel.atom(1),
), "changed label")
check("E4 changing one atomic label changes the complete rooted-dart key",
      unique_tetra.canonical_key() != changed_label_tetra.canonical_key())
named_tetra = am.SemanticSphere(unique_tetra.vertices, unique_tetra.faces, "other name")
tiny_variants = (
    unique_tetra, relabelled_tetra, reversed_tetra,
    changed_label_tetra, named_tetra, square,
)
pairwise_agreement = all(
    (left.canonical_key() == right.canonical_key())
    == (brute_oriented_key(left) == brute_oriented_key(right))
    for left, right in itertools.combinations(tiny_variants, 2)
)
check("E5 rooted-dart equality matches all-bijection oriented canonicalization on 15 pairs",
      pairwise_agreement)
check("E6 the canonical serialization names its oriented-map version explicitly",
      "oriented-map-v1" in unique_tetra.canonical_serialization())
check("E7 macroball serialization is inherited from S plus deterministic carrier counts",
      am.oriented_isomorphic(
          am.canonical_macroball(unique_tetra),
          am.canonical_macroball(relabelled_tetra),
      ))


section("F. Scratch scopes, connected zero-port sums, and zero object")

scratch = am.freshen_disjoint(left_context, right_context)
check("F1 deterministic scratch copies have disjoint semantic vertex and face namespaces",
      not set(scratch.left.label_map) & set(scratch.right.label_map)
      and not set(scratch.left.face_map) & set(scratch.right.face_map))
check("F2 scratch copies preserve each oriented labelled isomorphism class",
      am.oriented_isomorphic(left_context, scratch.left)
      and am.oriented_isomorphic(right_context, scratch.right))
left_ball = am.canonical_macroball(left_context)
right_ball = am.canonical_macroball(right_context)
sum_result = am.zero_port_sum(left_ball, right_ball)
summed = sum_result.macroball
check("F3 a zero-port sum is connected and preserves semantic addition",
      am.phi_semantic(summed)
      == sp.expand(am.phi_semantic(left_ball) + am.phi_semantic(right_ball)))
check("F4 zero-port gluing preserves the uncancelled occurrence bag",
      am.raw_occurrence_bag(am.U(summed))
      == am.raw_occurrence_bag(am.U(left_ball) + am.U(right_ball)))
check("F5 exactly two zero macrofaces are removed and no active face is lost",
      len(summed.semantic.faces)
      == len(left_context.faces) + len(right_context.faces) - 2
      and len(am.U(summed)) == len(am.U(left_ball)) + len(am.U(right_ball)))
check("F6 the carrier replacement is disclosed rather than hidden",
      "discards both input fine carriers" in sum_result.disclosure.statement
      and "canonical cone" in sum_result.disclosure.statement
      and sum_result.disclosure.result_semantic_digest
      == summed.semantic.canonical_digest())
nonzero_face = next(
    face.identifier for face in left_context.faces
    if am.face_is_active(left_context, face.identifier)
)
check("F7 a zero-port gluing cannot remove a nonzero face",
      rejects(lambda: am.semantic_zero_port_sum(
          left_context, right_context, nonzero_face, am.zero_ports(right_context)[0],
      ), ValueError, "not a semantic zero port"))
zero = am.canonical_zero_macroball()
check("F8 the canonical zero is a nonempty connected macroball with U empty",
      len(zero.semantic.faces) == 4
      and len(zero.carrier.tetrahedra) > 0
      and am.phi_semantic(zero) == 0
      and am.U(zero) == ())
all_zero_square = am.SemanticSphere(
    tuple(am.SemanticVertex(v.identifier, am.AtomicLabel.zero())
          for v in square.vertices),
    square.faces,
    "second zero representative",
)
second_zero = am.canonical_macroball(all_zero_square)
check("F9 two zero representatives share Phi and U without false structural equality",
      am.phi_semantic(second_zero) == am.phi_semantic(zero) == 0
      and am.U(second_zero) == am.U(zero) == ()
      and not am.oriented_isomorphic(second_zero, zero))
check("F10 scratch certificates are exact covering bijections with identity on the left",
      scratch.left is scratch.source_left is left_context
      and scratch.source_right is right_context
      and scratch.left_vertex_map
      == tuple((identifier, identifier) for identifier in sorted(left_context.label_map))
      and scratch.left_face_map
      == tuple((identifier, identifier) for identifier in sorted(left_context.face_map))
      and {old for old, _ in scratch.right_vertex_map}
      == set(right_context.label_map)
      and {new for _, new in scratch.right_vertex_map}
      == set(scratch.right.label_map)
      and {old for old, _ in scratch.right_face_map}
      == set(right_context.face_map)
      and {new for _, new in scratch.right_face_map}
      == set(scratch.right.face_map))
check("F11 both scratch outputs replay literally from their recorded reindexing maps",
      am.reindex_semantic_sphere(
          scratch.source_left, scratch.left_vertex_map, scratch.left_face_map,
      ) == scratch.left
      and am.reindex_semantic_sphere(
          scratch.source_right, scratch.right_vertex_map, scratch.right_face_map,
      ) == scratch.right)


section("G. Raw occurrence functor U and connected section G")

bag_panel = (
    (),
    (am.SignedOccurrence(1, ()),),
    (am.SignedOccurrence(-1, ()),),
    (am.SignedOccurrence(1, (0,)),),
    (am.SignedOccurrence(-1, (0, 0, 2)),),
    (am.SignedOccurrence(1, (0, 1, 2, 3)),),
    (am.SignedOccurrence(1, (4,)), am.SignedOccurrence(1, (4,))),
    (am.SignedOccurrence(1, (0, 0, 2)), am.SignedOccurrence(-1, (0, 0, 2))),
    (
        am.SignedOccurrence(-1, (7,)),
        am.SignedOccurrence(1, (0, 1, 2, 3)),
        am.SignedOccurrence(1, (7,)),
    ),
)
section_images = tuple(am.G(bag) for bag in bag_panel)
for index, (bag, image) in enumerate(zip(bag_panel, section_images), start=1):
    input_occurrences = tuple((item.sign, item.atoms) for item in bag)
    check(f"G{4 * index - 3} production U(G(a)) returns raw bag {index}",
          am.raw_occurrence_bag(am.U(image)) == am.raw_occurrence_bag(bag))
    check(f"G{4 * index - 2} independent image occurrences equal input Counter {index}",
          Counter(independent_occurrences(image.semantic))
          == Counter(input_occurrences))
    check(f"G{4 * index - 1} independent semantic Phi equals independent collect {index}",
          independent_semantic_phi(image.semantic)
          == independent_collect(input_occurrences))
    check(f"G{4 * index} production Phi separately equals independent collect {index}",
          am.phi_semantic(image)
          == independent_collect(input_occurrences))
check("G37 every section image has a nonempty connected canonical-cone carrier",
      all(len(image.semantic.faces) > 0 and len(image.carrier.tetrahedra) > 0
          for image in section_images))
check("G38 opposite occurrences survive U separately and cancel only in collect",
      len(am.U(section_images[7])) == 2
      and {item.sign for item in am.U(section_images[7])} == {-1, 1}
      and am.phi_semantic(section_images[7]) == 0)
shuffled = tuple(reversed(bag_panel[-1]))
check("G39 occurrence ordering is irrelevant to the canonical section image",
      am.G(shuffled).canonical_key() == section_images[-1].canonical_key())
check("G40 every lateral or scaffolding face omitted by U contains a semantic zero",
      all(
          all(
              am.face_is_active(image.semantic, face.identifier)
              or any(image.semantic.label_map[v].kind is am.LabelKind.ZERO
                     for v in face.cycle)
              for face in image.semantic.faces
          )
          for image in section_images
      ))
check("G41 mutable occurrence lists are rejected at the section boundary",
      rejects(lambda: am.G([]), TypeError, "immutable tuple"))


section("H. Degree-zero through arbitrary finite degree")

degree_cases = (0, 1, 3, 4, 17)
degree_records = tuple(am.degree_n_macroball(degree) for degree in degree_cases)
for degree, (ball, shape) in zip(degree_cases, degree_records):
    check(f"H{degree} degree {degree} has one exact occurrence and its closed shape",
          shape.verifies(ball)
          and am.U(ball) == (am.SignedOccurrence(1, tuple(range(degree))),)
          and len(ball.semantic.face_map[0].cycle) == degree + 4)
check("H18 degree-zero and degree-one bases are legal polygons padded by semantic ones",
      len(degree_records[0][0].semantic.face_map[0].cycle) == 4
      and len(degree_records[1][0].semantic.face_map[0].cycle) == 5
      and sum(v.label.kind is am.LabelKind.ONE
              for v in degree_records[0][0].semantic.vertices) >= 3
      and sum(v.label.kind is am.LabelKind.ONE
              for v in degree_records[1][0].semantic.vertices) >= 3)
check("H19 the symbolic degree-n formulas hold exactly for n=0 through 64",
      all(
          (shape := am.degree_n_shape(degree)).base_valence == degree + 4
          and shape.vertices == degree + 5
          and shape.edges == 2 * (degree + 4)
          and shape.faces == degree + 5
          and shape.tau_triangles == 4 * (degree + 4)
          and shape.carrier_tetrahedra == shape.tau_triangles
          for degree in range(65)
      ))
repeated_degree, repeated_shape = am.degree_n_macroball(17, (999,) * 17, -1)
check("H20 arbitrary finite repeated atom lists retain all seventeen factors",
      repeated_shape.verifies(repeated_degree)
      and am.U(repeated_degree) == (am.SignedOccurrence(-1, (999,) * 17),))
check("H21 the parametric formula has no fixed degree cap",
      am.degree_n_shape(1000).carrier_tetrahedra == 4016)
check("H22 negative degree and mutable atom-code payloads fail closed",
      rejects(lambda: am.degree_n_shape(-1), ValueError, "nonnegative")
      and rejects(lambda: am.degree_n_macroball(2, [0, 1]),
                  TypeError, "immutable tuple"))


section("I. Witness-scoped pack/erase and explicit coverage debt")

section1 = am.admissible_section1_ball(unique_tetra)
packed = am.pack(section1)
erased = am.erase(packed)
check("I1 pack commutes with Phi against the independent Section-1 face sum",
      am.phi_semantic(packed) == independent_semantic_phi(section1.semantic))
check("I2 erase commutes with Phi against the independent macroface sum",
      am.phi_section1(erased) == independent_semantic_phi(packed.semantic))
check("I3 erase(pack(K)) returns the exact oriented coarse boundary class",
      am.oriented_isomorphic(section1.semantic, erased.semantic))
check("I4 pack(erase(B)) preserves the accepted canonical macroball class",
      am.oriented_isomorphic(packed, am.pack(am.erase(packed))))
check("I5 raw boundary-only ArithComplex cannot masquerade as the witnessed domain",
      rejects(lambda: am.pack(ArithComplex()), TypeError, "strict witnessed"))
check("I6 a Boolean or mismatched digest cannot forge Section-1 admission",
      rejects(lambda: am.AdmissibleSection1Ball(
          unique_tetra, am.canonical_carrier(unique_tetra), True,
      ), TypeError, "evidence")
      and rejects(lambda: am.AdmissibleSection1Ball(
          unique_tetra, am.canonical_carrier(unique_tetra),
          am.Section1AdmissionEvidence("0" * 64),
      ), ValueError, "different semantic boundary"))

bridge_a, bridge_b = sp.symbols("bridge_a bridge_b", integer=True)
core_fixture = monomial_pyramid(
    (bridge_a, bridge_b), ports=2, name="witnessed boundary-only core"
)
core_oriented_cycles = (
    core_fixture.boundary[0],
) + tuple(tuple(reversed(face)) for face in core_fixture.boundary[1:])
core_witness = am.ArithComplexPackingWitness(
    ((bridge_a, 0), (bridge_b, 1)), core_oriented_cycles,
)
core_admitted = am.admit_arith_complex(core_fixture, core_witness)
core_packed = am.pack_arith_complex(core_fixture, core_witness)
core_erased = am.erase_to_arith_complex(core_packed, core_witness)
core_rename = {
    bridge_a: sp.Symbol("x_1", integer=True),
    bridge_b: sp.Symbol("x_2", integer=True),
}
check("I7 a valid core fixture freezes into the exact admitted semantic sphere",
      type(core_admitted) is am.AdmissibleSection1Ball
      and type(core_admitted.semantic) is am.SemanticSphere
      and Counter(independent_unoriented_cycle(face)
                  for face in core_fixture.boundary)
      == Counter(independent_unoriented_cycle(face.cycle)
                 for face in core_admitted.semantic.faces))
check("I8 explicit source-symbol renaming makes core Phi equal independent semantic Phi",
      sp.expand(core_fixture.value().xreplace(core_rename))
      == independent_semantic_phi(core_admitted.semantic)
      == am.phi_semantic(core_admitted.semantic))
check("I9 the strict raw bridge packs only by the declared canonical cone",
      core_packed.semantic == core_admitted.semantic
      and core_packed.carrier == am.canonical_carrier(core_admitted.semantic)
      and core_packed.evidence.origin is am.ConeOrigin.SECTION1_PACK)
check("I10 boundary erasure has exact core/semantic Phi parity under the same rename",
      core_erased.value() == core_fixture.value()
      and sp.expand(core_erased.value().xreplace(core_rename))
      == independent_semantic_phi(core_packed.semantic))
check("I11 the bridge roundtrip preserves labels and boundary occurrences with multiplicity",
      core_erased.labels == core_fixture.labels
      and Counter(independent_unoriented_cycle(face)
                  for face in core_erased.boundary)
      == Counter(independent_unoriented_cycle(face)
                 for face in core_fixture.boundary))

snapshot_source = core_fixture.copy()
snapshot_admitted = am.admit_arith_complex(snapshot_source, core_witness)
snapshot_digest = snapshot_admitted.semantic.canonical_digest()
snapshot_phi = am.phi_semantic(snapshot_admitted)
snapshot_source.labels[2] = 0
snapshot_source.boundary.clear()
check("I12 later source-dict and source-list mutation cannot affect an admitted snapshot",
      snapshot_admitted.semantic.canonical_digest() == snapshot_digest
      and am.phi_semantic(snapshot_admitted) == snapshot_phi
      and len(snapshot_admitted.semantic.faces) == len(core_oriented_cycles))


class ArithComplexSubclass(ArithComplex):
    pass


forged_core = ArithComplexSubclass(
    labels=dict(core_fixture.labels),
    boundary=list(core_fixture.boundary),
    name=core_fixture.name,
)
check("I13 raw unwitnessed and subclassed ArithComplex inputs fail closed",
      rejects(lambda: am.admit_arith_complex(core_fixture), TypeError, "witness")
      and rejects(lambda: am.pack_arith_complex(core_fixture), TypeError, "witness")
      and rejects(lambda: am.admit_arith_complex(forged_core, core_witness),
                  TypeError, "exact ArithComplex"))
missing_atom_witness = am.ArithComplexPackingWitness(
    ((bridge_a, 0),), core_oriented_cycles,
)
check("I14 malformed atom maps cannot omit a used symbol or reuse an atom code",
      rejects(lambda: am.admit_arith_complex(
          core_fixture, missing_atom_witness,
      ), ValueError, "cover exactly")
      and rejects(lambda: am.ArithComplexPackingWitness(
          ((bridge_a, 0), (bridge_b, 0)), core_oriented_cycles,
      ), ValueError, "injective"))
malformed_cycles = (
    core_oriented_cycles[0][:-1],
) + core_oriented_cycles[1:]
malformed_cycle_witness = am.ArithComplexPackingWitness(
    core_witness.atom_codes, malformed_cycles,
)
incoherent_orientation_witness = am.ArithComplexPackingWitness(
    core_witness.atom_codes, tuple(core_fixture.boundary),
)
check("I15 malformed or globally incoherent oriented-cycle witnesses fail closed",
      rejects(lambda: am.admit_arith_complex(
          core_fixture, malformed_cycle_witness,
      ), ValueError, "with multiplicity")
      and rejects(lambda: am.admit_arith_complex(
          core_fixture, incoherent_orientation_witness,
      ), ValueError, "once in each orientation"))
check("I16 mutable witness payloads and post-construction mutation fail closed",
      rejects(lambda: am.ArithComplexPackingWitness(
          list(core_witness.atom_codes), core_oriented_cycles,
      ), TypeError, "immutable tuple")
      and rejects(lambda: am.ArithComplexPackingWitness(
          core_witness.atom_codes, list(core_oriented_cycles),
      ), TypeError, "immutable tuple")
      and rejects(lambda: setattr(core_witness, "atom_codes", ()),
                  FrozenInstanceError))
bool_label_core = core_fixture.copy()
bool_label_core.labels[0] = True
check("I17 Boolean constants cannot cross the exact core-label boundary",
      rejects(lambda: am.admit_arith_complex(
          bool_label_core, core_witness,
      ), TypeError, "exact atomic labels"))
check("I18 the fixed bridge scope discloses re-coning and denies a carrier inverse",
      core_witness.scope_statement == am.ARITH_COMPLEX_PACKING_SCOPE
      and "boundary-only" in core_witness.scope_statement
      and "canonical cone" in core_witness.scope_statement
      and "no inverse" in core_witness.scope_statement
      and not hasattr(core_erased, "carrier"))
coverage = am.PACK_ERASE_COVERAGE
check("I19 pack/erase explicitly declines coextensive coverage",
      coverage.coextensive is False
      and "canonical cone" in coverage.exact_domain)
check("I20 every relative-triangulation and regularity limitation remains named",
      len(coverage.debts) == 6
      and any("boundary-only" in item for item in coverage.debts)
      and any("absent or unspecified" in item for item in coverage.debts)
      and any("regular oriented boundary adapter" in item for item in coverage.debts)
      and any("imposes tau(S)" in item for item in coverage.debts)
      and any("forgets fine carrier" in item for item in coverage.debts)
      and any("no path transport" in item for item in coverage.debts))
check("I21 the independently subdivided same-boundary carrier is outside pack/erase scope",
      subdivided_carrier != carrier
      and independent_carrier_boundary(subdivided_carrier)
      == independent_carrier_boundary(carrier)
      and any("canonical cone" in item for item in coverage.debts))


section("J. Exact-type attacks, immutability, and repository awareness")

label = am.AtomicLabel.atom(0)
check("J1 atomic labels, faces, spheres, and diagnostics reject ordinary mutation",
      rejects(lambda: setattr(label, "atom_code", 9), FrozenInstanceError)
      and rejects(lambda: setattr(unique_tetra.faces[0], "cycle", (0, 1, 2)),
                  FrozenInstanceError)
      and rejects(lambda: setattr(unique_tetra, "faces", ()), FrozenInstanceError)
      and rejects(lambda: setattr(mesh_diagnostic, "value", sp.Integer(0)),
                  FrozenInstanceError))
check("J2 Boolean identifiers and Boolean occurrence signs fail exact-type checks",
      rejects_either(lambda: am.SemanticVertex(True, am.AtomicLabel.one()))
      and rejects_either(lambda: am.SemanticFace(True, (0, 1, 2)))
      and rejects_either(lambda: am.SignedOccurrence(True, ())))


class SemanticVertexSubclass(am.SemanticVertex):
    pass


forged_subclass_vertices = (
    SemanticVertexSubclass(
        unique_tetra.vertices[0].identifier, unique_tetra.vertices[0].label,
    ),
) + unique_tetra.vertices[1:]
check("J3 a subclass cannot cross the exact semantic-vertex boundary",
      rejects(lambda: am.SemanticSphere(
          forged_subclass_vertices, unique_tetra.faces,
      ), TypeError, "exact SemanticVertex"))


class TupleSubclass(tuple):
    pass


check("J4 tuple subclasses and mutable nested payloads do not count as exact tuples",
      rejects(lambda: am.G(TupleSubclass()), TypeError, "immutable tuple")
      and rejects(lambda: am.SignedOccurrence(1, [0, 1]), TypeError, "immutable tuple")
      and rejects(lambda: am.BoundaryTriangulation(
          list(square_tau.vertices), square_tau.triangles,
      ), TypeError, "immutable tuple"))
check("J5 every public export resolves exactly and the export list has no duplicates",
      len(am.__all__) == len(set(am.__all__))
      and all(hasattr(am, name) for name in am.__all__))
required_files = (
    "apoly/arithmetic_macroball.py",
    "env-lean/EnvLean/ArithmeticMacroball.lean",
    "experiments/exp95_arithmetic_macroball.py",
    "audit-4.md",
    "audit-4-coverage.md",
    "theorem-ledger.json",
)
check("J6 every Work-80 implementation and live planning surface exists",
      all((ROOT / path).is_file() for path in required_files))
audit_text = (ROOT / "audit-4.md").read_text(encoding="utf-8")
check("J7 the reviewed Work-80 plan names all three implementation artifacts",
      all(path in audit_text for path in required_files[:3]))
ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
record = next(item for item in ledger["records"]
              if item["id"] == "geometry.macroball-contract")
artifacts = ledger["artifact_index"]["geometry.macroball-contract"]
implementation_evidence = {
    "apoly/arithmetic_macroball.py",
    "env-lean/EnvLean/ArithmeticMacroball.lean",
    "experiments/exp95_arithmetic_macroball.py",
}
ledger_phase_consistent = (
    record["status"] == "open"
    and set(record["evidence"]) == {"audit-4.md", "audit-4-coverage.md"}
    and set(artifacts) == {"audit-4.md", "audit-4-coverage.md"}
) or (
    record["status"] in {"definition", "computed", "proved", "conditional"}
    and implementation_evidence <= set(record["evidence"])
    and implementation_evidence <= set(artifacts)
)
check("J8 the narrow ledger row exists without requiring premature promotion",
      record["status"] in {"open", "definition", "computed", "proved", "conditional"}
      and "macroball" in record["object"]
      and ledger_phase_consistent
      and artifacts
      and all((ROOT / path).is_file() for path in artifacts))
coverage_text = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
check("J9 cumulative coverage retains the Work-80 stage without self-certifying it",
      "| 80 | `exp95` | immutable macroball, semantic `Phi`, `U`, and section |"
      in coverage_text)
check("J10 mutable scratch maps cannot forge an immutable namespace certificate",
      rejects(lambda: replace(
          scratch, left_vertex_map=list(scratch.left_vertex_map),
      ), TypeError, "exact tuple of int pairs"))
swapped_right_vertex_map = list(scratch.right_vertex_map)
swapped_right_vertex_map[0] = (
    scratch.right_vertex_map[0][0], scratch.right_vertex_map[1][1],
)
swapped_right_vertex_map[1] = (
    scratch.right_vertex_map[1][0], scratch.right_vertex_map[0][1],
)
changed_right_vertices = list(right_context.vertices)
changed_right_vertices[0] = am.SemanticVertex(
    changed_right_vertices[0].identifier, am.AtomicLabel.one(),
)
changed_right_source = am.SemanticSphere(
    tuple(changed_right_vertices), right_context.faces, right_context.name,
)
check("J11 wrong scratch maps and outputs that do not replay from sources fail closed",
      rejects(lambda: replace(
          scratch, right_vertex_map=tuple(swapped_right_vertex_map),
      ), ValueError, "canonical shift")
      and rejects(lambda: replace(
          scratch, source_right=changed_right_source,
      ), ValueError, "does not replay"))


EXPECTED_CHECKS = 145
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
print(f"\nExperiment 95 complete: {PASS} PASS, 0 FAIL", flush=True)
