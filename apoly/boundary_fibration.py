"""Exact vertical carrier fibres and relative Pachner reduction (Work 82).

The semantic base of a fibre is a frozen Work-80 sphere.  A fibre element is
not an arbitrary triangulation with an isomorphic boundary: it is a Work-81
locally certified ball whose *signed integer boundary chain* is literally the
canonical encoding of ``tau(S)``.  Boundary mesh and interior vertices carry
only the Work-80 inert policy, so vertical moves cannot silently contribute
new factors to semantic ``Phi``.

This module separates three kinds of evidence which are easy to conflate:

* :class:`CertifiedFibreCarrier` replays a Work-81 root certificate and every
  displayed interior bistellar occurrence;
* :class:`RelativePachnerAdapter` discharges the local hypotheses of the
  pinned Casali/Pachner imports but leaves those imports visibly external;
* :class:`BFSTranscript` is one bounded computation and returns ``UNKNOWN``
  on every truncation.  The eventual-discovery statement is a distinct,
  conditional implication and contains no numerical bound.

No definition below changes the semantic sphere.  Consequently this is only
the vertical part of the geometric-kernel problem; it provides no horizontal
semantic generator and no equality-``Phi`` classification theorem.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import itertools
import json
from typing import Iterable, Mapping, Sequence

import sympy as sp

from .arithmetic_macroball import (
    BoundaryMeshVertex,
    InertPolicy,
    Macroball,
    OrientedCellularIsomorphism,
    SemanticBoundaryVertex,
    SemanticSphere,
    canonical_macroball,
    phi_semantic,
    tau,
)
from .audit4_contracts import (
    AdapterEvidenceKind,
    source_adapter_manifest,
    source_manifest,
)
from .global_recognition import boundary_surface_components
from .proof_recognition import (
    CertifiedBall,
    CarrierSnapshot,
    MacroballSnapshot,
    certify_ball,
    certify_canonical_cone,
)


CASALI_SOURCE_ID = "casali-fixed-boundary-1995"
CASALI_ADAPTER_ID = "adapter.casali-fixed-boundary"
PACHNER_SOURCE_ID = "pachner-shellings-1991"
PACHNER_ADAPTER_ID = "adapter.pachner-shellings"

CASALI_FIXED_BOUNDARY_IMPORT = (
    "Work-79 pin casali-fixed-boundary-1995 / adapter.casali-fixed-boundary: "
    "finite triangulations of one compact PL manifold which agree literally "
    "on their boundary are connected by boundary-fixed interior bistellar "
    "operations in the source convention."
)
PACHNER_MOVE_IMPORT = (
    "Work-79 pin pachner-shellings-1991 / adapter.pachner-shellings: guarded "
    "dimension-three bistellar replacements are PL homeomorphisms relative "
    "to their unchanged boundary."
)
PL_BALL_UNIQUENESS_IMPLICATION = (
    "Any two finite PL triangulations certified to be PL 3-balls are PL "
    "homeomorphic; with their common literal boundary identified, the fixed-"
    "boundary Casali hypothesis is the explicitly imported relative-ball "
    "identification seam."
)
VERTICAL_PATH_PRESERVATION = (
    "Each replayed guarded interior 1<->4 or 2<->3 occurrence is a relative "
    "PL homeomorphism by the pinned Pachner move implication, hence transports "
    "the Work-81 certified root through the complete displayed path."
)
BFS_EVENTUAL_DISCOVERY_IMPLICATION = (
    "If a finite M_v path exists, exact finite branching, deterministic fresh "
    "names, boundary-fixed interior canonicalization, and fair breadth-first "
    "enumeration imply that some finite budget finds a replayable path.  "
    "Casali supplies the existence premise only through its named import; no "
    "path-length, state-count, or runtime bound is asserted."
)
BOUNDARY_FIBRATION_SCOPE = (
    "vertical connectivity inside one literal semantic fibre only; no "
    "horizontal semantic change, efficient bound, extensional termination, "
    "geometric-kernel generation, coherence, or FDT conclusion"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _strict_nonnegative(value: object, what: str) -> int:
    if type(value) is not int or value < 0:
        raise TypeError(f"{what} must be an exact nonnegative integer")
    return value


def _permutation_sign(values: Sequence[int]) -> int:
    inversions = sum(
        values[left] > values[right]
        for left in range(len(values))
        for right in range(left + 1, len(values))
    )
    return -1 if inversions % 2 else 1


def _signed_support(simplex: Sequence[int]) -> tuple[tuple[int, ...], int]:
    vertices = tuple(simplex)
    if len(vertices) != len(set(vertices)):
        raise ValueError("an oriented simplex cannot repeat a vertex")
    support = tuple(sorted(vertices))
    positions = {vertex: index for index, vertex in enumerate(support)}
    return support, _permutation_sign(tuple(positions[v] for v in vertices))


def _canonical_oriented(simplex: Sequence[int]) -> tuple[int, ...]:
    vertices = tuple(simplex)
    if any(type(vertex) is not int or vertex < 0 for vertex in vertices):
        raise TypeError("oriented simplices use exact nonnegative integers")
    support, sign = _signed_support(vertices)
    if sign == 1 or len(support) < 2:
        return support
    return (support[1], support[0], *support[2:])


def _canonical_oriented_tetrahedra(
    tetrahedra: Iterable[Sequence[int]],
) -> tuple[tuple[int, int, int, int], ...]:
    values = tuple(_canonical_oriented(tetrahedron) for tetrahedron in tetrahedra)
    if any(len(tetrahedron) != 4 for tetrahedron in values):
        raise TypeError("oriented tetrahedra are exact integer quadruples")
    supports = tuple(tuple(sorted(tetrahedron)) for tetrahedron in values)
    if len(supports) != len(set(supports)):
        raise ValueError("an oriented carrier cannot repeat a tetrahedron support")
    return tuple(sorted(values, key=lambda tet: (tuple(sorted(tet)), tet)))


def _oriented_boundary(
    tetrahedra: Sequence[Sequence[int]],
) -> tuple[tuple[tuple[int, int, int], int], ...]:
    chain: Counter[tuple[int, int, int]] = Counter()
    for raw in tetrahedra:
        tetrahedron = tuple(raw)
        if len(tetrahedron) != 4:
            raise TypeError("a tetrahedron needs four vertices")
        for index in range(4):
            face = tetrahedron[:index] + tetrahedron[index + 1 :]
            support, sign = _signed_support(face)
            chain[support] += (1 if index % 2 == 0 else -1) * sign
    return tuple(sorted((face, coefficient) for face, coefficient in chain.items() if coefficient))


def _signed_tetrahedra(
    tetrahedra: Sequence[Sequence[int]],
) -> tuple[tuple[tuple[int, int, int, int], int], ...]:
    return tuple(sorted(
        (tuple(sorted(tetrahedron)), _signed_support(tuple(tetrahedron))[1])
        for tetrahedron in tetrahedra
    ))


def _all_faces(tetrahedra: Sequence[Sequence[int]], size: int) -> set[tuple[int, ...]]:
    return {
        tuple(face)
        for tetrahedron in tetrahedra
        for face in itertools.combinations(tuple(sorted(tetrahedron)), size)
    }


def _used_vertices(tetrahedra: Sequence[Sequence[int]]) -> tuple[int, ...]:
    return tuple(sorted({vertex for tetrahedron in tetrahedra for vertex in tetrahedron}))


@dataclass(frozen=True, order=True)
class BoundaryCode:
    """One exact tagged vertex of the literal encoded ``tau(S)`` boundary."""

    sort: str
    source_identifier: int
    code: int

    def __post_init__(self) -> None:
        if self.sort not in {"semantic", "mesh"}:
            raise ValueError("a fibre boundary code is semantic or mesh, never interior")
        _strict_nonnegative(self.source_identifier, "boundary source identifier")
        _strict_nonnegative(self.code, "boundary integer code")


@dataclass(frozen=True)
class FibreBase:
    """Frozen semantic base and the literal signed encoding of ``tau(S)``."""

    semantic_macroball: MacroballSnapshot
    boundary_codes: tuple[BoundaryCode, ...]
    oriented_tau_chain: tuple[tuple[tuple[int, int, int], int], ...]
    semantic_phi_srepr: str
    digest: str

    @property
    def boundary_vertex_codes(self) -> tuple[int, ...]:
        return tuple(record.code for record in self.boundary_codes)

    @property
    def semantic_digest(self) -> str:
        return self.semantic_macroball.evidence_digest

    def rebuild_semantic(self) -> SemanticSphere:
        return self.semantic_macroball.rebuild().semantic

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            type(self.semantic_macroball) is not MacroballSnapshot
            or type(self.boundary_codes) is not tuple
            or any(type(record) is not BoundaryCode for record in self.boundary_codes)
            or type(self.oriented_tau_chain) is not tuple
            or type(self.semantic_phi_srepr) is not str
            or type(self.digest) is not str
        ):
            return False
        try:
            macroball = self.semantic_macroball.rebuild()
            cone = certify_canonical_cone(macroball)
        except (TypeError, ValueError, AssertionError):
            return False
        expected_codes = tuple(
            BoundaryCode(record.sort, record.source_identifier, record.code)
            for record in cone.vertex_codes
            if record.sort != "interior"
        )
        if self.boundary_codes != expected_codes:
            return False
        if len(self.boundary_vertex_codes) != len(set(self.boundary_vertex_codes)):
            return False
        expected_phi = sp.srepr(sp.expand(phi_semantic(macroball.semantic)))
        payload = (
            "work82-fibre-base-v1",
            self.semantic_macroball.digest,
            tuple((item.sort, item.source_identifier, item.code) for item in expected_codes),
            cone.oriented_integer_boundary,
            expected_phi,
        )
        return (
            self.oriented_tau_chain == cone.oriented_integer_boundary
            and self.semantic_phi_srepr == expected_phi
            and self.digest == _sha256(payload)
        )


def fibre_base(value: SemanticSphere | Macroball) -> FibreBase:
    """Build the canonical literal fibre base of one exact Work-80 sphere."""

    if type(value) is SemanticSphere:
        macroball = canonical_macroball(value)
    elif type(value) is Macroball:
        # Evidence origin is carrier provenance, not part of the semantic
        # fibre coordinate.  Rebuild the unique direct semantic snapshot so
        # all Work-80 constructors over literal S share exactly one base.
        macroball = canonical_macroball(value.semantic)
    else:
        raise TypeError("fibre_base needs an exact SemanticSphere or Work-80 Macroball")
    snapshot = MacroballSnapshot.from_macroball(macroball)
    cone = certify_canonical_cone(macroball)
    codes = tuple(
        BoundaryCode(record.sort, record.source_identifier, record.code)
        for record in cone.vertex_codes
        if record.sort != "interior"
    )
    semantic_phi = sp.srepr(sp.expand(phi_semantic(macroball.semantic)))
    payload = (
        "work82-fibre-base-v1",
        snapshot.digest,
        tuple((item.sort, item.source_identifier, item.code) for item in codes),
        cone.oriented_integer_boundary,
        semantic_phi,
    )
    result = FibreBase(
        snapshot, codes, cone.oriented_integer_boundary, semantic_phi, _sha256(payload)
    )
    if not result.verifies():
        raise AssertionError("internal fibre-base construction failed replay")
    return result


@dataclass(frozen=True)
class FibreDecoration:
    """Complete decoration audit; only semantic boundary vertices are active."""

    semantic_labels: tuple[tuple[int, str, int | None], ...]
    mesh_policies: tuple[tuple[int, str], ...]
    interior_policies: tuple[tuple[int, str], ...]

    @classmethod
    def canonical(
        cls, base: FibreBase, interior_vertices: Sequence[int]
    ) -> "FibreDecoration":
        sphere = base.rebuild_semantic()
        by_identifier = {vertex.identifier: vertex.label for vertex in sphere.vertices}
        semantic = tuple(
            (record.code, by_identifier[record.source_identifier].kind.value,
             by_identifier[record.source_identifier].atom_code)
            for record in base.boundary_codes
            if record.sort == "semantic"
        )
        inert = InertPolicy.INERT_ONE.value
        mesh = tuple(
            (record.code, inert) for record in base.boundary_codes if record.sort == "mesh"
        )
        interior = tuple((vertex, inert) for vertex in interior_vertices)
        return cls(semantic, mesh, interior)

    def verifies(self, base: FibreBase, interior_vertices: Sequence[int]) -> bool:
        try:
            return self == FibreDecoration.canonical(base, tuple(interior_vertices))
        except (TypeError, ValueError):
            return False


@dataclass(frozen=True)
class FibreState:
    """An oriented raw state over a base; certification lives in the wrapper."""

    base: FibreBase
    oriented_tetrahedra: tuple[tuple[int, int, int, int], ...]
    carrier: CarrierSnapshot
    boundary_chain: tuple[tuple[tuple[int, int, int], int], ...]
    interior_vertices: tuple[int, ...]
    decorations: FibreDecoration
    digest: str

    @classmethod
    def from_oriented(
        cls, base: FibreBase, tetrahedra: Iterable[Sequence[int]]
    ) -> "FibreState":
        if type(base) is not FibreBase or not base.verifies():
            raise TypeError("a fibre state needs one replayable exact FibreBase")
        oriented = _canonical_oriented_tetrahedra(tetrahedra)
        carrier = CarrierSnapshot.from_tetrahedra(oriented)
        boundary = _oriented_boundary(oriented)
        used = set(_used_vertices(oriented))
        boundary_vertices = set(base.boundary_vertex_codes)
        interior = tuple(sorted(used - boundary_vertices))
        decoration = FibreDecoration.canonical(base, interior)
        digest = _sha256((
            "work82-fibre-state-v1", base.digest, oriented, carrier.digest,
            boundary, interior, decoration.semantic_labels,
            decoration.mesh_policies, decoration.interior_policies,
        ))
        state = cls(base, oriented, carrier, boundary, interior, decoration, digest)
        if not state.verifies():
            raise ValueError(
                "oriented carrier is not a finite local 3-manifold with literal tau(S) boundary"
            )
        return state

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            type(self.base) is not FibreBase
            or not self.base.verifies()
            or type(self.oriented_tetrahedra) is not tuple
            or type(self.carrier) is not CarrierSnapshot
            or type(self.boundary_chain) is not tuple
            or type(self.interior_vertices) is not tuple
            or any(type(vertex) is not int or vertex < 0 for vertex in self.interior_vertices)
            or type(self.decorations) is not FibreDecoration
            or type(self.digest) is not str
        ):
            return False
        try:
            oriented = _canonical_oriented_tetrahedra(self.oriented_tetrahedra)
            carrier = CarrierSnapshot.from_tetrahedra(oriented)
            boundary = _oriented_boundary(oriented)
            used = set(_used_vertices(oriented))
            base_vertices = set(self.base.boundary_vertex_codes)
            interior = tuple(sorted(used - base_vertices))
            complex_ = carrier.rebuild()
            local = complex_.advertised_input_certificate()
            components = boundary_surface_components(complex_)
        except (TypeError, ValueError):
            return False
        if set(face for face, _ in boundary) != set(face for face, _ in self.base.oriented_tau_chain):
            return False
        expected_digest = _sha256((
            "work82-fibre-state-v1", self.base.digest, oriented, carrier.digest,
            boundary, interior, self.decorations.semantic_labels,
            self.decorations.mesh_policies, self.decorations.interior_policies,
        ))
        return (
            oriented == self.oriented_tetrahedra
            and carrier == self.carrier
            and boundary == self.boundary_chain == self.base.oriented_tau_chain
            and set(_used_vertices(oriented)) >= set(self.base.boundary_vertex_codes)
            and not (set(interior) & set(self.base.boundary_vertex_codes))
            and interior == self.interior_vertices
            and self.decorations.verifies(self.base, interior)
            and local.kind == "3_manifold_with_boundary"
            and len(components) == 1
            and components[0].certificate.kind == "S2"
            and self.digest == expected_digest
        )


class VerticalMoveKind(str, Enum):
    ONE_FOUR = "1-4"
    FOUR_ONE = "4-1"
    TWO_THREE = "2-3"
    THREE_TWO = "3-2"

    @property
    def inverse(self) -> "VerticalMoveKind":
        return {
            VerticalMoveKind.ONE_FOUR: VerticalMoveKind.FOUR_ONE,
            VerticalMoveKind.FOUR_ONE: VerticalMoveKind.ONE_FOUR,
            VerticalMoveKind.TWO_THREE: VerticalMoveKind.THREE_TWO,
            VerticalMoveKind.THREE_TWO: VerticalMoveKind.TWO_THREE,
        }[self]


@dataclass(frozen=True, order=True)
class VerticalSchema:
    identifier: str
    kind: VerticalMoveKind
    site_size: int
    inverse_site_size: int
    changed_tetrahedra_before: int
    changed_tetrahedra_after: int
    effective_guard: str


M_V: tuple[VerticalSchema, ...] = (
    VerticalSchema("Mv/v1/dim3/1->4/interior/literal-tau/inert",
                   VerticalMoveKind.ONE_FOUR, 4, 1, 1, 4,
                   "present tetrahedron; canonical fresh inert interior vertex"),
    VerticalSchema("Mv/v1/dim3/4->1/interior/literal-tau/inert",
                   VerticalMoveKind.FOUR_ONE, 1, 4, 4, 1,
                   "interior vertex with exact tetrahedral-sphere link"),
    VerticalSchema("Mv/v1/dim3/2->3/interior/literal-tau/inert",
                   VerticalMoveKind.TWO_THREE, 3, 2, 2, 3,
                   "interior face with two owners and absent opposite edge"),
    VerticalSchema("Mv/v1/dim3/3->2/interior/literal-tau/inert",
                   VerticalMoveKind.THREE_TWO, 2, 3, 3, 2,
                   "interior edge with exact triangular link and absent equator"),
)
M_V_DIGEST = _sha256((
    "work82-M_v-v1",
    tuple((row.identifier, row.kind.value, row.site_size, row.inverse_site_size,
           row.changed_tetrahedra_before, row.changed_tetrahedra_after,
           row.effective_guard) for row in M_V),
))


def canonical_fresh_interior_name(state: FibreState) -> int:
    if type(state) is not FibreState or not state.verifies():
        raise TypeError("fresh-name selection needs a replayable fibre state")
    used = set(_used_vertices(state.oriented_tetrahedra)) | set(state.base.boundary_vertex_codes)
    # Monotone unified names make the BFS successor relation independent of
    # gaps left by a preceding 4->1 move and match the frozen Lean convention.
    return max(used, default=-1) + 1


def _boundary_subfaces(state: FibreState, size: int) -> set[tuple[int, ...]]:
    return {
        tuple(face)
        for triangle, _ in state.boundary_chain
        for face in itertools.combinations(triangle, size)
    }


def _link_facets(
    tetrahedra: Sequence[Sequence[int]], site: tuple[int, ...]
) -> tuple[tuple[int, ...], ...]:
    site_set = set(site)
    return tuple(sorted({
        tuple(sorted(set(tetrahedron) - site_set))
        for tetrahedron in tetrahedra
        if site_set <= set(tetrahedron)
    }))


@dataclass(frozen=True)
class EffectiveLinkGuard:
    kind: VerticalMoveKind
    site: tuple[int, ...]
    inverse_site: tuple[int, ...]
    source_link_facets: tuple[tuple[int, ...], ...]
    removed_supports: tuple[tuple[int, int, int, int], ...]
    added_supports: tuple[tuple[int, int, int, int], ...]
    site_is_interior: bool
    inverse_simplex_absent_or_fresh: bool
    digest: str

    def verifies_for(self, source: FibreState) -> bool:
        try:
            guard = _effective_guard(source, self.kind, self.site, self.inverse_site,
                                     require_canonical_fresh=False)
        except (TypeError, ValueError):
            return False
        return self == guard


def _effective_guard(
    source: FibreState,
    kind: VerticalMoveKind,
    site: Sequence[int],
    inverse_site: Sequence[int] | None,
    *,
    require_canonical_fresh: bool,
) -> EffectiveLinkGuard:
    if type(source) is not FibreState or not source.verifies():
        raise TypeError("a vertical occurrence needs one replayable source state")
    if type(kind) is not VerticalMoveKind:
        raise TypeError("vertical move kind must be an exact VerticalMoveKind")
    site_tuple = tuple(site)
    if any(type(v) is not int or v < 0 for v in site_tuple):
        raise TypeError("move sites use exact nonnegative integers")
    if tuple(sorted(site_tuple)) != site_tuple or len(site_tuple) != len(set(site_tuple)):
        raise ValueError("move sites are canonical increasing simplices")
    supports = set(source.carrier.tetrahedra)
    all_vertices = set(_used_vertices(source.oriented_tetrahedra))
    boundary_vertices = set(source.base.boundary_vertex_codes)
    all_edges = _all_faces(source.carrier.tetrahedra, 2)
    all_triangles = _all_faces(source.carrier.tetrahedra, 3)

    if kind is VerticalMoveKind.ONE_FOUR:
        if len(site_tuple) != 4 or site_tuple not in supports:
            raise ValueError("1-4 site must be one present tetrahedron")
        if inverse_site is None:
            inverse = (canonical_fresh_interior_name(source),)
        else:
            inverse = tuple(inverse_site)
        if len(inverse) != 1 or any(type(v) is not int or v < 0 for v in inverse):
            raise ValueError("1-4 inverse site names one exact fresh vertex")
        fresh = inverse[0]
        if fresh in all_vertices or fresh in boundary_vertices:
            raise ValueError("1-4 vertex is not fresh and interior")
        if require_canonical_fresh and fresh != canonical_fresh_interior_name(source):
            raise ValueError("public 1-4 occurrences use the deterministic fresh name")
        removed = (site_tuple,)
        added = tuple(sorted(
            tuple(sorted((fresh, *face)))
            for face in itertools.combinations(site_tuple, 3)
        ))
        interior = True
        absent = True
    elif kind is VerticalMoveKind.FOUR_ONE:
        if len(site_tuple) != 1:
            raise ValueError("4-1 site names one vertex")
        vertex = site_tuple[0]
        if vertex in boundary_vertices:
            raise ValueError("4-1 cannot remove a boundary vertex")
        around = {tet for tet in supports if vertex in tet}
        if inverse_site is None:
            outer_vertices = tuple(sorted({v for tet in around for v in tet if v != vertex}))
        else:
            outer_vertices = tuple(inverse_site)
        if len(outer_vertices) != 4 or tuple(sorted(outer_vertices)) != outer_vertices:
            raise ValueError("4-1 inverse site names one sorted outer tetrahedron")
        expected = {
            tuple(sorted((vertex, *face)))
            for face in itertools.combinations(outer_vertices, 3)
        }
        if around != expected or outer_vertices in supports:
            raise ValueError("4-1 vertex lacks the exact four-tetrahedron star")
        if any(vertex in tet for tet in supports - around):
            raise ValueError("4-1 vertex occurs outside its displayed star")
        inverse = outer_vertices
        removed = tuple(sorted(around))
        added = (outer_vertices,)
        interior = True
        absent = True
    elif kind is VerticalMoveKind.TWO_THREE:
        if len(site_tuple) != 3:
            raise ValueError("2-3 site names one face")
        owners = {tet for tet in supports if set(site_tuple) <= set(tet)}
        if len(owners) != 2 or site_tuple in _boundary_subfaces(source, 3):
            raise ValueError("2-3 face must be an exact interior two-owner face")
        apices = tuple(sorted(next(iter(set(tet) - set(site_tuple))) for tet in owners))
        inverse = apices if inverse_site is None else tuple(inverse_site)
        if inverse != apices:
            raise ValueError("2-3 inverse site is not the exact opposite edge")
        if apices in all_edges:
            raise ValueError("2-3 opposite edge already exists")
        removed = tuple(sorted(owners))
        added = tuple(sorted(
            tuple(sorted((*apices, *edge)))
            for edge in itertools.combinations(site_tuple, 2)
        ))
        interior = True
        absent = True
    elif kind is VerticalMoveKind.THREE_TWO:
        if len(site_tuple) != 2:
            raise ValueError("3-2 site names one edge")
        if site_tuple in _boundary_subfaces(source, 2):
            raise ValueError("3-2 cannot act on a boundary edge")
        around = {tet for tet in supports if set(site_tuple) <= set(tet)}
        if inverse_site is None:
            equator = tuple(sorted({v for tet in around for v in tet if v not in site_tuple}))
        else:
            equator = tuple(inverse_site)
        if len(equator) != 3 or tuple(sorted(equator)) != equator:
            raise ValueError("3-2 inverse site names one sorted equatorial face")
        expected = {
            tuple(sorted((*site_tuple, *pair)))
            for pair in itertools.combinations(equator, 2)
        }
        if around != expected or equator in all_triangles:
            raise ValueError("3-2 edge lacks the exact three-tetrahedron link")
        inverse = equator
        removed = tuple(sorted(around))
        added = tuple(sorted(tuple(sorted((apex, *equator))) for apex in site_tuple))
        interior = True
        absent = True
    else:  # exhaustive exact enum guard
        raise TypeError("unknown vertical schema")

    link = _link_facets(source.carrier.tetrahedra, site_tuple)
    payload = (
        "work82-effective-link-v1", M_V_DIGEST, kind.value, site_tuple, inverse,
        link, removed, added, interior, absent,
    )
    return EffectiveLinkGuard(
        kind, site_tuple, inverse, link, removed, added, interior, absent,
        _sha256(payload),
    )


def _orientation_for_replacement(
    old_oriented: Sequence[Sequence[int]],
    added_supports: Sequence[Sequence[int]],
) -> tuple[tuple[int, int, int, int], ...]:
    desired = _oriented_boundary(old_oriented)
    supports = tuple(tuple(support) for support in added_supports)
    solutions = []
    for signs in itertools.product((1, -1), repeat=len(supports)):
        candidate = tuple(
            support if sign == 1 else (support[1], support[0], support[2], support[3])
            for support, sign in zip(supports, signs)
        )
        if _oriented_boundary(candidate) == desired:
            solutions.append(_canonical_oriented_tetrahedra(candidate))
    if len(solutions) != 1:
        raise ValueError("bistellar replacement has no unique boundary-compatible orientation")
    return solutions[0]


@dataclass(frozen=True)
class InertDecorationTransport:
    source_interior: tuple[int, ...]
    target_interior: tuple[int, ...]
    created_vertices: tuple[int, ...]
    deleted_vertices: tuple[int, ...]
    mesh_policy: str
    interior_policy: str
    semantic_phi_before: str
    semantic_phi_after: str

    def verifies(self, source: FibreState, target: FibreState) -> bool:
        created = tuple(sorted(set(target.interior_vertices) - set(source.interior_vertices)))
        deleted = tuple(sorted(set(source.interior_vertices) - set(target.interior_vertices)))
        inert = InertPolicy.INERT_ONE.value
        return (
            source.base == target.base
            and self.source_interior == source.interior_vertices
            and self.target_interior == target.interior_vertices
            and self.created_vertices == created
            and self.deleted_vertices == deleted
            and self.mesh_policy == inert
            and self.interior_policy == inert
            and source.decorations.verifies(source.base, source.interior_vertices)
            and target.decorations.verifies(target.base, target.interior_vertices)
            and self.semantic_phi_before == source.base.semantic_phi_srepr
            and self.semantic_phi_after == target.base.semantic_phi_srepr
            and self.semantic_phi_before == self.semantic_phi_after
        )


@dataclass(frozen=True)
class InverseOccurrenceSnapshot:
    kind: VerticalMoveKind
    site: tuple[int, ...]
    inverse_site: tuple[int, ...]
    source_digest: str
    target_digest: str
    removed_supports: tuple[tuple[int, int, int, int], ...]
    added_supports: tuple[tuple[int, int, int, int], ...]


@dataclass(frozen=True)
class VerticalMoveOccurrence:
    kind: VerticalMoveKind
    site: tuple[int, ...]
    inverse_site: tuple[int, ...]
    source: FibreState
    target: FibreState
    guard: EffectiveLinkGuard
    changed_before: tuple[tuple[int, int, int, int], ...]
    changed_after: tuple[tuple[int, int, int, int], ...]
    boundary_before: tuple[tuple[tuple[int, int, int], int], ...]
    boundary_after: tuple[tuple[tuple[int, int, int], int], ...]
    decoration_transport: InertDecorationTransport
    inverse_occurrence: InverseOccurrenceSnapshot
    schema_digest: str = M_V_DIGEST
    preservation_theorem: str = PACHNER_MOVE_IMPORT

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            type(self.kind) is not VerticalMoveKind
            or type(self.source) is not FibreState
            or type(self.target) is not FibreState
            or not self.source.verifies()
            or not self.target.verifies()
            or type(self.guard) is not EffectiveLinkGuard
            or type(self.decoration_transport) is not InertDecorationTransport
            or type(self.inverse_occurrence) is not InverseOccurrenceSnapshot
            or self.schema_digest != M_V_DIGEST
            or self.preservation_theorem != PACHNER_MOVE_IMPORT
        ):
            return False
        try:
            expected = _vertical_occurrence(
                self.source, self.kind, self.site, self.inverse_site,
                require_canonical_fresh=False,
            )
        except (TypeError, ValueError):
            return False
        return (
            self == expected
            and self.boundary_before == self.source.boundary_chain
            and self.boundary_after == self.target.boundary_chain
            and self.boundary_before == self.boundary_after
            and self.decoration_transport.verifies(self.source, self.target)
        )

    def inverse(self) -> "VerticalMoveOccurrence":
        if not self.verifies():
            raise ValueError("cannot invert a nonreplayable vertical occurrence")
        result = _vertical_occurrence(
            self.target,
            self.inverse_occurrence.kind,
            self.inverse_occurrence.site,
            self.inverse_occurrence.inverse_site,
            require_canonical_fresh=False,
        )
        if result.target != self.source:
            raise AssertionError("guarded inverse did not recover the literal source state")
        return result


def _vertical_occurrence(
    source: FibreState,
    kind: VerticalMoveKind,
    site: Sequence[int],
    inverse_site: Sequence[int] | None,
    *,
    require_canonical_fresh: bool,
) -> VerticalMoveOccurrence:
    guard = _effective_guard(
        source, kind, site, inverse_site,
        require_canonical_fresh=require_canonical_fresh,
    )
    oriented_by_support = {
        tuple(sorted(tetrahedron)): tetrahedron for tetrahedron in source.oriented_tetrahedra
    }
    changed_before = tuple(oriented_by_support[support] for support in guard.removed_supports)
    changed_after = _orientation_for_replacement(changed_before, guard.added_supports)
    unchanged = tuple(
        tetrahedron for support, tetrahedron in oriented_by_support.items()
        if support not in set(guard.removed_supports)
    )
    target = FibreState.from_oriented(source.base, (*unchanged, *changed_after))
    decoration = InertDecorationTransport(
        source.interior_vertices,
        target.interior_vertices,
        tuple(sorted(set(target.interior_vertices) - set(source.interior_vertices))),
        tuple(sorted(set(source.interior_vertices) - set(target.interior_vertices))),
        InertPolicy.INERT_ONE.value,
        InertPolicy.INERT_ONE.value,
        source.base.semantic_phi_srepr,
        target.base.semantic_phi_srepr,
    )
    inverse = InverseOccurrenceSnapshot(
        kind.inverse,
        guard.inverse_site,
        guard.site,
        target.digest,
        source.digest,
        guard.added_supports,
        guard.removed_supports,
    )
    occurrence = VerticalMoveOccurrence(
        kind, guard.site, guard.inverse_site, source, target, guard,
        changed_before, changed_after, source.boundary_chain, target.boundary_chain,
        decoration, inverse,
    )
    return occurrence


def vertical_occurrence(
    source: FibreState,
    kind: VerticalMoveKind,
    site: Sequence[int],
    inverse_site: Sequence[int] | None = None,
) -> VerticalMoveOccurrence:
    """Construct one exact occurrence; public 1-4 naming is deterministic."""

    occurrence = _vertical_occurrence(
        source, kind, site, inverse_site, require_canonical_fresh=True
    )
    if not occurrence.verifies():
        raise AssertionError("internal vertical-occurrence construction failed replay")
    inverse = occurrence.inverse()
    if inverse.target != source:
        raise AssertionError("new vertical occurrence lacks its literal inverse")
    return occurrence


@dataclass(frozen=True)
class CertifiedFibreCarrier:
    """Work-82 certificate: one Work-81 root plus a replayed vertical path."""

    root: FibreState
    root_ball: CertifiedBall
    steps: tuple[VerticalMoveOccurrence, ...]
    current: FibreState
    preservation_theorem: str = VERTICAL_PATH_PRESERVATION

    @property
    def base(self) -> FibreBase:
        return self.current.base

    @property
    def carrier(self) -> CarrierSnapshot:
        return self.current.carrier

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            type(self.root) is not FibreState
            or not self.root.verifies()
            or type(self.root_ball) is not CertifiedBall
            or not self.root_ball.verifies()
            or self.root_ball.carrier != self.root.carrier
            or type(self.steps) is not tuple
            or any(type(step) is not VerticalMoveOccurrence for step in self.steps)
            or type(self.current) is not FibreState
            or self.preservation_theorem != VERTICAL_PATH_PRESERVATION
        ):
            return False
        cursor = self.root
        for step in self.steps:
            if not step.verifies() or step.source != cursor or step.source.base != self.root.base:
                return False
            cursor = step.target
        return cursor == self.current and self.current.base == self.root.base


def admit_certified_fibre(
    base: FibreBase,
    oriented_tetrahedra: Iterable[Sequence[int]],
    certified_ball: CertifiedBall,
) -> CertifiedFibreCarrier:
    """Admit a Work-81 locally certified root with literal encoded boundary."""

    if type(certified_ball) is not CertifiedBall or not certified_ball.verifies():
        raise TypeError("fibre admission requires an exact Work-81 CertifiedBall")
    state = FibreState.from_oriented(base, oriented_tetrahedra)
    if state.carrier != certified_ball.carrier:
        raise ValueError("Work-81 certificate names a different abstract carrier")
    result = CertifiedFibreCarrier(state, certified_ball, (), state)
    if not result.verifies():
        raise AssertionError("certified fibre root failed exact replay")
    return result


def canonical_fibre_carrier(value: SemanticSphere | Macroball) -> CertifiedFibreCarrier:
    """The generic canonical element ``C(S) = cone(tau(S))``."""

    macroball = canonical_macroball(value) if type(value) is SemanticSphere else value
    if type(macroball) is not Macroball:
        raise TypeError("canonical fibre construction needs a SemanticSphere or Macroball")
    cone = certify_canonical_cone(macroball)
    base = fibre_base(macroball)
    result = admit_certified_fibre(
        base, cone.oriented_integer_tetrahedra, certify_ball(cone)
    )
    if result.current.boundary_chain != base.oriented_tau_chain:
        raise AssertionError("canonical C(S) lost its literal tau(S) boundary")
    return result


C = canonical_fibre_carrier


def transport_vertical(
    source: CertifiedFibreCarrier,
    occurrence: VerticalMoveOccurrence,
) -> CertifiedFibreCarrier:
    if type(source) is not CertifiedFibreCarrier or not source.verifies():
        raise TypeError("vertical transport needs a replayable certified fibre source")
    if type(occurrence) is not VerticalMoveOccurrence or not occurrence.verifies():
        raise TypeError("vertical transport needs a replayable exact occurrence")
    if occurrence.source != source.current:
        raise ValueError("vertical occurrence is spliced onto the wrong certified state")
    result = CertifiedFibreCarrier(
        source.root, source.root_ball, source.steps + (occurrence,), occurrence.target
    )
    if not result.verifies():
        raise AssertionError("vertical preservation transcript failed replay")
    return result


@dataclass(frozen=True)
class VerticalPathCertificate:
    start: CertifiedFibreCarrier
    occurrences: tuple[VerticalMoveOccurrence, ...]
    terminal: CertifiedFibreCarrier
    preservation_theorem: str = VERTICAL_PATH_PRESERVATION

    def verifies(self) -> bool:
        if (
            type(self.start) is not CertifiedFibreCarrier
            or not self.start.verifies()
            or type(self.occurrences) is not tuple
            or any(type(step) is not VerticalMoveOccurrence for step in self.occurrences)
            or type(self.terminal) is not CertifiedFibreCarrier
            or self.preservation_theorem != VERTICAL_PATH_PRESERVATION
        ):
            return False
        cursor = self.start
        try:
            for step in self.occurrences:
                cursor = transport_vertical(cursor, step)
        except (TypeError, ValueError, AssertionError):
            return False
        return cursor == self.terminal and self.terminal.verifies()


def certify_vertical_path(
    start: CertifiedFibreCarrier,
    occurrences: Sequence[VerticalMoveOccurrence],
) -> VerticalPathCertificate:
    if isinstance(occurrences, (str, bytes)):
        raise TypeError("a vertical path is one finite sequence of occurrences")
    steps = tuple(occurrences)
    cursor = start
    for step in steps:
        cursor = transport_vertical(cursor, step)
    result = VerticalPathCertificate(start, steps, cursor)
    if not result.verifies():
        raise AssertionError("vertical path certificate failed replay")
    return result


# ---------------------------------------------------------------------------
# Explicit terminal isomorphisms and oriented boundary reindexing
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BoundaryFixedSimplicialIsomorphism:
    """A total orientation-preserving simplicial map fixing tau(S) pointwise."""

    source: FibreState
    target: FibreState
    vertex_map: tuple[tuple[int, int], ...]
    mapped_oriented_tetrahedra: tuple[tuple[int, int, int, int], ...]

    def verifies(self) -> bool:
        if (
            type(self.source) is not FibreState
            or type(self.target) is not FibreState
            or not self.source.verifies()
            or not self.target.verifies()
            or self.source.base != self.target.base
            or type(self.vertex_map) is not tuple
            or any(
                type(pair) is not tuple
                or len(pair) != 2
                or any(type(vertex) is not int or vertex < 0 for vertex in pair)
                for pair in self.vertex_map
            )
            or type(self.mapped_oriented_tetrahedra) is not tuple
        ):
            return False
        mapping = dict(self.vertex_map)
        source_vertices = set(_used_vertices(self.source.oriented_tetrahedra))
        target_vertices = set(_used_vertices(self.target.oriented_tetrahedra))
        boundary = set(self.source.base.boundary_vertex_codes)
        if (
            len(mapping) != len(self.vertex_map)
            or set(mapping) != source_vertices
            or set(mapping.values()) != target_vertices
            or len(set(mapping.values())) != len(mapping)
            or any(mapping[vertex] != vertex for vertex in boundary)
        ):
            return False
        try:
            mapped = _canonical_oriented_tetrahedra(
                tuple(tuple(mapping[vertex] for vertex in tet)
                      for tet in self.source.oriented_tetrahedra)
            )
        except (TypeError, ValueError, KeyError):
            return False
        return (
            mapped == self.mapped_oriented_tetrahedra
            and mapped == self.target.oriented_tetrahedra
        )


def boundary_fixed_isomorphism(
    source: FibreState,
    target: FibreState,
    vertex_map: Sequence[Sequence[int]],
) -> BoundaryFixedSimplicialIsomorphism:
    mapping = tuple(tuple(pair) for pair in vertex_map)
    mapped = _canonical_oriented_tetrahedra(
        tuple(
            tuple(dict(mapping)[vertex] for vertex in tetrahedron)
            for tetrahedron in source.oriented_tetrahedra
        )
    )
    result = BoundaryFixedSimplicialIsomorphism(source, target, mapping, mapped)
    if not result.verifies():
        raise ValueError(
            "terminal map is not a total orientation-preserving boundary-fixed simplicial isomorphism"
        )
    return result


def find_boundary_fixed_isomorphism(
    source: FibreState, target: FibreState
) -> BoundaryFixedSimplicialIsomorphism | None:
    """Exact finite search; no opaque graph-isomorphism Boolean is retained."""

    if (
        type(source) is not FibreState
        or type(target) is not FibreState
        or not source.verifies()
        or not target.verifies()
        or source.base != target.base
        or len(source.interior_vertices) != len(target.interior_vertices)
    ):
        return None
    boundary_map = tuple((vertex, vertex) for vertex in source.base.boundary_vertex_codes)
    for image in itertools.permutations(target.interior_vertices):
        candidate = boundary_map + tuple(zip(source.interior_vertices, image))
        try:
            return boundary_fixed_isomorphism(source, target, candidate)
        except (TypeError, ValueError, KeyError):
            continue
    return None


def _canonical_interior_names(base: FibreBase, count: int) -> tuple[int, ...]:
    boundary = set(base.boundary_vertex_codes)
    names = []
    candidate = 0
    while len(names) < count:
        if candidate not in boundary:
            names.append(candidate)
        candidate += 1
    return tuple(names)


def _interior_canonicalization_data(
    source: FibreState,
) -> tuple[
    FibreState,
    tuple[tuple[int, int], ...],
    tuple[tuple[tuple[int, int, int, int], int], ...],
]:
    canonical_names = _canonical_interior_names(source.base, len(source.interior_vertices))
    boundary_map = tuple((vertex, vertex) for vertex in source.base.boundary_vertex_codes)
    candidates = []
    for images in itertools.permutations(canonical_names):
        mapping = boundary_map + tuple(zip(source.interior_vertices, images))
        dictionary = dict(mapping)
        mapped = _canonical_oriented_tetrahedra(
            tuple(tuple(dictionary[vertex] for vertex in tet)
                  for tet in source.oriented_tetrahedra)
        )
        signed_key = _signed_tetrahedra(mapped)
        candidates.append((signed_key, mapping, mapped))
    if not candidates:
        # itertools.permutations(()) has one element, so this is defensive.
        raise AssertionError("finite interior canonicalization had no candidate")
    signed_key, mapping, mapped = min(candidates, key=lambda row: row[0])
    canonical = FibreState.from_oriented(source.base, mapped)
    return canonical, mapping, signed_key


@dataclass(frozen=True)
class InteriorCanonicalizationCertificate:
    source: FibreState
    canonical: FibreState
    vertex_map: tuple[tuple[int, int], ...]
    canonical_key: tuple[tuple[tuple[int, int, int, int], int], ...]

    def verifies(self) -> bool:
        if type(self.source) is not FibreState or type(self.canonical) is not FibreState:
            return False
        try:
            expected, mapping, key = _interior_canonicalization_data(self.source)
            isomorphism = boundary_fixed_isomorphism(
                self.source, self.canonical, self.vertex_map
            )
        except (TypeError, ValueError, KeyError):
            return False
        return (
            self.canonical == expected
            and self.vertex_map == mapping
            and self.canonical_key == key
            and isomorphism.verifies()
        )


def canonicalize_interior(source: FibreState) -> InteriorCanonicalizationCertificate:
    if type(source) is not FibreState or not source.verifies():
        raise TypeError("interior canonicalization needs one replayable fibre state")
    canonical, mapping, key = _interior_canonicalization_data(source)
    result = InteriorCanonicalizationCertificate(source, canonical, mapping, key)
    if not result.verifies():
        raise AssertionError("boundary-fixed interior canonicalization failed replay")
    return result


def _map_oriented_chain(
    chain: Sequence[tuple[Sequence[int], int]], mapping: Mapping[int, int]
) -> tuple[tuple[tuple[int, int, int], int], ...]:
    result: Counter[tuple[int, int, int]] = Counter()
    for face, coefficient in chain:
        mapped = tuple(mapping[vertex] for vertex in face)
        support, sign = _signed_support(mapped)
        result[support] += coefficient * sign
    return tuple(sorted((face, coefficient) for face, coefficient in result.items() if coefficient))


@dataclass(frozen=True)
class BoundaryReindexCertificate:
    """Explicit oriented transport between two literal tau-fibre bases."""

    source: FibreBase
    target: FibreBase
    semantic_isomorphism: OrientedCellularIsomorphism
    boundary_vertex_map: tuple[tuple[int, int], ...]
    mapped_oriented_tau_chain: tuple[tuple[tuple[int, int, int], int], ...]
    digest: str

    def verifies(self) -> bool:
        if (
            type(self.source) is not FibreBase
            or type(self.target) is not FibreBase
            or not self.source.verifies()
            or not self.target.verifies()
            or type(self.semantic_isomorphism) is not OrientedCellularIsomorphism
            or type(self.boundary_vertex_map) is not tuple
            or type(self.digest) is not str
        ):
            return False
        source_sphere = self.source.rebuild_semantic()
        target_sphere = self.target.rebuild_semantic()
        if not self.semantic_isomorphism.verifies(source_sphere, target_sphere):
            return False
        vertex_map = dict(self.semantic_isomorphism.vertex_map)
        face_map = dict(self.semantic_isomorphism.face_map)
        source_codes = {(row.sort, row.source_identifier): row.code for row in self.source.boundary_codes}
        target_codes = {(row.sort, row.source_identifier): row.code for row in self.target.boundary_codes}
        expected = []
        try:
            for row in self.source.boundary_codes:
                identifier = (
                    vertex_map[row.source_identifier]
                    if row.sort == "semantic"
                    else face_map[row.source_identifier]
                )
                expected.append((row.code, target_codes[(row.sort, identifier)]))
        except KeyError:
            return False
        expected_map = tuple(expected)
        dictionary = dict(expected_map)
        if (
            self.boundary_vertex_map != expected_map
            or len(dictionary) != len(expected_map)
            or set(dictionary) != set(self.source.boundary_vertex_codes)
            or set(dictionary.values()) != set(self.target.boundary_vertex_codes)
            or len(set(dictionary.values())) != len(dictionary)
        ):
            return False
        try:
            mapped = _map_oriented_chain(self.source.oriented_tau_chain, dictionary)
        except (TypeError, ValueError, KeyError):
            return False
        payload = (
            "work82-boundary-reindex-v1", self.source.digest, self.target.digest,
            self.semantic_isomorphism.vertex_map, self.semantic_isomorphism.face_map,
            expected_map, mapped,
        )
        return (
            self.mapped_oriented_tau_chain == mapped
            and mapped == self.target.oriented_tau_chain
            and self.digest == _sha256(payload)
        )


def certify_boundary_reindex(
    source: FibreBase,
    target: FibreBase,
    isomorphism: OrientedCellularIsomorphism,
) -> BoundaryReindexCertificate:
    if type(source) is not FibreBase or type(target) is not FibreBase:
        raise TypeError("boundary reindexing needs two exact fibre bases")
    if type(isomorphism) is not OrientedCellularIsomorphism:
        raise TypeError("boundary reindexing needs an explicit oriented cellular isomorphism")
    source_sphere = source.rebuild_semantic()
    target_sphere = target.rebuild_semantic()
    if not isomorphism.verifies(source_sphere, target_sphere):
        raise ValueError("semantic reindexing is not label- and orientation-preserving")
    vertices = dict(isomorphism.vertex_map)
    faces = dict(isomorphism.face_map)
    target_codes = {(row.sort, row.source_identifier): row.code for row in target.boundary_codes}
    mapping = tuple(
        (
            row.code,
            target_codes[(
                row.sort,
                vertices[row.source_identifier] if row.sort == "semantic"
                else faces[row.source_identifier],
            )],
        )
        for row in source.boundary_codes
    )
    mapped = _map_oriented_chain(source.oriented_tau_chain, dict(mapping))
    payload = (
        "work82-boundary-reindex-v1", source.digest, target.digest,
        isomorphism.vertex_map, isomorphism.face_map, mapping, mapped,
    )
    result = BoundaryReindexCertificate(
        source, target, isomorphism, mapping, mapped, _sha256(payload)
    )
    if not result.verifies():
        raise ValueError("boundary reindex certificate failed signed-chain replay")
    return result


@dataclass(frozen=True)
class BoundaryAutomorphismCertificate:
    base: FibreBase
    reindex: BoundaryReindexCertificate

    def verifies(self) -> bool:
        return (
            type(self.base) is FibreBase
            and type(self.reindex) is BoundaryReindexCertificate
            and self.reindex.source == self.base
            and self.reindex.target == self.base
            and self.reindex.verifies()
        )


def certify_boundary_automorphism(
    base: FibreBase, isomorphism: OrientedCellularIsomorphism
) -> BoundaryAutomorphismCertificate:
    result = BoundaryAutomorphismCertificate(
        base, certify_boundary_reindex(base, base, isomorphism)
    )
    if not result.verifies():
        raise AssertionError("oriented boundary automorphism failed replay")
    return result


@dataclass(frozen=True)
class FibreReindexCertificate:
    source: FibreState
    target: FibreState
    boundary_reindex: BoundaryReindexCertificate
    interior_vertex_map: tuple[tuple[int, int], ...]
    total_vertex_map: tuple[tuple[int, int], ...]

    def verifies(self) -> bool:
        if (
            type(self.source) is not FibreState
            or type(self.target) is not FibreState
            or not self.source.verifies()
            or not self.target.verifies()
            or type(self.boundary_reindex) is not BoundaryReindexCertificate
            or not self.boundary_reindex.verifies()
            or self.source.base != self.boundary_reindex.source
            or self.target.base != self.boundary_reindex.target
            or type(self.interior_vertex_map) is not tuple
            or type(self.total_vertex_map) is not tuple
            or any(
                type(pair) is not tuple
                or len(pair) != 2
                or any(type(vertex) is not int or vertex < 0 for vertex in pair)
                for pair in self.interior_vertex_map
            )
            or any(
                type(pair) is not tuple
                or len(pair) != 2
                or any(type(vertex) is not int or vertex < 0 for vertex in pair)
                for pair in self.total_vertex_map
            )
        ):
            return False
        interior = dict(self.interior_vertex_map)
        if (
            len(interior) != len(self.interior_vertex_map)
            or set(interior) != set(self.source.interior_vertices)
            or set(interior.values()) != set(self.target.interior_vertices)
            or len(set(interior.values())) != len(interior)
            or set(interior.values()) & set(self.target.base.boundary_vertex_codes)
        ):
            return False
        total = self.boundary_reindex.boundary_vertex_map + self.interior_vertex_map
        if self.total_vertex_map != total:
            return False
        try:
            mapped = _canonical_oriented_tetrahedra(
                tuple(tuple(dict(total)[vertex] for vertex in tet)
                      for tet in self.source.oriented_tetrahedra)
            )
        except (TypeError, ValueError, KeyError):
            return False
        return mapped == self.target.oriented_tetrahedra


def certify_fibre_reindex(
    source: FibreState,
    boundary_reindex: BoundaryReindexCertificate,
    interior_vertex_map: Sequence[Sequence[int]],
) -> FibreReindexCertificate:
    if type(source) is not FibreState or not source.verifies():
        raise TypeError("fibre reindexing needs one replayable source state")
    if type(boundary_reindex) is not BoundaryReindexCertificate or not boundary_reindex.verifies():
        raise TypeError("fibre reindexing needs one replayable boundary certificate")
    if source.base != boundary_reindex.source:
        raise ValueError("boundary reindex names a different source fibre")
    interior = tuple(tuple(pair) for pair in interior_vertex_map)
    total = boundary_reindex.boundary_vertex_map + interior
    dictionary = dict(total)
    mapped = _canonical_oriented_tetrahedra(
        tuple(tuple(dictionary[vertex] for vertex in tet) for tet in source.oriented_tetrahedra)
    )
    target = FibreState.from_oriented(boundary_reindex.target, mapped)
    result = FibreReindexCertificate(source, target, boundary_reindex, interior, total)
    if not result.verifies():
        raise ValueError("fibre reindex is not a total sort-preserving simplicial map")
    return result


reindex_fibre_state = certify_fibre_reindex


# ---------------------------------------------------------------------------
# Source-specific Casali/Pachner hypothesis adapter
# ---------------------------------------------------------------------------


def _source_pin_payload(source_identifier: str) -> tuple:
    matches = tuple(row for row in source_manifest() if row.identifier == source_identifier)
    if len(matches) != 1:
        raise ValueError("Work-79 source pin is absent or duplicated")
    row = matches[0]
    return (
        row.identifier, row.authors, row.title, row.url, row.locator,
        row.source_local_statement, row.hypotheses, row.adapter_identifier,
        row.explicit_nonclaim,
    )


@dataclass(frozen=True)
class ExternalTheoremPin:
    source_identifier: str
    adapter_identifier: str
    source_payload_digest: str
    imported_statement: str

    def verifies(self) -> bool:
        expected_statement = {
            CASALI_SOURCE_ID: CASALI_FIXED_BOUNDARY_IMPORT,
            PACHNER_SOURCE_ID: PACHNER_MOVE_IMPORT,
        }.get(self.source_identifier)
        expected_adapter = {
            CASALI_SOURCE_ID: CASALI_ADAPTER_ID,
            PACHNER_SOURCE_ID: PACHNER_ADAPTER_ID,
        }.get(self.source_identifier)
        if expected_statement is None or expected_adapter is None:
            return False
        try:
            payload = _source_pin_payload(self.source_identifier)
        except ValueError:
            return False
        return (
            self.adapter_identifier == expected_adapter
            and self.source_payload_digest == _sha256(payload)
            and self.imported_statement == expected_statement
        )


def reviewed_external_pin(source_identifier: str) -> ExternalTheoremPin:
    statement = {
        CASALI_SOURCE_ID: CASALI_FIXED_BOUNDARY_IMPORT,
        PACHNER_SOURCE_ID: PACHNER_MOVE_IMPORT,
    }.get(source_identifier)
    adapter = {
        CASALI_SOURCE_ID: CASALI_ADAPTER_ID,
        PACHNER_SOURCE_ID: PACHNER_ADAPTER_ID,
    }.get(source_identifier)
    if statement is None or adapter is None:
        raise ValueError("Work 82 imports only the pinned Casali and Pachner sources")
    result = ExternalTheoremPin(
        source_identifier, adapter, _sha256(_source_pin_payload(source_identifier)), statement
    )
    if not result.verifies():
        raise AssertionError("reviewed source pin failed local manifest replay")
    return result


@dataclass(frozen=True)
class RelativeBallIdentificationSeam:
    implication: str = PL_BALL_UNIQUENESS_IMPLICATION
    relative_boundary_required: bool = True

    def verifies(self) -> bool:
        return (
            self.implication == PL_BALL_UNIQUENESS_IMPLICATION
            and type(self.relative_boundary_required) is bool
            and self.relative_boundary_required is True
        )


@dataclass(frozen=True)
class VerticalMoveTranslation:
    schema_identifiers: tuple[str, ...]
    schema_digest: str
    source_operations: tuple[tuple[str, str], ...]
    dimension: int = 3

    def verifies(self) -> bool:
        expected_ids = tuple(row.identifier for row in M_V)
        expected_operations = (
            ("interior bistellar 1->4", VerticalMoveKind.ONE_FOUR.value),
            ("interior bistellar 4->1", VerticalMoveKind.FOUR_ONE.value),
            ("interior bistellar 2->3", VerticalMoveKind.TWO_THREE.value),
            ("interior bistellar 3->2", VerticalMoveKind.THREE_TWO.value),
        )
        return (
            self.schema_identifiers == expected_ids
            and self.schema_digest == M_V_DIGEST
            and self.source_operations == expected_operations
            and type(self.dimension) is int
            and self.dimension == 3
            and {row.kind for row in M_V} == set(VerticalMoveKind)
            and all("/interior/literal-tau/inert" in row.identifier for row in M_V)
        )


def vertical_move_translation() -> VerticalMoveTranslation:
    result = VerticalMoveTranslation(
        tuple(row.identifier for row in M_V),
        M_V_DIGEST,
        (
            ("interior bistellar 1->4", VerticalMoveKind.ONE_FOUR.value),
            ("interior bistellar 4->1", VerticalMoveKind.FOUR_ONE.value),
            ("interior bistellar 2->3", VerticalMoveKind.TWO_THREE.value),
            ("interior bistellar 3->2", VerticalMoveKind.THREE_TWO.value),
        ),
    )
    if not result.verifies():
        raise AssertionError("M_v does not translate the complete dimension-three family")
    return result


@dataclass(frozen=True)
class AdapterRequest:
    """Typed trust inputs; local combinatorics are intentionally absent."""

    relative_ball_identification: RelativeBallIdentificationSeam | None
    casali_import: ExternalTheoremPin | None
    pachner_import: ExternalTheoremPin | None
    move_translation: VerticalMoveTranslation | None

    def verifies_available(self) -> bool:
        return (
            type(self.relative_ball_identification) is RelativeBallIdentificationSeam
            and self.relative_ball_identification.verifies()
            and type(self.casali_import) is ExternalTheoremPin
            and self.casali_import.verifies()
            and self.casali_import.source_identifier == CASALI_SOURCE_ID
            and type(self.pachner_import) is ExternalTheoremPin
            and self.pachner_import.verifies()
            and self.pachner_import.source_identifier == PACHNER_SOURCE_ID
            and type(self.move_translation) is VerticalMoveTranslation
            and self.move_translation.verifies()
        )


def reviewed_adapter_request() -> AdapterRequest:
    return AdapterRequest(
        RelativeBallIdentificationSeam(),
        reviewed_external_pin(CASALI_SOURCE_ID),
        reviewed_external_pin(PACHNER_SOURCE_ID),
        vertical_move_translation(),
    )


CASALI_LOCAL_PREDICATES = (
    "boundary_fibration.same_pl_ball",
    "boundary_fibration.boundary_literal_tau",
    "boundary_fibration.replay_relative_bistellar",
    "boundary_fibration.inert_decoration_transport",
    "source_trust.casali_pin",
)
PACHNER_LOCAL_PREDICATES = (
    "boundary_fibration.finite_pl_triangulation",
    "boundary_fibration.explicit_pl_homeomorphism",
    "boundary_fibration.pachner_move_translation",
    "source_trust.pachner_pin",
)
ALL_ADAPTER_PREDICATES = CASALI_LOCAL_PREDICATES + PACHNER_LOCAL_PREDICATES


@dataclass(frozen=True)
class AdapterReplay:
    predicate_id: str
    obligation_identifier: str
    evidence_kind: AdapterEvidenceKind
    evidence_digest: str
    assertion: str


def _work79_obligations() -> dict[str, tuple[str, str, AdapterEvidenceKind]]:
    result = {}
    for adapter in source_adapter_manifest():
        if adapter.identifier not in {CASALI_ADAPTER_ID, PACHNER_ADAPTER_ID}:
            continue
        for obligation in adapter.obligations:
            result[obligation.local_predicate_id] = (
                adapter.identifier, obligation.identifier, obligation.required_evidence
            )
    return result


def _all_inert_replays(carrier: CertifiedFibreCarrier) -> bool:
    return (
        carrier.verifies()
        and carrier.root.decorations.verifies(carrier.base, carrier.root.interior_vertices)
        and carrier.current.decorations.verifies(carrier.base, carrier.current.interior_vertices)
        and all(
            step.decoration_transport.verifies(step.source, step.target)
            for step in carrier.steps
        )
    )


def _finite_pl_replay(carrier: CertifiedFibreCarrier) -> bool:
    if not carrier.verifies() or not carrier.current.oriented_tetrahedra:
        return False
    try:
        local = carrier.current.carrier.rebuild().advertised_input_certificate()
        components = boundary_surface_components(carrier.current.carrier.rebuild())
    except (TypeError, ValueError):
        return False
    return (
        carrier.root_ball.verifies()
        and local.kind == "3_manifold_with_boundary"
        and len(components) == 1
        and components[0].certificate.kind == "S2"
    )


def _adapter_predicate(
    predicate_id: str,
    left: CertifiedFibreCarrier,
    right: CertifiedFibreCarrier,
    request: AdapterRequest,
) -> tuple[bool, str, object]:
    if predicate_id == "boundary_fibration.same_pl_ball":
        witness = request.relative_ball_identification
        ok = (
            _finite_pl_replay(left)
            and _finite_pl_replay(right)
            and type(witness) is RelativeBallIdentificationSeam
            and witness.verifies()
        )
        return ok, "both replay as certified PL B3 carriers; relative identification seam named", (
            left.root_ball.proof_kind, right.root_ball.proof_kind,
            None if witness is None else witness.implication,
        )
    if predicate_id == "boundary_fibration.boundary_literal_tau":
        ok = (
            left.verifies() and right.verifies()
            and left.base == right.base
            and left.current.boundary_chain == left.base.oriented_tau_chain
            and right.current.boundary_chain == left.base.oriented_tau_chain
        )
        return ok, "complete signed boundaries equal the same encoded tau(S)", (
            left.base.digest, right.base.digest,
            left.current.boundary_chain, right.current.boundary_chain,
        )
    if predicate_id in {
        "boundary_fibration.replay_relative_bistellar",
        "boundary_fibration.pachner_move_translation",
    }:
        translation = request.move_translation
        ok = type(translation) is VerticalMoveTranslation and translation.verifies()
        return ok, "all four guarded source operations translate to frozen M_v", (
            None if translation is None else translation.schema_identifiers,
            None if translation is None else translation.schema_digest,
        )
    if predicate_id == "boundary_fibration.inert_decoration_transport":
        ok = _all_inert_replays(left) and _all_inert_replays(right)
        return ok, "semantic labels frozen; every mesh/interior policy is inert", (
            left.current.decorations, right.current.decorations,
        )
    if predicate_id == "source_trust.casali_pin":
        pin = request.casali_import
        ok = (
            type(pin) is ExternalTheoremPin
            and pin.verifies()
            and pin.source_identifier == CASALI_SOURCE_ID
        )
        return ok, "exact Work-79 Casali source pin retained as external import", pin
    if predicate_id == "boundary_fibration.finite_pl_triangulation":
        ok = _finite_pl_replay(left) and _finite_pl_replay(right)
        return ok, "both inputs are finite replayed PL triangulations", (
            len(left.current.oriented_tetrahedra), len(right.current.oriented_tetrahedra),
        )
    if predicate_id == "boundary_fibration.explicit_pl_homeomorphism":
        witness = request.relative_ball_identification
        ok = (
            _finite_pl_replay(left) and _finite_pl_replay(right)
            and type(witness) is RelativeBallIdentificationSeam and witness.verifies()
        )
        return ok, "PL-ball uniqueness implication is explicitly named", witness
    if predicate_id == "source_trust.pachner_pin":
        pin = request.pachner_import
        ok = (
            type(pin) is ExternalTheoremPin
            and pin.verifies()
            and pin.source_identifier == PACHNER_SOURCE_ID
        )
        return ok, "exact Work-79 Pachner source pin retained as external import", pin
    raise ValueError(f"unknown Work-82 adapter predicate {predicate_id!r}")


def _adapter_evaluation(
    left: CertifiedFibreCarrier,
    right: CertifiedFibreCarrier,
    request: AdapterRequest,
) -> tuple[tuple[AdapterReplay, ...], str | None, str | None]:
    obligations = _work79_obligations()
    if set(obligations) & set(ALL_ADAPTER_PREDICATES) != set(ALL_ADAPTER_PREDICATES):
        return (), "work79.adapter-manifest", "required Work-79 predicate is absent"
    replays = []
    for predicate in ALL_ADAPTER_PREDICATES:
        ok, assertion, evidence = _adapter_predicate(predicate, left, right, request)
        if not ok:
            return tuple(replays), predicate, assertion
        adapter_id, obligation_id, evidence_kind = obligations[predicate]
        digest = _sha256((
            "work82-adapter-replay-v1", adapter_id, obligation_id, predicate,
            evidence_kind.value, assertion, repr(evidence),
            left.current.digest, right.current.digest,
        ))
        replays.append(AdapterReplay(
            predicate, obligation_id, evidence_kind, digest, assertion
        ))
    return tuple(replays), None, None


@dataclass(frozen=True)
class RelativePachnerAdapter:
    left: CertifiedFibreCarrier
    right: CertifiedFibreCarrier
    request: AdapterRequest
    replays: tuple[AdapterReplay, ...]
    casali_imported_conclusion: str = CASALI_FIXED_BOUNDARY_IMPORT
    pachner_preservation_import: str = PACHNER_MOVE_IMPORT
    relative_ball_identification: str = PL_BALL_UNIQUENESS_IMPLICATION

    def verifies(self) -> bool:
        if (
            type(self.left) is not CertifiedFibreCarrier
            or type(self.right) is not CertifiedFibreCarrier
            or type(self.request) is not AdapterRequest
            or type(self.replays) is not tuple
            or any(type(row) is not AdapterReplay for row in self.replays)
            or self.casali_imported_conclusion != CASALI_FIXED_BOUNDARY_IMPORT
            or self.pachner_preservation_import != PACHNER_MOVE_IMPORT
            or self.relative_ball_identification != PL_BALL_UNIQUENESS_IMPLICATION
        ):
            return False
        try:
            expected, failed, _ = _adapter_evaluation(self.left, self.right, self.request)
        except (TypeError, ValueError):
            return False
        return failed is None and self.replays == expected


@dataclass(frozen=True)
class AdapterDebt:
    left: CertifiedFibreCarrier
    right: CertifiedFibreCarrier
    request: AdapterRequest
    satisfied_replays: tuple[AdapterReplay, ...]
    failed_predicate_id: str
    reason: str
    conditional_result: str = "Conditional[VerticalConnectivity(T,C(S),M_v)]"

    def verifies(self) -> bool:
        if (
            type(self.left) is not CertifiedFibreCarrier
            or type(self.right) is not CertifiedFibreCarrier
            or type(self.request) is not AdapterRequest
            or type(self.failed_predicate_id) is not str
            or type(self.reason) is not str
        ):
            return False
        try:
            replays, failed, reason = _adapter_evaluation(self.left, self.right, self.request)
        except (TypeError, ValueError):
            return False
        return (
            failed is not None
            and self.satisfied_replays == replays
            and self.failed_predicate_id == failed
            and self.reason == reason
            and self.conditional_result == "Conditional[VerticalConnectivity(T,C(S),M_v)]"
        )


AdapterResult = RelativePachnerAdapter | AdapterDebt


def build_relative_pachner_adapter(
    left: CertifiedFibreCarrier,
    right: CertifiedFibreCarrier,
    request: AdapterRequest | None = None,
) -> AdapterResult:
    """Replay every local obligation or serialize the first exact debt."""

    if type(left) is not CertifiedFibreCarrier or type(right) is not CertifiedFibreCarrier:
        raise TypeError("relative adapter needs two Work-82 certified fibre carriers")
    if not left.verifies() or not right.verifies():
        raise ValueError("relative adapter inputs do not replay")
    actual_request = reviewed_adapter_request() if request is None else request
    if type(actual_request) is not AdapterRequest:
        raise TypeError("adapter trust inputs use the exact typed AdapterRequest")
    replays, failed, reason = _adapter_evaluation(left, right, actual_request)
    if failed is not None:
        result: AdapterResult = AdapterDebt(
            left, right, actual_request, replays, failed, reason or "unspecified adapter debt"
        )
    else:
        result = RelativePachnerAdapter(left, right, actual_request, replays)
    if not result.verifies():
        raise AssertionError("source-specific adapter result failed exact replay")
    return result


@dataclass(frozen=True)
class RelativeConnectivityExistence:
    """Imported existence of a finite path; deliberately not a path transcript."""

    adapter: RelativePachnerAdapter
    source_digest: str
    target_digest: str
    move_schema_digest: str = M_V_DIGEST
    imported_implication: str = CASALI_FIXED_BOUNDARY_IMPORT

    def verifies(self) -> bool:
        return (
            type(self.adapter) is RelativePachnerAdapter
            and self.adapter.verifies()
            and self.source_digest == self.adapter.left.current.digest
            and self.target_digest == self.adapter.right.current.digest
            and self.move_schema_digest == M_V_DIGEST
            and self.imported_implication == CASALI_FIXED_BOUNDARY_IMPORT
        )


def relative_connectivity_existence(
    adapter: RelativePachnerAdapter,
) -> RelativeConnectivityExistence:
    if type(adapter) is not RelativePachnerAdapter or not adapter.verifies():
        raise TypeError("connectivity existence consumes a fully replayed relative adapter")
    result = RelativeConnectivityExistence(
        adapter, adapter.left.current.digest, adapter.right.current.digest
    )
    if not result.verifies():
        raise AssertionError("relative connectivity implication failed replay")
    return result


def canonical_relative_reduction(
    source: CertifiedFibreCarrier,
    request: AdapterRequest | None = None,
) -> tuple[CertifiedFibreCarrier, AdapterResult]:
    """Specialize the adapter to ``T -> C(S)`` without inventing a path."""

    if type(source) is not CertifiedFibreCarrier or not source.verifies():
        raise TypeError("canonical reduction needs a certified fibre source")
    canonical = canonical_fibre_carrier(source.base.rebuild_semantic())
    if canonical.base != source.base:
        raise AssertionError("generic C(S) reconstructed a different literal fibre base")
    return canonical, build_relative_pachner_adapter(source, canonical, request)


# ---------------------------------------------------------------------------
# Deterministic bounded breadth-first enumeration
# ---------------------------------------------------------------------------


def _vertical_neighbors(state: FibreState) -> tuple[VerticalMoveOccurrence, ...]:
    """Complete finite ground occurrences in the frozen M_v order."""

    candidates: list[VerticalMoveOccurrence] = []
    tets = state.carrier.tetrahedra
    sites: dict[VerticalMoveKind, tuple[tuple[int, ...], ...]] = {
        VerticalMoveKind.ONE_FOUR: tuple(tets),
        VerticalMoveKind.FOUR_ONE: tuple((vertex,) for vertex in state.interior_vertices),
        VerticalMoveKind.TWO_THREE: tuple(sorted(_all_faces(tets, 3))),
        VerticalMoveKind.THREE_TWO: tuple(sorted(_all_faces(tets, 2))),
    }
    for schema in M_V:
        for site in sites[schema.kind]:
            try:
                occurrence = _vertical_occurrence(
                    state, schema.kind, site, None, require_canonical_fresh=True
                )
                inverse = _vertical_occurrence(
                    occurrence.target,
                    occurrence.inverse_occurrence.kind,
                    occurrence.inverse_occurrence.site,
                    occurrence.inverse_occurrence.inverse_site,
                    require_canonical_fresh=False,
                )
                if inverse.target != state:
                    raise ValueError("enumerated occurrence lacks a literal inverse")
            except (TypeError, ValueError):
                continue
            candidates.append(occurrence)
    return tuple(sorted(
        candidates,
        key=lambda row: (
            tuple(schema.kind for schema in M_V).index(row.kind),
            row.site,
            row.inverse_site,
            row.target.digest,
        ),
    ))


def vertical_neighbors(state: FibreState) -> tuple[VerticalMoveOccurrence, ...]:
    result = _vertical_neighbors(state)
    if any(not occurrence.verifies() or occurrence.source != state for occurrence in result):
        raise AssertionError("vertical neighbour enumeration emitted an invalid occurrence")
    return result


@dataclass(frozen=True)
class BFSBudget:
    max_depth: int
    max_states: int
    max_queue: int

    def __post_init__(self) -> None:
        if type(self.max_depth) is not int or self.max_depth < 0:
            raise ValueError("BFS max_depth must be an exact nonnegative integer")
        if type(self.max_states) is not int or self.max_states < 1:
            raise ValueError("BFS max_states must be a positive exact integer")
        if type(self.max_queue) is not int or self.max_queue < 1:
            raise ValueError("BFS max_queue must be a positive exact integer")


class BFSDecision(str, Enum):
    FOUND = "FOUND"
    UNKNOWN = "UNKNOWN"


class BFSTruncation(str, Enum):
    DEPTH_LIMIT = "depth-limit"
    STATE_LIMIT = "state-limit"
    QUEUE_LIMIT = "queue-limit"


CanonicalStateKey = tuple[tuple[tuple[int, int, int, int], int], ...]


def _is_canonical_state_key(value: object) -> bool:
    return (
        type(value) is tuple
        and all(
            type(row) is tuple
            and len(row) == 2
            and type(row[0]) is tuple
            and len(row[0]) == 4
            and all(type(vertex) is int and vertex >= 0 for vertex in row[0])
            and tuple(sorted(row[0])) == row[0]
            and type(row[1]) is int
            and row[1] in (-1, 1)
            for row in value
        )
    )


def _canonical_state_key_digest(key: CanonicalStateKey) -> str:
    """Metadata only; BFS equality and pruning always use ``key`` itself."""

    if not _is_canonical_state_key(key):
        raise TypeError("canonical state digest needs the full exact signed key")
    return _sha256(("work82-canonical-state-key-v1", key))


@dataclass(frozen=True)
class BFSTranscript:
    start: CertifiedFibreCarrier
    target: CertifiedFibreCarrier
    budget: BFSBudget
    decision: BFSDecision
    visited_canonical_keys: tuple[CanonicalStateKey, ...]
    visited_canonical_digests: tuple[str, ...]
    expanded_states: int
    enqueued_states: int
    max_observed_queue: int
    path: VerticalPathCertificate | None
    terminal_isomorphism: BoundaryFixedSimplicialIsomorphism | None
    truncation: BFSTruncation | None
    schema_digest: str
    transcript_digest: str

    @property
    def found(self) -> bool:
        return self.decision is BFSDecision.FOUND

    def verifies(self) -> bool:
        if (
            type(self.start) is not CertifiedFibreCarrier
            or type(self.target) is not CertifiedFibreCarrier
            or type(self.budget) is not BFSBudget
            or type(self.decision) is not BFSDecision
            or type(self.visited_canonical_keys) is not tuple
            or any(not _is_canonical_state_key(value)
                   for value in self.visited_canonical_keys)
            or type(self.visited_canonical_digests) is not tuple
            or any(type(value) is not str for value in self.visited_canonical_digests)
            or len(self.visited_canonical_digests) != len(self.visited_canonical_keys)
            or any(
                len(value) != 64
                or any(character not in "0123456789abcdef" for character in value)
                for value in self.visited_canonical_digests
            )
            or type(self.expanded_states) is not int
            or type(self.enqueued_states) is not int
            or type(self.max_observed_queue) is not int
            or self.schema_digest != M_V_DIGEST
        ):
            return False
        try:
            expected = _bounded_vertical_bfs(self.start, self.target, self.budget)
        except (TypeError, ValueError, AssertionError):
            return False
        return self == expected


def _bfs_digest(
    start: CertifiedFibreCarrier,
    target: CertifiedFibreCarrier,
    budget: BFSBudget,
    decision: BFSDecision,
    visited_keys: tuple[CanonicalStateKey, ...],
    visited_digests: tuple[str, ...],
    expanded: int,
    enqueued: int,
    max_queue: int,
    path: VerticalPathCertificate | None,
    terminal: BoundaryFixedSimplicialIsomorphism | None,
    truncation: BFSTruncation | None,
) -> str:
    return _sha256((
        "work82-bounded-bfs-v1",
        start.current.digest,
        target.current.digest,
        (budget.max_depth, budget.max_states, budget.max_queue),
        decision.value,
        visited_keys,
        visited_digests,
        expanded,
        enqueued,
        max_queue,
        None if path is None else tuple(step.target.digest for step in path.occurrences),
        None if terminal is None else terminal.vertex_map,
        None if truncation is None else truncation.value,
        M_V_DIGEST,
    ))


def _make_bfs_transcript(
    start: CertifiedFibreCarrier,
    target: CertifiedFibreCarrier,
    budget: BFSBudget,
    decision: BFSDecision,
    visited: Sequence[CanonicalStateKey],
    visited_digests: Sequence[str],
    expanded: int,
    enqueued: int,
    max_queue: int,
    path: VerticalPathCertificate | None,
    terminal: BoundaryFixedSimplicialIsomorphism | None,
    truncation: BFSTruncation | None,
) -> BFSTranscript:
    frozen_keys = tuple(visited)
    if any(not _is_canonical_state_key(key) for key in frozen_keys):
        raise TypeError("BFS transcript needs full signed canonical state keys")
    frozen_digests = tuple(visited_digests)
    if (
        len(frozen_digests) != len(frozen_keys)
        or any(
            type(value) is not str
            or len(value) != 64
            or any(character not in "0123456789abcdef" for character in value)
            for value in frozen_digests
        )
    ):
        raise TypeError("BFS digest metadata must align with every full canonical key")
    digest = _bfs_digest(
        start, target, budget, decision, frozen_keys, frozen_digests, expanded, enqueued,
        max_queue, path, terminal, truncation,
    )
    return BFSTranscript(
        start, target, budget, decision, frozen_keys, frozen_digests,
        expanded, enqueued, max_queue, path, terminal, truncation,
        M_V_DIGEST, digest,
    )


def _bounded_vertical_bfs(
    start: CertifiedFibreCarrier,
    target: CertifiedFibreCarrier,
    budget: BFSBudget,
) -> BFSTranscript:
    if (
        type(start) is not CertifiedFibreCarrier
        or type(target) is not CertifiedFibreCarrier
        or not start.verifies()
        or not target.verifies()
    ):
        raise TypeError("bounded vertical BFS needs two replayable certified fibre carriers")
    if type(budget) is not BFSBudget:
        raise TypeError("bounded vertical BFS needs one exact BFSBudget")
    if start.base != target.base:
        raise ValueError("vertical BFS cannot cross semantic fibre bases")

    _, _, start_key = _interior_canonicalization_data(start.current)
    _, _, target_key = _interior_canonicalization_data(target.current)
    queue = deque([(start.current, tuple(), 0)])
    visited = {start_key}
    visited_order = [start_key]
    visited_digest_order = [_canonical_state_key_digest(start_key)]
    expanded = 0
    enqueued = 1
    max_observed_queue = 1

    initial_iso = find_boundary_fixed_isomorphism(start.current, target.current)
    if start_key == target_key:
        if initial_iso is None:
            raise AssertionError("equal canonical states lack an explicit terminal isomorphism")
        path = certify_vertical_path(start, ())
        return _make_bfs_transcript(
            start, target, budget, BFSDecision.FOUND, visited_order,
            visited_digest_order,
            expanded, enqueued, max_observed_queue, path, initial_iso, None,
        )

    hit_depth = False
    while queue:
        state, steps, depth = queue.popleft()
        if depth >= budget.max_depth:
            hit_depth = True
            continue
        expanded += 1
        for occurrence in _vertical_neighbors(state):
            _, _, key = _interior_canonicalization_data(occurrence.target)
            if key in visited:
                continue
            if len(visited) >= budget.max_states:
                return _make_bfs_transcript(
                    start, target, budget, BFSDecision.UNKNOWN, visited_order,
                    visited_digest_order,
                    expanded, enqueued, max_observed_queue, None, None,
                    BFSTruncation.STATE_LIMIT,
                )
            if len(queue) >= budget.max_queue:
                return _make_bfs_transcript(
                    start, target, budget, BFSDecision.UNKNOWN, visited_order,
                    visited_digest_order,
                    expanded, enqueued, max_observed_queue, None, None,
                    BFSTruncation.QUEUE_LIMIT,
                )
            new_steps = steps + (occurrence,)
            visited.add(key)
            visited_order.append(key)
            visited_digest_order.append(_canonical_state_key_digest(key))
            enqueued += 1
            queue.append((occurrence.target, new_steps, depth + 1))
            max_observed_queue = max(max_observed_queue, len(queue))
            if key == target_key:
                terminal = find_boundary_fixed_isomorphism(occurrence.target, target.current)
                if terminal is None:
                    raise AssertionError("canonical target match lacks explicit terminal isomorphism")
                path = certify_vertical_path(start, new_steps)
                return _make_bfs_transcript(
                    start, target, budget, BFSDecision.FOUND, visited_order,
                    visited_digest_order,
                    expanded, enqueued, max_observed_queue, path, terminal, None,
                )

    # Exhausting this bounded queue never proves disconnection.  A finite
    # depth cut was necessarily reached in the unbounded 1->4 state graph;
    # retain UNKNOWN even if a future restricted schema changes that fact.
    return _make_bfs_transcript(
        start, target, budget, BFSDecision.UNKNOWN, visited_order,
        visited_digest_order,
        expanded, enqueued, max_observed_queue, None, None,
        BFSTruncation.DEPTH_LIMIT if hit_depth else BFSTruncation.DEPTH_LIMIT,
    )


def bounded_vertical_bfs(
    start: CertifiedFibreCarrier,
    target: CertifiedFibreCarrier,
    budget: BFSBudget,
) -> BFSTranscript:
    result = _bounded_vertical_bfs(start, target, budget)
    if not result.verifies():
        raise AssertionError("bounded vertical BFS transcript failed deterministic replay")
    return result


@dataclass(frozen=True)
class FiniteBranchingCertificate:
    schema_identifiers: tuple[str, ...]
    schema_digest: str
    successor_order: str
    fresh_name_rule: str
    quotient_rule: str

    def verifies(self) -> bool:
        return (
            self.schema_identifiers == tuple(row.identifier for row in M_V)
            and self.schema_digest == M_V_DIGEST
            and self.successor_order == "M_v-order/lexicographic-site/inverse-site/target-digest"
            and self.fresh_name_rule == "max-used-unified-integer-code-plus-one"
            and self.quotient_rule == "exact-boundary-fixed-interior-permutation-minimum"
        )


def finite_branching_certificate() -> FiniteBranchingCertificate:
    result = FiniteBranchingCertificate(
        tuple(row.identifier for row in M_V), M_V_DIGEST,
        "M_v-order/lexicographic-site/inverse-site/target-digest",
        "max-used-unified-integer-code-plus-one",
        "exact-boundary-fixed-interior-permutation-minimum",
    )
    if not result.verifies():
        raise AssertionError("finite branching certificate failed replay")
    return result


EXPLICIT_PATH_ENUMERATION_COMPLETENESS = (
    "For every finite M_v occurrence path from an admitted labelled source, "
    "the deterministic successor enumeration plus boundary-fixed interior "
    "canonicalization enqueues an isomorphic representative at its finite "
    "depth.  This universal equivariance/coverage premise is explicit and is "
    "not inferred merely from the finite schema manifest."
)


@dataclass(frozen=True)
class ExplicitPathEnumerationCompletenessSeam:
    """Named universal premise; Work 82 supplies no automatic inhabitant."""

    theorem: str
    schema_digest: str
    successor_relation: str
    canonicalization_relation: str

    def verifies(self) -> bool:
        return (
            self.theorem == EXPLICIT_PATH_ENUMERATION_COMPLETENESS
            and self.schema_digest == M_V_DIGEST
            and self.successor_relation == "vertical_neighbors-complete-for-every-ground-M_v-occurrence"
            and self.canonicalization_relation == "boundary-fixed-isomorphism-equivariant-path-lift"
        )


@dataclass(frozen=True)
class EventualDiscoveryImplication:
    existence: RelativeConnectivityExistence
    finite_branching: FiniteBranchingCertificate
    enumeration_completeness: ExplicitPathEnumerationCompletenessSeam
    implication: str = BFS_EVENTUAL_DISCOVERY_IMPLICATION
    practical_bound: None = None

    def verifies(self) -> bool:
        return (
            type(self.existence) is RelativeConnectivityExistence
            and self.existence.verifies()
            and type(self.finite_branching) is FiniteBranchingCertificate
            and self.finite_branching.verifies()
            and type(self.enumeration_completeness) is ExplicitPathEnumerationCompletenessSeam
            and self.enumeration_completeness.verifies()
            and self.existence.move_schema_digest == self.finite_branching.schema_digest
            and self.enumeration_completeness.schema_digest == self.finite_branching.schema_digest
            and self.implication == BFS_EVENTUAL_DISCOVERY_IMPLICATION
            and self.practical_bound is None
        )


def eventual_bfs_discovery(
    existence: RelativeConnectivityExistence,
    enumeration_completeness: ExplicitPathEnumerationCompletenessSeam,
) -> EventualDiscoveryImplication:
    if type(existence) is not RelativeConnectivityExistence or not existence.verifies():
        raise TypeError("eventual discovery requires the explicit finite-path existence premise")
    if (
        type(enumeration_completeness) is not ExplicitPathEnumerationCompletenessSeam
        or not enumeration_completeness.verifies()
    ):
        raise TypeError(
            "eventual discovery requires the explicit universal path-enumeration premise"
        )
    result = EventualDiscoveryImplication(
        existence, finite_branching_certificate(), enumeration_completeness
    )
    if not result.verifies():
        raise AssertionError("conditional eventual-discovery implication failed replay")
    return result


__all__ = [
    "CASALI_SOURCE_ID",
    "CASALI_ADAPTER_ID",
    "PACHNER_SOURCE_ID",
    "PACHNER_ADAPTER_ID",
    "CASALI_FIXED_BOUNDARY_IMPORT",
    "PACHNER_MOVE_IMPORT",
    "PL_BALL_UNIQUENESS_IMPLICATION",
    "VERTICAL_PATH_PRESERVATION",
    "BFS_EVENTUAL_DISCOVERY_IMPLICATION",
    "BOUNDARY_FIBRATION_SCOPE",
    "BoundaryCode",
    "FibreBase",
    "fibre_base",
    "FibreDecoration",
    "FibreState",
    "VerticalMoveKind",
    "VerticalSchema",
    "M_V",
    "M_V_DIGEST",
    "canonical_fresh_interior_name",
    "EffectiveLinkGuard",
    "InertDecorationTransport",
    "InverseOccurrenceSnapshot",
    "VerticalMoveOccurrence",
    "vertical_occurrence",
    "vertical_neighbors",
    "CertifiedFibreCarrier",
    "admit_certified_fibre",
    "canonical_fibre_carrier",
    "C",
    "transport_vertical",
    "VerticalPathCertificate",
    "certify_vertical_path",
    "BoundaryFixedSimplicialIsomorphism",
    "boundary_fixed_isomorphism",
    "find_boundary_fixed_isomorphism",
    "InteriorCanonicalizationCertificate",
    "canonicalize_interior",
    "BoundaryReindexCertificate",
    "certify_boundary_reindex",
    "BoundaryAutomorphismCertificate",
    "certify_boundary_automorphism",
    "FibreReindexCertificate",
    "certify_fibre_reindex",
    "reindex_fibre_state",
    "ExternalTheoremPin",
    "reviewed_external_pin",
    "RelativeBallIdentificationSeam",
    "VerticalMoveTranslation",
    "vertical_move_translation",
    "AdapterRequest",
    "reviewed_adapter_request",
    "CASALI_LOCAL_PREDICATES",
    "PACHNER_LOCAL_PREDICATES",
    "ALL_ADAPTER_PREDICATES",
    "AdapterReplay",
    "RelativePachnerAdapter",
    "AdapterDebt",
    "AdapterResult",
    "build_relative_pachner_adapter",
    "RelativeConnectivityExistence",
    "relative_connectivity_existence",
    "canonical_relative_reduction",
    "BFSBudget",
    "BFSDecision",
    "BFSTruncation",
    "CanonicalStateKey",
    "BFSTranscript",
    "bounded_vertical_bfs",
    "FiniteBranchingCertificate",
    "finite_branching_certificate",
    "EXPLICIT_PATH_ENUMERATION_COMPLETENESS",
    "ExplicitPathEnumerationCompletenessSeam",
    "EventualDiscoveryImplication",
    "eventual_bfs_discovery",
]
