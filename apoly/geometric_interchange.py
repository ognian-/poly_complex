"""Exact geometric square census for the frozen Work-85 ``G_total``.

The final horizontal move family is empty.  Horizontal/horizontal and
vertical/horizontal critical families are therefore *proved vacuous* and are
retained as explicit rows rather than silently omitted.  The vertical family
is not vacuous: one genuine commuting pair of guarded ``2 -> 3`` occurrences
is retained with four certified carrier corners and both forward and reverse
paths.  It is a regression witness, not an occurrence-completeness theorem for
all vertical criticals.

The two frozen structural equations do provide two exact inverse round-trip
boundaries in the finite ground regression category.  No filler is inferred
from either equal endpoint.  A map from ``P_AC`` is unavailable because no
typed object/generator map or naturality squares have been constructed.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import inspect
from pathlib import Path

from . import ac_equation_proofs as pac
from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import geometric_polygraph as gp
from . import kernel_gadgets as gadgets


FROZEN_WORK85_SOURCE_SHA256 = (
    "43e19591dd7bb1b8c01453fbeacac5044ee76245be1e0b3db592acb361f94614"
)
FROZEN_BOUNDARY_FIBRATION_SHA256 = (
    "d87399f546b97ddcbf5763616ad3fadb23104e9cea67fb8298f44a3449451942"
)
FROZEN_GEOMETRIC_POLYGRAPH_SHA256 = (
    "b6c0078949cd61b503c662874822cccb10e9de3749922e88910453d98a4c91d2"
)


def _digest(payload: object) -> str:
    return hashlib.sha256(repr(payload).encode("utf-8")).hexdigest()


def _module_digest(module: object) -> str:
    source = inspect.getsourcefile(module)
    if source is None:
        raise ValueError("a frozen module needs a source file")
    return hashlib.sha256(Path(source).read_bytes()).hexdigest()


class GeometricFamily(str, Enum):
    VERTICAL_VERTICAL = "vertical/vertical"
    HORIZONTAL_HORIZONTAL = "horizontal/horizontal"
    VERTICAL_HORIZONTAL = "M_v/M_h"
    STRUCTURAL_MOVE = "structural-equation/move"
    PEIFFER = "Peiffer/interchange"
    EQUATION_COHERENCE = "equation-coherence"


class GeometricCompleteness(str, Enum):
    EXACT_VACUOUS = "exact-vacuous"
    EXACT_GROUND_REGISTRY = "exact-ground-registry"
    BOUNDED_WITNESS_ONLY = "bounded-witness-only"
    NOT_ESTABLISHED = "not-established"


@dataclass(frozen=True, slots=True)
class VerticalSquareRoute:
    first: bf.VerticalMoveOccurrence
    second: bf.VerticalMoveOccurrence
    forward: bf.VerticalPathCertificate
    reverse: tuple[bf.VerticalMoveOccurrence, ...]
    route_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-vertical-square-route-v1", self.first.kind.value,
            self.first.site, self.first.inverse_site, self.first.source.digest,
            self.first.target.digest, self.second.kind.value, self.second.site,
            self.second.inverse_site, self.second.target.digest,
            tuple((row.kind.value, row.site, row.inverse_site,
                   row.source.digest, row.target.digest) for row in self.reverse),
        )

    def verifies(self) -> bool:
        if (
            not self.first.verifies() or not self.second.verifies()
            or self.first.target != self.second.source
            or not self.forward.verifies()
            or self.forward.occurrences != (self.first, self.second)
            or self.forward.start.current != self.first.source
            or self.forward.terminal.current != self.second.target
            or len(self.reverse) != 2
            or any(not row.verifies() for row in self.reverse)
            or self.reverse[0] != self.second.inverse()
            or self.reverse[1] != self.first.inverse()
            or self.reverse[0].source != self.second.target
            or self.reverse[0].target != self.reverse[1].source
            or self.reverse[1].target != self.first.source
        ):
            return False
        return self.route_digest == _digest(self.canonical_payload)


def _vertical_route(
    start: bf.CertifiedFibreCarrier,
    first: bf.VerticalMoveOccurrence,
    second: bf.VerticalMoveOccurrence,
) -> VerticalSquareRoute:
    forward = bf.certify_vertical_path(start, (first, second))
    reverse = (second.inverse(), first.inverse())
    provisional = VerticalSquareRoute(first, second, forward, reverse, "")
    result = VerticalSquareRoute(
        provisional.first, provisional.second, provisional.forward,
        provisional.reverse, _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("vertical square route failed replay")
    return result


@dataclass(frozen=True, slots=True)
class VerticalPeifferSquare:
    identifier: str
    presentation_digest: str
    source: bf.CertifiedFibreCarrier
    left_corner: bf.CertifiedFibreCarrier
    right_corner: bf.CertifiedFibreCarrier
    target: bf.FibreState
    left_route: VerticalSquareRoute
    right_route: VerticalSquareRoute
    occurrence_contexts: tuple[tuple[str, tuple[int, ...], tuple[int, ...], str], ...]
    substitutions: tuple[object, ...]
    carrier_certificates: tuple[bf.CertifiedFibreCarrier, ...]
    filler: None
    occurrence_complete: bool
    square_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-geometric-VV-Peiffer-square-v1", self.identifier,
            self.presentation_digest, self.source.current.digest,
            self.left_corner.current.digest, self.right_corner.current.digest,
            self.target.digest, self.left_route.route_digest,
            self.right_route.route_digest, self.occurrence_contexts,
            self.substitutions,
            tuple(row.current.digest for row in self.carrier_certificates),
            self.filler, self.occurrence_complete,
        )

    def verifies(self) -> bool:
        occurrences = (
            self.left_route.first, self.left_route.second,
            self.right_route.first, self.right_route.second,
        )
        expected_contexts = tuple(
            (row.kind.value, row.site, row.inverse_site, row.guard.digest)
            for row in occurrences
        )
        if (
            self.occurrence_contexts != expected_contexts
            or self.substitutions != ()
            or self.filler is not None
            or self.occurrence_complete is not False
            or self.square_digest != _digest(self.canonical_payload)
        ):
            return False
        total = gadgets.build_total_move_presentation()
        return (
            total.verifies() and self.presentation_digest == total.total_digest
            and self.presentation_digest
            == "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8"
            and self.source.verifies() and self.left_corner.verifies()
            and self.right_corner.verifies() and self.target.verifies()
            and self.left_route.verifies() and self.right_route.verifies()
            and self.left_route.first.source == self.source.current
            and self.right_route.first.source == self.source.current
            and self.left_corner.current == self.left_route.first.target
            and self.right_corner.current == self.right_route.first.target
            and self.left_route.second.target == self.target
            and self.right_route.second.target == self.target
            and self.left_route.first.kind is bf.VerticalMoveKind.TWO_THREE
            and self.left_route.second.kind is bf.VerticalMoveKind.TWO_THREE
            and self.right_route.first.kind is bf.VerticalMoveKind.TWO_THREE
            and self.right_route.second.kind is bf.VerticalMoveKind.TWO_THREE
            and self.carrier_certificates == (
                self.source, self.left_corner, self.right_corner,
                self.left_route.forward.terminal,
            )
            and all(row.verifies() for row in self.carrier_certificates)
        )


def _tetrahedral_semantic_sphere() -> am.SemanticSphere:
    one = am.AtomicLabel.one()
    return am.SemanticSphere(
        tuple(am.SemanticVertex(index, one) for index in range(4)),
        (
            am.SemanticFace(0, (1, 2, 3)),
            am.SemanticFace(1, (0, 3, 2)),
            am.SemanticFace(2, (0, 1, 3)),
            am.SemanticFace(3, (0, 2, 1)),
        ),
        "Work93-VV-Peiffer-source",
    )


@lru_cache(maxsize=1)
def vertical_peiffer_square() -> VerticalPeifferSquare:
    total = gadgets.build_total_move_presentation()
    source = bf.canonical_fibre_carrier(_tetrahedral_semantic_sphere())
    candidates = tuple(
        row for row in bf.vertical_neighbors(source.current)
        if row.kind is bf.VerticalMoveKind.TWO_THREE
    )
    selected = None
    for left_index, first_left in enumerate(candidates):
        for first_right in candidates[left_index + 1:]:
            try:
                second_left = bf.vertical_occurrence(
                    first_left.target, first_right.kind,
                    first_right.site, first_right.inverse_site,
                )
                second_right = bf.vertical_occurrence(
                    first_right.target, first_left.kind,
                    first_left.site, first_left.inverse_site,
                )
            except (TypeError, ValueError):
                continue
            if second_left.target == second_right.target:
                selected = (first_left, second_left, first_right, second_right)
                break
        if selected is not None:
            break
    if selected is None:
        raise ArithmeticError("the frozen certified carrier lost its commuting 2-3 pair")
    first_left, second_left, first_right, second_right = selected
    left_route = _vertical_route(source, first_left, second_left)
    right_route = _vertical_route(source, first_right, second_right)
    left_corner = bf.transport_vertical(source, first_left)
    right_corner = bf.transport_vertical(source, first_right)
    contexts = tuple(
        (row.kind.value, row.site, row.inverse_site, row.guard.digest)
        for row in (first_left, second_left, first_right, second_right)
    )
    provisional = VerticalPeifferSquare(
        "Gtotal.VV.2-3-sibling-regression", total.total_digest,
        source, left_corner, right_corner, second_left.target,
        left_route, right_route, contexts, (),
        (source, left_corner, right_corner, left_route.forward.terminal),
        None, False, "",
    )
    result = VerticalPeifferSquare(
        provisional.identifier, provisional.presentation_digest,
        provisional.source, provisional.left_corner, provisional.right_corner,
        provisional.target, provisional.left_route, provisional.right_route,
        provisional.occurrence_contexts, provisional.substitutions,
        provisional.carrier_certificates, provisional.filler,
        provisional.occurrence_complete, _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("geometric vertical Peiffer square failed replay")
    return result


@dataclass(frozen=True, slots=True)
class StructuralRoundTripBoundary:
    identifier: str
    presentation_digest: str
    source: gp.GroundSemanticPatch
    round_trip: gp.GeometricPath
    identity: gp.GeometricPath
    generator_ids: tuple[str, ...]
    filler: None
    boundary_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-Egeom-roundtrip-boundary-v1", self.identifier,
            self.presentation_digest, self.source, self.generator_ids,
            tuple(row.identifier for row in self.round_trip.steps),
            len(self.identity.steps), self.filler,
        )

    def verifies(self) -> bool:
        total = gadgets.build_total_move_presentation()
        category = total.g_total.regression_category
        if category is None:
            return False
        return (
            self.presentation_digest == total.horizontal.candidate_digest
            and self.round_trip.verifies(category.generating_one_cells)
            and self.identity.verifies(category.generating_one_cells)
            and self.round_trip.source == self.source == self.identity.source
            and self.round_trip.target == self.source == self.identity.target
            and self.generator_ids
            == tuple(row.identifier for row in self.round_trip.steps)
            and len(self.round_trip.steps) == 2 and not self.identity.steps
            and self.filler is None
            and self.boundary_digest == _digest(self.canonical_payload)
            and self in structural_roundtrip_boundaries()
        )


@lru_cache(maxsize=1)
def structural_roundtrip_boundaries() -> tuple[StructuralRoundTripBoundary, ...]:
    total = gadgets.build_total_move_presentation()
    category = total.g_total.regression_category
    if category is None:
        raise AssertionError("frozen finite computad lost its regression category")
    generators = category.generating_one_cells
    rows = []
    for first in generators:
        matching = tuple(
            second for second in generators
            if first.target_object == second.source_object
            and second.target_object == first.source_object
        )
        if len(matching) != 1:
            raise ArithmeticError("E_geom registry does not have one literal inverse")
        second = matching[0]
        first_path = gp.GeometricPath.generator(first)
        second_path = gp.GeometricPath.generator(second)
        round_trip = first_path.then(second_path)
        identity = gp.GeometricPath.identity(first.presentation_digest, first.source_object)
        provisional = StructuralRoundTripBoundary(
            f"Egeom.roundtrip.{first.identifier}", first.presentation_digest,
            first.source_object, round_trip, identity,
            (first.identifier, second.identifier), None, "",
        )
        rows.append(StructuralRoundTripBoundary(
            provisional.identifier, provisional.presentation_digest,
            provisional.source, provisional.round_trip, provisional.identity,
            provisional.generator_ids, provisional.filler,
            _digest(provisional.canonical_payload),
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class GeometricFamilyCensus:
    family: GeometricFamily
    schema_pair_count: int
    constructed_boundary_count: int
    filler_count: int
    completeness: GeometricCompleteness
    vacuous: bool
    exact_scope: str
    residual: str

    def verifies(self) -> bool:
        return (
            type(self.schema_pair_count) is int and self.schema_pair_count >= 0
            and type(self.constructed_boundary_count) is int
            and self.constructed_boundary_count >= 0
            and type(self.filler_count) is int and self.filler_count >= 0
            and type(self.completeness) is GeometricCompleteness
            and type(self.vacuous) is bool
            and bool(self.exact_scope) and bool(self.residual)
            and (not self.vacuous or (
                self.schema_pair_count == 0
                and self.constructed_boundary_count == 0
                and self.completeness is GeometricCompleteness.EXACT_VACUOUS
            ))
        )


def geometric_family_census() -> tuple[GeometricFamilyCensus, ...]:
    return (
        GeometricFamilyCensus(
            GeometricFamily.VERTICAL_VERTICAL, 16, 1, 0,
            GeometricCompleteness.BOUNDED_WITNESS_ONLY, False,
            "one exact certified commuting 2->3/2->3 occurrence pair",
            "all overlapping M_v schema occurrences remain unclassified",
        ),
        GeometricFamilyCensus(
            GeometricFamily.HORIZONTAL_HORIZONTAL, 0, 0, 0,
            GeometricCompleteness.EXACT_VACUOUS, True,
            "the frozen Work-85 M_h manifest is literally empty",
            "vacuity says nothing about revised collared horizontal schemas",
        ),
        GeometricFamilyCensus(
            GeometricFamily.VERTICAL_HORIZONTAL, 0, 0, 0,
            GeometricCompleteness.EXACT_VACUOUS, True,
            "M_v has four schemas and the frozen M_h has zero schemas",
            "no M_v/revised-M_h conclusion",
        ),
        GeometricFamilyCensus(
            GeometricFamily.STRUCTURAL_MOVE, 8, 0, 0,
            GeometricCompleteness.NOT_ESTABLISHED, False,
            "four M_v schemas paired with two ground E_geom generators",
            "the frozen APIs have no typed action of ground semantic reindexings on carrier occurrences",
        ),
        GeometricFamilyCensus(
            GeometricFamily.PEIFFER, 16, 1, 0,
            GeometricCompleteness.BOUNDED_WITNESS_ONLY, False,
            "the same exact certified VV commuting fixture",
            "no schematic all-context Peiffer classification",
        ),
        GeometricFamilyCensus(
            GeometricFamily.EQUATION_COHERENCE, 2, 2, 0,
            GeometricCompleteness.EXACT_GROUND_REGISTRY, False,
            "both composable inverse roundtrips in the exact two-generator ground E_geom registry",
            "roundtrip boundaries have no attached equation-coherence fillers",
        ),
    )


@dataclass(frozen=True, slots=True)
class PACGeometricComparison:
    pac_presentation_digest: str
    geometric_presentation_digest: str
    object_map: tuple[tuple[str, str], ...]
    generator_map: tuple[tuple[str, str], ...]
    naturality_squares: tuple[str, ...]
    complete: bool
    transfer_claim: bool
    disposition: str
    missing_requirements: tuple[str, ...]
    comparison_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-PAC-to-Gtotal-comparison-v1", self.pac_presentation_digest,
            self.geometric_presentation_digest, self.object_map,
            self.generator_map, self.naturality_squares, self.complete,
            self.transfer_claim, self.disposition, self.missing_requirements,
        )

    def verifies(self) -> bool:
        if (
            self.object_map != () or self.generator_map != ()
            or self.naturality_squares != ()
            or self.complete is not False or self.transfer_claim is not False
            or self.disposition != "unavailable-no-typed-generator-map"
            or self.missing_requirements != (
                "a typed object map from raw arithmetic terms to certified geometric objects",
                "images of all R, E, and S generators in G_total",
                "naturality squares for every mapped generator",
            )
            or self.comparison_digest != _digest(self.canonical_payload)
        ):
            return False
        p = pac.build_pac_presentation()
        g = gadgets.build_total_move_presentation()
        return (
            self.pac_presentation_digest == p.presentation_digest
            and self.geometric_presentation_digest == g.total_digest
            and self.object_map == () and self.generator_map == ()
            and self.naturality_squares == ()
            and self.complete is False and self.transfer_claim is False
            and self.disposition == "unavailable-no-typed-generator-map"
            and self.missing_requirements == (
                "a typed object map from raw arithmetic terms to certified geometric objects",
                "images of all R, E, and S generators in G_total",
                "naturality squares for every mapped generator",
            )
            and self.comparison_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def pac_geometric_comparison() -> PACGeometricComparison:
    p = pac.build_pac_presentation()
    g = gadgets.build_total_move_presentation()
    provisional = PACGeometricComparison(
        p.presentation_digest, g.total_digest, (), (), (), False, False,
        "unavailable-no-typed-generator-map",
        (
            "a typed object map from raw arithmetic terms to certified geometric objects",
            "images of all R, E, and S generators in G_total",
            "naturality squares for every mapped generator",
        ),
        "",
    )
    result = PACGeometricComparison(
        provisional.pac_presentation_digest,
        provisional.geometric_presentation_digest, provisional.object_map,
        provisional.generator_map, provisional.naturality_squares,
        provisional.complete, provisional.transfer_claim,
        provisional.disposition, provisional.missing_requirements,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("P_AC/G_total comparison failed exact replay")
    return result


@dataclass(frozen=True, slots=True)
class GeometricSquareAtlas:
    total_presentation_digest: str
    mh_digest: str
    mh_schema_count: int
    mv_digest: str
    mv_schema_count: int
    egeom_ids: tuple[str, ...]
    work85_source_sha256: str
    boundary_fibration_sha256: str
    geometric_polygraph_sha256: str
    vv_peiffer: tuple[VerticalPeifferSquare, ...]
    equation_boundaries: tuple[StructuralRoundTripBoundary, ...]
    census: tuple[GeometricFamilyCensus, ...]
    pac_comparison: PACGeometricComparison
    coherence_claim: bool
    fdt_claim: bool
    atlas_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work93-geometric-square-atlas-v1",
            self.total_presentation_digest, self.mh_digest,
            self.mh_schema_count, self.mv_digest, self.mv_schema_count,
            self.egeom_ids, self.work85_source_sha256,
            self.boundary_fibration_sha256, self.geometric_polygraph_sha256,
            tuple(row.square_digest for row in self.vv_peiffer),
            tuple(row.boundary_digest for row in self.equation_boundaries),
            self.census, self.pac_comparison.comparison_digest,
            self.coherence_claim, self.fdt_claim,
        )

    def verifies(self) -> bool:
        total = gadgets.build_total_move_presentation()
        if (
            self.total_presentation_digest != total.total_digest
            or self.mh_digest != total.horizontal.mh_digest
            or self.mh_schema_count != len(total.horizontal.selected_schemas)
            or self.mh_schema_count != 0
            or self.mv_digest != bf.M_V_DIGEST
            or self.mv_schema_count != len(total.g_total.vertical_schema_generators)
            or self.mv_schema_count != 4
            or self.egeom_ids
            != tuple(row.identifier for row in total.structural_theory.equations)
            or len(self.egeom_ids) != 2
            or self.work85_source_sha256 != FROZEN_WORK85_SOURCE_SHA256
            or self.boundary_fibration_sha256 != FROZEN_BOUNDARY_FIBRATION_SHA256
            or self.geometric_polygraph_sha256 != FROZEN_GEOMETRIC_POLYGRAPH_SHA256
            or self.vv_peiffer != (vertical_peiffer_square(),)
            or self.equation_boundaries != structural_roundtrip_boundaries()
            or len(self.equation_boundaries) != 2
            or self.census != geometric_family_census()
            or self.pac_comparison != pac_geometric_comparison()
            or self.coherence_claim is not False or self.fdt_claim is not False
            or self.atlas_digest != _digest(self.canonical_payload)
        ):
            return False
        return (
            total.verifies()
            and _module_digest(gadgets) == self.work85_source_sha256
            and _module_digest(bf) == self.boundary_fibration_sha256
            and _module_digest(gp) == self.geometric_polygraph_sha256
            and all(row.verifies() for row in self.vv_peiffer)
            and all(row.verifies() for row in self.equation_boundaries)
            and all(row.verifies() for row in self.census)
            and self.pac_comparison.verifies()
        )


@lru_cache(maxsize=1)
def build_geometric_square_atlas() -> GeometricSquareAtlas:
    total = gadgets.build_total_move_presentation()
    provisional = GeometricSquareAtlas(
        total.total_digest, total.horizontal.mh_digest,
        len(total.horizontal.selected_schemas), bf.M_V_DIGEST,
        len(total.g_total.vertical_schema_generators),
        tuple(row.identifier for row in total.structural_theory.equations),
        _module_digest(gadgets), _module_digest(bf), _module_digest(gp),
        (vertical_peiffer_square(),), structural_roundtrip_boundaries(),
        geometric_family_census(), pac_geometric_comparison(),
        False, False, "",
    )
    result = GeometricSquareAtlas(
        provisional.total_presentation_digest, provisional.mh_digest,
        provisional.mh_schema_count, provisional.mv_digest,
        provisional.mv_schema_count, provisional.egeom_ids,
        provisional.work85_source_sha256,
        provisional.boundary_fibration_sha256,
        provisional.geometric_polygraph_sha256, provisional.vv_peiffer,
        provisional.equation_boundaries, provisional.census,
        provisional.pac_comparison, provisional.coherence_claim,
        provisional.fdt_claim, _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-93 geometric square atlas failed exact replay")
    return result


__all__ = [
    "FROZEN_WORK85_SOURCE_SHA256", "FROZEN_BOUNDARY_FIBRATION_SHA256",
    "FROZEN_GEOMETRIC_POLYGRAPH_SHA256", "GeometricFamily",
    "GeometricCompleteness", "VerticalSquareRoute",
    "VerticalPeifferSquare", "StructuralRoundTripBoundary",
    "GeometricFamilyCensus", "PACGeometricComparison",
    "GeometricSquareAtlas", "vertical_peiffer_square",
    "structural_roundtrip_boundaries", "geometric_family_census",
    "pac_geometric_comparison", "build_geometric_square_atlas",
]
