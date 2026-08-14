"""Experiment 75 -- pinned Regina backend and explicit trust boundary.

This deterministic Work-60 gate checks package identity, strict stable input
serialization, independent face-gluing reconstruction, canonical isoSig round
trips, the frozen fixture panel, and the distinction between replayable bridge
certificates and opaque backend recognition Booleans.

It deliberately does not expose the Work-61 total project recognizer and does
not change ``carrier.global-recognition``.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import fields, replace
import itertools
import os
import sys
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import regina  # noqa: E402

from apoly.recognition import (  # noqa: E402
    ADVERTISED_INPUT_CLASS,
    BACKEND_FIXTURE_PANEL,
    CERTIFICATE_CAPABILITIES,
    PINNED_REGINA_DISTRIBUTION,
    PINNED_REGINA_ENGINE_VERSION,
    PINNED_REGINA_VERSION,
    SERIALIZATION_FORMAT,
    SERIALIZATION_VERSION,
    TRUST_STATEMENT,
    WORK61_REQUIRED_FIXTURES,
    AbstractSimplicial3,
    BackendFixture,
    InvalidTriangulationSerialization,
    OpaqueBackendDecision,
    RecognitionBackendVersionMismatch,
    backend_identity,
    deserialize_simplicial3,
    face_gluings,
    isosig_round_trip,
    load_backend_fixture,
    opaque_backend_decision,
    regina_from_canonical_isosig,
    simplicial_bridge_certificate,
    simplicial_to_regina,
    validate_regina_input,
)


PASSED = 0
EXPECTED_CHECKS = 57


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


def stellar_subdivide_one(tetrahedra, selected, new_vertex):
    """Independent literal 1-to-4 subdivision of one abstract tetrahedron."""

    selected = tuple(sorted(selected))
    result = [tuple(sorted(tet)) for tet in tetrahedra if tuple(sorted(tet)) != selected]
    for face in itertools.combinations(selected, 3):
        result.append(tuple(sorted((*face, new_vertex))))
    return tuple(result)


def independently_glue(tetrahedra):
    """A second bridge implementation used only by this regression."""

    tetrahedra = tuple(sorted(tuple(sorted(tet)) for tet in tetrahedra))
    triangulation = regina.Triangulation3()
    backend_tetrahedra = [triangulation.newTetrahedron() for _ in tetrahedra]
    incidences = {}
    for tetrahedron_index, tetrahedron in enumerate(tetrahedra):
        for opposite in range(4):
            face = tuple(tetrahedron[i] for i in range(4) if i != opposite)
            incidences.setdefault(face, []).append((tetrahedron_index, opposite))
    for face, entries in sorted(incidences.items()):
        if len(entries) == 2:
            (left, left_opposite), (right, right_opposite) = entries
            permutation = []
            for vertex in tetrahedra[left]:
                permutation.append(
                    tetrahedra[right].index(vertex)
                    if vertex in face
                    else right_opposite
                )
            backend_tetrahedra[left].join(
                left_opposite,
                backend_tetrahedra[right],
                regina.Perm4(permutation),
            )
    return triangulation


def backend_replays_records(triangulation, tetrahedra, records):
    """Inspect every Regina facet adjacency against the stored bridge records."""

    expected = {
        (tetrahedron, facet): None
        for tetrahedron in range(len(tetrahedra))
        for facet in range(4)
    }
    for record in records:
        permutation = record.source_to_target_vertices
        inverse = tuple(permutation.index(image) for image in range(4))
        expected[(record.source_tetrahedron, record.source_facet)] = (
            record.target_tetrahedron,
            record.target_facet,
            permutation,
        )
        expected[(record.target_tetrahedron, record.target_facet)] = (
            record.source_tetrahedron,
            record.source_facet,
            inverse,
        )

    for (tetrahedron, facet), target in expected.items():
        backend_tetrahedron = triangulation.tetrahedron(tetrahedron)
        adjacent = backend_tetrahedron.adjacentTetrahedron(facet)
        if target is None:
            if adjacent is not None:
                return False
            continue
        target_tetrahedron, target_facet, permutation = target
        if adjacent is None or int(adjacent.index()) != target_tetrahedron:
            return False
        if int(backend_tetrahedron.adjacentFace(facet)) != target_facet:
            return False
        backend_permutation = backend_tetrahedron.adjacentGluing(facet)
        if tuple(int(backend_permutation[index]) for index in range(4)) != permutation:
            return False
    return True


print("Experiment 75 -- pinned Regina backend and explicit trust boundary")

section("A. Exact backend identity and frozen trust declaration")

identity = backend_identity()
check(
    identity.distribution == PINNED_REGINA_DISTRIBUTION == "regina"
    and identity.distribution_version == PINNED_REGINA_VERSION == "7.4.1",
    "A1 package metadata captures the exact repository pin",
    identity,
)
check(
    identity.engine_version == PINNED_REGINA_ENGINE_VERSION == "7.4"
    and identity.build_info == "Self-contained Python wheel",
    "A2 engine and wheel build identities are captured separately",
)
check(
    len(CERTIFICATE_CAPABILITIES) == 6
    and sum(capability.locally_replayable for capability in CERTIFICATE_CAPABILITIES)
    == 4
    and sum(not capability.locally_replayable for capability in CERTIFICATE_CAPABILITIES)
    == 2,
    "A3 capability inventory separates four local replays from two opaque decisions",
)
check(
    {capability.fact for capability in CERTIFICATE_CAPABILITIES
     if not capability.locally_replayable}
    == {"3-sphere decision", "3-ball decision"},
    "A4 only the two global topology decisions cross the external trust boundary",
)
check(
    "trusted external total decisions" in TRUST_STATEMENT
    and "no normal-surface/crushing proof trace" in TRUST_STATEMENT,
    "A5 the trust statement names both totality and the missing proof trace",
)
check(
    "abstract simplicial" in ADVERTISED_INPUT_CLASS
    and "Work-46" in ADVERTISED_INPUT_CLASS
    and "self-identified" in ADVERTISED_INPUT_CLASS,
    "A6 the Work-61 advertised project input class is explicit and bounded by syntax",
)
check(
    len(BACKEND_FIXTURE_PANEL) == 8
    and len({fixture.name for fixture in BACKEND_FIXTURE_PANEL}) == 8
    and len(WORK61_REQUIRED_FIXTURES) == 8,
    "A7 backend fixtures and Work-61 project fixtures are frozen without duplicates",
)
with mock.patch("apoly.recognition.metadata.version", return_value="7.4"):
    unpinned_identity = backend_identity(require_pin=False)
    pin_mismatch_rejected = (
        check_raises(RecognitionBackendVersionMismatch, backend_identity) is None
    )
with mock.patch.object(regina, "versionString", return_value="7.4.1"):
    engine_mismatch_rejected = (
        check_raises(RecognitionBackendVersionMismatch, backend_identity) is None
    )
check(
    unpinned_identity.distribution_version == "7.4"
    and pin_mismatch_rejected
    and engine_mismatch_rejected,
    "A8 distribution and coarser engine identities are both enforced",
)

section("B. Stable strict abstract-simplicial serialization")

boundary_delta4_tets = tuple(itertools.combinations(range(5), 4))
boundary_delta4 = AbstractSimplicial3.from_tetrahedra(boundary_delta4_tets)
tetrahedral_ball = AbstractSimplicial3.from_tetrahedra(((0, 1, 2, 3),))
subdivided_delta4 = AbstractSimplicial3.from_tetrahedra(
    stellar_subdivide_one(boundary_delta4_tets, (0, 1, 2, 3), 5)
)
relabel = {0: 31, 1: -7, 2: 44, 3: 9, 4: 101}
relabeled_delta4 = AbstractSimplicial3.from_tetrahedra(
    tuple(tuple(relabel[vertex] for vertex in tet) for tet in boundary_delta4_tets)
)

expected_ball_json = (
    '{"format":"apoly.abstract-simplicial-3",'
    '"tetrahedra":[[0,1,2,3]],"version":1}'
)
check(
    tetrahedral_ball.serialize() == expected_ball_json,
    "B1 canonical JSON has literal versioned bytes",
    expected_ball_json,
)
check(
    deserialize_simplicial3(expected_ball_json) == tetrahedral_ball
    and deserialize_simplicial3(expected_ball_json).serialize() == expected_ball_json,
    "B2 decode-encode is a byte-stable round trip",
)
unordered_json = (
    '{ "version": 1, "tetrahedra": [[3, 0, 2, 1]], '
    f'"format": "{SERIALIZATION_FORMAT}" }}'
)
check(
    deserialize_simplicial3(unordered_json).serialize() == expected_ball_json,
    "B3 presentation order and whitespace normalize deterministically",
)
scrambled = AbstractSimplicial3.from_tetrahedra(
    tuple(tuple(reversed(tet)) for tet in reversed(boundary_delta4_tets))
)
check(
    scrambled == boundary_delta4
    and scrambled.serialize() == boundary_delta4.serialize(),
    "B4 tetrahedron, facet, and vertex order do not change canonical bytes",
)
check(
    SERIALIZATION_VERSION == 1
    and SERIALIZATION_FORMAT == "apoly.abstract-simplicial-3"
    and relabeled_delta4.serialize() != boundary_delta4.serialize(),
    "B5 vertex names remain honest presentation data",
)
check(
    len(subdivided_delta4.tetrahedra) == 8
    and len(subdivided_delta4.vertices) == 6,
    "B6 literal stellar subdivision retains exact combinatorial counts",
)

bad_serializations = (
    '{"format":"x","tetrahedra":[],"version":1}',
    '{"format":"apoly.abstract-simplicial-3","tetrahedra":[],"version":2}',
    '{"format":"apoly.abstract-simplicial-3","tetrahedra":[],"version":true}',
    '{"format":"apoly.abstract-simplicial-3","tetrahedra":[],"version":1.0}',
    '{"format":"apoly.abstract-simplicial-3","tetrahedra":[],"version":1e999}',
    '{"format":"apoly.abstract-simplicial-3","tetrahedra":[],"version":1,"x":0}',
    '{"format":"apoly.abstract-simplicial-3","format":"x",'
    '"tetrahedra":[],"version":1}',
    '{"format":"apoly.abstract-simplicial-3",'
    '"tetrahedra":[{"x":0,"x":1}],"version":1}',
    '["apoly.abstract-simplicial-3",1,[]]',
    '{"format":"apoly.abstract-simplicial-3","tetrahedra":NaN,"version":1}',
    '{bad json}',
)
check(
    all(
        (lambda text: (
            check_raises(InvalidTriangulationSerialization,
                         deserialize_simplicial3, text) is None
        ))(text)
        for text in bad_serializations
    ),
    "B7 wrong formats, versions, keys, constants, and JSON fail closed",
)

bad_tetrahedra = (
    ((0, 1, 2),),
    ((0, 1, 2, 2),),
    ((0, 1, 2, True),),
    ((0, 1, 2, 3.0),),
    ((0, 1, 2, 3), (3, 2, 1, 0)),
)
check(
    all(
        (lambda value: (
            check_raises(InvalidTriangulationSerialization,
                         AbstractSimplicial3.from_tetrahedra, value) is None
        ))(value)
        for value in bad_tetrahedra
    ),
    "B8 wrong arity, repeated vertices, booleans, floats, and duplicates are rejected",
)
check(
    all(
        (lambda value: (
            check_raises(InvalidTriangulationSerialization,
                         deserialize_simplicial3, value) is None
        ))(value)
        for value in (None, b"{}", 17, [expected_ball_json])
    ),
    "B9 non-text JSON carriers are rejected before coercion",
)

section("C. Locally replayed face gluings and bridge certificates")

ball_gluings = face_gluings(tetrahedral_ball)
sphere_gluings = face_gluings(boundary_delta4)
check(
    ball_gluings == ()
    and Counter(tetrahedral_ball.triangle_incidence.values()) == {1: 4},
    "C1 a single tetrahedron has four boundary faces and no gluing",
)
check(
    len(sphere_gluings) == 10
    and Counter(boundary_delta4.triangle_incidence.values()) == {2: 10},
    "C2 boundary Delta4 has ten independently paired interior triangles",
)
check(
    all(
        sorted(record.source_to_target_vertices) == [0, 1, 2, 3]
        and record.source_to_target_vertices[record.source_facet]
        == record.target_facet
        for record in sphere_gluings
    ),
    "C3 every recorded Perm4 is bijective and maps opposite facet to opposite facet",
)
check(
    backend_replays_records(
        simplicial_to_regina(tetrahedral_ball),
        tetrahedral_ball.tetrahedra,
        ball_gluings,
    )
    and backend_replays_records(
        simplicial_to_regina(boundary_delta4),
        boundary_delta4.tetrahedra,
        sphere_gluings,
    ),
    "C4 every Regina adjacency and reciprocal Perm4 matches the stored gluing",
)

ball_bridge = simplicial_bridge_certificate(tetrahedral_ball)
sphere_bridge = simplicial_bridge_certificate(boundary_delta4)
subdivided_bridge = simplicial_bridge_certificate(subdivided_delta4)
relabeled_bridge = simplicial_bridge_certificate(relabeled_delta4)
check(
    ball_bridge.verifies()
    and ball_bridge.face_gluing_records == ball_gluings
    and (ball_bridge.tetrahedra, ball_bridge.vertices,
         ball_bridge.boundary_triangles, ball_bridge.interior_face_gluings)
    == (1, 4, 4, 0),
    "C5 tetrahedral-ball bridge certificate replays every local count",
)
check(
    sphere_bridge.verifies()
    and sphere_bridge.regina_iso_sig == "fvPQccdedeegovcfb"
    and (sphere_bridge.tetrahedra, sphere_bridge.vertices,
         sphere_bridge.boundary_triangles, sphere_bridge.interior_face_gluings)
    == (5, 5, 0, 10),
    "C6 simplicial S3 bridge reproduces Regina's frozen canonical isoSig",
)
check(
    subdivided_bridge.verifies()
    and (subdivided_bridge.tetrahedra, subdivided_bridge.vertices,
         subdivided_bridge.boundary_triangles,
         subdivided_bridge.interior_face_gluings)
    == (8, 6, 0, 16),
    "C7 the nonstandard stellar subdivision has a complete bridge certificate",
)
check(
    relabeled_bridge.verifies()
    and relabeled_bridge.regina_iso_sig == sphere_bridge.regina_iso_sig,
    "C8 arbitrary integer relabeling preserves backend combinatorial type",
)

for check_index, (complex_, certificate) in enumerate((
    (tetrahedral_ball, ball_bridge),
    (boundary_delta4, sphere_bridge),
    (subdivided_delta4, subdivided_bridge),
    (relabeled_delta4, relabeled_bridge),
), start=9):
    independent = independently_glue(complex_.tetrahedra)
    check(
        independent.isoSig() == certificate.regina_iso_sig
        and independent.size() == certificate.regina_tetrahedra,
        f"C{check_index} independent gluing agrees for "
        f"{len(complex_.tetrahedra)} tetrahedra",
    )

foreign_round_trip = isosig_round_trip(
    load_backend_fixture(next(
        fixture for fixture in BACKEND_FIXTURE_PANEL
        if fixture.name == "Poincare homology sphere"
    ))
)
spliced_bridge = replace(
    sphere_bridge,
    regina_iso_sig=foreign_round_trip.iso_sig,
    iso_round_trip=foreign_round_trip,
)
check(
    foreign_round_trip.tetrahedra == sphere_bridge.tetrahedra
    and foreign_round_trip.boundary_triangles == sphere_bridge.boundary_triangles
    and not spliced_bridge.verifies(),
    "C13 a same-size foreign isoSig cannot be spliced onto an abstract certificate",
)
check(
    not replace(sphere_bridge, tetrahedra=True).verifies()
    and not replace(sphere_bridge, serialization="not JSON").verifies()
    and not replace(sphere_bridge, face_gluing_records=()).verifies()
    and not replace(sphere_bridge, regina_vertices=1).verifies(),
    "C14 malformed or type-confused bridge records fail closed",
)

triple_face = AbstractSimplicial3.from_tetrahedra(
    ((0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5))
)
disconnected = AbstractSimplicial3.from_tetrahedra(
    ((0, 1, 2, 3), (4, 5, 6, 7))
)
empty = AbstractSimplicial3.from_tetrahedra(())
check(
    check_raises(ValueError, face_gluings, triple_face) is None
    and check_raises(ValueError, simplicial_to_regina, triple_face) is None,
    "C15 triangle incidence three is rejected before backend recognition",
)
check(
    check_raises(ValueError, simplicial_to_regina, disconnected) is None
    and check_raises(ValueError, simplicial_to_regina, empty) is None,
    "C16 disconnected and empty complexes fail the advertised input gate",
)

section("D. Canonical backend round trips and opaque total decisions")

fixture_results = []
for fixture in BACKEND_FIXTURE_PANEL:
    triangulation = load_backend_fixture(fixture)
    round_trip = isosig_round_trip(triangulation)
    sphere = opaque_backend_decision(triangulation, "S3")
    ball = opaque_backend_decision(triangulation, "B3")
    fixture_results.append(
        (fixture, round_trip, sphere.result, ball.result, sphere, ball)
    )

check(
    all(round_trip.verifies() for _, round_trip, *_ in fixture_results),
    "D1 all eight frozen default isoSigs reconstruct up to explicit isomorphism",
)
check(
    all(
        round_trip.iso_sig == fixture.iso_sig
        and round_trip.tetrahedra == fixture.tetrahedra
        for fixture, round_trip, *_ in fixture_results
    ),
    "D2 every reconstructed signature and tetrahedron count is version-frozen",
)
check(
    all(
        sphere == fixture.expected_sphere and ball == fixture.expected_ball
        for fixture, _, sphere, ball, *_ in fixture_results
    ),
    "D3 the complete backend matches every positive and negative fixture",
)
check(
    sum(sphere for _, _, sphere, _, *_ in fixture_results) == 3
    and sum(ball for _, _, _, ball, *_ in fixture_results) == 1,
    "D4 the panel contains three S3 positives and one B3 positive",
)
check(
    all(
        decision.trust_kind == "trusted_external_boolean"
        and decision.locally_replayable_trace is False
        and decision.trace is None
        for *_, sphere, ball in fixture_results
        for decision in (sphere, ball)
    ),
    "D5 all sixteen topology answers remain visibly opaque trusted Booleans",
)
check(
    all(
        sphere.backend == identity and ball.backend == identity
        for *_, sphere, ball in fixture_results
    ),
    "D6 every decision carries the exact backend identity",
)
check(
    next(sphere for fixture, _, sphere, _, *_ in fixture_results
         if fixture.name == "Poincare homology sphere") is False,
    "D7 the Poincare homology sphere is not mistaken for S3",
)
check(
    next(ball for fixture, _, _, ball, *_ in fixture_results
         if fixture.name == "one-tetrahedron solid torus") is False,
    "D8 a real-boundary solid torus is not mistaken for B3",
)
check(
    opaque_backend_decision(simplicial_to_regina(subdivided_delta4), "S3").result
    is True,
    "D9 the nonstandard subdivided presentation is accepted by the backend",
)
check(
    check_raises(ValueError, opaque_backend_decision,
                 simplicial_to_regina(tetrahedral_ball), "S2") is None,
    "D10 undeclared topology predicates are rejected",
)
check(
    all(
        (lambda value: (
            check_raises(InvalidTriangulationSerialization,
                         regina_from_canonical_isosig, value) is None
        ))(value)
        for value in (
            " not-an-isosig ", "baa ", "b aa", "baa\n", "baa\x00", "\N{SNOWMAN}",
            17, None,
        )
    ),
    "D11 malformed, padded, non-ASCII, and non-text isoSigs fail closed",
)
weeks = regina.Example3.weeks()
weeks_alternative = str(weeks.isoSig_EdgeDegrees())
check(
    weeks_alternative != str(weeks.isoSig())
    and regina.Triangulation3.fromIsoSig(weeks_alternative).isIsomorphicTo(weeks)
    is not None
    and check_raises(InvalidTriangulationSerialization,
                     regina_from_canonical_isosig, "baaa") is None
    and check_raises(InvalidTriangulationSerialization,
                     regina_from_canonical_isosig, weeks_alternative) is None,
    "D12 redundant and non-default valid encodings are rejected as noncanonical",
)
sample_round_trip = fixture_results[0][1]
check(
    not replace(sample_round_trip, tetrahedra=True).verifies()
    and not replace(sample_round_trip, valid=1).verifies()
    and not replace(sample_round_trip, reconstructed_iso_sig="baa").verifies(),
    "D13 isoSig reconstruction records recompute evidence and reject type confusion",
)

section("E. Backend input guards and the Work-61 handoff")

empty_backend = regina.Triangulation3()
disconnected_backend = regina.Triangulation3()
disconnected_backend.newTetrahedron()
disconnected_backend.newTetrahedron()
ideal_backend = regina.Example3.figureEight()
invalid_backend = regina.Triangulation3()
invalid_tetrahedron = invalid_backend.newTetrahedron()
invalid_tetrahedron.join(0, invalid_tetrahedron, regina.Perm4((1, 0, 3, 2)))
check(
    check_raises(ValueError, validate_regina_input, empty_backend) is None
    and check_raises(ValueError, validate_regina_input, disconnected_backend) is None,
    "E1 empty and disconnected backend inputs fail closed",
)
check(
    not invalid_backend.isValid()
    and check_raises(ValueError, validate_regina_input, invalid_backend) is None
    and check_raises(InvalidTriangulationSerialization,
                     regina_from_canonical_isosig, "bGah") is None,
    "E2 invalid generalized triangulations and their canonical isoSigs fail closed",
)
check(
    ideal_backend.isIdeal()
    and check_raises(ValueError, validate_regina_input, ideal_backend) is None,
    "E3 ideal triangulations are excluded from the compact advertised backend class",
)
check(
    check_raises(ValueError, validate_regina_input,
                 regina.Example3.ball(), require_closed=True) is None
    and check_raises(ValueError, validate_regina_input,
                     regina.Example3.sphere(), require_closed=False) is None,
    "E4 explicit closed/real-boundary requirements are enforced",
)
check(
    check_raises(TypeError, backend_identity, require_pin=1) is None
    and check_raises(TypeError, simplicial_to_regina, tetrahedral_ball,
                     require_advertised_input=1) is None
    and check_raises(TypeError, validate_regina_input, regina.Example3.ball(),
                     require_closed=1) is None
    and check_raises(TypeError, opaque_backend_decision,
                     regina.Example3.ball(), ["B3"]) is None,
    "E5 Boolean controls and predicate names require exact literal types",
)
bad_fixture = BackendFixture("type-confused", "baa", True, False, True, "negative")
check(
    check_raises(TypeError, validate_regina_input, object()) is None
    and check_raises(TypeError, load_backend_fixture, object()) is None,
    "E6 wrong public backend and fixture record types are rejected",
)
check(
    check_raises(TypeError, load_backend_fixture, bad_fixture) is None,
    "E7 fixture counts cannot exploit Boolean-equals-integer coercion",
)
generalised_sphere = load_backend_fixture(BACKEND_FIXTURE_PANEL[0])
abstract_one_tetrahedron = simplicial_to_regina(tetrahedral_ball)
check(
    generalised_sphere.size() == abstract_one_tetrahedron.size() == 1
    and generalised_sphere.isClosed()
    and generalised_sphere.isSphere()
    and not abstract_one_tetrahedron.isClosed()
    and abstract_one_tetrahedron.isBall()
    and generalised_sphere.isoSig() != abstract_one_tetrahedron.isoSig(),
    "E8 generalized backend fixtures do not enlarge the abstract project class",
)
check(
    all(isinstance(fixture, BackendFixture) and fixture.role
        for fixture in BACKEND_FIXTURE_PANEL)
    and any("relabeling" in requirement for requirement in WORK61_REQUIRED_FIXTURES)
    and any("incidence three" in requirement
            for requirement in WORK61_REQUIRED_FIXTURES),
    "E9 Work 61 inherits explicit positive, relabeling, and singular controls",
)
check(
    not hasattr(opaque_backend_decision(
        simplicial_to_regina(boundary_delta4), "S3"), "verifies")
    and all(
        not item.init
        for item in fields(OpaqueBackendDecision)
        if item.name in {"trust_kind", "locally_replayable_trace", "trace"}
    )
    and check_raises(
        TypeError,
        OpaqueBackendDecision,
        "S3", True, "baa", identity,
        locally_replayable_trace=True,
    ) is None,
    "E10 an opaque Boolean is not dressed up as a project-verifiable certificate",
)
check(
    "triangulation" in regina.Example3.sphere().recogniser()
    and not any(
        capability.locally_replayable
        for capability in CERTIFICATE_CAPABILITIES
        if capability.fact in {"3-sphere decision", "3-ball decision"}
    ),
    "E11 Regina's recogniser export is treated as triangulation serialization, not proof",
)

if PASSED != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, ran {PASSED}")
print(f"\nexp75 summary: {PASSED}/{EXPECTED_CHECKS} checks passed")
print("Work 60 gate passed; carrier.global-recognition remains open until Work 61.")
