"""Work 199: chain maps, kernels, and cones for three lossy folds.

The same word ``fold`` can hide different chain-level behaviour.  This module
puts three bounded maps into literal integral chain complexes:

* the expanded-to-shared EML displayed totalization;
* one coordinate of the factor-defect normalization display; and
* Work 166's bounded lineage-word realization onto ``S3``.

It then computes degreewise kernels and mapping cones over ``ZZ``.  A separate
three-edge history nerve records the Work-166 pairwise-without-joint example.
The point is diagnostic: cone homology is an invariant of a *typed chain
presentation*, not an ontology-independent measure of forgotten history.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import displayed_state_totalization as w194
from . import eml_semantic_state as w184
from . import factor_semantic_state as w183
from . import hdag_typed_transfer as w166
from . import integral_chain as ic


__all__ = [
    "WORK199_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "HomologySignature", "ChainSummary", "FoldChainCensus",
    "JointHistoryCensus", "FoldConeControls", "Work199FoldChainConesReport",
    "build_work199_fold_chain_cones_report",
    "verify_work199_fold_chain_cones_report", "focused_attacks", "self_check",
]


WORK199_IDENTIFIER = "Coh_poly/work199-fold-chain-cones/v1"
EXPECTED_REPORT_DIGEST = "950af1373eb7401105f1ae044a5ef3ed508c50255039a0693412f33f00dc80fc"
SOURCE_PINS = (
    ("apoly/interaction_atlas_charter.py",
     "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4"),
    ("apoly/displayed_state_totalization.py",
     "ff52c0e798773434dc8c8d2d3e653a53c515f23fc62fea58992d108a415c9dd0"),
    ("apoly/factor_semantic_state.py",
     "fdbdb38ef6cd21011886171f53cc9f2e4d87fde7df0065fb591ce8d31e0558d7"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/hdag_typed_transfer.py",
     "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
    ("apoly/integral_chain.py",
     "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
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


def _matrix_tuple(matrix) -> ic.Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


@dataclass(frozen=True, slots=True)
class HomologySignature:
    degree: int
    free_rank: int
    torsion: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class ChainSummary:
    identifier: str
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[HomologySignature, ...]
    euler_characteristic: int
    square_zero: bool
    digest: str


def _chain_summary(identifier: str, ranks: tuple[int, ...], boundaries) -> ChainSummary:
    certificate = ic.build_integral_chain_certificate(
        identifier, ranks, tuple(_matrix_tuple(row) for row in boundaries),
    )
    return _seal(ChainSummary(
        identifier, ranks, certificate.boundary_ranks,
        tuple(HomologySignature(row.degree, row.free_rank, row.torsion)
              for row in certificate.homology),
        sum(((-1) ** degree) * rank for degree, rank in enumerate(ranks)),
        certificate.square_zero, "",
    ))


@dataclass(frozen=True, slots=True)
class FoldChainCensus:
    identifier: str
    source: ChainSummary
    target: ChainSummary
    map_ranks: tuple[int, ...]
    chain_map_square_count: int
    chain_map_failures: int
    degreewise_kernel_ranks: tuple[int, ...]
    kernel: ChainSummary
    cone: ChainSummary
    cone_acyclic: bool
    quasi_isomorphism_on_presented_chains: bool
    degreewise_injective: bool
    degreewise_surjective: bool
    object_fiber_profile: tuple[tuple[int, int], ...]
    source_one_cells: int
    target_one_cells: int
    collapsed_one_cells: int
    nonzero_one_cell_fiber_profile: tuple[tuple[int, int], ...]
    raw_object_kernel_rank: int
    homological_history_loss_rank: int
    occurrence_or_lineage_tokens_retained_upstream: bool
    quotient_is_faithful: bool
    digest: str


@dataclass(frozen=True, slots=True)
class _ChainMapData:
    identifier: str
    source_ranks: tuple[int, ...]
    source_boundaries: tuple[object, ...]
    target_ranks: tuple[int, ...]
    target_boundaries: tuple[object, ...]
    maps: tuple[object, ...]
    object_images: tuple[int, ...]
    nonzero_one_cell_images: tuple[int, ...]
    collapsed_one_cells: int
    tokens_retained_upstream: bool


def _fiber_profile(images: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    counts = tuple(images.count(value) for value in sorted(set(images)))
    return tuple((size, counts.count(size)) for size in sorted(set(counts)))


def _zero_homology(summary: ChainSummary) -> bool:
    return all(row.free_rank == 0 and not row.torsion for row in summary.homology)


def _kernel_data(data: _ChainMapData):
    from sage.all import ZZ, matrix

    kernels = tuple(mapping.right_kernel_matrix() for mapping in data.maps)
    boundaries = []
    for degree in range(1, len(kernels)):
        previous = kernels[degree - 1].transpose()
        current = kernels[degree].transpose()
        rhs = data.source_boundaries[degree - 1] * current
        if current.ncols() == 0:
            induced = matrix(ZZ, previous.ncols(), 0)
        else:
            induced_q = previous.solve_right(rhs)
            induced = matrix(ZZ, induced_q)
            if previous * induced != rhs:
                raise AssertionError("kernel differential did not replay")
        boundaries.append(induced)
    return tuple(kernel.nrows() for kernel in kernels), tuple(boundaries)


def _cone_data(data: _ChainMapData):
    from sage.all import ZZ, matrix

    source_length = len(data.source_ranks)
    target_length = len(data.target_ranks)
    length = max(target_length, source_length + 1)
    source_ranks = data.source_ranks + (0,) * (length - 1 - source_length)
    target_ranks = data.target_ranks + (0,) * (length - target_length)
    ranks = tuple(
        target_ranks[degree] + (data.source_ranks[degree - 1] if degree else 0)
        for degree in range(length)
    )

    def target_boundary(degree: int):
        rows = target_ranks[degree - 1] if degree else 0
        columns = target_ranks[degree]
        if 1 <= degree <= len(data.target_boundaries):
            return data.target_boundaries[degree - 1]
        return matrix(ZZ, rows, columns)

    def source_boundary(degree: int):
        rows = data.source_ranks[degree - 1] if degree else 0
        columns = data.source_ranks[degree] if degree < source_length else 0
        if 1 <= degree <= len(data.source_boundaries):
            return data.source_boundaries[degree - 1]
        return matrix(ZZ, rows, columns)

    def fmap(degree: int):
        rows = target_ranks[degree]
        columns = data.source_ranks[degree] if degree < source_length else 0
        if degree < len(data.maps):
            return data.maps[degree]
        return matrix(ZZ, rows, columns)

    boundaries = []
    for degree in range(1, length):
        target_rows = target_ranks[degree - 1]
        source_rows = data.source_ranks[degree - 2] if degree >= 2 else 0
        target_cols = target_ranks[degree]
        source_cols = data.source_ranks[degree - 1]
        left_top = target_boundary(degree)
        right_top = fmap(degree - 1)
        left_bottom = matrix(ZZ, source_rows, target_cols)
        right_bottom = -source_boundary(degree - 1) if degree >= 2 \
            else matrix(ZZ, 0, source_cols)
        rows = []
        for row in range(target_rows):
            rows.append(tuple(left_top[row, column] for column in range(target_cols))
                        + tuple(right_top[row, column] for column in range(source_cols)))
        for row in range(source_rows):
            rows.append(tuple(left_bottom[row, column] for column in range(target_cols))
                        + tuple(right_bottom[row, column] for column in range(source_cols)))
        boundaries.append(matrix(ZZ, rows) if rows else matrix(
            ZZ, target_rows + source_rows, target_cols + source_cols,
        ))
    return ranks, tuple(boundaries)


def _summarize_map(data: _ChainMapData) -> FoldChainCensus:
    source = _chain_summary(
        data.identifier + "/source", data.source_ranks, data.source_boundaries,
    )
    target = _chain_summary(
        data.identifier + "/target", data.target_ranks, data.target_boundaries,
    )
    checks = failures = 0
    for degree in range(1, len(data.maps)):
        checks += 1
        left = data.target_boundaries[degree - 1] * data.maps[degree]
        right = data.maps[degree - 1] * data.source_boundaries[degree - 1]
        failures += left != right
    kernel_ranks, kernel_boundaries = _kernel_data(data)
    kernel = _chain_summary(
        data.identifier + "/kernel", kernel_ranks, kernel_boundaries,
    )
    cone_ranks, cone_boundaries = _cone_data(data)
    cone = _chain_summary(data.identifier + "/cone", cone_ranks, cone_boundaries)
    map_ranks = tuple(int(row.rank()) for row in data.maps)
    injective = all(rank == source_rank for rank, source_rank
                    in zip(map_ranks, data.source_ranks, strict=True))
    surjective = all(rank == target_rank for rank, target_rank
                     in zip(map_ranks, data.target_ranks, strict=True))
    object_profile = _fiber_profile(data.object_images)
    edge_profile = _fiber_profile(data.nonzero_one_cell_images) \
        if data.nonzero_one_cell_images else ()
    history_rank = sum(row.free_rank for row in cone.homology[1:])
    return _seal(FoldChainCensus(
        data.identifier, source, target, map_ranks, checks, failures,
        kernel_ranks, kernel, cone, _zero_homology(cone), _zero_homology(cone),
        injective, surjective, object_profile,
        data.source_ranks[1] if len(data.source_ranks) > 1 else 0,
        data.target_ranks[1] if len(data.target_ranks) > 1 else 0,
        data.collapsed_one_cells, edge_profile,
        data.source_ranks[0] - map_ranks[0], history_rank,
        data.tokens_retained_upstream, injective, "",
    ))


def _eml_chain_map() -> _ChainMapData:
    from sage.all import ZZ, matrix

    expanded = w184.build_eml_fixture("expanded")
    shared = w184.build_eml_fixture("shared")
    source = w194.build_totalization(expanded.diagram, identifier="work199/eml/source")
    target = w194.build_totalization(shared.diagram, identifier="work199/eml/target")
    source_points = tuple(source.points)
    target_points = tuple(target.points)
    source_edges = tuple(source.cover_arrows)
    target_edges = tuple(target.cover_arrows)
    source_point_index = {w194._point_key(row): index for index, row in enumerate(source_points)}
    target_point_index = {w194._point_key(row): index for index, row in enumerate(target_points)}
    source_edge_index = {w194._arrow_key(row): index for index, row in enumerate(source_edges)}
    target_edge_index = {w194._arrow_key(row): index for index, row in enumerate(target_edges)}
    components = w194._eml_fold_components(expanded.diagram, shared.diagram)
    point_image = {}
    for ideal, (target_ideal, mapping) in components.items():
        for source_state, target_state in mapping.table:
            point_image[(ideal, source_state)] = (target_ideal, target_state)
    object_images = tuple(target_point_index[point_image[w194._point_key(point)]]
                          for point in source_points)

    d_source_1 = matrix(ZZ, len(source_points), len(source_edges))
    for column, edge in enumerate(source_edges):
        d_source_1[source_point_index[w194._point_key(edge.source)], column] = -1
        d_source_1[source_point_index[w194._point_key(edge.target)], column] = 1
    d_source_2 = matrix(ZZ, len(source_edges), len(source.diamonds))
    for column, diamond in enumerate(source.diamonds):
        source_key = w194._point_key(diamond.source)
        left_key = w194._point_key(diamond.left_corner)
        right_key = w194._point_key(diamond.right_corner)
        target_key = w194._point_key(diamond.target)
        for edge_key, coefficient in (
            ((source_key, left_key), 1), ((left_key, target_key), 1),
            ((source_key, right_key), -1), ((right_key, target_key), -1),
        ):
            d_source_2[source_edge_index[edge_key], column] = coefficient

    d_target_1 = matrix(ZZ, len(target_points), len(target_edges))
    for column, edge in enumerate(target_edges):
        d_target_1[target_point_index[w194._point_key(edge.source)], column] = -1
        d_target_1[target_point_index[w194._point_key(edge.target)], column] = 1

    f0 = matrix(ZZ, len(target_points), len(source_points))
    for column, image in enumerate(object_images):
        f0[image, column] = 1
    f1 = matrix(ZZ, len(target_edges), len(source_edges))
    nonzero_images = []
    collapsed = 0
    for column, edge in enumerate(source_edges):
        ends = (point_image[w194._point_key(edge.source)],
                point_image[w194._point_key(edge.target)])
        if ends[0] == ends[1]:
            collapsed += 1
            continue
        image = target_edge_index[ends]
        f1[image, column] = 1
        nonzero_images.append(image)
    f2 = matrix(ZZ, 0, len(source.diamonds))
    return _ChainMapData(
        "work199/eml-expanded-to-shared",
        (len(source_points), len(source_edges), len(source.diamonds)),
        (d_source_1, d_source_2), (len(target_points), len(target_edges), 0),
        (d_target_1, matrix(ZZ, len(target_edges), 0)), (f0, f1, f2),
        object_images, tuple(nonzero_images), collapsed, True,
    )


def _factor_coordinate_chain_map() -> _ChainMapData:
    from sage.all import ZZ, matrix

    # This is the literal one-coordinate slice d in F3 -> anchor 0 of Work 183.
    # The three pending occurrence-defect states meet one released state.
    d_source_1 = matrix(ZZ, (
        (-1, 0, 0),
        (0, -1, 0),
        (0, 0, -1),
        (1, 1, 1),
    ))
    d_target_1 = matrix(ZZ, ((-1,), (1,)))
    f0 = matrix(ZZ, (
        (1, 1, 1, 0),
        (0, 0, 0, 1),
    ))
    f1 = matrix(ZZ, ((1, 1, 1),))
    return _ChainMapData(
        "work199/factor-one-coordinate-release",
        (4, 3), (d_source_1,), (2, 1), (d_target_1,), (f0, f1),
        (0, 0, 0, 1), (0, 0, 0), 0, True,
    )


def _hdag_chain_map() -> _ChainMapData:
    from sage.all import ZZ, matrix

    lineage = w166._lineage_panel()
    targets = tuple(sorted({row.realization for row in lineage.words}))
    target_index = {value: index for index, value in enumerate(targets)}
    images = tuple(target_index[row.realization] for row in lineage.words)
    f0 = matrix(ZZ, len(targets), len(lineage.words))
    for column, image in enumerate(images):
        f0[image, column] = 1
    return _ChainMapData(
        "work199/hdag-bounded-word-realization",
        (len(lineage.words),), (), (len(targets),), (), (f0,), images, (), 0, True,
    )


@dataclass(frozen=True, slots=True)
class JointHistoryCensus:
    histories: tuple[tuple[str, ...], ...]
    candidate_joint_history: tuple[str, ...]
    realized_pair_count: int
    joint_realized: bool
    unfilled_nerve: ChainSummary
    filled_comparison_nerve: ChainSummary
    missing_joint_class_degree: int
    missing_joint_class_free_rank: int
    formal_fill_kills_class: bool
    formal_fill_certifies_source_joint_history: bool
    digest: str


def _joint_history_census() -> JointHistoryCensus:
    from sage.all import ZZ, matrix

    control = w166._coherence_control()
    # Vertices x,y',z'; the three witnessed histories are the oriented edges.
    d1 = matrix(ZZ, (
        (-1, 0, -1),
        (1, -1, 0),
        (0, 1, 1),
    ))
    # Boundary of [x,y',z'] is [y',z'] - [x,z'] + [x,y'].
    d2 = matrix(ZZ, ((1,), (1,), (-1,)))
    unfilled = _chain_summary("work199/joint-history/unfilled", (3, 3), (d1,))
    filled = _chain_summary("work199/joint-history/formally-filled", (3, 3, 1), (d1, d2))
    return _seal(JointHistoryCensus(
        control.input_histories, control.candidate_joint_history,
        control.realized_pair_checks - control.realized_pair_failures,
        control.jointly_realized, unfilled, filled, 1,
        unfilled.homology[1].free_rank,
        unfilled.homology[1].free_rank == 1 and filled.homology[1].free_rank == 0,
        False, "",
    ))


@dataclass(frozen=True, slots=True)
class FoldConeControls:
    cone_homology_is_representation_independent_history_measure: bool
    acyclic_cone_implies_faithful_quotient: bool
    formal_comparison_fill_implies_joint_history: bool
    degreewise_kernel_equals_kernel_homology: bool
    all_three_fold_fibers_have_one_semantic_type: bool
    eml_sharing_identified_with_factor_release: bool
    hdag_realization_identified_with_eml_sharing: bool
    universal_fold_ontology_claimed: bool


@dataclass(frozen=True, slots=True)
class Work199FoldChainConesReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    eml: FoldChainCensus
    factor: FoldChainCensus
    hdag: FoldChainCensus
    joint_history: JointHistoryCensus
    controls: FoldConeControls
    theorem_instances: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in SOURCE_PINS
    )


def build_work199_fold_chain_cones_report() -> Work199FoldChainConesReport:
    return _seal(Work199FoldChainConesReport(
        WORK199_IDENTIFIER, SOURCE_PINS,
        _summarize_map(_eml_chain_map()),
        _summarize_map(_factor_coordinate_chain_map()),
        _summarize_map(_hdag_chain_map()),
        _joint_history_census(), FoldConeControls(
            False, False, False, False, False, False, False, False,
        ),
        (
            "the expanded-to-shared EML totalization induces an integral cellular chain map",
            "the one-coordinate F3 factor normalization induces a star-to-interval chain map",
            "both displayed folds are quasi-isomorphisms with acyclic kernels and cones",
            "the discrete bounded HDAG realization has cone H1 free of rank 34",
            "the three pair histories form an unfilled one-cycle killed by a formal triangle",
        ),
        (
            "acyclic cone homology does not imply occurrence-faithful release",
            "cone homology is not a presentation-independent measure of history loss",
            "a formal comparison triangle does not witness a source joint history",
            "degreewise kernel rank is not the homology rank of the kernel complex",
            "the three fibers retain their distinct semantic types",
            "no EML, factor, and HDAG fold objects are identified",
            "no universal fold ontology or complete obstruction theory is claimed",
        ), "",
    ))


def verify_work199_fold_chain_cones_report(
    report: Work199FoldChainConesReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work199FoldChainConesReport:
            return False
        if report.identifier != WORK199_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if check_files and not _pins_valid():
            return False
        eml, factor, hdag = report.eml, report.factor, report.hdag
        if not (
            eml.source.chain_ranks == (35, 35, 7)
            and eml.target.chain_ranks == (21, 14, 0)
            and eml.map_ranks == (21, 14, 0)
            and eml.degreewise_kernel_ranks == (14, 21, 7)
            and eml.kernel.chain_ranks == (14, 21, 7)
            and eml.cone.chain_ranks == (21, 49, 35, 7)
            and eml.object_fiber_profile == ((1, 14), (3, 7))
            and (eml.source_one_cells, eml.target_one_cells,
                 eml.collapsed_one_cells) == (35, 14, 14)
            and eml.nonzero_one_cell_fiber_profile == ((1, 7), (2, 7))
            and eml.raw_object_kernel_rank == 14
            and eml.homological_history_loss_rank == 0
            and eml.cone_acyclic and eml.quasi_isomorphism_on_presented_chains
            and not eml.degreewise_injective and eml.degreewise_surjective
            and eml.occurrence_or_lineage_tokens_retained_upstream
            and not eml.quotient_is_faithful
        ):
            return False
        if not (
            factor.source.chain_ranks == (4, 3)
            and factor.target.chain_ranks == (2, 1)
            and factor.map_ranks == (2, 1)
            and factor.degreewise_kernel_ranks == (2, 2)
            and factor.kernel.chain_ranks == (2, 2)
            and factor.cone.chain_ranks == (2, 5, 3)
            and factor.object_fiber_profile == ((1, 1), (3, 1))
            and (factor.source_one_cells, factor.target_one_cells,
                 factor.collapsed_one_cells) == (3, 1, 0)
            and factor.nonzero_one_cell_fiber_profile == ((3, 1),)
            and factor.raw_object_kernel_rank == 2
            and factor.homological_history_loss_rank == 0
            and factor.cone_acyclic and factor.quasi_isomorphism_on_presented_chains
            and not factor.degreewise_injective and factor.degreewise_surjective
            and factor.occurrence_or_lineage_tokens_retained_upstream
            and not factor.quotient_is_faithful
        ):
            return False
        if not (
            hdag.source.chain_ranks == (40,) and hdag.target.chain_ranks == (6,)
            and hdag.map_ranks == (6,) and hdag.degreewise_kernel_ranks == (34,)
            and hdag.kernel.chain_ranks == (34,) and hdag.cone.chain_ranks == (6, 40)
            and hdag.object_fiber_profile == ((3, 2), (4, 1), (10, 3))
            and hdag.raw_object_kernel_rank == 34
            and hdag.homological_history_loss_rank == 34
            and not hdag.cone_acyclic and not hdag.quasi_isomorphism_on_presented_chains
            and not hdag.degreewise_injective and hdag.degreewise_surjective
            and hdag.occurrence_or_lineage_tokens_retained_upstream
            and not hdag.quotient_is_faithful
        ):
            return False
        for row in (eml, factor, hdag):
            if row.chain_map_failures or not row.source.square_zero \
                    or not row.target.square_zero or not row.kernel.square_zero \
                    or not row.cone.square_zero:
                return False
        joint = report.joint_history
        if not (
            joint.histories == (("x", "y'"), ("y'", "z'"), ("x", "z'"))
            and joint.candidate_joint_history == ("x", "y'", "z'")
            and joint.realized_pair_count == 3 and not joint.joint_realized
            and joint.unfilled_nerve.chain_ranks == (3, 3)
            and joint.filled_comparison_nerve.chain_ranks == (3, 3, 1)
            and joint.missing_joint_class_degree == 1
            and joint.missing_joint_class_free_rank == 1
            and joint.formal_fill_kills_class
            and not joint.formal_fill_certifies_source_joint_history
        ):
            return False
        if any(asdict(report.controls).values()):
            return False
        return len(report.theorem_instances) == 5 and len(report.nonclaims) == 7
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work199FoldChainConesReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work199_fold_chain_cones_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("eml-kernel-erased", replace(report, eml=replace(
            report.eml, degreewise_kernel_ranks=(0, 0, 0)), digest=""), True),
        ("eml-cone-made-nonacyclic", replace(report, eml=replace(
            report.eml, cone_acyclic=False), digest=""), True),
        ("factor-made-faithful", replace(report, factor=replace(
            report.factor, quotient_is_faithful=True), digest=""), True),
        ("factor-fiber-erased", replace(report, factor=replace(
            report.factor, object_fiber_profile=((1, 2),)), digest=""), True),
        ("hdag-loss-erased", replace(report, hdag=replace(
            report.hdag, homological_history_loss_rank=0), digest=""), True),
        ("hdag-made-quasi-iso", replace(report, hdag=replace(
            report.hdag, quasi_isomorphism_on_presented_chains=True), digest=""), True),
        ("joint-invented", replace(report, joint_history=replace(
            report.joint_history, joint_realized=True), digest=""), True),
        ("joint-cycle-erased", replace(report, joint_history=replace(
            report.joint_history, missing_joint_class_free_rank=0), digest=""), True),
        ("formal-fill-made-history", replace(report, joint_history=replace(
            report.joint_history, formal_fill_certifies_source_joint_history=True),
            digest=""), True),
        ("cone-made-universal", replace(report, controls=replace(
            report.controls,
            cone_homology_is_representation_independent_history_measure=True),
            digest=""), True),
        ("ontology-frozen", replace(report, controls=replace(
            report.controls, universal_fold_ontology_claimed=True), digest=""), True),
    )
    return tuple((label, not verify_work199_fold_chain_cones_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work199FoldChainConesReport:
    report = build_work199_fold_chain_cones_report()
    if not verify_work199_fold_chain_cones_report(report):
        raise AssertionError("Work199 verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work199 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
