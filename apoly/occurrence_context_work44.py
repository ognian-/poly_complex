"""Honest Work-44 contexts for the neutral occurrence-fold complex.

The neutral ``copy4(x)`` fiber is not identified with the bounded rewrite
fiber ``X_x``.  This module retains two literal identity-tower subcomplexes,
the exact carrier mismatch, and only the augmentation cospan shared by both
carriers.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import hashlib
from pathlib import Path
from typing import Callable

from . import integral_chain as ic
from . import occurrence_fiber as occ
from . import operation_fold as of
from . import partition_forest as pf
from . import polygraph as pg


__all__ = [
    "TowerSubcomplex", "TowerIsomorphism", "DegreeMap", "ChainMapRecord",
    "AugmentationCospan",
    "Work44OccurrenceContext", "build_work44_occurrence_context",
    "work44_occurrence_context_valid",
]


WORK44_POLYGRAPH_SHA256 = "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475"
ADDITIVE_VERTICES = (0, 2, 10, 49)
ADDITIVE_EDGES = (0, 1, 2, 6, 7, 26)
ADDITIVE_CELLS = (0, 1, 2, 6)
MULTIPLICATIVE_VERTICES = (46, 47, 48, 49)
MULTIPLICATIVE_EDGES = (105, 106, 107, 108, 109, 110)
MULTIPLICATIVE_CELLS = (79, 80, 81, 82)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


@dataclass(frozen=True, slots=True)
class TowerSubcomplex:
    identifier: str
    vertex_ids: tuple[int, ...]
    edge_ids: tuple[int, ...]
    cell_ids: tuple[int, ...]
    vertex_terms: tuple[str, ...]
    edge_labels: tuple[str, ...]
    cell_boundaries: tuple[tuple[int, ...], ...]
    chain_ranks: tuple[int, ...]
    boundaries: tuple[ic.Matrix, ...]
    chain_certificate: ic.IntegralChainCertificate
    closure_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TowerIsomorphism:
    source_identifier: str
    target_identifier: str
    vertex_map: tuple[tuple[int, int], ...]
    edge_map: tuple[tuple[int, int], ...]
    cell_map: tuple[tuple[int, int], ...]
    comparison_layer: str
    cellular_isomorphism_checked: bool
    decorations_preserved: bool
    same_homology_as_p3: bool
    same_carrier_as_p3: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DegreeMap:
    degree: int
    source_rank: int
    target_rank: int
    matrix: ic.Matrix
    digest: str


@dataclass(frozen=True, slots=True)
class ChainMapRecord:
    identifier: str
    source_identifier: str
    target_identifier: str
    source_chain_ranks: tuple[int, ...]
    target_chain_ranks: tuple[int, ...]
    degree_maps: tuple[DegreeMap, ...]
    chain_intertwining_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AugmentationCospan:
    left_identifier: str
    apex_identifier: str
    right_identifier: str
    left_map: ChainMapRecord
    right_map: ChainMapRecord
    direct_cross_carrier_map: ChainMapRecord | None
    positive_degree_information_forgotten: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work44OccurrenceContext:
    identifier: str
    polygraph_sha256: str
    x_leaf_count_profile: tuple[tuple[int, int], ...]
    four_x_term_count: int
    full_chain_ranks: tuple[int, ...]
    full_boundary_ranks: tuple[int, ...]
    full_homology: tuple[tuple[int, tuple[int, ...]], ...]
    additive_tower: TowerSubcomplex
    multiplicative_tower: TowerSubcomplex
    tower_isomorphism: TowerIsomorphism
    p3_chain_ranks: tuple[int, ...]
    p4_chain_ranks: tuple[int, ...]
    p4_h2_torsion: tuple[int, ...]
    integral_chain_equivalence_with_p4: bool
    cospan: AugmentationCospan
    retained_nonclaims: tuple[str, ...]
    digest: str


def _source_hash() -> str:
    path = Path(pg.__file__).resolve()
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _tower(
    identifier: str, fiber: pg.EvaluationFiber,
    cells: tuple[pg.RewriteTwoCell, ...], vertex_ids: tuple[int, ...],
    edge_ids: tuple[int, ...], cell_ids: tuple[int, ...],
) -> TowerSubcomplex:
    vertex_index = {item: index for index, item in enumerate(vertex_ids)}
    edge_index = {item: index for index, item in enumerate(edge_ids)}
    d1 = [[0] * len(edge_ids) for _ in vertex_ids]
    closure = True
    for column, edge_id in enumerate(edge_ids):
        edge = fiber.edges[edge_id]
        closure = closure and edge.source in vertex_index and edge.target in vertex_index
        d1[vertex_index[edge.source]][column] -= 1
        d1[vertex_index[edge.target]][column] += 1
    d2 = [[0] * len(cell_ids) for _ in edge_ids]
    local_boundaries = []
    for column, cell_id in enumerate(cell_ids):
        boundary = cells[cell_id].boundary
        local = []
        for signed in boundary:
            edge_id = abs(signed) - 1
            closure = closure and edge_id in edge_index
            local_id = edge_index[edge_id]
            coefficient = 1 if signed > 0 else -1
            d2[local_id][column] += coefficient
            local.append(coefficient * (local_id + 1))
        local_boundaries.append(tuple(local))
    boundaries = (
        tuple(tuple(row) for row in d1),
        tuple(tuple(row) for row in d2),
    )
    certificate = ic.build_integral_chain_certificate(
        identifier, (len(vertex_ids), len(edge_ids), len(cell_ids)), boundaries,
    )
    return of._seal(TowerSubcomplex(
        identifier, vertex_ids, edge_ids, cell_ids,
        tuple(pg.pretty(fiber.vertices[item]) for item in vertex_ids),
        tuple(fiber.edges[item].redex.label for item in edge_ids),
        tuple(local_boundaries), (len(vertex_ids), len(edge_ids), len(cell_ids)),
        boundaries, certificate, bool(closure), "",
    ))


def _tower_iso(source: TowerSubcomplex, target: TowerSubcomplex) -> TowerIsomorphism:
    cellular = (
        source.chain_ranks == target.chain_ranks
        and source.boundaries == target.boundaries
        and source.cell_boundaries == target.cell_boundaries
        and source.closure_checked and target.closure_checked
    )
    p3 = pf.partition_forest_complex(3)
    source_h = source.chain_certificate.homology
    same_homology = (
        tuple((row.free_rank, row.torsion) for row in source_h)
        == tuple((row.free_rank, row.torsion) for row in p3.chain_certificate.homology)
    )
    return of._seal(TowerIsomorphism(
        source.identifier, target.identifier,
        tuple(zip(source.vertex_ids, target.vertex_ids, strict=True)),
        tuple(zip(source.edge_ids, target.edge_ids, strict=True)),
        tuple(zip(source.cell_ids, target.cell_ids, strict=True)),
        "underlying-undecorated-cellular-complex", bool(cellular), False,
        bool(same_homology), source.chain_ranks == p3.chain_ranks, "",
    ))


def _x_leaf_count(term: pg.Term) -> int:
    if term[0] == "var":
        return int(term[1] == "x")
    if term[0] == "const":
        return 0
    return sum(_x_leaf_count(child) for child in pg.children(term))


def _augmentation_cospan(
    p4: occ.OccurrenceFoldComplex, fiber: pg.EvaluationFiber,
    cells: tuple[pg.RewriteTwoCell, ...],
) -> AugmentationCospan:
    left_checked = all(
        sum(p4.boundaries[0][row][column]
            for row in range(p4.chain_ranks[0])) == 0
        for column in range(p4.chain_ranks[1])
    )
    d1, d2 = pg.chain_matrices(fiber, cells)
    right_checked = all(sum(int(d1[row, column]) for row in range(d1.nrows())) == 0
                        for column in range(d1.ncols())) and d1 * d2 == 0
    apex = "semantic-point/x"
    right_identifier = "work44/native-X_x"
    right_ranks = (len(fiber.vertices), len(fiber.edges), len(cells))

    def augmentation(
        identifier: str, source_identifier: str, ranks: tuple[int, ...], checked: bool,
    ) -> ChainMapRecord:
        degree_maps = tuple(of._seal(DegreeMap(
            degree, rank, 1 if degree == 0 else 0,
            (tuple(1 for _ in range(rank)),) if degree == 0 else (), "",
        )) for degree, rank in enumerate(ranks))
        return of._seal(ChainMapRecord(
            identifier, source_identifier, apex, ranks,
            (1,) + (0,) * (len(ranks) - 1), degree_maps, bool(checked), "",
        ))

    return of._seal(AugmentationCospan(
        p4.identifier, apex, right_identifier,
        augmentation("augmentation/copy4-to-x", p4.identifier,
                     p4.chain_ranks, left_checked),
        augmentation("augmentation/work44-to-x", right_identifier,
                     right_ranks, right_checked),
        None, True, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work44OccurrenceContext:
    if _source_hash() != WORK44_POLYGRAPH_SHA256:
        raise AssertionError("the pinned Work44 polygraph source changed")
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("the frozen bounded Work44 fiber gained an unresolved branch")
    additive = _tower(
        "work44/additive-zero-identity-tower", fiber, cells,
        ADDITIVE_VERTICES, ADDITIVE_EDGES, ADDITIVE_CELLS,
    )
    multiplicative = _tower(
        "work44/multiplicative-one-identity-tower", fiber, cells,
        MULTIPLICATIVE_VERTICES, MULTIPLICATIVE_EDGES, MULTIPLICATIVE_CELLS,
    )
    full = pg.integral_homology(fiber, cells)
    p3 = pf.partition_forest_complex(3)
    p4 = occ.occurrence_fold_complex(4)
    counts: dict[int, int] = {}
    for term in fiber.vertices:
        count = _x_leaf_count(term)
        counts[count] = counts.get(count, 0) + 1
    full_homology = (
        (int(full["H0_free_rank"]), ()),
        (int(full["H1_free_rank"]), tuple(full["H1_torsion"])),
        (int(full["H2_free_rank"]), ()),
    )
    result = of._seal(Work44OccurrenceContext(
        "work138/work44-occurrence-context/v1", WORK44_POLYGRAPH_SHA256,
        tuple(sorted(counts.items())), counts.get(4, 0),
        (len(fiber.vertices), len(fiber.edges), len(cells)),
        (int(full["d1_rank"]), int(full["d2_rank"])), full_homology,
        additive, multiplicative, _tower_iso(additive, multiplicative),
        p3.chain_ranks, p4.chain_ranks,
        p4.chain_certificate.homology[2].torsion, False,
        _augmentation_cospan(p4, fiber, cells),
        (
            "the neutral copy4(x) carrier is not a Work44 term or induced subfiber",
            "the tower isomorphism forgets add-zero versus mul-one decorations",
            "equal undecorated tower and P3 homology is not a cellular identification",
            "the two supplied augmentations do not supply a P4-to-X_x chain arrow",
            "the Work44 free H2 classes do not realize the P4 order-two class",
        ), "",
    ))
    return result


def build_work44_occurrence_context() -> Work44OccurrenceContext:
    result = _assemble()
    if not work44_occurrence_context_valid(result):
        raise AssertionError("invalid Work44 occurrence context")
    return result


def work44_occurrence_context_valid(context: object) -> bool:
    def check() -> bool:
        return (
            of._seal_valid(context, Work44OccurrenceContext)
            and context == _assemble()
            and context.polygraph_sha256 == WORK44_POLYGRAPH_SHA256
            and context.x_leaf_count_profile == ((1, 38), (2, 10), (3, 2))
            and context.four_x_term_count == 0
            and context.full_chain_ranks == (50, 111, 83)
            and context.full_boundary_ranks == (49, 62)
            and context.full_homology == ((1, ()), (0, ()), (21, ()))
            and of._seal_valid(context.additive_tower, TowerSubcomplex)
            and of._seal_valid(context.multiplicative_tower, TowerSubcomplex)
            and ic.integral_chain_certificate_valid(
                context.additive_tower.chain_certificate)
            and ic.integral_chain_certificate_valid(
                context.multiplicative_tower.chain_certificate)
            and context.additive_tower.chain_ranks == (4, 6, 4)
            and context.additive_tower.chain_certificate.boundary_ranks == (3, 3)
            and tuple((row.free_rank, row.torsion)
                      for row in context.additive_tower.chain_certificate.homology)
                == ((1, ()), (0, ()), (1, ()))
            and of._seal_valid(context.tower_isomorphism, TowerIsomorphism)
            and context.tower_isomorphism.cellular_isomorphism_checked
            and context.tower_isomorphism.comparison_layer
                == "underlying-undecorated-cellular-complex"
            and not context.tower_isomorphism.decorations_preserved
            and context.tower_isomorphism.same_homology_as_p3
            and not context.tower_isomorphism.same_carrier_as_p3
            and context.p3_chain_ranks == (5, 6, 3)
            and context.p4_chain_ranks == (15, 31, 33, 16)
            and context.p4_h2_torsion == (2,)
            and not context.integral_chain_equivalence_with_p4
            and of._seal_valid(context.cospan, AugmentationCospan)
            and of._seal_valid(context.cospan.left_map, ChainMapRecord)
            and of._seal_valid(context.cospan.right_map, ChainMapRecord)
            and all(of._seal_valid(row, DegreeMap)
                    for row in context.cospan.left_map.degree_maps
                    + context.cospan.right_map.degree_maps)
            and context.cospan.left_map.source_identifier
                == context.cospan.left_identifier
            and context.cospan.left_map.target_identifier
                == context.cospan.apex_identifier
            and context.cospan.right_map.source_identifier
                == context.cospan.right_identifier
            and context.cospan.right_map.target_identifier
                == context.cospan.apex_identifier
            and context.cospan.left_map.chain_intertwining_checked
            and context.cospan.right_map.chain_intertwining_checked
            and context.cospan.direct_cross_carrier_map is None
            and context.cospan.positive_degree_information_forgotten
        )
    return _fails_closed(check)
