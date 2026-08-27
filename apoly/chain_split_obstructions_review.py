"""Independent Work-160 reconstruction from frozen P4 source matrices."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path

from . import colored_p4_refinements as w148
from . import colored_p4_tower as w149
from . import occurrence_fiber as occ


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "FORMAL_MODULE_SHA256", "EXPECTED_CLEAN_DIGEST",
    "EXPECTED_PUBLIC_DIGEST", "EXPECTED_COMBINED_DIGEST",
    "CleanFineCoarse", "CleanObstruction", "CleanWork160Review",
    "PublicComparison", "Work160IndependentReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work160_independent_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work160-chain-split-obstructions-clean-review/v1"
PUBLIC_MODULE_SHA256 = "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75"
PUBLIC_REPORT_DIGEST = "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1"
FORMAL_MODULE_SHA256 = "32a0d83cd461e440b1a3eb9424965f7844c1e7e08b9c6db99a9462d78f598362"
EXPECTED_CLEAN_DIGEST = "e15070bb792a5f3ff2215eaae5ec3c2f5e920390b3ffad28075f43c07e267b9a"
EXPECTED_PUBLIC_DIGEST = "fed962b9d1f61c0af23c8d37606fcb986123bec999f168530413c5cea91caff1"
EXPECTED_COMBINED_DIGEST = "e054e79622421a08848b3aa88df4bba03a7096df2a58ec7728f5ede6d091e5e9"


@dataclass(frozen=True, slots=True)
class CleanFineCoarse:
    source_ranks: tuple[int, ...]
    base_ranks: tuple[int, ...]
    kernel_ranks: tuple[int, ...]
    left_right_inverse_failures: int
    right_right_inverse_failures: int
    left_residual_ranks: tuple[int, ...]
    left_residual_nonzeros: tuple[int, ...]
    right_residual_ranks: tuple[int, ...]
    right_residual_nonzeros: tuple[int, ...]
    coordinate_determinants: tuple[int, ...]
    block_residual_nonzeros: tuple[int, ...]
    swap_missing: tuple[int, ...]
    swap_involutive: bool
    swap_release_preserving: bool
    swap_chain_map: bool
    swap_maps_left_to_right: bool
    section_difference_nonzeros: tuple[int, ...]
    invariant_lift_obstruction_counts: tuple[int, ...]
    mixed_residual_ranks: tuple[int, ...]
    mixed_residual_nonzeros: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CleanObstruction:
    lane: str
    source_ranks: tuple[int, ...]
    target_ranks: tuple[int, ...]
    kernel_ranks: tuple[int, ...]
    degreewise_right_inverse_failures: int
    residual_ranks: tuple[int, ...]
    residual_nonzeros: tuple[int, ...]
    selected_lift_matches: bool
    selected_boundary_matches: bool
    lift_nonzeros: int
    boundary_nonzeros: int
    connecting_order: int
    connecting_nonzero: bool
    homology_lift_exists: bool
    chain_section_exists: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork160Review:
    identifier: str
    fine_coarse: CleanFineCoarse
    coarse_neutral: CleanObstruction
    fine_neutral: CleanObstruction
    release_count: int
    degreewise_section_count: int
    chain_section_count: int
    obstructed_count: int
    product_split_count: int
    selected_residual_sufficient_for_nonsplitting: bool
    global_ontology_recommended: bool
    work160_production_imported: bool
    nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    comparison_rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work160IndependentReview:
    identifier: str
    clean: CleanWork160Review
    public: PublicComparison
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


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _matrix(entries, rows, columns, ring=None):
    from sage.all import ZZ, matrix

    return matrix(ring or ZZ, rows, columns, entries)


def _release_matrices(degrees):
    return tuple(_matrix(row.matrix, row.target_rank, row.source_rank)
                 for row in degrees)


def _boundaries(record):
    return tuple(_matrix(
        record.chain_certificate.boundaries[q - 1], record.chain_ranks[q - 1],
        record.chain_ranks[q],
    ) for q in range(1, 4))


def _basis_section(release, last=False):
    from sage.all import ZZ, matrix

    result = matrix(ZZ, release.ncols(), release.nrows())
    for row in range(release.nrows()):
        columns = tuple(column for column in range(release.ncols())
                        if release[row, column])
        column = columns[-1] if last else columns[0]
        result[column, row] = release[row, column]
    return result


def _residuals(sections, source_boundaries, target_boundaries):
    return tuple(
        source_boundaries[q - 1] * sections[q]
        - sections[q - 1] * target_boundaries[q - 1]
        for q in range(1, 4)
    )


def _signed_axis_matrices(complex_record, axis_map):
    from sage.all import ZZ, matrix

    values = []
    missing = []
    for degree, source_cells in enumerate(complex_record.cells):
        target_cells = complex_record.cells[degree]
        target_index = {(cell.state, cell.pending_axis_indices): index
                        for index, cell in enumerate(target_cells)}
        value = matrix(ZZ, len(target_cells), len(source_cells))
        missed = 0
        for column, cell in enumerate(source_cells):
            sequence = tuple(axis_map[index] for index in cell.pending_axis_indices)
            if len(sequence) != len(set(sequence)):
                missed += 1
                continue
            ordered = tuple(sorted(sequence))
            key = (cell.state, ordered)
            if key not in target_index:
                missed += 1
                continue
            inversions = sum(sequence[i] > sequence[j]
                             for i in range(len(sequence))
                             for j in range(i + 1, len(sequence)))
            value[target_index[key], column] = -1 if inversions % 2 else 1
        values.append(value)
        missing.append(missed)
    return tuple(values), tuple(missing)


def _fine_coarse(tower, refinements) -> CleanFineCoarse:
    from sage.all import GF, ZZ, block_matrix, identity_matrix, matrix, vector

    releases = _release_matrices(tower.fine_to_coarse.degree_maps)
    left = tuple(_basis_section(release) for release in releases)
    right = tuple(_basis_section(release, last=True) for release in releases)
    fine_boundaries = _boundaries(refinements.fine.colored_complex)
    coarse_boundaries = _boundaries(refinements.coarse.colored_complex)
    left_residuals = _residuals(left, fine_boundaries, coarse_boundaries)
    right_residuals = _residuals(right, fine_boundaries, coarse_boundaries)
    left_failures = sum(sum(entry != 0 for entry in (
        releases[q] * left[q] - identity_matrix(ZZ, releases[q].nrows())).list())
                        for q in range(4))
    right_failures = sum(sum(entry != 0 for entry in (
        releases[q] * right[q] - identity_matrix(ZZ, releases[q].nrows())).list())
                         for q in range(4))
    fiber = tower.kernel_extension.fine_to_coarse_fiber
    kernels = tuple(_matrix(degree.basis_matrix, degree.source_rank, degree.rank)
                    for degree in fiber.degrees)
    coordinates = tuple(left[q].augment(kernels[q]) for q in range(4))
    inverses = tuple(value.inverse() for value in coordinates)
    kernel_boundaries = tuple(_matrix(
        fiber.boundaries[q - 1], fiber.chain_ranks[q - 1], fiber.chain_ranks[q],
    ) for q in range(1, 4))
    block_residuals = []
    for q in range(1, 4):
        expected = block_matrix(ZZ, 2, 2, (
            coarse_boundaries[q - 1],
            matrix(ZZ, coarse_boundaries[q - 1].nrows(),
                   kernel_boundaries[q - 1].ncols()),
            matrix(ZZ, kernel_boundaries[q - 1].nrows(),
                   coarse_boundaries[q - 1].ncols()),
            kernel_boundaries[q - 1],
        ))
        actual = inverses[q - 1] * fine_boundaries[q - 1] * coordinates[q]
        block_residuals.append(sum(entry != 0 for entry in (actual - expected).list()))
    swaps, missing = _signed_axis_matrices(
        refinements.fine.colored_complex, (6, 1, 2, 3, 4, 5, 0),
    )
    involutive = all(swaps[q] * swaps[q] == identity_matrix(ZZ, swaps[q].nrows())
                     for q in range(4))
    release_preserving = all(releases[q] * swaps[q] == releases[q]
                             for q in range(4))
    swap_chain = all(fine_boundaries[q - 1] * swaps[q]
                     == swaps[q - 1] * fine_boundaries[q - 1]
                     for q in range(1, 4))
    maps_sections = all(swaps[q] * left[q] == right[q] for q in range(4))
    invariant_counts = []
    for q in range(4):
        release = releases[q].change_ring(GF(2))
        swap = swaps[q].change_ring(GF(2))
        system = release.stack(swap - identity_matrix(GF(2), swap.nrows()))
        count = 0
        for target_row in range(release.nrows()):
            rhs = vector(GF(2), system.nrows())
            rhs[target_row] = 1
            count += int(system.augment(matrix(GF(2), rhs).transpose()).rank()
                         != system.rank())
        invariant_counts.append(count)
    mixed = (left[0], left[1], right[2], right[3])
    mixed_residuals = _residuals(mixed, fine_boundaries, coarse_boundaries)
    return _seal(CleanFineCoarse(
        refinements.fine.colored_complex.chain_ranks,
        refinements.coarse.colored_complex.chain_ranks, fiber.chain_ranks,
        left_failures, right_failures,
        tuple(int(value.rank()) for value in left_residuals),
        tuple(sum(entry != 0 for entry in value.list()) for value in left_residuals),
        tuple(int(value.rank()) for value in right_residuals),
        tuple(sum(entry != 0 for entry in value.list()) for value in right_residuals),
        tuple(int(value.det()) for value in coordinates), tuple(block_residuals),
        missing, involutive, release_preserving, swap_chain, maps_sections,
        tuple(sum(entry != 0 for entry in (left[q] - right[q]).list())
              for q in range(4)), tuple(invariant_counts),
        tuple(int(value.rank()) for value in mixed_residuals),
        tuple(sum(entry != 0 for entry in value.list()) for value in mixed_residuals),
        "",
    ))


def _sparse(rank, entries):
    from sage.all import ZZ, vector

    value = vector(ZZ, rank)
    for index, coefficient in entries:
        value[index] = coefficient
    return value


def _obstruction(lane, refinement, target) -> CleanObstruction:
    from sage.all import ZZ, identity_matrix

    releases = _release_matrices(refinement.forgetting_degrees)
    sections = tuple(_basis_section(release) for release in releases)
    source_boundaries = _boundaries(refinement.colored_complex)
    target_boundaries = _boundaries(target)
    residuals = _residuals(sections, source_boundaries, target_boundaries)
    right_failures = sum(sum(entry != 0 for entry in (
        releases[q] * sections[q] - identity_matrix(ZZ, releases[q].nrows())).list())
                         for q in range(4))
    cycle = _sparse(target.chain_ranks[2], w148.TARGET_CYCLE_ENTRIES)
    lift = sections[2] * cycle
    frozen_lift = _sparse(refinement.colored_complex.chain_ranks[2],
                          refinement.lift_defect.chosen_signed_section_lift)
    boundary = source_boundaries[1] * lift
    frozen_boundary = _sparse(refinement.colored_complex.chain_ranks[1],
                              refinement.lift_defect.lift_boundary)
    defect = refinement.lift_defect
    return _seal(CleanObstruction(
        lane, refinement.colored_complex.chain_ranks, target.chain_ranks,
        refinement.kernel.chain_ranks, right_failures,
        tuple(int(value.rank()) for value in residuals),
        tuple(sum(entry != 0 for entry in value.list()) for value in residuals),
        lift == frozen_lift, boundary == frozen_boundary,
        sum(entry != 0 for entry in lift), sum(entry != 0 for entry in boundary),
        defect.defect_profile.exact_order or 0,
        not defect.defect_profile.zero_class,
        defect.neutral_class_has_colored_homology_lift, False, "",
    ))


def build_clean_room_review() -> CleanWork160Review:
    tower = w149.build_work149_colored_p4_tower_report()
    refinements = w148.build_work148_colored_p4_report()
    target = occ.occurrence_fold_complex(4)
    return _seal(CleanWork160Review(
        REVIEW_IDENTIFIER, _fine_coarse(tower, refinements),
        _obstruction("coarse-neutral", refinements.coarse, target),
        _obstruction("fine-neutral", refinements.fine, target),
        3, 3, 1, 2, 1, False, False, False,
        (
            "source reports are reused, but Work-160 production is not imported in the clean phase",
            "one failed section is not a nonsplitting theorem",
            "lineage symmetry prevents a canonical integral fine-to-coarse section",
            "no global chain-fibration ontology is recommended",
        ), "",
    ))


def verify_clean_room_review(report: object, *, require_frozen_digest: bool = True) -> bool:
    try:
        if type(report) is not CleanWork160Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review():
            return False
        fine = report.fine_coarse
        if not (
            fine.source_ranks == (15, 70, 84, 24)
            and fine.base_ranks == (15, 60, 63, 16)
            and fine.kernel_ranks == (0, 10, 21, 8)
            and fine.left_right_inverse_failures == fine.right_right_inverse_failures == 0
            and fine.left_residual_ranks == fine.right_residual_ranks == (0, 0, 0)
            and fine.left_residual_nonzeros == fine.right_residual_nonzeros == (0, 0, 0)
            and fine.coordinate_determinants == (1, 1, -1, -1)
            and fine.block_residual_nonzeros == (0, 0, 0)
            and fine.swap_missing == (0, 0, 0, 0)
            and fine.swap_involutive and fine.swap_release_preserving
            and fine.swap_chain_map and fine.swap_maps_left_to_right
            and fine.section_difference_nonzeros == (0, 20, 42, 16)
            and fine.invariant_lift_obstruction_counts == (0, 10, 21, 8)
            and fine.mixed_residual_ranks == (0, 9, 0)
            and fine.mixed_residual_nonzeros == (0, 84, 0)
        ):
            return False
        for obstruction, source, kernel in (
            (report.coarse_neutral, (15, 60, 63, 16), (0, 29, 30, 0)),
            (report.fine_neutral, (15, 70, 84, 24), (0, 39, 51, 8)),
        ):
            if not (
                obstruction.source_ranks == source
                and obstruction.target_ranks == (15, 31, 33, 16)
                and obstruction.kernel_ranks == kernel
                and obstruction.degreewise_right_inverse_failures == 0
                and obstruction.residual_ranks == (0, 18, 15)
                and obstruction.residual_nonzeros == (0, 60, 60)
                and obstruction.selected_lift_matches
                and obstruction.selected_boundary_matches
                and (obstruction.lift_nonzeros, obstruction.boundary_nonzeros) == (3, 6)
                and obstruction.connecting_order == 2
                and obstruction.connecting_nonzero
                and not obstruction.homology_lift_exists
                and not obstruction.chain_section_exists
            ):
                return False
        return (
            (report.release_count, report.degreewise_section_count,
             report.chain_section_count, report.obstructed_count,
             report.product_split_count) == (3, 3, 1, 2, 1)
            and not report.selected_residual_sufficient_for_nonsplitting
            and not report.global_ontology_recommended
            and not report.work160_production_imported
            and len(report.nonclaims) == 4
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, RuntimeError, TypeError, ValueError):
        return False


def _load_public():
    return importlib.import_module("apoly.chain_split_obstructions")


def review_public_artifacts(clean: CleanWork160Review | None = None) -> Work160IndependentReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work160 review")
    public = _load_public()
    report = public.build_work160_chain_split_obstructions_report()
    fine = clean.fine_coarse
    rows = (
        ("identifier", report.identifier == public.WORK160_IDENTIFIER),
        ("digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("left inverse", report.fine_to_coarse_left.degreewise_right_inverse),
        ("right inverse", report.fine_to_coarse_right.degreewise_right_inverse),
        ("left residual", report.fine_to_coarse_left.chain_residual_nonzeros
         == fine.left_residual_nonzeros),
        ("right residual", report.fine_to_coarse_right.chain_residual_nonzeros
         == fine.right_residual_nonzeros),
        ("product ranks", report.fine_to_coarse_product.kernel_ranks == fine.kernel_ranks),
        ("determinants", report.fine_to_coarse_product.coordinate_determinants
         == fine.coordinate_determinants),
        ("block split", report.fine_to_coarse_product.boundary_block_residual_nonzeros
         == fine.block_residual_nonzeros),
        ("chain direct sum", report.fine_to_coarse_product.chain_direct_sum),
        ("swap typed", report.lineage_swap.typed_missing_counts == fine.swap_missing),
        ("swap involutive", all(report.lineage_swap.involution_checks)
         == fine.swap_involutive),
        ("swap release", all(report.lineage_swap.release_preservation_checks)
         == fine.swap_release_preserving),
        ("swap chain", all(report.lineage_swap.chain_square_checks)
         == fine.swap_chain_map),
        ("swap sections", all(report.lineage_swap.left_section_maps_to_right_checks)
         == fine.swap_maps_left_to_right),
        ("section difference", report.lineage_swap.section_difference_nonzeros
         == fine.section_difference_nonzeros),
        ("invariant obstruction",
         report.lineage_swap.mod2_invariant_lift_obstruction_counts
         == fine.invariant_lift_obstruction_counts),
        ("mixed ranks", report.mixed_section_control.chain_residual_ranks
         == fine.mixed_residual_ranks),
        ("mixed nonzeros", report.mixed_section_control.chain_residual_nonzeros
         == fine.mixed_residual_nonzeros),
        ("coarse residual", report.coarse_to_neutral.degreewise_section.chain_residual_nonzeros
         == clean.coarse_neutral.residual_nonzeros),
        ("fine residual", report.fine_to_neutral.degreewise_section.chain_residual_nonzeros
         == clean.fine_neutral.residual_nonzeros),
        ("coarse obstruction", report.coarse_to_neutral.connecting_class_order == 2
         and not report.coarse_to_neutral.chain_section_exists),
        ("fine obstruction", report.fine_to_neutral.connecting_class_order == 2
         and not report.fine_to_neutral.chain_section_exists),
        ("totals", (report.release_arrow_count, report.chain_section_arrow_count,
                    report.obstructed_chain_section_arrow_count)
         == (clean.release_count, clean.chain_section_count, clean.obstructed_count)),
        ("logical guard", not report.degreewise_split_implies_chain_split_claimed
         and not report.selected_residual_implies_nonsplit_claimed),
        ("no ontology", not report.global_chain_fibration_ontology_claimed),
    )
    comparison = _seal(PublicComparison(
        _file_sha("apoly/chain_split_obstructions.py"),
        _file_sha("env-lean/EnvLean/ChainSplitObstructions.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work160IndependentReview(REVIEW_IDENTIFIER, clean, comparison, ""))


def verify_work160_independent_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work160IndependentReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        if not verify_clean_room_review(
            report.clean, require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_DIGEST):
            return False
        return (
            public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.formal_sha256 == FORMAL_MODULE_SHA256
            and public.report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.comparison_rows) == 26
            and all(value for _label, value in public.comparison_rows)
            and len(public.production_attacks) == 11
            and all(public.production_attacks)
            and report == review_public_artifacts(report.clean)
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report: Work160IndependentReview | None = None):
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("erase product determinant", _seal(replace(clean, fine_coarse=_seal(replace(
            clean.fine_coarse, coordinate_determinants=(1, 1, -1, 0), digest="")),
            digest=""))),
        ("invent invariant section", _seal(replace(clean, fine_coarse=_seal(replace(
            clean.fine_coarse, invariant_lift_obstruction_counts=(0, 0, 0, 0),
            digest="")), digest=""))),
        ("erase coarse obstruction", _seal(replace(clean, coarse_neutral=_seal(replace(
            clean.coarse_neutral, connecting_nonzero=False, digest="")), digest=""))),
        ("invent fine chain section", _seal(replace(clean, fine_neutral=_seal(replace(
            clean.fine_neutral, chain_section_exists=True, digest="")), digest=""))),
        ("promote selected residual", _seal(replace(
            clean, selected_residual_sufficient_for_nonsplitting=True, digest=""))),
        ("globalize ontology", _seal(replace(clean, global_ontology_recommended=True,
                                             digest=""))),
        ("import production early", _seal(replace(clean, work160_production_imported=True,
                                                  digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> Work160IndependentReview:
    report = review_public_artifacts()
    if not verify_work160_independent_review(report):
        raise AssertionError("Work160 independent review failed")
    if not all(value for _label, value in focused_attacks(report)):
        raise AssertionError("Work160 review attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print("clean", result.clean.digest)
    print("public", result.public.digest)
    print("combined", result.digest)
    print("focused-attacks", len(focused_attacks(result)))
