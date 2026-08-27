"""Work 160: degreewise sections, chain splits, and connecting obstructions.

The colored P4 tower supplies three degreewise-surjective integral chain
maps.  Fine-to-coarse has two explicit chain sections, exchanged by the
duplicate-lineage involution, and splits as a direct sum with its relative
kernel complex.  Fine-to-neutral and coarse-to-neutral have degreewise basis
sections but no chain sections: the frozen neutral order-two class has a
nonzero connecting defect for both arrows.

A deliberately mixed fine-to-coarse degreewise section fails a chain square
even though coherent chain sections exist.  Thus failure of one selected
section is not used as a nonsplitting proof; the connecting obstruction is.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import colored_p4_refinements as w148
from . import colored_p4_tower as w149
from . import occurrence_fiber as occ


__all__ = [
    "WORK160_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "SectionDegree", "DegreewiseChainSection", "ChainProductSplit",
    "LineageSwap", "ConnectingSectionObstruction", "MixedSectionControl",
    "Work160ChainSplitObstructionsReport", "SOURCE_PINS",
    "build_work160_chain_split_obstructions_report",
    "verify_work160_chain_split_obstructions_report", "focused_attacks",
    "self_check",
]


Matrix = tuple[tuple[int, ...], ...]
WORK160_IDENTIFIER = "Coh_poly/work160-chain-split-obstructions/v1"
EXPECTED_REPORT_DIGEST = "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        148, "apoly/colored_p4_refinements.py",
        "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205",
        "Coh_poly/work148-colored-p4-refinements/v1",
        "fbd481e5ebed514409d9cfc24c4d7e5901b4158ef77f51e9a9ffda9331ad2b02",
    ),
    ArtifactPin(
        149, "apoly/colored_p4_tower.py",
        "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3",
        "Coh_poly/work149-colored-p4-tower/v1",
        "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3",
    ),
    ArtifactPin(
        159, "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
        "Coh_poly/work159-structured-defect-splits/v1",
        "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f",
    ),
)


@dataclass(frozen=True, slots=True)
class SectionDegree:
    degree: int
    release_source_rank: int
    release_target_rank: int
    section_matrix: Matrix
    section_matrix_digest: str
    section_nonzeros: int
    right_inverse_checks: int
    right_inverse_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class DegreewiseChainSection:
    identifier: str
    release_identifier: str
    selection_rule: str
    degrees: tuple[SectionDegree, ...]
    degree_count: int
    degreewise_right_inverse: bool
    chain_square_checks: int
    chain_residual_ranks: tuple[int, ...]
    chain_residual_nonzeros: tuple[int, ...]
    chain_section: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ChainProductSplit:
    identifier: str
    release_identifier: str
    kernel_identifier: str
    source_ranks: tuple[int, ...]
    base_ranks: tuple[int, ...]
    kernel_ranks: tuple[int, ...]
    rank_additivity_checks: tuple[bool, ...]
    coordinate_determinants: tuple[int, ...]
    coordinate_unimodular: tuple[bool, ...]
    forward_inverse_checks: int
    inverse_forward_checks: int
    inverse_integral_checks: tuple[bool, ...]
    release_is_base_projection: tuple[bool, ...]
    kernel_is_zero_base_fiber: tuple[bool, ...]
    boundary_block_checks: int
    boundary_block_residual_nonzeros: tuple[int, ...]
    chain_direct_sum: bool
    product_coordinate_formula: str
    defect_coordinate_formula: str
    digest: str


@dataclass(frozen=True, slots=True)
class LineageSwap:
    identifier: str
    axis_permutation: tuple[int, ...]
    signed_basis_nonzeros: tuple[int, ...]
    typed_missing_counts: tuple[int, ...]
    involution_checks: tuple[bool, ...]
    release_preservation_checks: tuple[bool, ...]
    chain_square_checks: tuple[bool, ...]
    left_section_maps_to_right_checks: tuple[bool, ...]
    section_difference_nonzeros: tuple[int, ...]
    mod2_invariant_lift_obstruction_counts: tuple[int, ...]
    invariant_section_exists: bool
    left_section_canonical_under_swap: bool
    right_section_canonical_under_swap: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ConnectingSectionObstruction:
    identifier: str
    release_identifier: str
    source_ranks: tuple[int, ...]
    target_ranks: tuple[int, ...]
    kernel_ranks: tuple[int, ...]
    degreewise_section: DegreewiseChainSection
    target_cycle: tuple[tuple[int, int], ...]
    selected_lift_equals_frozen_lift: bool
    selected_lift_boundary_equals_frozen_defect: bool
    selected_lift_nonzeros: int
    defect_boundary_nonzeros: int
    connecting_class_order: int
    connecting_class_nonzero: bool
    all_source_two_cycles_map_to_zero_target_homology: bool
    target_class_has_source_homology_lift: bool
    no_closed_chain_level_lift: bool
    chain_section_exists: bool
    obstruction_theorem: str
    residual_alone_used_as_nonsplitting_proof: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MixedSectionControl:
    identifier: str
    degree_selection: tuple[str, ...]
    degreewise_right_inverse: bool
    chain_residual_ranks: tuple[int, ...]
    chain_residual_nonzeros: tuple[int, ...]
    selected_section_is_chain_map: bool
    coherent_chain_section_known_to_exist: bool
    selected_failure_implies_nonsplitting: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work160ChainSplitObstructionsReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    fine_to_coarse_left: DegreewiseChainSection
    fine_to_coarse_right: DegreewiseChainSection
    fine_to_coarse_product: ChainProductSplit
    lineage_swap: LineageSwap
    coarse_to_neutral: ConnectingSectionObstruction
    fine_to_neutral: ConnectingSectionObstruction
    mixed_section_control: MixedSectionControl
    release_arrow_count: int
    degreewise_section_arrow_count: int
    chain_section_arrow_count: int
    obstructed_chain_section_arrow_count: int
    chain_product_split_count: int
    noncanonical_chain_split_count: int
    repeated_connecting_obstruction_count: int
    degreewise_split_implies_chain_split_claimed: bool
    selected_residual_implies_nonsplit_claimed: bool
    global_chain_fibration_ontology_claimed: bool
    formal_declarations: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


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


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _sage(entries: Matrix, rows: int, columns: int, ring=None):
    from sage.all import ZZ, matrix

    return matrix(ring or ZZ, rows, columns, entries)


def _tuple_matrix(value) -> Matrix:
    return tuple(tuple(int(entry) for entry in row) for row in value.rows())


def _basis_section(release, *, last: bool = False):
    from sage.all import ZZ, matrix

    section = matrix(ZZ, release.ncols(), release.nrows())
    for target in range(release.nrows()):
        preimages = tuple(source for source in range(release.ncols())
                          if release[target, source])
        if not preimages:
            raise AssertionError("surjective basis map has empty row")
        source = preimages[-1] if last else preimages[0]
        section[source, target] = release[target, source]
    return section


def _matrices_from_degrees(degrees):
    return tuple(_sage(row.matrix, row.target_rank, row.source_rank)
                 for row in degrees)


def _boundaries(record):
    ranks = record.chain_ranks
    return tuple(_sage(record.chain_certificate.boundaries[degree - 1],
                       ranks[degree - 1], ranks[degree])
                 for degree in range(1, len(ranks)))


def _section_record(
    identifier: str, release_identifier: str, releases, source_boundaries,
    target_boundaries, *, last: bool, selection_rule: str,
) -> tuple[DegreewiseChainSection, tuple]:
    from sage.all import ZZ, identity_matrix

    sections = tuple(_basis_section(release, last=last) for release in releases)
    degrees = tuple(_seal(SectionDegree(
        degree, releases[degree].ncols(), releases[degree].nrows(),
        _tuple_matrix(section), _digest(_tuple_matrix(section)),
        sum(entry != 0 for entry in section.list()), releases[degree].nrows(),
        sum(entry != 0 for entry in (
            releases[degree] * section
            - identity_matrix(ZZ, releases[degree].nrows())).list()), "",
    )) for degree, section in enumerate(sections))
    residuals = tuple(
        source_boundaries[degree - 1] * sections[degree]
        - sections[degree - 1] * target_boundaries[degree - 1]
        for degree in range(1, len(sections))
    )
    ranks = tuple(int(residual.rank()) for residual in residuals)
    nonzeros = tuple(sum(entry != 0 for entry in residual.list())
                     for residual in residuals)
    record = _seal(DegreewiseChainSection(
        identifier, release_identifier, selection_rule, degrees, len(degrees),
        all(row.right_inverse_failures == 0 for row in degrees), len(residuals),
        ranks, nonzeros, not any(nonzeros), "",
    ))
    return record, sections


def _chain_product(
    tower: w149.Work149ColoredP4TowerReport,
    refinements: w148.Work148ColoredP4Report, releases, sections,
) -> ChainProductSplit:
    from sage.all import ZZ, block_matrix, identity_matrix, matrix

    fiber = tower.kernel_extension.fine_to_coarse_fiber
    kernels = tuple(_sage(
        degree.basis_matrix, degree.source_rank, degree.rank,
    ) for degree in fiber.degrees)
    coordinates = tuple(section.augment(kernel)
                        for section, kernel in zip(sections, kernels, strict=True))
    determinants = tuple(int(value.det()) for value in coordinates)
    inverses = tuple(value.inverse() for value in coordinates)
    inverse_integral = tuple(all(entry.denominator() == 1 for entry in inverse.list())
                             for inverse in inverses)
    forward_checks = sum(
        coordinates[degree] * inverses[degree]
        == identity_matrix(ZZ, coordinates[degree].nrows())
        for degree in range(4)
    )
    inverse_checks = sum(
        inverses[degree] * coordinates[degree]
        == identity_matrix(ZZ, coordinates[degree].nrows())
        for degree in range(4)
    )
    release_projection = tuple(
        releases[degree] * coordinates[degree]
        == identity_matrix(ZZ, releases[degree].nrows()).augment(
            matrix(ZZ, releases[degree].nrows(), kernels[degree].ncols()))
        for degree in range(4)
    )
    kernel_zero = tuple(releases[degree] * kernels[degree] == 0
                        for degree in range(4))
    source_boundaries = _boundaries(refinements.fine.colored_complex)
    base_boundaries = _boundaries(refinements.coarse.colored_complex)
    kernel_boundaries = tuple(_sage(
        fiber.boundaries[degree - 1], fiber.chain_ranks[degree - 1],
        fiber.chain_ranks[degree],
    ) for degree in range(1, 4))
    block_residuals = []
    for degree in range(1, 4):
        upper_right = matrix(
            ZZ, base_boundaries[degree - 1].nrows(),
            kernel_boundaries[degree - 1].ncols(),
        )
        lower_left = matrix(
            ZZ, kernel_boundaries[degree - 1].nrows(),
            base_boundaries[degree - 1].ncols(),
        )
        expected = block_matrix(ZZ, 2, 2, (
            base_boundaries[degree - 1], upper_right, lower_left,
            kernel_boundaries[degree - 1],
        ))
        actual = (inverses[degree - 1] * source_boundaries[degree - 1]
                  * coordinates[degree])
        block_residuals.append(sum(entry != 0 for entry in (actual - expected).list()))
    rank_additivity = tuple(
        source == base + kernel for source, base, kernel in zip(
            refinements.fine.colored_complex.chain_ranks,
            refinements.coarse.colored_complex.chain_ranks,
            fiber.chain_ranks, strict=True,
        )
    )
    return _seal(ChainProductSplit(
        "work160/fine-coarse/chain-product", tower.fine_to_coarse.identifier,
        fiber.identifier, refinements.fine.colored_complex.chain_ranks,
        refinements.coarse.colored_complex.chain_ranks, fiber.chain_ranks,
        rank_additivity, determinants, tuple(abs(value) == 1 for value in determinants),
        forward_checks, inverse_checks, inverse_integral, release_projection,
        kernel_zero, 3, tuple(block_residuals),
        (all(rank_additivity) and all(abs(value) == 1 for value in determinants)
         and all(inverse_integral) and forward_checks == inverse_checks == 4
         and all(release_projection) and all(kernel_zero)
         and not any(block_residuals)),
        "C_fine[n] <-> C_coarse[n] + J[n] via [section | kernel inclusion]",
        "defect(x)=x-section(release(x)), expressed in the saturated kernel basis",
        "",
    ))


def _lineage_swap(
    tower: w149.Work149ColoredP4TowerReport,
    refinements: w148.Work148ColoredP4Report, releases, left_sections,
    right_sections,
) -> LineageSwap:
    from sage.all import GF, ZZ, identity_matrix, matrix, vector

    fine = refinements.fine
    axis_permutation = (6, 1, 2, 3, 4, 5, 0)
    raw, missing = w149._raw_maps(fine, fine, axis_permutation)
    swaps = tuple(_sage(entries, rank, rank)
                  for entries, rank in zip(
                      raw, fine.colored_complex.chain_ranks, strict=True))
    source_boundaries = _boundaries(fine.colored_complex)
    involution = tuple(
        swap * swap == identity_matrix(ZZ, swap.nrows()) for swap in swaps)
    release_checks = tuple(releases[degree] * swaps[degree] == releases[degree]
                           for degree in range(4))
    chain_checks = tuple(
        source_boundaries[degree - 1] * swaps[degree]
        == swaps[degree - 1] * source_boundaries[degree - 1]
        for degree in range(1, 4)
    )
    maps_sections = tuple(
        swaps[degree] * left_sections[degree] == right_sections[degree]
        for degree in range(4)
    )
    differences = tuple(sum(entry != 0 for entry in (
        left_sections[degree] - right_sections[degree]).list())
                        for degree in range(4))
    obstruction_counts = []
    for degree in range(4):
        release = releases[degree].change_ring(GF(2))
        swap = swaps[degree].change_ring(GF(2))
        fixed_system = release.stack(
            swap - identity_matrix(GF(2), swap.nrows()))
        obstructed = 0
        for target in range(release.nrows()):
            rhs = vector(GF(2), fixed_system.nrows())
            rhs[target] = 1
            augmented = fixed_system.augment(matrix(GF(2), rhs).transpose())
            obstructed += int(augmented.rank() != fixed_system.rank())
        obstruction_counts.append(obstructed)
    invariant = not any(obstruction_counts)
    return _seal(LineageSwap(
        "work160/fine-lineage-swap", axis_permutation,
        tuple(sum(entry != 0 for entry in swap.list()) for swap in swaps),
        missing, involution, release_checks, chain_checks, maps_sections,
        differences, tuple(obstruction_counts), invariant, invariant, invariant, "",
    ))


def _sparse_vector(rank: int, entries: tuple[tuple[int, int], ...]):
    from sage.all import ZZ, vector

    value = vector(ZZ, rank)
    for index, coefficient in entries:
        value[index] = coefficient
    return value


def _connecting_obstruction(
    refinement: w148.ColoredP4Refinement, target, *, name: str,
) -> ConnectingSectionObstruction:
    releases = _matrices_from_degrees(refinement.forgetting_degrees)
    source_boundaries = _boundaries(refinement.colored_complex)
    target_boundaries = _boundaries(target)
    section, sections = _section_record(
        f"work160/{name}/degreewise-section", refinement.identifier + "/forget-neutral",
        releases, source_boundaries, target_boundaries, last=False,
        selection_rule="first signed basis preimage in every neutral row",
    )
    target_cycle = _sparse_vector(target.chain_ranks[2], w148.TARGET_CYCLE_ENTRIES)
    selected_lift = sections[2] * target_cycle
    frozen_lift = _sparse_vector(
        refinement.colored_complex.chain_ranks[2],
        refinement.lift_defect.chosen_signed_section_lift,
    )
    selected_boundary = source_boundaries[1] * selected_lift
    frozen_boundary = _sparse_vector(
        refinement.colored_complex.chain_ranks[1],
        refinement.lift_defect.lift_boundary,
    )
    defect = refinement.lift_defect
    return _seal(ConnectingSectionObstruction(
        f"work160/{name}/connecting-obstruction",
        refinement.identifier + "/forget-neutral",
        refinement.colored_complex.chain_ranks, target.chain_ranks,
        refinement.kernel.chain_ranks, section, w148.TARGET_CYCLE_ENTRIES,
        selected_lift == frozen_lift, selected_boundary == frozen_boundary,
        sum(entry != 0 for entry in selected_lift),
        sum(entry != 0 for entry in selected_boundary),
        defect.defect_profile.exact_order or 0,
        not defect.defect_profile.zero_class,
        defect.all_source_two_cycles_map_to_zero_homology,
        defect.neutral_class_has_colored_homology_lift,
        (not defect.neutral_class_has_colored_homology_lift
         and defect.all_source_two_cycles_map_to_zero_homology),
        False,
        "EnvLean.ChainSplitObstructions.noChainSection_of_noClosedLift",
        False, "",
    ))


def _mixed_control(releases, left_sections, right_sections,
                   source_boundaries, target_boundaries) -> MixedSectionControl:
    selected = (left_sections[0], left_sections[1],
                right_sections[2], right_sections[3])
    residuals = tuple(
        source_boundaries[degree - 1] * selected[degree]
        - selected[degree - 1] * target_boundaries[degree - 1]
        for degree in range(1, 4)
    )
    from sage.all import ZZ, identity_matrix
    right_inverse = all(
        releases[degree] * selected[degree]
        == identity_matrix(ZZ, releases[degree].nrows())
        for degree in range(4)
    )
    nonzeros = tuple(sum(entry != 0 for entry in residual.list())
                     for residual in residuals)
    return _seal(MixedSectionControl(
        "work160/control/mixed-lineage-section", ("left", "left", "right", "right"),
        right_inverse, tuple(int(residual.rank()) for residual in residuals),
        nonzeros, not any(nonzeros), True, False, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work160ChainSplitObstructionsReport:
    tower = w149.build_work149_colored_p4_tower_report()
    refinements = w148.build_work148_colored_p4_report()
    target = occ.occurrence_fold_complex(4)
    releases = _matrices_from_degrees(tower.fine_to_coarse.degree_maps)
    fine_boundaries = _boundaries(refinements.fine.colored_complex)
    coarse_boundaries = _boundaries(refinements.coarse.colored_complex)
    left, left_sections = _section_record(
        "work160/fine-coarse/left-section", tower.fine_to_coarse.identifier,
        releases, fine_boundaries, coarse_boundaries, last=False,
        selection_rule="embed coarse lineage 01 as fine lineage 01a",
    )
    right, right_sections = _section_record(
        "work160/fine-coarse/right-section", tower.fine_to_coarse.identifier,
        releases, fine_boundaries, coarse_boundaries, last=True,
        selection_rule="embed coarse lineage 01 as fine lineage 01b",
    )
    product_split = _chain_product(
        tower, refinements, releases, left_sections,
    )
    swap = _lineage_swap(
        tower, refinements, releases, left_sections, right_sections,
    )
    coarse_obstruction = _connecting_obstruction(
        refinements.coarse, target, name="coarse-neutral",
    )
    fine_obstruction = _connecting_obstruction(
        refinements.fine, target, name="fine-neutral",
    )
    mixed = _mixed_control(
        releases, left_sections, right_sections, fine_boundaries,
        coarse_boundaries,
    )
    return _seal(Work160ChainSplitObstructionsReport(
        WORK160_IDENTIFIER, SOURCE_PINS,
        (refinements.digest, tower.digest, SOURCE_PINS[2].report_digest),
        left, right, product_split, swap, coarse_obstruction,
        fine_obstruction, mixed, 3, 3, 1, 2, 1, 1, 2,
        False, False, False,
        (
            "EnvLean.ChainSplitObstructions.splitAddEquiv",
            "EnvLean.ChainSplitObstructions.splitDefect_mem_ker",
            "EnvLean.ChainSplitObstructions.split_reconstruct",
            "EnvLean.ChainSplitObstructions.chainSection_closedLift",
            "EnvLean.ChainSplitObstructions.noChainSection_of_noClosedLift",
            "EnvLean.ChainSplitObstructions.movedSection_notInvariant",
        ),
        (
            "the fine-to-coarse P4 release has two explicit integral chain sections",
            "the fine complex is chain-isomorphic to the coarse complex direct-summed with the relative duplicate-lineage kernel",
            "the lineage-swap involution exchanges the sections and admits no integral invariant section",
            "both colored-to-neutral releases split degreewise but have no chain section because their connecting classes are nonzero",
            "failure of one mixed degreewise section is retained as evidence that a residual alone does not prove nonsplitting",
        ),
        (
            "degreewise surjectivity alone does not imply a chain section",
            "failure of a selected degreewise section alone does not imply no chain section exists",
            "the fine-to-coarse chain section is not canonical under duplicate-lineage symmetry",
            "the two colored-to-neutral obstruction instances do not identify their kernel complexes",
            "no arbitrary-colored-complex splitting classification is claimed",
            "no global chain fibration or defect ontology is inferred",
        ), "",
    ))


def build_work160_chain_split_obstructions_report(
) -> Work160ChainSplitObstructionsReport:
    report = _assemble()
    if not verify_work160_chain_split_obstructions_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work160 chain-split report")
    return report


def verify_work160_chain_split_obstructions_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work160ChainSplitObstructionsReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK160_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.source_report_digests != tuple(row.report_digest for row in SOURCE_PINS):
            return False
        for section, selection in (
            (report.fine_to_coarse_left, "01a"),
            (report.fine_to_coarse_right, "01b"),
        ):
            if not (
                section.degree_count == 4 and section.degreewise_right_inverse
                and section.chain_square_checks == 3
                and section.chain_residual_ranks == (0, 0, 0)
                and section.chain_residual_nonzeros == (0, 0, 0)
                and section.chain_section and selection in section.selection_rule
                and tuple((row.release_source_rank, row.release_target_rank)
                          for row in section.degrees)
                    == ((15, 15), (70, 60), (84, 63), (24, 16))
                and tuple(row.section_nonzeros for row in section.degrees)
                    == (15, 60, 63, 16)
                and all(row.right_inverse_checks == row.release_target_rank
                        and row.right_inverse_failures == 0
                        for row in section.degrees)
            ):
                return False
        split = report.fine_to_coarse_product
        if not (
            split.source_ranks == (15, 70, 84, 24)
            and split.base_ranks == (15, 60, 63, 16)
            and split.kernel_ranks == (0, 10, 21, 8)
            and all(split.rank_additivity_checks)
            and split.coordinate_determinants == (1, 1, -1, -1)
            and all(split.coordinate_unimodular)
            and split.forward_inverse_checks == split.inverse_forward_checks == 4
            and all(split.inverse_integral_checks)
            and all(split.release_is_base_projection)
            and all(split.kernel_is_zero_base_fiber)
            and split.boundary_block_checks == 3
            and split.boundary_block_residual_nonzeros == (0, 0, 0)
            and split.chain_direct_sum
        ):
            return False
        swap = report.lineage_swap
        if not (
            swap.axis_permutation == (6, 1, 2, 3, 4, 5, 0)
            and swap.signed_basis_nonzeros == (15, 70, 84, 24)
            and swap.typed_missing_counts == (0, 0, 0, 0)
            and all(swap.involution_checks) and all(swap.release_preservation_checks)
            and all(swap.chain_square_checks)
            and all(swap.left_section_maps_to_right_checks)
            and swap.section_difference_nonzeros == (0, 20, 42, 16)
            and swap.mod2_invariant_lift_obstruction_counts == (0, 10, 21, 8)
            and not swap.invariant_section_exists
            and not swap.left_section_canonical_under_swap
            and not swap.right_section_canonical_under_swap
        ):
            return False
        for obstruction, source_ranks, kernel_ranks in (
            (report.coarse_to_neutral, (15, 60, 63, 16), (0, 29, 30, 0)),
            (report.fine_to_neutral, (15, 70, 84, 24), (0, 39, 51, 8)),
        ):
            section = obstruction.degreewise_section
            if not (
                obstruction.source_ranks == source_ranks
                and obstruction.target_ranks == (15, 31, 33, 16)
                and obstruction.kernel_ranks == kernel_ranks
                and section.degreewise_right_inverse and not section.chain_section
                and section.chain_residual_ranks == (0, 18, 15)
                and section.chain_residual_nonzeros == (0, 60, 60)
                and obstruction.target_cycle == w148.TARGET_CYCLE_ENTRIES
                and obstruction.selected_lift_equals_frozen_lift
                and obstruction.selected_lift_boundary_equals_frozen_defect
                and (obstruction.selected_lift_nonzeros,
                     obstruction.defect_boundary_nonzeros) == (3, 6)
                and obstruction.connecting_class_order == 2
                and obstruction.connecting_class_nonzero
                and obstruction.all_source_two_cycles_map_to_zero_target_homology
                and not obstruction.target_class_has_source_homology_lift
                and obstruction.no_closed_chain_level_lift
                and not obstruction.chain_section_exists
                and not obstruction.residual_alone_used_as_nonsplitting_proof
            ):
                return False
        control = report.mixed_section_control
        if not (
            control.degree_selection == ("left", "left", "right", "right")
            and control.degreewise_right_inverse
            and control.chain_residual_ranks == (0, 9, 0)
            and control.chain_residual_nonzeros == (0, 84, 0)
            and not control.selected_section_is_chain_map
            and control.coherent_chain_section_known_to_exist
            and not control.selected_failure_implies_nonsplitting
        ):
            return False
        return (
            (report.release_arrow_count, report.degreewise_section_arrow_count,
             report.chain_section_arrow_count,
             report.obstructed_chain_section_arrow_count,
             report.chain_product_split_count,
             report.noncanonical_chain_split_count,
             report.repeated_connecting_obstruction_count)
                == (3, 3, 1, 2, 1, 1, 2)
            and not report.degreewise_split_implies_chain_split_claimed
            and not report.selected_residual_implies_nonsplit_claimed
            and not report.global_chain_fibration_ontology_claimed
            and len(report.formal_declarations) == 6
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 6
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report: Work160ChainSplitObstructionsReport) -> tuple[bool, ...]:
    attacks = (
        replace(report, chain_section_arrow_count=3),
        replace(report, degreewise_split_implies_chain_split_claimed=True),
        replace(report, selected_residual_implies_nonsplit_claimed=True),
        replace(report, fine_to_coarse_product=replace(
            report.fine_to_coarse_product, chain_direct_sum=False)),
        replace(report, lineage_swap=replace(
            report.lineage_swap, invariant_section_exists=True)),
        replace(report, lineage_swap=replace(
            report.lineage_swap, mod2_invariant_lift_obstruction_counts=(0, 9, 21, 8))),
        replace(report, coarse_to_neutral=replace(
            report.coarse_to_neutral, chain_section_exists=True)),
        replace(report, coarse_to_neutral=replace(
            report.coarse_to_neutral, connecting_class_nonzero=False)),
        replace(report, fine_to_neutral=replace(
            report.fine_to_neutral, connecting_class_order=1)),
        replace(report, mixed_section_control=replace(
            report.mixed_section_control, selected_failure_implies_nonsplitting=True)),
        replace(report, global_chain_fibration_ontology_claimed=True),
    )
    return tuple(not verify_work160_chain_split_obstructions_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check() -> Work160ChainSplitObstructionsReport:
    report = build_work160_chain_split_obstructions_report()
    if not verify_work160_chain_split_obstructions_report(report):
        raise AssertionError("Work160 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work160 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
