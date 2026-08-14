"""Experiment 76 -- total ``S3``/``B3`` integration on the advertised class.

This deterministic Audit-3 Work-61 regression uses Sage's independent
simplicial fixtures, Work-46 local gates, Work-60's pinned Regina bridge, and
the explicit PL boundary-capping reduction.  It also verifies that bounded
Pachner search remains a separate three-valued source of evidence.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import itertools
import os
import sys
from unittest import mock

from sage.all import SimplicialComplex, simplicial_complexes

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import apoly.global_recognition as global_api  # noqa: E402
from apoly.certification import (  # noqa: E402
    certify_triangulated_surface,
    edge_link_certificate,
    integral_homology_signature,
    vertex_link_certificate,
)
from apoly.global_recognition import (  # noqa: E402
    ADVERTISED_INPUT_CLASS,
    PL_BALL_CAPPING_REDUCTION,
    BoundedPachnerResult,
    ThreeValuedDecision,
    boundary_surface_components,
    bounded_pachner_recognition_search,
    cap_spherical_boundary,
    recognize_b3,
    recognize_b3_decision,
    recognize_s3,
    recognize_s3_decision,
)
from apoly.recognition import (  # noqa: E402
    AbstractSimplicial3,
    deserialize_simplicial3,
    simplicial_to_regina,
)


PASSED = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(condition: bool, label: str, detail=None) -> None:
    global PASSED
    if not condition:
        raise AssertionError(label if detail is None else f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail is None else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}")


def check_raises(exception, function, *args, **kwargs) -> None:
    try:
        function(*args, **kwargs)
    except exception:
        return
    except Exception as exc:  # pragma: no cover - fail-fast diagnostic
        raise AssertionError(
            f"expected {exception.__name__}, received {type(exc).__name__}"
        ) from exc
    raise AssertionError(f"expected {exception.__name__}")


def sage_integer_facets(complex_):
    facets = [tuple(facet) for facet in complex_.facets()]
    vertices = sorted(set().union(*(set(facet) for facet in facets)), key=str)
    vertex_ids = {vertex: index for index, vertex in enumerate(vertices)}
    return tuple(tuple(vertex_ids[vertex] for vertex in facet) for facet in facets)


def stellar_subdivide(tetrahedra, selected, new_vertex):
    selected = tuple(sorted(selected))
    untouched = [tet for tet in tetrahedra if tuple(sorted(tet)) != selected]
    replacement = [(*face, new_vertex) for face in itertools.combinations(selected, 3)]
    return tuple((*untouched, *replacement))


def search(complex_, problem, bounds):
    return bounded_pachner_recognition_search(
        complex_,
        problem,
        max_vertices=bounds[0],
        max_tetrahedra=bounds[1],
        max_states=bounds[2],
        max_depth=bounds[3],
    )


def independent_boundary_partition(complex_):
    """Reconstruct boundary components without the project helper."""

    incidence = Counter(
        tuple(sorted(face))
        for tetrahedron in complex_.tetrahedra
        for face in itertools.combinations(tetrahedron, 3)
    )
    boundary = tuple(sorted(face for face, count in incidence.items() if count == 1))
    adjacency = {face: set() for face in boundary}
    for left, right in itertools.combinations(boundary, 2):
        if len(set(left) & set(right)) == 2:
            adjacency[left].add(right)
            adjacency[right].add(left)
    unseen = set(boundary)
    components = []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        frontier = [seed]
        component = []
        while frontier:
            face = frontier.pop()
            component.append(face)
            for neighbour in sorted(adjacency[face]):
                if neighbour in unseen:
                    unseen.remove(neighbour)
                    frontier.append(neighbour)
        components.append(tuple(sorted(component)))
    return tuple(sorted(components))


def cap_has_exact_simplex_link_profile(original, capped, certificate):
    """Check every local link type changed by the boundary cone."""

    boundary = certificate.boundary.triangles
    boundary_vertices = sorted({vertex for triangle in boundary for vertex in triangle})
    boundary_edges = sorted({
        tuple(sorted(edge))
        for triangle in boundary
        for edge in itertools.combinations(triangle, 2)
    })
    expected_cone = {
        tuple(sorted((*triangle, certificate.cone_vertex)))
        for triangle in boundary
    }
    cone_link = vertex_link_certificate(
        capped.tetrahedra,
        certificate.cone_vertex,
    )
    return (
        set(certificate.cone_tetrahedra) == expected_cone
        and all(count == 2 for count in capped.triangle_incidence.values())
        and cone_link.kind == "S2"
        and cone_link.triangles == boundary
        and all(
            vertex_link_certificate(original.tetrahedra, vertex).kind == "D2"
            and vertex_link_certificate(capped.tetrahedra, vertex).kind == "S2"
            for vertex in boundary_vertices
        )
        and all(
            edge_link_certificate(original.tetrahedra, edge).kind == "interval"
            and edge_link_certificate(capped.tetrahedra, edge).kind == "S1"
            for edge in boundary_edges
        )
        and all(
            edge_link_certificate(
                capped.tetrahedra,
                (certificate.cone_vertex, vertex),
            ).kind == "S1"
            for vertex in boundary_vertices
        )
    )


print("Experiment 76 -- total S3/B3 integration and bounded-search separation")

boundary_delta4 = AbstractSimplicial3.from_tetrahedra(
    tuple(itertools.combinations(range(5), 4))
)
tetrahedral_ball = AbstractSimplicial3.from_tetrahedra(((0, 1, 2, 3),))
subdivided_sphere = AbstractSimplicial3.from_tetrahedra(
    stellar_subdivide(boundary_delta4.tetrahedra, (0, 1, 2, 3), 5)
)
subdivided_ball = AbstractSimplicial3.from_tetrahedra(
    stellar_subdivide(tetrahedral_ball.tetrahedra, (0, 1, 2, 3), 4)
)
relabel = {0: 101, 1: -9, 2: 44, 3: 7, 4: 1001}
relabeled_sphere = AbstractSimplicial3.from_tetrahedra(
    tuple(tuple(relabel[vertex] for vertex in tet)
          for tet in boundary_delta4.tetrahedra)
)

poincare_sage = simplicial_complexes.PoincareHomologyThreeSphere()
poincare = AbstractSimplicial3.from_tetrahedra(
    tuple(tuple(int(vertex) for vertex in facet)
          for facet in poincare_sage.facets())
)
punctured_poincare = AbstractSimplicial3.from_tetrahedra(
    poincare.tetrahedra[1:]
)

# The cyclic seven-tetrahedron complex has the Csaszar seven-vertex torus as
# boundary and H1=Z, hence is a compact triangulated solid torus.
solid_torus = AbstractSimplicial3.from_tetrahedra(
    tuple(tuple((index + offset) % 7 for offset in range(4))
          for index in range(7))
)
s2_times_interval = AbstractSimplicial3.from_tetrahedra(
    sage_integer_facets(
        simplicial_complexes.Sphere(2).product(SimplicialComplex([[0, 1]]))
    )
)
s2_times_s1 = AbstractSimplicial3.from_tetrahedra(
    sage_integer_facets(
        simplicial_complexes.Sphere(2).product(simplicial_complexes.Sphere(1))
    )
)
three_torus = AbstractSimplicial3.from_tetrahedra(
    sage_integer_facets(
        simplicial_complexes.Torus().product(simplicial_complexes.Sphere(1))
    )
)

section("A. Exact local gate and complete advertised domain")

check(
    "nonempty finite connected abstract simplicial" in ADVERTISED_INPUT_CLASS
    and "Work-46" in ADVERTISED_INPUT_CLASS,
    "A1 the total API uses exactly the Work-60 advertised input class",
)
check(
    boundary_delta4.local_certificate().kind == "closed_3_manifold"
    and tetrahedral_ball.local_certificate().kind == "3_manifold_with_boundary",
    "A2 standard sphere and ball pass the exact Work-46 local gate",
)
ball_boundary = boundary_surface_components(tetrahedral_ball)
check(
    len(ball_boundary) == 1
    and ball_boundary[0].certificate.kind == "S2"
    and ball_boundary[0].certificate.euler_characteristic == 2
    and len(ball_boundary[0].triangles) == 4,
    "A3 the tetrahedral boundary is independently certified as one S2",
)
check(
    ball_boundary[0].verifies()
    and all(link.kind == "S1"
            for link in ball_boundary[0].certificate.local_vertex_links.values()),
    "A4 every local vertex link in the boundary sphere is replayed as S1",
)
solid_boundary = boundary_surface_components(solid_torus)
check(
    solid_torus.local_certificate().kind == "3_manifold_with_boundary"
    and len(solid_boundary) == 1
    and solid_boundary[0].certificate.connected
    and solid_boundary[0].certificate.euler_characteristic == 0
    and solid_boundary[0].certificate.kind == "invalid"
    and integral_homology_signature(solid_torus.tetrahedra)
    == {0: (0,), 1: (0,)}
    and bool(simplicial_to_regina(solid_torus).isSolidTorus())
    and not bool(simplicial_to_regina(solid_torus).isBall()),
    "A5 the seven-vertex solid-torus boundary is exactly not S2",
)
product_boundary = boundary_surface_components(s2_times_interval)
check(
    len(product_boundary) == 2
    and all(component.certificate.kind == "S2" for component in product_boundary),
    "A6 S2 times I has two separately certified S2 boundary components",
)
check(
    (len(poincare.vertices), len(poincare.tetrahedra)) == (16, 90)
    and poincare.local_certificate().kind == "closed_3_manifold"
    and all(link.kind == "S2"
            for link in poincare.local_certificate().vertex_links.values()),
    "A7 Sage's independent Poincare fixture has 16 vertices and 90 tetrahedra",
)
punctured_boundary = boundary_surface_components(punctured_poincare)
check(
    len(punctured_poincare.tetrahedra) == 89
    and len(punctured_boundary) == 1
    and punctured_boundary[0].certificate.kind == "S2"
    and len(punctured_boundary[0].triangles) == 4,
    "A8 removing one Poincare tetrahedron leaves one certified S2 boundary",
)

triple_face = AbstractSimplicial3.from_tetrahedra(
    ((0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5))
)
disconnected = AbstractSimplicial3.from_tetrahedra(
    ((0, 1, 2, 3), (4, 5, 6, 7))
)
empty = AbstractSimplicial3.from_tetrahedra(())
check(
    independent_boundary_partition(tetrahedral_ball)
    == tuple(component.triangles for component in ball_boundary)
    and independent_boundary_partition(punctured_poincare)
    == tuple(component.triangles for component in punctured_boundary)
    and independent_boundary_partition(solid_torus)
    == tuple(component.triangles for component in solid_boundary)
    and independent_boundary_partition(s2_times_interval)
    == tuple(component.triangles for component in product_boundary),
    "A9 independent incidence/BFS reconstruction agrees on every boundary panel",
)

check(
    not triple_face.local_certificate().valid
    and not disconnected.local_certificate().valid
    and not empty.local_certificate().valid,
    "A10 singular, disconnected, and empty complexes lie outside the domain",
)
check(
    all(
        check_raises(ValueError, function, malformed) is None
        for malformed in (triple_face, disconnected, empty)
        for function in (recognize_s3, recognize_b3)
    ),
    "A11 every total entry point rejects inputs outside its advertised domain",
)
check(
    check_raises(TypeError, recognize_s3, object()) is None
    and check_raises(TypeError, boundary_surface_components, object()) is None,
    "A12 wrong public input types fail closed",
)
check(
    all(
        check_raises(ValueError, certify_triangulated_surface, malformed) is None
        for malformed in (
            ((0, 1),),
            ((0, 1, 1),),
            ((0, 1, True),),
            ((0, 1, 2.0),),
            ((0, 1, 2), (2, 1, 0)),
        )
    )
    and check_raises(TypeError, certify_triangulated_surface, "012") is None,
    "A13 the public surface gate rejects arity, degeneracy, coercion, and duplicates",
)

section("B. Exact S2 cone cap and PL Schoenflies reduction")

capped_ball, ball_cap = cap_spherical_boundary(tetrahedral_ball)
check(
    ball_cap.verifies()
    and ball_cap.cone_vertex == 4
    and len(ball_cap.cone_tetrahedra) == 4,
    "B1 the single-tetrahedron cap certificate replays with one fresh vertex",
)
check(
    capped_ball == boundary_delta4
    and ball_cap.capped_kind == "closed_3_manifold"
    and ball_cap.original_kind == "3_manifold_with_boundary",
    "B2 capping the standard tetrahedron produces literal boundary Delta4",
)
independent_cap = AbstractSimplicial3.from_tetrahedra(
    (*tetrahedral_ball.tetrahedra,
     *(tuple(sorted((*triangle, 4))) for triangle in ball_boundary[0].triangles))
)
check(
    independent_cap == capped_ball,
    "B3 an independent cone construction reproduces the stored capped complex",
)
capped_puncture, puncture_cap = cap_spherical_boundary(punctured_poincare)
check(
    cap_has_exact_simplex_link_profile(tetrahedral_ball, capped_ball, ball_cap)
    and cap_has_exact_simplex_link_profile(
        punctured_poincare,
        capped_puncture,
        puncture_cap,
    ),
    "B4 both caps have the exact cone, incidence, vertex-link, and edge-link profile",
)
check(
    "iff" in PL_BALL_CAPPING_REDUCTION
    and "PL Schoenflies" in PL_BALL_CAPPING_REDUCTION
    and "embedded cone ball" in PL_BALL_CAPPING_REDUCTION,
    "B5 the reduction states both directions and its reverse theorem",
)
check(
    puncture_cap.verifies()
    and len(capped_puncture.tetrahedra) == 93
    and capped_puncture.local_certificate().kind == "closed_3_manifold",
    "B6 the punctured homology sphere cap closes by four explicit tetrahedra",
)
check(
    check_raises(ValueError, cap_spherical_boundary, boundary_delta4) is None
    and check_raises(ValueError, cap_spherical_boundary, solid_torus) is None
    and check_raises(ValueError, cap_spherical_boundary, s2_times_interval) is None,
    "B7 closed, torus-boundary, and two-boundary inputs cannot forge an S2 cap",
)
forged_cap = replace(ball_cap, cone_vertex=99)
check(
    not forged_cap.verifies(),
    "B8 changing the fresh cone vertex invalidates the capping certificate",
)
forged_cone = replace(ball_cap, cone_tetrahedra=ball_cap.cone_tetrahedra[:-1])
check(
    not forged_cone.verifies(),
    "B9 deleting one cone tetrahedron invalidates the capping certificate",
)
alternate_vertex = 99
alternate_cone = tuple(
    sorted(
        tuple(sorted((*triangle, alternate_vertex)))
        for triangle in ball_boundary[0].triangles
    )
)
alternate_capped = AbstractSimplicial3.from_tetrahedra(
    (*tetrahedral_ball.tetrahedra, *alternate_cone)
)
alternate_cap = replace(
    ball_cap,
    cone_vertex=alternate_vertex,
    cone_tetrahedra=alternate_cone,
    capped_serialization=alternate_capped.serialize(),
)
check(
    alternate_capped.local_certificate().kind == "closed_3_manifold"
    and not alternate_cap.verifies(),
    "B10 a self-consistent but noncanonical fresh cone vertex fails provenance",
)
coerced_tetrahedron = (
    (False, *ball_cap.cone_tetrahedra[0][1:]),
    *ball_cap.cone_tetrahedra[1:],
)
coerced_surface = replace(ball_boundary[0].certificate, connected=1)
coerced_boundary = replace(ball_boundary[0], certificate=coerced_surface)
check(
    coerced_tetrahedron == ball_cap.cone_tetrahedra
    and not replace(ball_cap, cone_tetrahedra=coerced_tetrahedron).verifies()
    and not coerced_boundary.verifies(),
    "B11 Boolean/integer-equal nested capping and surface forgeries fail closed",
)

section("C. Total S3 and B3 decisions with explicit trust decomposition")

sphere_decision = recognize_s3_decision(boundary_delta4)
subdivided_decision = recognize_s3_decision(subdivided_sphere)
relabeled_decision = recognize_s3_decision(relabeled_sphere)
check(
    sphere_decision.result
    and subdivided_decision.result
    and relabeled_decision.result
    and all(decision.reduction_verifies()
            for decision in (sphere_decision, subdivided_decision,
                             relabeled_decision)),
    "C1 standard, subdivided, and relabeled S3 presentations are recognized",
)
check(
    sphere_decision.uses_trusted_backend
    and sphere_decision.backend_decision.problem == "S3"
    and sphere_decision.backend_decision.trace is None
    and sphere_decision.bridge_certificate.verifies(),
    "C2 the total S3 answer exposes its replayable bridge and opaque Boolean",
)
check(
    sphere_decision.bridge_certificate.regina_iso_sig
    == relabeled_decision.bridge_certificate.regina_iso_sig
    and sphere_decision.input_serialization != relabeled_decision.input_serialization,
    "C3 relabeling changes project bytes but not backend combinatorial type",
)

ball_s3 = recognize_s3_decision(tetrahedral_ball)
ball_b3 = recognize_b3_decision(tetrahedral_ball)
check(
    not ball_s3.result and not ball_s3.uses_trusted_backend
    and ball_s3.reduction_verifies(),
    "C4 nonempty boundary is a locally certified S3 refutation",
)
check(
    ball_b3.result and ball_b3.reduction_verifies()
    and ball_b3.capping_certificate.verifies()
    and ball_b3.backend_decision.problem == "S3",
    "C5 B3 recognition actually delegates the certified cap to S3",
)
check(
    ball_b3.bridge_certificate.serialization
    == ball_b3.capping_certificate.capped_serialization
    and ball_b3.bridge_certificate.regina_iso_sig
    == sphere_decision.bridge_certificate.regina_iso_sig,
    "C6 the trusted input is bound to the literal capped sphere",
)
backend_problems = []
real_backend_decision = global_api.opaque_backend_decision


def recording_backend(triangulation, problem):
    backend_problems.append(problem)
    return real_backend_decision(triangulation, problem)


with mock.patch.object(
    global_api,
    "opaque_backend_decision",
    side_effect=recording_backend,
):
    spied_ball_decision = global_api.recognize_b3_decision(tetrahedral_ball)
check(
    spied_ball_decision.result
    and spied_ball_decision.reduction_verifies()
    and backend_problems == ["S3"],
    "C7 the B3 implementation calls only the capped S3 decision, never isBall",
)

poincare_decision = recognize_s3_decision(poincare)
punctured_decision = recognize_b3_decision(punctured_poincare)
check(
    integral_homology_signature(poincare.tetrahedra)
    == {0: (0,), 3: (0,)}
    and not poincare_decision.result
    and poincare_decision.reduction_verifies(),
    "C8 the closed Poincare homology sphere is correctly rejected as S3",
)
check(
    integral_homology_signature(punctured_poincare.tetrahedra)
    == integral_homology_signature(tetrahedral_ball.tetrahedra)
    == {0: (0,)}
    and not punctured_decision.result
    and punctured_decision.reduction_verifies(),
    "C9 the homology-ball false positive is rejected after its cap is recognized non-S3",
)
check(
    punctured_decision.uses_trusted_backend
    and punctured_decision.backend_decision.problem == "S3"
    and not punctured_decision.backend_decision.result,
    "C10 the punctured-Poincare negative is the trusted capped-sphere decision",
)

solid_decision = recognize_b3_decision(solid_torus)
product_decision = recognize_b3_decision(s2_times_interval)
check(
    not solid_decision.result and not solid_decision.uses_trusted_backend
    and solid_decision.reduction_verifies(),
    "C11 torus boundary gives a local B3 refutation without backend use",
)
check(
    not product_decision.result and not product_decision.uses_trusted_backend
    and product_decision.reduction_verifies(),
    "C12 two S2 boundary components give a local B3 refutation",
)

s2s1_decision = recognize_s3_decision(s2_times_s1)
t3_decision = recognize_s3_decision(three_torus)
check(
    (len(s2_times_s1.vertices), len(s2_times_s1.tetrahedra)) == (12, 36)
    and (len(three_torus.vertices), len(three_torus.tetrahedra)) == (21, 126)
    and integral_homology_signature(s2_times_s1.tetrahedra)
    == {0: (0,), 1: (0,), 2: (0,), 3: (0,)}
    and integral_homology_signature(three_torus.tetrahedra)
    == {0: (0,), 1: (0, 0, 0), 2: (0, 0, 0), 3: (0,)},
    "C13 independent Sage products have exact S2xS1 and T3 homology",
)
check(
    not s2s1_decision.result and not t3_decision.result
    and s2s1_decision.reduction_verifies() and t3_decision.reduction_verifies(),
    "C14 both closed product manifolds are correctly rejected as S3",
)
check(
    all(
        recognize_b3(complex_) == bool(simplicial_to_regina(complex_).isBall())
        for complex_ in (tetrahedral_ball, punctured_poincare,
                         solid_torus, s2_times_interval)
    ),
    "C15 an independent direct Regina isBall cross-check agrees on the boundary panel",
)
check(
    type(recognize_s3(boundary_delta4)) is bool
    and type(recognize_b3(tetrahedral_ball)) is bool,
    "C16 public total entry points return literal Booleans",
)

forged_sphere = replace(sphere_decision, result=False)
forged_local = replace(sphere_decision, backend_decision=None,
                       bridge_certificate=None, result=False)
check(
    not forged_sphere.reduction_verifies()
    and not forged_local.reduction_verifies(),
    "C17 result flips and omitted trusted decisions cannot verify",
)

input_splice_to_puncture = replace(
    ball_b3,
    input_serialization=punctured_decision.input_serialization,
    local_certificate=punctured_decision.local_certificate,
    boundary_components=punctured_decision.boundary_components,
)
input_splice_to_ball = replace(
    punctured_decision,
    input_serialization=ball_b3.input_serialization,
    local_certificate=ball_b3.local_certificate,
    boundary_components=ball_b3.boundary_components,
)
check(
    not input_splice_to_puncture.reduction_verifies()
    and not input_splice_to_ball.reduction_verifies(),
    "C18 complete input/local/boundary splices cannot retain an unrelated cap",
)
backend_splice = replace(
    ball_b3,
    result=punctured_decision.result,
    bridge_certificate=punctured_decision.bridge_certificate,
    backend_decision=punctured_decision.backend_decision,
)
bridge_splice = replace(
    sphere_decision,
    bridge_certificate=relabeled_decision.bridge_certificate,
)
check(
    not backend_splice.reduction_verifies()
    and not bridge_splice.reduction_verifies(),
    "C19 unrelated backend and same-isoSig bridge evidence cannot be spliced",
)

forged_local_certificate = replace(sphere_decision.local_certificate, connected=1)
first_gluing = sphere_decision.bridge_certificate.face_gluing_records[0]
coerced_gluing = replace(
    first_gluing,
    source_tetrahedron=bool(first_gluing.source_tetrahedron),
)
forged_bridge_certificate = replace(
    sphere_decision.bridge_certificate,
    face_gluing_records=(
        coerced_gluing,
        *sphere_decision.bridge_certificate.face_gluing_records[1:],
    ),
)


class EqualString(str):
    pass


forged_identity = replace(
    sphere_decision.backend_decision.backend,
    distribution_version=EqualString(
        sphere_decision.backend_decision.backend.distribution_version
    ),
)
forged_backend_decision = replace(
    sphere_decision.backend_decision,
    backend=forged_identity,
)
check(
    not replace(
        sphere_decision,
        local_certificate=forged_local_certificate,
    ).reduction_verifies()
    and not replace(
        sphere_decision,
        bridge_certificate=forged_bridge_certificate,
    ).reduction_verifies()
    and not replace(
        sphere_decision,
        backend_decision=forged_backend_decision,
    ).reduction_verifies(),
    "C20 Boolean-equal local, bridge, and backend dataclass forgeries fail closed",
)

section("D. Three-valued bounded Pachner search remains separate")

standard_sphere_search = search(boundary_delta4, "S3", (5, 5, 10, 0))
standard_ball_search = search(tetrahedral_ball, "B3", (4, 1, 10, 0))
check(
    standard_sphere_search.decision == ThreeValuedDecision.YES
    and standard_ball_search.decision == ThreeValuedDecision.YES
    and not standard_sphere_search.path and not standard_ball_search.path,
    "D1 frozen standard models have zero-step positive certificates",
)
check(
    standard_sphere_search.scope_verifies()
    and standard_ball_search.scope_verifies()
    and standard_sphere_search.backend_calls == standard_ball_search.backend_calls == 0,
    "D2 zero-step search certificates replay without any backend call",
)

subdivided_sphere_search = search(subdivided_sphere, "S3", (6, 8, 50, 1))
subdivided_ball_search = search(subdivided_ball, "B3", (5, 4, 50, 1))
check(
    subdivided_sphere_search.decision == ThreeValuedDecision.YES
    and len(subdivided_sphere_search.path) == 1
    and subdivided_sphere_search.path[0].kind == "4-1"
    and subdivided_sphere_search.verifies_positive_path(),
    "D3 the subdivided sphere has an explicit replayed 4-to-1 witness",
)
check(
    subdivided_ball_search.decision == ThreeValuedDecision.YES
    and len(subdivided_ball_search.path) == 1
    and subdivided_ball_search.path[0].kind == "4-1"
    and subdivided_ball_search.scope_verifies(),
    "D4 the subdivided ball has a separate explicit 4-to-1 witness",
)

unknown_depth = search(subdivided_sphere, "S3", (6, 8, 20, 0))
unknown_box = search(poincare, "S3", (5, 5, 1, 0))
check(
    unknown_depth.decision == ThreeValuedDecision.UNKNOWN
    and unknown_depth.scope_verifies()
    and unknown_depth.path == (),
    "D5 an insufficient depth bound returns literal unknown, never no",
)
check(
    unknown_box.decision == ThreeValuedDecision.UNKNOWN
    and "outside the declared search box" in unknown_box.reason
    and unknown_box.backend_calls == 0,
    "D6 a large known negative outside the box still returns search-unknown",
)

local_no_sphere = search(tetrahedral_ball, "S3", (4, 1, 10, 0))
local_no_ball = search(solid_torus, "B3", (7, 7, 10, 0))
check(
    local_no_sphere.decision == ThreeValuedDecision.NO
    and local_no_ball.decision == ThreeValuedDecision.NO
    and local_no_sphere.scope_verifies() and local_no_ball.scope_verifies(),
    "D7 only exact local boundary obstructions yield bounded-search no",
)
check(
    all(result.backend_calls == 0 for result in (
        standard_sphere_search, standard_ball_search,
        subdivided_sphere_search, subdivided_ball_search,
        unknown_depth, unknown_box, local_no_sphere, local_no_ball,
    )),
    "D8 bounded search never calls the total Regina decision",
)

forbidden_backend = mock.Mock(
    side_effect=AssertionError("bounded search crossed the total-backend boundary")
)
with mock.patch.object(
    global_api,
    "opaque_backend_decision",
    new=forbidden_backend,
), mock.patch.object(
    global_api,
    "simplicial_bridge_certificate",
    new=forbidden_backend,
), mock.patch.object(
    global_api,
    "simplicial_to_regina",
    new=forbidden_backend,
):
    backend_isolated_search = global_api.bounded_pachner_recognition_search(
        subdivided_sphere,
        "S3",
        max_vertices=6,
        max_tetrahedra=8,
        max_states=50,
        max_depth=1,
    )
check(
    backend_isolated_search.decision is ThreeValuedDecision.YES
    and backend_isolated_search.scope_verifies()
    and forbidden_backend.call_count == 0,
    "D9 backend/bridge functions can be made fatal without affecting bounded search",
)

with mock.patch("apoly.completeness.enum_moves", return_value=()):
    exhausted_unknown = search(subdivided_sphere, "S3", (6, 8, 20, 1))
    exhausted_scope_holds = exhausted_unknown.scope_verifies()
check(
    exhausted_unknown.decision is ThreeValuedDecision.UNKNOWN
    and exhausted_unknown.exhausted_within_bounds
    and exhausted_scope_holds,
    "D10 even explicit finite-graph exhaustion returns unknown rather than no",
)

positive_scope_forgeries = (
    replace(subdivided_sphere_search, max_depth=0),
    replace(subdivided_sphere_search, max_vertices=5),
    replace(subdivided_sphere_search, explored_states=1),
    replace(subdivided_sphere_search, exhausted_within_bounds=True),
    replace(subdivided_sphere_search, decision="yes"),
    replace(subdivided_sphere_search, backend_calls=False),
)
check(
    all(not forged.scope_verifies() for forged in positive_scope_forgeries),
    "D11 positive paths reject forged bounds, counts, flags, enum types, and backend metadata",
)
unknown_scope_forgeries = (
    replace(unknown_depth, explored_states=unknown_depth.explored_states + 1),
    replace(unknown_depth, exhausted_within_bounds=True),
    replace(unknown_depth, reason=unknown_depth.reason + "!"),
    replace(unknown_depth, decision="unknown"),
)
check(
    all(not forged.scope_verifies() for forged in unknown_scope_forgeries),
    "D12 unknown certificates replay exact exploration provenance and field types",
)

forged_path = replace(
    subdivided_sphere_search,
    path=(replace(subdivided_sphere_search.path[0], site=(999,)),),
)
forged_no = replace(local_no_sphere, start_serialization=boundary_delta4.serialize())
check(
    not forged_path.verifies_positive_path()
    and not forged_no.scope_verifies(),
    "D13 a bad move site and a false local-no provenance both fail replay",
)
check(
    check_raises(ValueError, search, boundary_delta4, "S2", (5, 5, 1, 0)) is None
    and check_raises(ValueError, search, boundary_delta4, "S3", (5, 5, 1, -1)) is None
    and check_raises(ValueError, search, boundary_delta4, "S3", (True, 5, 1, 0)) is None,
    "D14 unknown predicates, negative bounds, and Boolean bounds fail closed",
)
check(
    isinstance(unknown_depth, BoundedPachnerResult)
    and {value.value for value in ThreeValuedDecision} == {"yes", "no", "unknown"},
    "D15 the bounded API exposes exactly the declared three values",
)

section("E. Serialization/relabeling stability and integration nonclaims")

serialization_panel = (
    ("standard sphere", boundary_delta4),
    ("subdivided sphere", subdivided_sphere),
    ("relabeled sphere", relabeled_sphere),
    ("standard ball", tetrahedral_ball),
    ("punctured Poincare", punctured_poincare),
    ("solid torus", solid_torus),
    ("S2 times I", s2_times_interval),
    ("S2 times S1", s2_times_s1),
    ("T3", three_torus),
)
for index, (name, complex_) in enumerate(serialization_panel, 1):
    check(
        deserialize_simplicial3(complex_.serialize()) == complex_,
        f"E{index} serialization round trip for {name}",
    )

check(
    recognize_s3(boundary_delta4) == recognize_s3(relabeled_sphere)
    and recognize_s3(boundary_delta4) == recognize_s3(subdivided_sphere),
    "E10 recognition is invariant under the tested relabeling and subdivision",
)
check(
    recognize_b3(tetrahedral_ball) == recognize_b3(subdivided_ball),
    "E11 ball recognition is invariant under the tested stellar subdivision",
)
check(
    all(decision.backend_decision.trace is None for decision in (
        sphere_decision, poincare_decision, s2s1_decision, t3_decision,
        ball_b3, punctured_decision,
    )),
    "E12 no opaque topology Boolean is rebranded as a local proof trace",
)

EXPECTED_CHECKS = 71
if PASSED != EXPECTED_CHECKS:
    raise AssertionError(f"check-count drift: {PASSED} != {EXPECTED_CHECKS}")
print(f"\nexp76 summary: {PASSED}/{EXPECTED_CHECKS} checks passed")
print("Total recognition is reduced to local certificates, PL capping, and pinned Regina.")
print("Bounded Pachner absence remains unknown and proves no global path bound.")
