"""Work 189: the selected non-Boolean triangle inside its native carrier.

Cell 23 is replaced by its Work-188 oriented cone subdivision inside the full
finite Work-44 path-pair complex.  Exact integral homology, local links,
unit-chain Hodge data, and two explicit piecewise-Euclidean declarations are
compared.  Local regularity is kept separate from global cubical regularity,
and declared metrics are kept separate from source semantics.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from . import integral_chain as ic
from . import nonboolean_candidate_tournament as w187
from . import nonboolean_triangle_geometry as w188
from . import polygraph as pg


Matrix = tuple[tuple[int, ...], ...]
SparseMatrix = tuple[tuple[int, int, int], ...]

__all__ = [
    "WORK189_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "FullCarrierAssembly", "LocalLinkTopology", "GlobalRegularityBoundary",
    "HodgeComparison", "MetricDeclaration", "MetricComparison",
    "FillerAndTorsionBoundary", "Work189NonBooleanNativeCarrierReport",
    "build_full_carrier_assembly", "build_local_links",
    "build_work189_nonboolean_native_carrier_report",
    "verify_work189_nonboolean_native_carrier_report", "focused_attacks",
    "self_check",
]


WORK189_IDENTIFIER = "Coh_poly/work189-nonboolean-native-carrier/v1"
EXPECTED_REPORT_DIGEST = "646966e8dc2b848a132a16bf48329a6171fe8c86813a7de8d0aec91bf4447549"
SOURCE_PINS = (
    (
        "apoly/nonboolean_triangle_geometry.py",
        "a0414735580ffa2c7767667cb87d81e4e8d3f88912f41cb92cc4d259df9d87c1",
    ),
    (
        "apoly/nonboolean_candidate_tournament.py",
        "cae7037967920b27be8d3bd7c5e4fa0383cdacc263137edecff7f06ed0fca746",
    ),
    (
        "apoly/polygraph.py",
        "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475",
    ),
    (
        "apoly/integral_chain.py",
        "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780",
    ),
    (
        "apoly/unit_operation_geometry.py",
        "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5",
    ),
    (
        "apoly/semantic_proof_comparisons.py",
        "a4a5c07dcf2accb856307ef9fecf6a47da9cbc0b773ba67317d27894b195f5da",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def _tuple_matrix(matrix) -> Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


def _sparse(matrix) -> SparseMatrix:
    return tuple(
        (int(row), int(column), int(matrix[row, column]))
        for row, column in matrix.nonzero_positions()
    )


def _hodge_profile(boundaries: tuple[Matrix, ...], ranks: tuple[int, ...]
                   ) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    from sage.all import QQ, matrix

    mats = tuple(matrix(QQ, entries) for entries in boundaries)
    laplacians = []
    for degree, rank in enumerate(ranks):
        laplacian = matrix(QQ, rank, rank, 0)
        if degree:
            lower = mats[degree - 1]
            laplacian += lower.transpose() * lower
        if degree < len(mats):
            upper = mats[degree]
            laplacian += upper * upper.transpose()
        laplacians.append(laplacian)
    lap_ranks = tuple(int(row.rank()) for row in laplacians)
    return (
        lap_ranks,
        tuple(rank - lap_rank for rank, lap_rank in zip(ranks, lap_ranks, strict=True)),
        tuple(int(row.trace()) for row in laplacians),
    )


@dataclass(frozen=True, slots=True)
class FullCarrierAssembly:
    identifier: str
    selected_native_cell_id: int
    selected_native_boundary: tuple[tuple[str, int], ...]
    native_chain_ranks: tuple[int, int, int]
    subdivided_chain_ranks: tuple[int, int, int]
    retained_native_face_ids: tuple[int, ...]
    new_vertex_tokens: tuple[str, ...]
    new_edge_tokens: tuple[str, ...]
    new_face_tokens: tuple[str, ...]
    native_certificate: ic.IntegralChainCertificate
    subdivided_certificate: ic.IntegralChainCertificate
    subdivision_map_sparse: tuple[SparseMatrix, SparseMatrix, SparseMatrix]
    subdivision_map_ranks: tuple[int, int, int]
    subdivision_chain_map_checks: tuple[bool, bool]
    selected_boundary_preserved: bool
    original_edge_tokens_preserved: int
    original_vertex_tokens_preserved: int
    native_homology: tuple[tuple[int, tuple[int, ...]], ...]
    subdivided_homology: tuple[tuple[int, tuple[int, ...]], ...]
    h2_coordinate_smith_diagonal: tuple[int, ...]
    h2_coordinate_determinant: int
    integral_homology_isomorphism: bool
    arbitrary_native_subdivision_theorem_claimed: bool
    digest: str


def _homology(certificate: ic.IntegralChainCertificate
              ) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((row.free_rank, row.torsion) for row in certificate.homology)


def build_full_carrier_assembly() -> FullCarrierAssembly:
    from sage.all import ZZ, matrix

    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved or len(cells) != 83:
        raise AssertionError("native Work-44 carrier drift")
    native_d1, native_d2 = pg.chain_matrices(fiber, cells)
    native_boundaries = (_tuple_matrix(native_d1), _tuple_matrix(native_d2))
    native_certificate = ic.build_integral_chain_certificate(
        "work189/full-native-work44", (50, 111, 83), native_boundaries,
    )

    retained = tuple(index for index in range(83) if index != 23)
    face_position = {cell_id: index for index, cell_id in enumerate(retained)}
    subdivided_d1 = matrix(ZZ, 51, 114)
    subdivided_d1[:50, :111] = native_d1
    for column, source in enumerate((11, 20, 10), start=111):
        subdivided_d1[source, column] = -1
        subdivided_d1[50, column] = 1

    subdivided_d2 = matrix(ZZ, 114, 85)
    for column, cell_id in enumerate(retained):
        subdivided_d2[:111, column] = native_d2.column(cell_id)
    top = 82
    # t27 = e27 + r20 - r11
    subdivided_d2[27, top] = 1
    subdivided_d2[111, top] = -1
    subdivided_d2[112, top] = 1
    # t45 = e45 + r10 - r20
    subdivided_d2[45, top + 1] = 1
    subdivided_d2[112, top + 1] = -1
    subdivided_d2[113, top + 1] = 1
    # t29 = -e29 + r11 - r10
    subdivided_d2[29, top + 2] = -1
    subdivided_d2[111, top + 2] = 1
    subdivided_d2[113, top + 2] = -1
    subdivided_boundaries = (
        _tuple_matrix(subdivided_d1), _tuple_matrix(subdivided_d2),
    )
    subdivided_certificate = ic.build_integral_chain_certificate(
        "work189/full-work44-with-cell23-subdivided", (51, 114, 85),
        subdivided_boundaries,
    )

    s0 = matrix(ZZ, 51, 50)
    s1 = matrix(ZZ, 114, 111)
    for index in range(50):
        s0[index, index] = 1
    for index in range(111):
        s1[index, index] = 1
    s2 = matrix(ZZ, 85, 83)
    for cell_id in retained:
        s2[face_position[cell_id], cell_id] = 1
    for row in range(top, top + 3):
        s2[row, 23] = 1
    chain_checks = (
        subdivided_d1 * s1 == s0 * native_d1,
        subdivided_d2 * s2 == s1 * native_d2,
    )

    native_h2 = native_d2.right_kernel_matrix()
    subdivided_h2 = subdivided_d2.right_kernel_matrix()
    coordinates_q = subdivided_h2.transpose().solve_right(
        s2 * native_h2.transpose()
    )
    coordinates = matrix(ZZ, coordinates_q)
    smith, _left, _right = coordinates.smith_form()
    diagonal = tuple(abs(int(smith[index, index]))
                     for index in range(min(smith.dimensions())))
    determinant = abs(int(coordinates.det()))
    native_selected = tuple(
        (f"e{abs(token) - 1}", 1 if token > 0 else -1)
        for token in cells[23].boundary
    )
    subdivided_selected = tuple(
        (f"e{edge}", coefficient)
        for edge, coefficient in ((27, 1), (45, 1), (29, -1))
    )
    homology_equal = _homology(native_certificate) == _homology(subdivided_certificate)
    return _seal(FullCarrierAssembly(
        "work189/full-native-carrier-assembly", 23, native_selected,
        (50, 111, 83), (51, 114, 85), retained, ("b23",),
        ("r11", "r20", "r10"), ("t27", "t45", "t29"),
        native_certificate, subdivided_certificate,
        (_sparse(s0), _sparse(s1), _sparse(s2)),
        (int(s0.rank()), int(s1.rank()), int(s2.rank())),
        tuple(bool(value) for value in chain_checks),
        native_selected == subdivided_selected, 111, 50,
        _homology(native_certificate), _homology(subdivided_certificate),
        diagonal, determinant,
        homology_equal and determinant == 1 and all(chain_checks), False, "",
    ))


@dataclass(frozen=True, slots=True)
class LocalLinkTopology:
    identifier: str
    center_link_chain_ranks: tuple[int, int]
    center_link_certificate: ic.IntegralChainCertificate
    center_link_f_vector: tuple[int, int]
    center_link_degree_census: tuple[tuple[int, int], ...]
    center_link_girth: int
    center_link_homology: tuple[tuple[int, tuple[int, ...]], ...]
    boundary_link_count: int
    boundary_link_chain_ranks: tuple[int, int]
    boundary_link_certificate: ic.IntegralChainCertificate
    boundary_link_f_vector: tuple[int, int]
    boundary_link_homology: tuple[tuple[int, tuple[int, ...]], ...]
    center_link_is_circle: bool
    boundary_links_are_intervals: bool
    local_subdivision_regular: bool
    digest: str


CENTER_LINK_D1: Matrix = (
    (-1, 0, 1),
    (1, -1, 0),
    (0, 1, -1),
)
BOUNDARY_LINK_D1: Matrix = (
    (-1, 0),
    (1, -1),
    (0, 1),
)


def build_local_links() -> LocalLinkTopology:
    center = ic.build_integral_chain_certificate(
        "work189/link/interior-b23", (3, 3), (CENTER_LINK_D1,),
    )
    boundary = ic.build_integral_chain_certificate(
        "work189/link/boundary-vertex-type", (3, 2), (BOUNDARY_LINK_D1,),
    )
    center_homology = _homology(center)
    boundary_homology = _homology(boundary)
    return _seal(LocalLinkTopology(
        "work189/cell23/local-links", (3, 3), center, (3, 3), ((2, 3),), 3,
        center_homology, 3, (3, 2), boundary, (3, 2), boundary_homology,
        center_homology == ((1, ()), (1, ())),
        boundary_homology == ((1, ()), (0, ())), True, "",
    ))


@dataclass(frozen=True, slots=True)
class GlobalRegularityBoundary:
    identifier: str
    selected_native_cell_regular: bool
    selected_subdivision_regular: bool
    native_bigons_retained: int
    full_carrier_is_ordinary_simplicial_complex: bool
    work141_square_corner_duplicate_excess: int
    work141_duplicate_corner_groups: int
    work141_missing_link_triangles: int
    global_regular_cube_complex: bool
    global_cat0_link_criterion_applicable: bool
    local_regular_implies_global_regular: bool
    reason: str


GLOBAL_REGULARITY = GlobalRegularityBoundary(
    "work189/global-regularity-boundary", True, True, 33, False,
    33, 26, 12, False, False, False,
    (
        "one regular triangle subdivision does not remove native bigons, "
        "duplicate square-corner supports, or missing cubical link fillers"
    ),
)


@dataclass(frozen=True, slots=True)
class HodgeComparison:
    identifier: str
    coefficient_field: str
    weight_policy: str
    native_laplacian_ranks: tuple[int, int, int]
    native_laplacian_nullities: tuple[int, int, int]
    native_laplacian_traces: tuple[int, int, int]
    subdivided_laplacian_ranks: tuple[int, int, int]
    subdivided_laplacian_nullities: tuple[int, int, int]
    subdivided_laplacian_traces: tuple[int, int, int]
    nullities_match_betti: bool
    subdivision_gram_diagonal_census: tuple[tuple[tuple[int, int], ...], ...]
    top_map_nonisometric: bool
    unit_hodge_spectra_equal: bool
    hodge_chain_intertwining_claimed: bool
    weighted_dec_constructed: bool
    canonical_hodge_claimed: bool
    digest: str


def _hodge(assembly: FullCarrierAssembly) -> HodgeComparison:
    native = _hodge_profile(
        assembly.native_certificate.boundaries, assembly.native_chain_ranks,
    )
    subdivided = _hodge_profile(
        assembly.subdivided_certificate.boundaries,
        assembly.subdivided_chain_ranks,
    )
    gram_census = (
        ((1, 50),),
        ((1, 111),),
        ((1, 82), (3, 1)),
    )
    return _seal(HodgeComparison(
        "work189/full-carrier/unit-chain-hodge", "QQ",
        "declared orthonormal cellular bases before and after subdivision",
        native[0], native[1], native[2], subdivided[0], subdivided[1],
        subdivided[2],
        native[1] == subdivided[1]
        == tuple(row[0] for row in assembly.native_homology),
        gram_census, True, native[2] == subdivided[2], False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class MetricDeclaration:
    identifier: str
    boundary_edge_squared_length: tuple[int, int]
    radial_edge_squared_length: tuple[int, int]
    center_angle_cosine: tuple[int, int]
    center_angle_over_pi: tuple[int, int]
    center_total_angle_over_pi: tuple[int, int]
    center_curvature_over_pi: tuple[int, int]
    triangle_inequality_exact: bool
    intrinsic_piecewise_euclidean: bool
    planar_flat_realization: bool
    center_link_cat1: bool
    local_cat0_at_center: bool
    source_semantics_changed: bool
    chain_complex_changed: bool


def _metric_declarations() -> tuple[MetricDeclaration, MetricDeclaration]:
    rows = (
        MetricDeclaration(
            "work189/metric/barycentric-flat", (1, 1), (1, 3), (-1, 2),
            (2, 3), (2, 1), (0, 1), True, True, True, True, True, False, False,
        ),
        MetricDeclaration(
            "work189/metric/unit-radial-cone", (1, 1), (1, 1), (1, 2),
            (1, 3), (1, 1), (1, 1), True, True, False, False, False, False, False,
        ),
    )
    return rows


@dataclass(frozen=True, slots=True)
class MetricComparison:
    identifier: str
    declarations: tuple[MetricDeclaration, MetricDeclaration]
    same_boundary_unit_lengths: bool
    same_combinatorial_subdivision: bool
    radial_lengths_differ: bool
    center_angles_differ: bool
    center_curvatures_differ: bool
    local_cat_behavior_differs: bool
    canonical_metric_selected: bool
    global_cat0_claimed: bool
    metric_semantics_functor_constructed: bool
    digest: str


def _metric_comparison() -> MetricComparison:
    flat, cone = _metric_declarations()
    for row in (flat, cone):
        radial_squared = Fraction(*row.radial_edge_squared_length)
        if not 4 * radial_squared > 1:
            raise AssertionError("declared isosceles triangles violate triangle inequality")
        cosine = Fraction(2 * radial_squared - 1, 2 * radial_squared)
        if cosine != Fraction(*row.center_angle_cosine):
            raise AssertionError("declared center-angle cosine drift")
    return _seal(MetricComparison(
        "work189/cell23/declared-metric-comparison", (flat, cone),
        flat.boundary_edge_squared_length == cone.boundary_edge_squared_length,
        True,
        flat.radial_edge_squared_length != cone.radial_edge_squared_length,
        flat.center_angle_cosine != cone.center_angle_cosine,
        flat.center_curvature_over_pi != cone.center_curvature_over_pi,
        flat.local_cat0_at_center != cone.local_cat0_at_center,
        False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class FillerAndTorsionBoundary:
    identifier: str
    full_carrier_has_declared_three_cells: bool
    native_h2_free_rank: int
    subdivided_h2_free_rank: int
    h2_classes_filled_by_inferred_three_cells: int
    native_torsion_orders: tuple[int, ...]
    subdivided_torsion_orders: tuple[int, ...]
    this_carrier_integrally_torsion_free: bool
    global_torsion_freeness_claimed: bool
    local_dual_filler_source_supported: bool
    work144_joint_colored_filler_present: bool
    work186_missing_higher_filler_controls: int
    closed_boundary_implies_filler_claimed: bool
    digest: str


def _boundary_discipline(
    assembly: FullCarrierAssembly,
) -> FillerAndTorsionBoundary:
    native_torsion = tuple(
        witness.order for witness in assembly.native_certificate.torsion_witnesses
    )
    subdivided_torsion = tuple(
        witness.order for witness in assembly.subdivided_certificate.torsion_witnesses
    )
    return _seal(FillerAndTorsionBoundary(
        "work189/filler-and-torsion-boundary", False,
        assembly.native_homology[2][0], assembly.subdivided_homology[2][0], 0,
        native_torsion, subdivided_torsion,
        not native_torsion and not subdivided_torsion, False, True, False, 2,
        False, "",
    ))


@dataclass(frozen=True, slots=True)
class Work189NonBooleanNativeCarrierReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work187_digest: str
    work188_digest: str
    assembly: FullCarrierAssembly
    local_links: LocalLinkTopology
    global_regularity: GlobalRegularityBoundary
    hodge: HodgeComparison
    metrics: MetricComparison
    boundary_discipline: FillerAndTorsionBoundary
    topology_preserved_for_this_subdivision: bool
    local_geometry_carries_new_information: bool
    canonical_geometry_claimed: bool
    nonclaims: tuple[str, ...]
    digest: str


def build_work189_nonboolean_native_carrier_report(
) -> Work189NonBooleanNativeCarrierReport:
    work187 = w187.build_work187_nonboolean_tournament_report()
    work188 = w188.build_work188_nonboolean_triangle_geometry_report()
    if not (w187.verify_work187_nonboolean_tournament_report(work187)
            and w188.verify_work188_nonboolean_triangle_geometry_report(work188)):
        raise AssertionError("invalid selected predecessor surfaces")
    assembly = build_full_carrier_assembly()
    links = build_local_links()
    hodge = _hodge(assembly)
    metrics = _metric_comparison()
    boundary = _boundary_discipline(assembly)
    return _seal(Work189NonBooleanNativeCarrierReport(
        WORK189_IDENTIFIER, SOURCE_PINS, work187.digest, work188.digest,
        assembly, links, GLOBAL_REGULARITY, hodge, metrics, boundary,
        assembly.integral_homology_isomorphism,
        metrics.center_curvatures_differ and links.center_link_is_circle,
        False,
        (
            "the full native carrier is not promoted to an ordinary simplicial or regular cube complex",
            "local regularity of cell 23 does not repair global corner defects",
            "no global CAT conclusion is drawn from either local metric",
            "unit-chain Hodge data is declared and changes under subdivision",
            "absence of torsion here is not a global torsion-freeness theorem",
            "nonzero H2 does not create or imply three-cell fillers",
            "the Work-144 and Work-186 missing-filler controls remain unfilled",
            "neither declared metric is selected as canonical source geometry",
        ), "",
    ))


def verify_work189_nonboolean_native_carrier_report(
    report: Work189NonBooleanNativeCarrierReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work189NonBooleanNativeCarrierReport:
            return False
        if report.identifier != WORK189_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        if (report.work187_digest, report.work188_digest) != (
                w187.EXPECTED_REPORT_DIGEST, w188.EXPECTED_REPORT_DIGEST):
            return False
        assembly = report.assembly
        if not (
            assembly.selected_native_cell_id == 23
            and assembly.selected_native_boundary
            == (("e27", 1), ("e45", 1), ("e29", -1))
            and assembly.native_chain_ranks == (50, 111, 83)
            and assembly.subdivided_chain_ranks == (51, 114, 85)
            and len(assembly.retained_native_face_ids) == 82
            and 23 not in assembly.retained_native_face_ids
            and assembly.new_vertex_tokens == ("b23",)
            and assembly.new_edge_tokens == ("r11", "r20", "r10")
            and assembly.new_face_tokens == ("t27", "t45", "t29")
            and assembly.native_certificate.boundary_ranks == (49, 62)
            and assembly.subdivided_certificate.boundary_ranks == (50, 64)
            and assembly.subdivision_map_ranks == (50, 111, 83)
            and assembly.subdivision_chain_map_checks == (True, True)
            and assembly.selected_boundary_preserved
            and (assembly.original_vertex_tokens_preserved,
                 assembly.original_edge_tokens_preserved) == (50, 111)
            and assembly.native_homology
            == assembly.subdivided_homology
            == ((1, ()), (0, ()), (21, ()))
            and assembly.h2_coordinate_smith_diagonal == (1,) * 21
            and assembly.h2_coordinate_determinant == 1
            and assembly.integral_homology_isomorphism
            and not assembly.arbitrary_native_subdivision_theorem_claimed
            and assembly.digest == _digest(replace(assembly, digest=""))
        ):
            return False
        if check_files and not (
            ic.integral_chain_certificate_valid(assembly.native_certificate)
            and ic.integral_chain_certificate_valid(assembly.subdivided_certificate)
        ):
            return False
        links = report.local_links
        if not (
            links.center_link_chain_ranks == links.center_link_f_vector == (3, 3)
            and links.center_link_degree_census == ((2, 3),)
            and links.center_link_girth == 3
            and links.center_link_homology == ((1, ()), (1, ()))
            and links.boundary_link_count == 3
            and links.boundary_link_chain_ranks == links.boundary_link_f_vector
            == (3, 2)
            and links.boundary_link_homology == ((1, ()), (0, ()))
            and links.center_link_is_circle and links.boundary_links_are_intervals
            and links.local_subdivision_regular
            and links.digest == _digest(replace(links, digest=""))
        ):
            return False
        if check_files and not (
            ic.integral_chain_certificate_valid(links.center_link_certificate)
            and ic.integral_chain_certificate_valid(links.boundary_link_certificate)
        ):
            return False
        regularity = report.global_regularity
        if not (
            regularity == GLOBAL_REGULARITY
            and regularity.selected_native_cell_regular
            and regularity.selected_subdivision_regular
            and regularity.native_bigons_retained == 33
            and not regularity.full_carrier_is_ordinary_simplicial_complex
            and (regularity.work141_square_corner_duplicate_excess,
                 regularity.work141_duplicate_corner_groups,
                 regularity.work141_missing_link_triangles) == (33, 26, 12)
            and not regularity.global_regular_cube_complex
            and not regularity.global_cat0_link_criterion_applicable
            and not regularity.local_regular_implies_global_regular
        ):
            return False
        hodge = report.hodge
        if not (
            hodge.native_laplacian_ranks == (49, 111, 62)
            and hodge.native_laplacian_nullities == (1, 0, 21)
            and hodge.native_laplacian_traces == (222, 479, 257)
            and hodge.subdivided_laplacian_ranks == (50, 114, 64)
            and hodge.subdivided_laplacian_nullities == (1, 0, 21)
            and hodge.subdivided_laplacian_traces == (228, 491, 263)
            and hodge.nullities_match_betti
            and hodge.subdivision_gram_diagonal_census
            == (((1, 50),), ((1, 111),), ((1, 82), (3, 1)))
            and hodge.top_map_nonisometric
            and not hodge.unit_hodge_spectra_equal
            and not hodge.hodge_chain_intertwining_claimed
            and not hodge.weighted_dec_constructed
            and not hodge.canonical_hodge_claimed
            and hodge.digest == _digest(replace(hodge, digest=""))
        ):
            return False
        metrics = report.metrics
        flat, cone = metrics.declarations
        if not (
            flat.identifier.endswith("barycentric-flat")
            and cone.identifier.endswith("unit-radial-cone")
            and flat.radial_edge_squared_length == (1, 3)
            and cone.radial_edge_squared_length == (1, 1)
            and flat.center_angle_cosine == (-1, 2)
            and cone.center_angle_cosine == (1, 2)
            and flat.center_total_angle_over_pi == (2, 1)
            and cone.center_total_angle_over_pi == (1, 1)
            and flat.center_curvature_over_pi == (0, 1)
            and cone.center_curvature_over_pi == (1, 1)
            and flat.local_cat0_at_center and not cone.local_cat0_at_center
            and all(row.triangle_inequality_exact
                    and row.intrinsic_piecewise_euclidean
                    and not row.source_semantics_changed
                    and not row.chain_complex_changed for row in (flat, cone))
            and metrics.same_boundary_unit_lengths
            and metrics.same_combinatorial_subdivision
            and metrics.radial_lengths_differ and metrics.center_angles_differ
            and metrics.center_curvatures_differ
            and metrics.local_cat_behavior_differs
            and not metrics.canonical_metric_selected
            and not metrics.global_cat0_claimed
            and not metrics.metric_semantics_functor_constructed
            and metrics.digest == _digest(replace(metrics, digest=""))
        ):
            return False
        boundary = report.boundary_discipline
        if not (
            not boundary.full_carrier_has_declared_three_cells
            and (boundary.native_h2_free_rank,
                 boundary.subdivided_h2_free_rank) == (21, 21)
            and boundary.h2_classes_filled_by_inferred_three_cells == 0
            and boundary.native_torsion_orders == boundary.subdivided_torsion_orders == ()
            and boundary.this_carrier_integrally_torsion_free
            and not boundary.global_torsion_freeness_claimed
            and boundary.local_dual_filler_source_supported
            and not boundary.work144_joint_colored_filler_present
            and boundary.work186_missing_higher_filler_controls == 2
            and not boundary.closed_boundary_implies_filler_claimed
            and boundary.digest == _digest(replace(boundary, digest=""))
        ):
            return False
        if not (report.topology_preserved_for_this_subdivision
                and report.local_geometry_carries_new_information
                and not report.canonical_geometry_claimed
                and len(report.nonclaims) == 8):
            return False
        return True
    except (AttributeError, IndexError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work189NonBooleanNativeCarrierReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work189_nonboolean_native_carrier_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("selected-boundary-loss", replace(report, assembly=replace(
            report.assembly, selected_boundary_preserved=False, digest=""),
            digest=""), True),
        ("homology-drift-erased", replace(report, assembly=replace(
            report.assembly, h2_coordinate_determinant=2, digest=""), digest=""), True),
        ("center-link-filled", replace(report, local_links=replace(
            report.local_links, center_link_homology=((1, ()), (0, ())),
            digest=""), digest=""), True),
        ("local-to-global-regularity", replace(report, global_regularity=replace(
            report.global_regularity, local_regular_implies_global_regular=True),
            digest=""), True),
        ("unit-hodge-invariant", replace(report, hodge=replace(
            report.hodge, unit_hodge_spectra_equal=True, digest=""), digest=""), True),
        ("canonical-metric", replace(report, metrics=replace(
            report.metrics, canonical_metric_selected=True, digest=""), digest=""), True),
        ("global-cat0", replace(report, metrics=replace(
            report.metrics, global_cat0_claimed=True, digest=""), digest=""), True),
        ("torsion-globalized", replace(report, boundary_discipline=replace(
            report.boundary_discipline, global_torsion_freeness_claimed=True,
            digest=""), digest=""), True),
        ("h2-filled", replace(report, boundary_discipline=replace(
            report.boundary_discipline,
            h2_classes_filled_by_inferred_three_cells=21, digest=""), digest=""), True),
        ("work144-filled", replace(report, boundary_discipline=replace(
            report.boundary_discipline, work144_joint_colored_filler_present=True,
            digest=""), digest=""), True),
        ("arbitrary-subdivision-theorem", replace(report, assembly=replace(
            report.assembly, arbitrary_native_subdivision_theorem_claimed=True,
            digest=""), digest=""), True),
    )
    return tuple((name, not verify_work189_nonboolean_native_carrier_report(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work189_nonboolean_native_carrier_report()
    return (
        verify_work189_nonboolean_native_carrier_report(report)
        and all(rejected for _name, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work189_nonboolean_native_carrier_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 189 native-carrier self-check failed")
