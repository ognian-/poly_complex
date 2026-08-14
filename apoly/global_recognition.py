"""Total project-facing ``S3``/``B3`` recognition (Audit-3 Work 61).

The public domain is the abstract-simplicial input class frozen by Work 60.
Every input first passes Work 46's exact local combinatorial-manifold gate.
Closed inputs are delegated to pinned Regina through the visibly opaque trust
boundary.  A boundary input is a ball exactly when it has one certified
``S2`` boundary and coning that boundary produces a recognized ``S3``.

The bounded Pachner search below is deliberately separate.  It returns
``yes``, ``no``, or ``unknown`` and never supplies the total answer used by
``recognize_s3``/``recognize_b3``.
"""

from __future__ import annotations

from collections import defaultdict, deque
from collections.abc import Mapping as MappingABC
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from typing import Sequence

from .certification import (
    Simplicial3Certificate,
    SurfaceLinkCertificate,
    certify_triangulated_surface,
)
from .recognition import (
    ADVERTISED_INPUT_CLASS,
    AbstractSimplicial3,
    BackendIdentity,
    FaceGluing,
    OpaqueBackendDecision,
    SimplicialBridgeCertificate,
    backend_identity,
    opaque_backend_decision,
    simplicial_bridge_certificate,
    simplicial_to_regina,
)


PL_BALL_CAPPING_REDUCTION = (
    "Let M be a finite connected combinatorial 3-manifold with boundary one "
    "combinatorial S2.  If C is the simplicial cone on that boundary, then "
    "M is a PL 3-ball iff M union_boundary C is a PL 3-sphere: the forward "
    "direction glues two PL balls along S2, and the reverse direction is the "
    "PL Schoenflies theorem applied to the embedded cone ball in S3."
)

_S3_BOUNDARY_REASON = "a compact 3-sphere has empty boundary"
_B3_EMPTY_BOUNDARY_REASON = "a compact 3-ball has nonempty boundary"
_B3_NONSPHERE_BOUNDARY_REASON = (
    "a compact 3-ball has exactly one combinatorial S2 boundary"
)
_S3_BACKEND_REASON = (
    "closed input delegated to pinned Regina's trusted complete S3 decision"
)
_B3_BACKEND_REASON = (
    "PL capping/Schoenflies reduction to pinned Regina's trusted S3 decision"
)


def _same_exact_value(left, right) -> bool:
    """Compare certificate data without Python's ``True == 1`` coercion."""

    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _same_exact_value(getattr(left, item.name), getattr(right, item.name))
            for item in fields(left)
        )
    if isinstance(left, MappingABC):
        if len(left) != len(right):
            return False
        unmatched = list(right.items())
        for left_key, left_value in left.items():
            for index, (right_key, right_value) in enumerate(unmatched):
                if _same_exact_value(left_key, right_key):
                    if not _same_exact_value(left_value, right_value):
                        return False
                    unmatched.pop(index)
                    break
            else:
                return False
        return not unmatched
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _same_exact_value(left_item, right_item)
            for left_item, right_item in zip(left, right)
        )
    return bool(left == right)


@dataclass(frozen=True)
class BoundarySurfaceComponent:
    """One connected component of the exact boundary triangle complex."""

    triangles: tuple[tuple[int, int, int], ...]
    certificate: SurfaceLinkCertificate

    def verifies(self) -> bool:
        if (
            type(self.triangles) is not tuple
            or any(type(triangle) is not tuple for triangle in self.triangles)
            or type(self.certificate) is not SurfaceLinkCertificate
        ):
            return False
        try:
            rebuilt = certify_triangulated_surface(self.triangles)
        except (TypeError, ValueError):
            return False
        return (
            rebuilt.triangles == self.triangles
            and _same_exact_value(rebuilt, self.certificate)
        )


def boundary_surface_components(
    complex_: AbstractSimplicial3,
) -> tuple[BoundarySurfaceComponent, ...]:
    """Certify every connected boundary component of an advertised input."""

    if not isinstance(complex_, AbstractSimplicial3):
        raise TypeError("an AbstractSimplicial3 value is required")
    local = complex_.advertised_input_certificate()
    triangles = tuple(local.boundary_triangles)
    if not triangles:
        return ()

    edge_to_triangles: dict[tuple[int, int], list[int]] = defaultdict(list)
    for index, triangle in enumerate(triangles):
        a, b, c = triangle
        for edge in ((a, b), (a, c), (b, c)):
            edge_to_triangles[tuple(sorted(edge))].append(index)
    adjacency = {index: set() for index in range(len(triangles))}
    for owners in edge_to_triangles.values():
        for left in owners:
            adjacency[left].update(right for right in owners if right != left)

    unseen = set(range(len(triangles)))
    components = []
    while unseen:
        seed = min(unseen)
        queue = [seed]
        indices = set()
        unseen.remove(seed)
        while queue:
            current = queue.pop()
            indices.add(current)
            for neighbour in sorted(adjacency[current]):
                if neighbour in unseen:
                    unseen.remove(neighbour)
                    queue.append(neighbour)
        component_triangles = tuple(triangles[index] for index in sorted(indices))
        components.append(
            BoundarySurfaceComponent(
                component_triangles,
                certify_triangulated_surface(component_triangles),
            )
        )
    return tuple(
        sorted(components, key=lambda component: component.triangles)
    )


@dataclass(frozen=True)
class BallCappingCertificate:
    """Locally replayable premises of the PL ball-to-sphere reduction."""

    original_serialization: str
    boundary: BoundarySurfaceComponent
    cone_vertex: int
    cone_tetrahedra: tuple[tuple[int, int, int, int], ...]
    capped_serialization: str
    original_kind: str
    capped_kind: str
    reduction_theorem: str = PL_BALL_CAPPING_REDUCTION

    def verifies(self) -> bool:
        from .recognition import deserialize_simplicial3

        if (
            type(self.original_serialization) is not str
            or type(self.boundary) is not BoundarySurfaceComponent
            or type(self.cone_vertex) is not int
            or type(self.cone_tetrahedra) is not tuple
            or any(type(tetrahedron) is not tuple for tetrahedron in self.cone_tetrahedra)
            or any(
                any(type(vertex) is not int for vertex in tetrahedron)
                for tetrahedron in self.cone_tetrahedra
            )
            or type(self.capped_serialization) is not str
            or type(self.original_kind) is not str
            or type(self.capped_kind) is not str
            or type(self.reduction_theorem) is not str
        ):
            return False
        try:
            original = deserialize_simplicial3(self.original_serialization)
            capped = deserialize_simplicial3(self.capped_serialization)
            components = boundary_surface_components(original)
        except (TypeError, ValueError):
            return False
        if (
            original.serialize() != self.original_serialization
            or capped.serialize() != self.capped_serialization
            or len(components) != 1
            or not _same_exact_value(components[0], self.boundary)
            or not self.boundary.verifies()
            or self.boundary.certificate.kind != "S2"
            or self.cone_vertex != max(original.vertices) + 1
        ):
            return False
        expected_cone = tuple(
            sorted(tuple(sorted((*triangle, self.cone_vertex)))
                   for triangle in components[0].triangles)
        )
        try:
            expected_capped = AbstractSimplicial3.from_tetrahedra(
                (*original.tetrahedra, *expected_cone)
            )
            original_local = original.advertised_input_certificate()
            capped_local = capped.advertised_input_certificate()
        except (TypeError, ValueError):
            return False
        return (
            self.cone_vertex not in original.vertices
            and self.cone_tetrahedra == expected_cone
            and capped == expected_capped
            and original_local.kind == self.original_kind
            == "3_manifold_with_boundary"
            and capped_local.kind == self.capped_kind == "closed_3_manifold"
            and not capped_local.boundary_triangles
            and self.reduction_theorem == PL_BALL_CAPPING_REDUCTION
        )


def cap_spherical_boundary(
    complex_: AbstractSimplicial3,
) -> tuple[AbstractSimplicial3, BallCappingCertificate]:
    """Cone the unique certified ``S2`` boundary using one fresh vertex."""

    if not isinstance(complex_, AbstractSimplicial3):
        raise TypeError("an AbstractSimplicial3 value is required")
    local = complex_.advertised_input_certificate()
    if local.kind != "3_manifold_with_boundary":
        raise ValueError("ball capping requires a manifold with real boundary")
    components = boundary_surface_components(complex_)
    if len(components) != 1 or components[0].certificate.kind != "S2":
        kinds = tuple(component.certificate.kind for component in components)
        raise ValueError(f"boundary must be exactly one certified S2, found {kinds}")
    cone_vertex = max(complex_.vertices) + 1
    cone_tetrahedra = tuple(
        sorted(tuple(sorted((*triangle, cone_vertex)))
               for triangle in components[0].triangles)
    )
    capped = AbstractSimplicial3.from_tetrahedra(
        (*complex_.tetrahedra, *cone_tetrahedra)
    )
    capped_local = capped.advertised_input_certificate()
    if capped_local.kind != "closed_3_manifold" or capped_local.boundary_triangles:
        raise AssertionError("coning a certified S2 boundary did not close the manifold")
    certificate = BallCappingCertificate(
        complex_.serialize(),
        components[0],
        cone_vertex,
        cone_tetrahedra,
        capped.serialize(),
        local.kind,
        capped_local.kind,
    )
    if not certificate.verifies():
        raise AssertionError("internal ball-capping certificate failed replay")
    return capped, certificate


@dataclass(frozen=True)
class GlobalRecognitionDecision:
    """Exact local reduction plus, when needed, one trusted backend Boolean."""

    problem: str
    result: bool
    input_serialization: str
    local_certificate: Simplicial3Certificate
    boundary_components: tuple[BoundarySurfaceComponent, ...]
    local_reason: str
    bridge_certificate: SimplicialBridgeCertificate | None
    backend_decision: OpaqueBackendDecision | None
    capping_certificate: BallCappingCertificate | None

    @property
    def uses_trusted_backend(self) -> bool:
        return self.backend_decision is not None

    def reduction_verifies(self) -> bool:
        from .recognition import deserialize_simplicial3

        if (
            type(self.problem) is not str
            or self.problem not in {"S3", "B3"}
            or type(self.result) is not bool
            or type(self.input_serialization) is not str
            or type(self.local_certificate) is not Simplicial3Certificate
            or type(self.boundary_components) is not tuple
            or any(
                type(component) is not BoundarySurfaceComponent
                for component in self.boundary_components
            )
            or type(self.local_reason) is not str
            or (
                self.bridge_certificate is not None
                and type(self.bridge_certificate) is not SimplicialBridgeCertificate
            )
            or (
                self.backend_decision is not None
                and type(self.backend_decision) is not OpaqueBackendDecision
            )
            or (
                self.capping_certificate is not None
                and type(self.capping_certificate) is not BallCappingCertificate
            )
        ):
            return False
        try:
            complex_ = deserialize_simplicial3(self.input_serialization)
            local = complex_.advertised_input_certificate()
            rebuilt_components = boundary_surface_components(complex_)
        except (TypeError, ValueError):
            return False
        if complex_.serialize() != self.input_serialization:
            return False
        if not _same_exact_value(local, self.local_certificate):
            return False
        if not _same_exact_value(rebuilt_components, self.boundary_components):
            return False
        if self.backend_decision is None:
            if not (
                self.result is False
                and self.bridge_certificate is None
                and self.capping_certificate is None
            ):
                return False
            if self.problem == "S3":
                return (
                    local.kind != "closed_3_manifold"
                    and self.local_reason == _S3_BOUNDARY_REASON
                )
            if local.kind != "3_manifold_with_boundary":
                return (
                    self.problem == "B3"
                    and self.local_reason == _B3_EMPTY_BOUNDARY_REASON
                )
            return (
                self.problem == "B3"
                and (
                    len(self.boundary_components) != 1
                    or self.boundary_components[0].certificate.kind != "S2"
                )
                and self.local_reason == _B3_NONSPHERE_BOUNDARY_REASON
            )
        if (
            type(self.backend_decision.problem) is not str
            or type(self.backend_decision.result) is not bool
            or type(self.backend_decision.iso_sig) is not str
            or not self.backend_decision.iso_sig
            or type(self.backend_decision.trust_kind) is not str
            or self.backend_decision.trust_kind != "trusted_external_boolean"
            or type(self.backend_decision.locally_replayable_trace) is not bool
            or self.backend_decision.locally_replayable_trace
            or self.backend_decision.trace is not None
            or type(self.backend_decision.backend) is not BackendIdentity
            or any(
                type(getattr(self.backend_decision.backend, name)) is not str
                for name in (
                    "distribution",
                    "distribution_version",
                    "engine_version",
                    "build_info",
                )
            )
            or not _same_exact_value(
                self.backend_decision.backend,
                backend_identity(),
            )
            or self.bridge_certificate is None
            or not self.bridge_certificate.verifies()
            or any(
                type(record) is not FaceGluing
                or type(record.triangle) is not tuple
                or any(type(vertex) is not int for vertex in record.triangle)
                or type(record.source_tetrahedron) is not int
                or type(record.source_facet) is not int
                or type(record.target_tetrahedron) is not int
                or type(record.target_facet) is not int
                or type(record.source_to_target_vertices) is not tuple
                or any(
                    type(vertex) is not int
                    for vertex in record.source_to_target_vertices
                )
                for record in self.bridge_certificate.face_gluing_records
            )
            or self.result is not self.backend_decision.result
            or self.backend_decision.iso_sig
            != self.bridge_certificate.regina_iso_sig
        ):
            return False
        if self.problem == "S3":
            return (
                local.kind == "closed_3_manifold"
                and self.capping_certificate is None
                and self.backend_decision.problem == "S3"
                and self.bridge_certificate.serialization == self.input_serialization
                and self.local_reason == _S3_BACKEND_REASON
            )
        return (
            self.problem == "B3"
            and local.kind == "3_manifold_with_boundary"
            and len(self.boundary_components) == 1
            and self.boundary_components[0].certificate.kind == "S2"
            and self.capping_certificate is not None
            and self.capping_certificate.verifies()
            and self.capping_certificate.original_serialization
            == self.input_serialization
            and _same_exact_value(
                self.capping_certificate.boundary,
                self.boundary_components[0],
            )
            and self.backend_decision.problem == "S3"
            and self.bridge_certificate.serialization
            == self.capping_certificate.capped_serialization
            and self.local_reason == _B3_BACKEND_REASON
        )


def recognize_s3_decision(
    complex_: AbstractSimplicial3,
) -> GlobalRecognitionDecision:
    """Total ``S3`` decision on the advertised finite valid input class."""

    if not isinstance(complex_, AbstractSimplicial3):
        raise TypeError("an AbstractSimplicial3 value is required")
    local = complex_.advertised_input_certificate()
    components = boundary_surface_components(complex_)
    if local.kind != "closed_3_manifold":
        return GlobalRecognitionDecision(
            "S3",
            False,
            complex_.serialize(),
            local,
            components,
            _S3_BOUNDARY_REASON,
            None,
            None,
            None,
        )
    bridge = simplicial_bridge_certificate(complex_)
    backend = opaque_backend_decision(simplicial_to_regina(complex_), "S3")
    decision = GlobalRecognitionDecision(
        "S3",
        backend.result,
        complex_.serialize(),
        local,
        components,
        _S3_BACKEND_REASON,
        bridge,
        backend,
        None,
    )
    if not decision.reduction_verifies():
        raise AssertionError("internal S3 reduction certificate failed replay")
    return decision


def recognize_b3_decision(
    complex_: AbstractSimplicial3,
) -> GlobalRecognitionDecision:
    """Total ``B3`` decision via certified boundary capping and ``S3``."""

    if not isinstance(complex_, AbstractSimplicial3):
        raise TypeError("an AbstractSimplicial3 value is required")
    local = complex_.advertised_input_certificate()
    components = boundary_surface_components(complex_)
    if local.kind != "3_manifold_with_boundary":
        return GlobalRecognitionDecision(
            "B3",
            False,
            complex_.serialize(),
            local,
            components,
            _B3_EMPTY_BOUNDARY_REASON,
            None,
            None,
            None,
        )
    if len(components) != 1 or components[0].certificate.kind != "S2":
        return GlobalRecognitionDecision(
            "B3",
            False,
            complex_.serialize(),
            local,
            components,
            _B3_NONSPHERE_BOUNDARY_REASON,
            None,
            None,
            None,
        )
    capped, cap = cap_spherical_boundary(complex_)
    bridge = simplicial_bridge_certificate(capped)
    backend = opaque_backend_decision(simplicial_to_regina(capped), "S3")
    decision = GlobalRecognitionDecision(
        "B3",
        backend.result,
        complex_.serialize(),
        local,
        components,
        _B3_BACKEND_REASON,
        bridge,
        backend,
        cap,
    )
    if not decision.reduction_verifies():
        raise AssertionError("internal B3 reduction certificate failed replay")
    return decision


def recognize_s3(complex_: AbstractSimplicial3) -> bool:
    """Return the total Boolean ``S3`` decision on the advertised class."""

    return recognize_s3_decision(complex_).result


def recognize_b3(complex_: AbstractSimplicial3) -> bool:
    """Return the total Boolean ``B3`` decision on the advertised class."""

    return recognize_b3_decision(complex_).result


class ThreeValuedDecision(str, Enum):
    YES = "yes"
    NO = "no"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class PachnerSearchStep:
    """One exactly replayable step in a positive bounded-search witness."""

    kind: str
    site: tuple[int, ...]
    before_serialization: str
    after_serialization: str


@dataclass(frozen=True)
class BoundedPachnerResult:
    """Three-valued bounded evidence, never substituted for total recognition."""

    problem: str
    decision: ThreeValuedDecision
    reason: str
    start_serialization: str
    explored_states: int
    max_vertices: int
    max_tetrahedra: int
    max_states: int
    max_depth: int
    exhausted_within_bounds: bool
    path: tuple[PachnerSearchStep, ...]
    backend_calls: int = 0

    def _well_typed_scope(self) -> bool:
        integer_fields = (
            self.explored_states,
            self.max_vertices,
            self.max_tetrahedra,
            self.max_states,
            self.max_depth,
            self.backend_calls,
        )
        return (
            type(self.problem) is str
            and self.problem in {"S3", "B3"}
            and type(self.decision) is ThreeValuedDecision
            and type(self.reason) is str
            and type(self.start_serialization) is str
            and all(type(value) is int for value in integer_fields)
            and 0 <= self.explored_states <= self.max_states
            and self.max_vertices >= 1
            and self.max_tetrahedra >= 1
            and self.max_states >= 1
            and self.max_depth >= 0
            and self.backend_calls == 0
            and type(self.exhausted_within_bounds) is bool
            and type(self.path) is tuple
            and all(
                type(step) is PachnerSearchStep
                and type(step.kind) is str
                and type(step.site) is tuple
                and all(type(vertex) is int for vertex in step.site)
                and type(step.before_serialization) is str
                and type(step.after_serialization) is str
                for step in self.path
            )
        )

    def verifies_positive_path(self) -> bool:
        if (
            not self._well_typed_scope()
            or self.decision is not ThreeValuedDecision.YES
            or self.reason
            != "explicit guarded Pachner path reaches the frozen standard model"
            or self.exhausted_within_bounds
            or len(self.path) > self.max_depth
            or self.explored_states < len(self.path) + 1
        ):
            return False
        from .recognition import deserialize_simplicial3

        try:
            current = deserialize_simplicial3(self.start_serialization)
            current.advertised_input_certificate()
        except (TypeError, ValueError):
            return False
        if (
            current.serialize() != self.start_serialization
            or len(current.vertices) > self.max_vertices
            or len(current.tetrahedra) > self.max_tetrahedra
            or _local_search_no_reason(current, self.problem) is not None
        ):
            return False
        if self.path and self.path[0].before_serialization != current.serialize():
            return False
        for step in self.path:
            if step.before_serialization != current.serialize():
                return False
            try:
                current = _apply_recorded_step(current, step.kind, step.site)
                current.advertised_input_certificate()
            except (TypeError, ValueError):
                return False
            if (
                current.serialize() != step.after_serialization
                or len(current.vertices) > self.max_vertices
                or len(current.tetrahedra) > self.max_tetrahedra
                or _local_search_no_reason(current, self.problem) is not None
            ):
                return False
        return _is_search_goal(current, self.problem)

    def scope_verifies(self) -> bool:
        """Replay this deterministic bounded run without upgrading absence to no."""

        from .recognition import deserialize_simplicial3

        if not self._well_typed_scope():
            return False
        try:
            start = deserialize_simplicial3(self.start_serialization)
            start.advertised_input_certificate()
        except (TypeError, ValueError):
            return False
        if start.serialize() != self.start_serialization:
            return False
        if self.decision is ThreeValuedDecision.YES:
            scope_holds = self.verifies_positive_path()
        else:
            if self.path:
                return False
            local_no_reason = _local_search_no_reason(start, self.problem)
            if self.decision is ThreeValuedDecision.NO:
                scope_holds = (
                    local_no_reason is not None
                    and self.reason == "locally certified obstruction: " + local_no_reason
                    and self.explored_states == 1
                    and self.exhausted_within_bounds
                )
            elif (
                self.decision is not ThreeValuedDecision.UNKNOWN
                or local_no_reason is not None
            ):
                return False
            else:
                outside_box = (
                    len(start.vertices) > self.max_vertices
                    or len(start.tetrahedra) > self.max_tetrahedra
                )
                if self.reason == "input lies outside the declared search box":
                    scope_holds = (
                        outside_box
                        and self.explored_states == 0
                        and not self.exhausted_within_bounds
                    )
                else:
                    scope_holds = (
                        self.reason
                        == "bounded search found no standard-model path; this is not a negative theorem"
                        and not outside_box
                        and not _is_search_goal(start, self.problem)
                        and self.explored_states >= 1
                    )
        if not scope_holds:
            return False
        try:
            replayed = bounded_pachner_recognition_search(
                start,
                self.problem,
                max_vertices=self.max_vertices,
                max_tetrahedra=self.max_tetrahedra,
                max_states=self.max_states,
                max_depth=self.max_depth,
            )
        except (TypeError, ValueError):
            return False
        return _same_exact_value(replayed, self)


def _as_tetball(complex_: AbstractSimplicial3):
    from .pachner import TetBall

    return TetBall(
        labels={vertex: 0 for vertex in complex_.vertices},
        tets=[frozenset(tet) for tet in complex_.tetrahedra],
        name="bounded recognition search",
    )


def _from_tetball(ball) -> AbstractSimplicial3:
    return AbstractSimplicial3.from_tetrahedra(
        tuple(tuple(sorted(tet)) for tet in ball.tets)
    )


def _move_site(move) -> tuple[int, ...]:
    if isinstance(move.arg, int):
        return (move.arg,)
    return tuple(sorted(move.arg))


def _apply_recorded_step(
    complex_: AbstractSimplicial3, kind: str, site: Sequence[int]
) -> AbstractSimplicial3:
    from .completeness import Move, apply_move

    if kind in {"4-1", "b3-1"}:
        if len(site) != 1:
            raise ValueError(f"{kind} requires one vertex")
        argument = int(site[0])
    else:
        argument = frozenset(site)
    moved = apply_move(_as_tetball(complex_), Move(kind, argument, 0))
    return _from_tetball(moved)


def _search_target(problem: str) -> AbstractSimplicial3:
    if problem == "B3":
        return AbstractSimplicial3.from_tetrahedra(((0, 1, 2, 3),))
    if problem == "S3":
        import itertools

        return AbstractSimplicial3.from_tetrahedra(
            tuple(itertools.combinations(range(5), 4))
        )
    raise ValueError("problem must be exactly 'S3' or 'B3'")


def _is_search_goal(complex_: AbstractSimplicial3, problem: str) -> bool:
    from .completeness import canonical_key

    return canonical_key(_as_tetball(complex_)) == canonical_key(
        _as_tetball(_search_target(problem))
    )


def _local_search_no_reason(
    complex_: AbstractSimplicial3, problem: str
) -> str | None:
    local = complex_.advertised_input_certificate()
    if problem == "S3":
        return None if local.kind == "closed_3_manifold" else "nonempty boundary"
    components = boundary_surface_components(complex_)
    if local.kind != "3_manifold_with_boundary":
        return "empty boundary"
    if len(components) != 1 or components[0].certificate.kind != "S2":
        return "boundary is not exactly one certified S2"
    return None


def bounded_pachner_recognition_search(
    complex_: AbstractSimplicial3,
    problem: str,
    *,
    max_vertices: int,
    max_tetrahedra: int,
    max_states: int,
    max_depth: int,
) -> BoundedPachnerResult:
    """Search for a standard Pachner witness without calling Regina.

    A local boundary obstruction yields ``no``.  A found path yields ``yes``.
    Every finite-budget exhaustion or truncation yields literal ``unknown``;
    absence of a path inside the box is never reported as a topology theorem.
    """

    if not isinstance(complex_, AbstractSimplicial3):
        raise TypeError("an AbstractSimplicial3 value is required")
    if type(problem) is not str:
        raise TypeError("problem must be text")
    if problem not in {"S3", "B3"}:
        raise ValueError("problem must be exactly 'S3' or 'B3'")
    complex_.advertised_input_certificate()
    for name, value, allow_zero in (
        ("max_vertices", max_vertices, False),
        ("max_tetrahedra", max_tetrahedra, False),
        ("max_states", max_states, False),
        ("max_depth", max_depth, True),
    ):
        if type(value) is not int or value < (0 if allow_zero else 1):
            raise ValueError(f"{name} has an invalid exact integer bound")

    no_reason = _local_search_no_reason(complex_, problem)
    if no_reason is not None:
        return BoundedPachnerResult(
            problem,
            ThreeValuedDecision.NO,
            "locally certified obstruction: " + no_reason,
            complex_.serialize(),
            1,
            max_vertices,
            max_tetrahedra,
            max_states,
            max_depth,
            True,
            (),
        )
    if len(complex_.vertices) > max_vertices or len(complex_.tetrahedra) > max_tetrahedra:
        return BoundedPachnerResult(
            problem,
            ThreeValuedDecision.UNKNOWN,
            "input lies outside the declared search box",
            complex_.serialize(),
            0,
            max_vertices,
            max_tetrahedra,
            max_states,
            max_depth,
            False,
            (),
        )

    from .completeness import apply_move, canonical_key, enum_moves

    start_ball = _as_tetball(complex_)
    start_key = canonical_key(start_ball)
    target_key = canonical_key(_as_tetball(_search_target(problem)))
    nodes = {start_key: complex_}
    depth = {start_key: 0}
    parent: dict[object, tuple[object, PachnerSearchStep]] = {}
    queue = deque([start_key])
    truncated = False

    while queue:
        key = queue.popleft()
        current = nodes[key]
        if key == target_key:
            steps = []
            cursor = key
            while cursor != start_key:
                previous, step = parent[cursor]
                steps.append(step)
                cursor = previous
            path = tuple(reversed(steps))
            result = BoundedPachnerResult(
                problem,
                ThreeValuedDecision.YES,
                "explicit guarded Pachner path reaches the frozen standard model",
                complex_.serialize(),
                len(nodes),
                max_vertices,
                max_tetrahedra,
                max_states,
                max_depth,
                False,
                path,
            )
            if not result.verifies_positive_path():
                raise AssertionError("internal bounded Pachner path failed replay")
            return result
        if depth[key] >= max_depth:
            truncated = True
            continue

        ball = _as_tetball(current)
        for move in enum_moves(ball, (0,), max_vertices):
            try:
                moved_ball = apply_move(ball, move)
                if (
                    moved_ball.num_verts() > max_vertices
                    or moved_ball.num_tets() > max_tetrahedra
                ):
                    truncated = True
                    continue
                candidate = _from_tetball(moved_ball)
                candidate.advertised_input_certificate()
            except ValueError:
                continue
            if _local_search_no_reason(candidate, problem) is not None:
                raise AssertionError("a guarded Pachner move changed local topology")
            candidate_key = canonical_key(moved_ball)
            if candidate_key in nodes:
                continue
            if len(nodes) >= max_states:
                truncated = True
                continue
            step = PachnerSearchStep(
                move.kind,
                _move_site(move),
                current.serialize(),
                candidate.serialize(),
            )
            nodes[candidate_key] = candidate
            depth[candidate_key] = depth[key] + 1
            parent[candidate_key] = (key, step)
            queue.append(candidate_key)

    return BoundedPachnerResult(
        problem,
        ThreeValuedDecision.UNKNOWN,
        "bounded search found no standard-model path; this is not a negative theorem",
        complex_.serialize(),
        len(nodes),
        max_vertices,
        max_tetrahedra,
        max_states,
        max_depth,
        not truncated,
        (),
    )


__all__ = [
    "ADVERTISED_INPUT_CLASS",
    "PL_BALL_CAPPING_REDUCTION",
    "BoundarySurfaceComponent",
    "boundary_surface_components",
    "BallCappingCertificate",
    "cap_spherical_boundary",
    "GlobalRecognitionDecision",
    "recognize_s3_decision",
    "recognize_b3_decision",
    "recognize_s3",
    "recognize_b3",
    "ThreeValuedDecision",
    "PachnerSearchStep",
    "BoundedPachnerResult",
    "bounded_pachner_recognition_search",
]
