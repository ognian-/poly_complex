"""Independent executable review for the Work-134 shielded relabelling.

This module intentionally does not import the production Work-134 module.
It reconstructs the source-only star matcher, relabelling, complement audit,
canonical-carrier comparison, and inverse from the Work-80/82 primitives.
Its fixture panel ranges over several unrelated bipyramid exteriors, sparse
identifier reindexings, both admitted link types, and nonbinary exterior
decorations.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from typing import Callable

import sympy as sp

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import collared_zero_pachner as cz
from . import versioned_kernel_classification as vk


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_REVIEW_DIGEST", "ReviewDirection",
    "IndependentMatch", "ReviewCase", "IndependentReviewReport",
    "independent_match", "independent_apply", "build_independent_review",
    "verify_independent_review", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work134-shielded-relabel-independent-review/v1"
EXPECTED_REVIEW_DIGEST = (
    "5e3fb6c215e04a34e3af0852fa1d4e8e910c36e41097952d1e8cad9092a96700"
)


def _typed(value: object) -> object:
    if value is None:
        return ["none"]
    if type(value) is bool:
        return ["bool", value]
    if type(value) is int:
        return ["int", str(value)]
    if type(value) is str:
        return ["str", value]
    if isinstance(value, Enum):
        return ["enum", f"{type(value).__module__}.{type(value).__qualname__}",
                _typed(value.value)]
    if is_dataclass(value):
        return [
            "dataclass", f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    raise TypeError(f"unsupported canonical review payload: {type(value)!r}")


def _sha256(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":"),
    ).encode("utf-8")).hexdigest()


def _seal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, expected: type) -> bool:
    return (
        type(value) is expected and type(value.digest) is str
        and len(value.digest) == 64
        and value.digest == _sha256(replace(value, digest=""))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


class ReviewDirection(str, Enum):
    FORWARD = "zero-to-one"
    REVERSE = "one-to-zero"


@dataclass(frozen=True, slots=True)
class IndependentMatch:
    center: int
    incident_face_ids: tuple[int, int, int]
    link_cycle: tuple[int, int, int]
    full_collar: tuple[tuple[int, int], tuple[int, int], tuple[int, int]]
    neighbor_bits: tuple[int, int, int]
    complement_face_ids: tuple[int, ...]
    topology_digest: str
    complement_digest: str
    uses_requested_target: bool
    uses_phi_oracle: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ReviewCase:
    identifier: str
    equator_size: int
    neighbor_weight: int
    sparse_reindex: bool
    source_digest: str
    target_digest: str
    match: IndependentMatch
    source_phi_srepr: str
    target_phi_srepr: str
    carrier_digest: str
    carrier_equal: bool
    oriented_tetrahedra_equal: bool
    boundary_chain_equal: bool
    changed_decoration_count: int
    exact_inverse: bool
    nonbinary_exterior_vertices: int
    digest: str


@dataclass(frozen=True, slots=True)
class IndependentReviewReport:
    identifier: str
    implementation_boundary: str
    case_specs: tuple[tuple[int, int, bool], ...]
    cases: tuple[ReviewCase, ...]
    negative_controls: tuple[str, ...]
    all_negative_controls_rejected: bool
    full_collar_every_case: bool
    arbitrary_exterior_panel: bool
    promotion_recommendation: str
    digest: str


def _topology_payload(sphere: am.SemanticSphere) -> tuple[object, ...]:
    return (
        tuple(vertex.identifier for vertex in sphere.vertices),
        tuple((face.identifier, face.cycle) for face in sphere.faces),
    )


def _complement_payload(
    sphere: am.SemanticSphere, center: int, incident: tuple[int, ...],
) -> tuple[object, ...]:
    return (
        tuple((vertex.identifier, vertex.label.token())
              for vertex in sphere.vertices if vertex.identifier != center),
        tuple((face.identifier, face.cycle,
               tuple(sphere.label_map[vertex].token() for vertex in face.cycle))
              for face in sphere.faces if face.identifier not in set(incident)),
    )


def _directed_link(
    sphere: am.SemanticSphere, center: int,
) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    incident = tuple(face for face in sphere.faces if center in face.cycle)
    if len(incident) != 3 or any(len(face.cycle) != 3 for face in incident):
        raise ValueError("the reviewed source needs one degree-three triangular star")
    opposite = []
    for face in incident:
        edges = tuple(edge for edge in face.directed_edges if center not in edge)
        if len(edges) != 1:
            raise ValueError("an incident triangle lost its unique opposite edge")
        opposite.append(edges[0])
    outgoing: dict[int, int] = {}
    incoming: dict[int, int] = {}
    for left, right in opposite:
        if left in outgoing or right in incoming:
            raise ValueError("the reviewed link does not have unit oriented incidence")
        outgoing[left] = right
        incoming[right] = left
    if set(outgoing) != set(incoming) or len(outgoing) != 3:
        raise ValueError("the reviewed link is not one complete triangle")
    start = min(outgoing)
    link = (start, outgoing[start], outgoing[outgoing[start]])
    if len(set(link)) != 3 or outgoing[link[-1]] != start:
        raise ValueError("the reviewed oriented link does not close")
    return link, tuple(sorted(face.identifier for face in incident))


def independent_match(
    source: am.Macroball, center: int, direction: ReviewDirection,
) -> IndependentMatch:
    if type(source) is not am.Macroball or type(center) is not int:
        raise TypeError("the independent matcher needs one exact macroball and center")
    if type(direction) is not ReviewDirection:
        raise TypeError("the independent matcher needs one exact direction")
    required = (am.AtomicLabel.zero() if direction is ReviewDirection.FORWARD
                else am.AtomicLabel.one())
    if source.semantic.label_map.get(center) != required:
        raise ValueError("the center label does not match the requested direction")
    link, incident = _directed_link(source.semantic, center)
    labels = tuple(source.semantic.label_map[vertex] for vertex in link)
    if any(label.kind not in (am.LabelKind.ZERO, am.LabelKind.ONE)
           for label in labels):
        raise ValueError("the complete link is not binary-labelled")
    bits = tuple(1 if label.kind is am.LabelKind.ONE else 0 for label in labels)
    if sum(bits) > 1:
        raise ValueError("two link ones expose an unshielded incident face")
    collar = tuple((link[index], link[(index + 1) % 3]) for index in range(3))
    actual_opposite = {
        edge for face in source.semantic.faces if face.identifier in set(incident)
        for edge in face.directed_edges if center not in edge
    }
    if set(collar) != actual_opposite:
        raise ValueError("the matcher did not expose the literal full collar")
    complement = tuple(
        face.identifier for face in source.semantic.faces
        if face.identifier not in set(incident)
    )
    provisional = IndependentMatch(
        center, incident, link, collar, bits, complement,
        _sha256(_topology_payload(source.semantic)),
        _sha256(_complement_payload(source.semantic, center, incident)),
        False, False, "",
    )
    return _seal(provisional)


def _relabel(
    source: am.Macroball, center: int, label: am.AtomicLabel, name: str,
) -> am.Macroball:
    vertices = tuple(
        am.SemanticVertex(vertex.identifier,
                          label if vertex.identifier == center else vertex.label)
        for vertex in source.semantic.vertices
    )
    return am.canonical_macroball(am.SemanticSphere(
        vertices, source.semantic.faces, name,
    ))


def independent_apply(
    source: am.Macroball, center: int, direction: ReviewDirection,
) -> tuple[am.Macroball, IndependentMatch]:
    match = independent_match(source, center, direction)
    target_label = (am.AtomicLabel.one() if direction is ReviewDirection.FORWARD
                    else am.AtomicLabel.zero())
    target = _relabel(source, center, target_label,
                      source.semantic.name + "/independent-review-target")
    return target, match


def _match_replays(
    value: object, source: am.Macroball, center: int, direction: ReviewDirection,
) -> bool:
    try:
        return (
            type(value) is IndependentMatch
            and _seal_valid(value, IndependentMatch)
            and value == independent_match(source, center, direction)
        )
    except (TypeError, ValueError, AssertionError):
        return False


def _decorate_exterior(
    source: am.Macroball, protected: set[int], seed: int,
) -> am.Macroball:
    exterior = tuple(sorted(set(source.semantic.label_map) - protected))
    labels: dict[int, am.AtomicLabel] = {}
    for index, vertex in enumerate(exterior):
        mode = (index + seed) % 3
        labels[vertex] = (
            am.AtomicLabel.atom(seed + index)
            if mode == 0 else
            am.AtomicLabel.neg_one()
            if mode == 1 else
            am.AtomicLabel.one()
        )
    vertices = tuple(
        am.SemanticVertex(vertex.identifier,
                          labels.get(vertex.identifier, vertex.label))
        for vertex in source.semantic.vertices
    )
    return am.canonical_macroball(am.SemanticSphere(
        vertices, source.semantic.faces, source.semantic.name + "/decorated",
    ))


def _sparse_reindex(
    source: am.Macroball, center: int,
) -> tuple[am.Macroball, int]:
    vertex_map = {
        vertex.identifier: 101 + 11 * index
        for index, vertex in enumerate(source.semantic.vertices)
    }
    face_map = {
        face.identifier: 503 + 17 * index
        for index, face in enumerate(source.semantic.faces)
    }
    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(vertex_map[vertex.identifier], vertex.label)
              for vertex in source.semantic.vertices),
        tuple(am.SemanticFace(face_map[face.identifier],
                              tuple(vertex_map[value] for value in face.cycle))
              for face in source.semantic.faces),
        source.semantic.name + "/sparse",
    )
    return am.canonical_macroball(sphere), vertex_map[center]


def _fixture(
    equator_size: int, neighbor_weight: int, sparse: bool,
) -> tuple[am.Macroball, int]:
    if neighbor_weight not in (0, 1):
        raise ValueError("the review fixture admits only A or B link weight")
    base = vk.all_zero_bipyramid_macroball(equator_size)
    face_identifier = min(base.semantic.face_map)
    face = base.semantic.face_map[face_identifier]
    context = _decorate_exterior(base, set(face.cycle), equator_size)
    fresh_vertex = max(context.semantic.label_map) + 3
    first_face = max(context.semantic.face_map) + 5
    z13 = cz.instantiate_z13(
        context, face_identifier,
        new_vertex_identifier=fresh_vertex,
        new_face_identifiers=(first_face, first_face + 4),
    )
    source = z13.target.rebuild()
    center = fresh_vertex
    link, _ = _directed_link(source.semantic, center)
    if neighbor_weight == 1:
        source = _relabel(
            source, link[(equator_size + 1) % 3], am.AtomicLabel.one(),
            source.semantic.name + "/one-link",
        )
    if sparse:
        source, center = _sparse_reindex(source, center)
    return source, center


def _case(equator_size: int, neighbor_weight: int, sparse: bool) -> ReviewCase:
    source, center = _fixture(equator_size, neighbor_weight, sparse)
    target, match = independent_apply(source, center, ReviewDirection.FORWARD)
    inverse, _ = independent_apply(target, center, ReviewDirection.REVERSE)
    source_fibre = bf.canonical_fibre_carrier(source)
    target_fibre = bf.canonical_fibre_carrier(target)
    before = {row[0]: row[1:] for row in source_fibre.current.decorations.semantic_labels}
    after = {row[0]: row[1:] for row in target_fibre.current.decorations.semantic_labels}
    changed = tuple(code for code in before if before[code] != after[code])
    exterior_nonbinary = sum(
        vertex.label.kind not in (am.LabelKind.ZERO, am.LabelKind.ONE)
        for vertex in source.semantic.vertices
        if vertex.identifier not in set(match.link_cycle) | {center}
    )
    provisional = ReviewCase(
        f"review/n{equator_size}/w{neighbor_weight}/sparse-{str(sparse).lower()}",
        equator_size, neighbor_weight, sparse,
        source.canonical_digest(), target.canonical_digest(), match,
        sp.srepr(sp.expand(am.phi_semantic(source))),
        sp.srepr(sp.expand(am.phi_semantic(target))),
        source_fibre.carrier.digest,
        source_fibre.carrier == target_fibre.carrier,
        source_fibre.current.oriented_tetrahedra
            == target_fibre.current.oriented_tetrahedra,
        source_fibre.current.boundary_chain == target_fibre.current.boundary_chain,
        len(changed),
        inverse.semantic.vertices == source.semantic.vertices
            and inverse.semantic.faces == source.semantic.faces,
        exterior_nonbinary,
        "",
    )
    return _seal(provisional)


_CASE_SPECS = tuple(
    (size, weight, (size + weight) % 2 == 0)
    for size in (3, 4, 5, 6, 8, 11)
    for weight in (0, 1)
)


def _case_valid(row: ReviewCase) -> bool:
    if not _seal_valid(row, ReviewCase) or not _seal_valid(row.match, IndependentMatch):
        return False
    expected = _case(row.equator_size, row.neighbor_weight, row.sparse_reindex)
    return (
        row == expected
        and row.match.neighbor_bits.count(1) == row.neighbor_weight
        and len(row.match.full_collar) == len(set(row.match.full_collar)) == 3
        and row.source_phi_srepr == row.target_phi_srepr
        and row.carrier_equal and row.oriented_tetrahedra_equal
        and row.boundary_chain_equal and row.changed_decoration_count == 1
        and row.exact_inverse and row.nonbinary_exterior_vertices >= 1
        and not row.match.uses_requested_target and not row.match.uses_phi_oracle
    )


def _negative_controls() -> tuple[tuple[str, bool], ...]:
    source, center = _fixture(5, 0, False)
    valid = independent_match(source, center, ReviewDirection.FORWARD)
    link = valid.link_cycle

    two_one = _relabel(source, link[0], am.AtomicLabel.one(), "attack/two-one-a")
    two_one = _relabel(two_one, link[1], am.AtomicLabel.one(), "attack/two-one-b")
    nonbinary = _relabel(source, link[0], am.AtomicLabel.atom(99), "attack/nonbinary")
    wrong_center = _relabel(source, center, am.AtomicLabel.one(), "attack/wrong-center")
    degree_five = vk.all_zero_bipyramid_macroball(5)

    def rejected(call: Callable[[], object]) -> bool:
        try:
            call()
        except (TypeError, ValueError, AssertionError):
            return True
        return False

    valid_case = _case(5, 0, False)
    incomplete = replace(
        valid_case.match,
        full_collar=valid_case.match.full_collar[:2],
        digest="",
    )
    incomplete = replace(incomplete, digest=_sha256(incomplete))
    reversed_collar = replace(
        valid_case.match,
        full_collar=tuple((right, left)
                          for left, right in valid_case.match.full_collar),
        digest="",
    )
    reversed_collar = replace(reversed_collar, digest=_sha256(reversed_collar))
    forged_complement = replace(
        valid_case.match,
        complement_face_ids=valid_case.match.complement_face_ids[:-1],
        digest="",
    )
    forged_complement = replace(forged_complement, digest=_sha256(forged_complement))

    return (
        ("two link ones", rejected(lambda: independent_match(
            two_one, center, ReviewDirection.FORWARD))),
        ("nonbinary link", rejected(lambda: independent_match(
            nonbinary, center, ReviewDirection.FORWARD))),
        ("wrong directional center label", rejected(lambda: independent_match(
            wrong_center, center, ReviewDirection.FORWARD))),
        ("degree-five impersonation", rejected(lambda: independent_match(
            degree_five, 0, ReviewDirection.FORWARD))),
        ("incomplete collar transcript", not _match_replays(
            incomplete, source, center, ReviewDirection.FORWARD)),
        ("orientation-reversed collar transcript", not _match_replays(
            reversed_collar, source, center, ReviewDirection.FORWARD)),
        ("truncated complement transcript", not _match_replays(
            forged_complement, source, center, ReviewDirection.FORWARD)),
    )


@lru_cache(maxsize=1)
def build_independent_review() -> IndependentReviewReport:
    cases = tuple(_case(*spec) for spec in _CASE_SPECS)
    controls = _negative_controls()
    provisional = IndependentReviewReport(
        REVIEW_IDENTIFIER,
        "standalone star/link/relabel/carrier implementation; no import of the production Work-134 module",
        _CASE_SPECS,
        cases,
        tuple(name for name, _ in controls),
        all(value for _, value in controls),
        all(len(row.match.full_collar) == 3 for row in cases),
        len({row.equator_size for row in cases}) == 6
            and all(row.nonbinary_exterior_vertices >= 1 for row in cases),
        "promote only with the separate generic Lean theorem and exact v4 digest guard",
        "",
    )
    return _seal(provisional)


def verify_independent_review(
    report: object, *, enforce_release_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        type(report) is IndependentReviewReport
        and _seal_valid(report, IndependentReviewReport)
        and report == build_independent_review()
        and report.identifier == REVIEW_IDENTIFIER
        and report.case_specs == _CASE_SPECS
        and len(report.cases) == 12
        and all(_case_valid(row) for row in report.cases)
        and len(report.negative_controls) == 7
        and report.all_negative_controls_rejected
        and report.full_collar_every_case
        and report.arbitrary_exterior_panel
        and (
            not enforce_release_digest
            or report.digest == EXPECTED_REVIEW_DIGEST
        )
    ))


def self_check() -> bool:
    return verify_independent_review(build_independent_review())
