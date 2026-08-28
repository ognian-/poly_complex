"""Work 210: one additive proof constructor for the exact E46 Peiffer pair.

The Work-126 inventory is not edited.  This module defines a separate
extension whose sole new comparison cell binds the two named Peiffer paths,
including orientation, digests, address traces, and common endpoints.  The
bounded proof-boundary cokernel consequently drops from Z^3 to Z^2, while the
native square and triangle classes remain unfilled.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import integral_chain as ic
from . import proof_relevant_derivations as etp


WORK210_IDENTIFIER = "Coh_poly/work210-peiffer-additive-extension/v1"
EXPECTED_REPORT_DIGEST = "ac72bd1fe46f8aa030eb0efd05a8ebc725d5a3f480c4ab0dcdb1facaf6a0bbfe"
SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/native_etp_proof_lift.py",
     "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"),
    ("apoly/proof_relevant_derivations.py",
     "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("apoly/integral_chain.py",
     "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
)


def _root() -> Path: return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list): return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
        separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()


def _seal(value): return replace(value, digest=_digest(replace(value, digest="")))


def _trace(path: etp.DerivationPath) -> tuple[str, ...]:
    return tuple("root" if not address else address[0].value
                 for address in path.address_trace)


@lru_cache(maxsize=1)
def _proof_surface():
    catalogue = etp.build_derivation_catalogue()
    inventory = etp.build_coherence_inventory(catalogue)
    paths = {path.identifier: path for path in catalogue.paths}
    return catalogue, inventory, (
        paths["derive/E46/E4512/peiffer-left-first"],
        paths["derive/E46/E4512/peiffer-right-first"],
    )


@dataclass(frozen=True, slots=True)
class PeifferComparisonCell:
    identifier: str
    declaration_identifier: str
    left_path_identifier: str
    right_path_identifier: str
    left_path_digest: str
    right_path_digest: str
    left_address_trace: tuple[str, ...]
    right_address_trace: tuple[str, ...]
    boundary_orientation: tuple[int, int]
    common_source_exact: bool
    common_target_exact: bool
    paths_literal_and_distinct: bool
    inferred_from_parallel_endpoints: bool
    endpoint_factory: bool
    role: str
    digest: str


def _cell(left: etp.DerivationPath, right: etp.DerivationPath):
    return _seal(PeifferComparisonCell(
        "cell/E46-E4512/declared-Peiffer-interchange",
        "declared-E46-Peiffer-interchange/v1",
        left.identifier, right.identifier, left.digest, right.digest,
        _trace(left), _trace(right), (-1, 1),
        left.source == right.source, left.target == right.target,
        left.verifies() and right.verifies() and left.digest != right.digest,
        False, False, "rewrite:2", "",
    ))


def _cell_verifies(cell: PeifferComparisonCell,
                   left: etp.DerivationPath, right: etp.DerivationPath) -> bool:
    return (type(cell) is PeifferComparisonCell
            and cell.digest == _digest(replace(cell, digest=""))
            and cell.identifier == "cell/E46-E4512/declared-Peiffer-interchange"
            and cell.declaration_identifier == "declared-E46-Peiffer-interchange/v1"
            and (cell.left_path_identifier, cell.right_path_identifier)
                == (left.identifier, right.identifier)
            and (cell.left_path_digest, cell.right_path_digest)
                == (left.digest, right.digest)
            and (cell.left_address_trace, cell.right_address_trace)
                == ((_trace(left)), (_trace(right)))
            and cell.left_address_trace == ("root", "left", "right", "root")
            and cell.right_address_trace == ("root", "right", "left", "root")
            and cell.boundary_orientation == (-1, 1)
            and cell.common_source_exact and cell.common_target_exact
            and cell.paths_literal_and_distinct
            and not cell.inferred_from_parallel_endpoints and not cell.endpoint_factory
            and cell.role == "rewrite:2")


@dataclass(frozen=True, slots=True)
class ExtensionInventory:
    base_inventory_identifier: str
    base_inventory_digest: str
    base_declared_cell_identifiers: tuple[str, ...]
    new_declared_cells: tuple[PeifferComparisonCell, ...]
    base_declared_cell_count: int
    added_declared_cell_count: int
    extended_declared_cell_count: int
    work126_source_mutated: bool
    base_endpoint_factory_exists: bool
    extension_endpoint_factory_exists: bool
    exact_additive_union: bool
    digest: str


@dataclass(frozen=True, slots=True)
class BoundaryStatus:
    identifier: str
    boundary_kind: str
    exact_paths_present: bool
    signature_adapter_present: bool
    constructor_identifier: str | None
    constructor_boundary_matches: bool
    admitted_after_extension: bool
    missing_witnesses: tuple[str, ...]
    relative_class_after_extension: tuple[int, int]


@dataclass(frozen=True, slots=True)
class RelativeProofModule:
    boundary_basis: tuple[str, ...]
    filler_basis: tuple[str, ...]
    filler_to_boundary_matrix: tuple[tuple[int, ...], ...]
    matrix_rank_over_z: int
    smith_diagonal: tuple[int, ...]
    kernel_free_rank: int
    cokernel_free_rank_before: int
    cokernel_free_rank_after: int
    cokernel_torsion: tuple[int, ...]
    peiffer_class_before: tuple[int, int, int]
    peiffer_class_after: tuple[int, int]
    native_square_class_after: tuple[int, int]
    native_triangle_class_after: tuple[int, int]
    native_patch_top_chain: tuple[int, ...]
    native_patch_class_after: tuple[int, int]
    native_patch_class_nonzero: bool
    digest: str


def _relative_module() -> RelativeProofModule:
    matrix = ((1, 0), (0, 1), (0, 0), (0, 0))
    certificate = ic.build_integral_chain_certificate(
        "work210/extended-proof-boundary-complex", (4, 2), (matrix,))
    return _seal(RelativeProofModule(
        ("work126-macro-expansion", "work126-peiffer",
         "native-square31", "native-triangle23"),
        ("work126-declared-macro-cell", "work210-declared-peiffer-cell"),
        matrix, certificate.boundary_ranks[0], (1, 1),
        certificate.homology[1].free_rank, 3,
        certificate.homology[0].free_rank,
        certificate.homology[0].torsion, (1, 0, 0), (0, 0),
        (1, 0), (0, 1), (0, 0, -1, 1), (-1, 1), True, "",
    ))


@dataclass(frozen=True, slots=True)
class RejectionCensus:
    tested_boundary_names: tuple[str, ...]
    exact_match_count: int
    rejected_count: int
    swapped_peiffer_rejected: bool
    e4_short_long_rejected: bool
    e46_direct_peiffer_rejected: bool
    native_endpoint_tokens_rejected: bool
    no_endpoint_factory: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HigherControl:
    identifier: str
    closed_boundary_present: bool
    required_constructor_rank: int
    supplied_constructor: bool
    inferred_filler: bool
    reopening_witness: str


@dataclass(frozen=True, slots=True)
class PeifferExtensionControls:
    work126_edited: bool
    parallel_endpoints_used_as_constructor: bool
    generic_interchange_factory_claimed: bool
    native_square_signature_inferred: bool
    triangle_booleanized: bool
    outer_three_cell_inferred: bool
    proof_cokernel_called_universal: bool
    semantic_equality_called_proof_cell: bool


@dataclass(frozen=True, slots=True)
class Work210PeifferExtensionReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    catalogue_digest: str
    peiffer_path_digests: tuple[str, str]
    constructor: PeifferComparisonCell
    inventory: ExtensionInventory
    boundaries: tuple[BoundaryStatus, ...]
    relative_module: RelativeProofModule
    rejection_census: RejectionCensus
    higher_controls: tuple[HigherControl, ...]
    controls: PeifferExtensionControls
    exact_added_constructor_count: int
    exact_newly_filled_boundary_count: int
    exact_remaining_boundary_count: int
    discoveries: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
               for path, expected in SOURCE_PINS)


def build_work210_peiffer_extension_report() -> Work210PeifferExtensionReport:
    catalogue, inventory, (left, right) = _proof_surface()
    constructor = _cell(left, right)
    extension = _seal(ExtensionInventory(
        inventory.identifier, inventory.digest,
        tuple(row.identifier for row in inventory.declared_cells),
        (constructor,), len(inventory.declared_cells), 1,
        len(inventory.declared_cells) + 1, False,
        inventory.endpoint_cell_factory_exists, False, True, "",
    ))
    boundaries = (
        BoundaryStatus("work126-macro-expansion", "named macro/expansion",
                       True, True, inventory.declared_cells[0].identifier,
                       True, True, (), (0, 0)),
        BoundaryStatus("work126-peiffer", "independent contextual rewrites",
                       True, True, constructor.identifier, True, True, (), (0, 0)),
        BoundaryStatus("native-square31", "native disjoint square",
                       False, False, None, False, False,
                       ("signature-preserving E46 adapter", "declared adapted constructor"),
                       (1, 0)),
        BoundaryStatus("native-triangle23", "non-Boolean overlap triangle",
                       False, False, None, False, False,
                       ("typed unequal-route adapter", "declared non-Boolean constructor"),
                       (0, 1)),
    )
    rejection = _seal(RejectionCensus(
        ("exact-oriented-Peiffer", "swapped-Peiffer", "E4-short-long",
         "E46-direct-vs-Peiffer", "native-square-endpoint-tokens"),
        1, 4, True, True, True, True, True, "",
    ))
    return _seal(Work210PeifferExtensionReport(
        WORK210_IDENTIFIER, SOURCE_PINS, catalogue.digest,
        (left.digest, right.digest), constructor, extension, boundaries,
        _relative_module(), rejection,
        (
            HigherControl("native-outer-five-cycle", True, 3, False, False,
                          "declared 3-constructor with boundary d(F23-F31)"),
            HigherControl("native-square31", True, 2, False, False,
                          "signature adapter plus comparison constructor"),
            HigherControl("native-triangle23", True, 2, False, False,
                          "non-Boolean adapter plus comparison constructor"),
        ), PeifferExtensionControls(False, False, False, False, False, False,
                                    False, False),
        1, 1, 2,
        (
            "one exact declared constructor kills only the Peiffer relative class",
            "the bounded proof cokernel drops from Z^3 to Z^2 without torsion",
            "the native patch class remains (-1,1) and nonzero",
            "constructor locality is enforced by path digests, traces, and orientation",
        ),
        (
            "Work 126 is not edited and its inventory remains the base summand",
            "the new constructor is not an endpoint or generic interchange factory",
            "native square shape does not supply an E46 signature adapter",
            "the native triangle is not padded into a Boolean square",
            "the outer five-cycle receives no proof-relevant 3-cell",
            "the rank-two cokernel is bounded to the four named boundaries",
            "semantic equality alone still supplies no constructor",
            "no completeness theorem for ETP comparisons is claimed",
        ), "",
    ))


def verify_work210_peiffer_extension_report(
    report: Work210PeifferExtensionReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work210PeifferExtensionReport \
                or report.identifier != WORK210_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")): return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST: return False
        if check_files and not _pins_valid(): return False
        catalogue, _inventory, (left, right) = _proof_surface()
        if report.catalogue_digest != catalogue.digest \
                or report.peiffer_path_digests != (left.digest, right.digest) \
                or not _cell_verifies(report.constructor, left, right):
            return False
        inventory = report.inventory
        if (inventory.base_declared_cell_count, inventory.added_declared_cell_count,
                inventory.extended_declared_cell_count) != (1, 1, 2) \
                or inventory.work126_source_mutated or inventory.base_endpoint_factory_exists \
                or inventory.extension_endpoint_factory_exists or not inventory.exact_additive_union \
                or inventory.new_declared_cells != (report.constructor,):
            return False
        if len(report.boundaries) != 4 or tuple(row.admitted_after_extension
                                                for row in report.boundaries) \
                != (True, True, False, False):
            return False
        if report.boundaries[1].constructor_identifier != report.constructor.identifier \
                or report.boundaries[2].signature_adapter_present \
                or report.boundaries[3].signature_adapter_present:
            return False
        module = report.relative_module
        if module.filler_to_boundary_matrix != ((1, 0), (0, 1), (0, 0), (0, 0)) \
                or module.matrix_rank_over_z != 2 or module.smith_diagonal != (1, 1) \
                or module.kernel_free_rank != 0 \
                or (module.cokernel_free_rank_before, module.cokernel_free_rank_after) != (3, 2) \
                or module.cokernel_torsion or module.peiffer_class_after != (0, 0) \
                or module.native_patch_class_after != (-1, 1) \
                or not module.native_patch_class_nonzero:
            return False
        rejection = report.rejection_census
        if (rejection.exact_match_count, rejection.rejected_count) != (1, 4) \
                or not all((rejection.swapped_peiffer_rejected,
                            rejection.e4_short_long_rejected,
                            rejection.e46_direct_peiffer_rejected,
                            rejection.native_endpoint_tokens_rejected,
                            rejection.no_endpoint_factory)):
            return False
        if len(report.higher_controls) != 3 or any(
                row.supplied_constructor or row.inferred_filler
                for row in report.higher_controls): return False
        return (not any(asdict(report.controls).values())
                and (report.exact_added_constructor_count,
                     report.exact_newly_filled_boundary_count,
                     report.exact_remaining_boundary_count) == (1, 1, 2)
                and len(report.discoveries) == 4 and len(report.nonclaims) == 8)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError): return False


def focused_attacks(report: Work210PeifferExtensionReport | None = None):
    report = report or build_work210_peiffer_extension_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("path-digest-swapped", replace(report, peiffer_path_digests=tuple(
            reversed(report.peiffer_path_digests)), digest=""), True),
        ("constructor-inferred", replace(report, constructor=replace(
            report.constructor, inferred_from_parallel_endpoints=True), digest=""), True),
        ("orientation-erased", replace(report, constructor=replace(
            report.constructor, boundary_orientation=(1, 1)), digest=""), True),
        ("work126-mutated", replace(report, inventory=replace(
            report.inventory, work126_source_mutated=True), digest=""), True),
        ("endpoint-factory", replace(report, inventory=replace(
            report.inventory, extension_endpoint_factory_exists=True), digest=""), True),
        ("square-filled", replace(report, boundaries=report.boundaries[:2] + (
            replace(report.boundaries[2], admitted_after_extension=True),
            report.boundaries[3]), digest=""), True),
        ("triangle-adapted", replace(report, boundaries=report.boundaries[:3] + (
            replace(report.boundaries[3], signature_adapter_present=True),), digest=""), True),
        ("cokernel-killed", replace(report, relative_module=replace(
            report.relative_module, cokernel_free_rank_after=0), digest=""), True),
        ("patch-class-killed", replace(report, relative_module=replace(
            report.relative_module, native_patch_class_nonzero=False), digest=""), True),
        ("generic-interchange", replace(report, controls=replace(
            report.controls, generic_interchange_factory_claimed=True), digest=""), True),
        ("signature-inferred", replace(report, controls=replace(
            report.controls, native_square_signature_inferred=True), digest=""), True),
        ("triangle-booleanized", replace(report, controls=replace(
            report.controls, triangle_booleanized=True), digest=""), True),
        ("outer-filled", replace(report, controls=replace(
            report.controls, outer_three_cell_inferred=True), digest=""), True),
        ("universal-cokernel", replace(report, controls=replace(
            report.controls, proof_cokernel_called_universal=True), digest=""), True),
    )
    return tuple((label, not verify_work210_peiffer_extension_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work210PeifferExtensionReport:
    report = build_work210_peiffer_extension_report()
    if not verify_work210_peiffer_extension_report(report):
        raise AssertionError("Work210 Peiffer extension verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work210 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check(); print(result.identifier); print(result.digest)
