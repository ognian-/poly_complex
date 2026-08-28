"""Work 197: typed proof-lift classification for the native patch.

Four semantic boundaries are compared with the literal Work-126 proof
inventory.  Only the declared macro/expansion boundary has a proof filler.
The E46 Peiffer pair has an exact ETP boundary but no constructor; Work-195's
disjoint square matches the Peiffer independence skeleton but not its magma
signature; the overlap triangle has no square adapter.  A rank-three cokernel
records these three distinct unfilled boundary classes.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import nonconstant_native_patch as w195
from . import proof_relevant_derivations as w126


__all__ = [
    "WORK197_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "NativeIndependenceAdapter", "TypedProofBoundary", "ProofInventoryCensus",
    "RelativeProofObstruction", "HigherProofControl",
    "Work197NativeEtpProofLiftReport", "build_work197_native_etp_proof_lift_report",
    "verify_work197_native_etp_proof_lift_report", "focused_attacks", "self_check",
]


WORK197_IDENTIFIER = "Coh_poly/work197-native-etp-proof-lift/v1"
EXPECTED_REPORT_DIGEST = "ba90a6bcfcde70fd88459c5ab10fa069d4e2aad18e2dd3650490b0169a531b4d"
SOURCE_PINS = (
    (
        "apoly/interaction_atlas_charter.py",
        "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4",
    ),
    (
        "apoly/nonconstant_native_patch.py",
        "1bde5e47f7833ebe3004f58dbd037fd1b74c4eedca1ae8094da9a27b35246c71",
    ),
    (
        "apoly/proof_relevant_derivations.py",
        "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75",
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
        _canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class NativeIndependenceAdapter:
    identifier: str
    native_cell_id: int
    native_left_edges: tuple[int, int]
    native_right_edges: tuple[int, int]
    native_left_rule_roles: tuple[str, str]
    native_right_rule_roles: tuple[str, str]
    etp_left_addresses: tuple[str, str]
    etp_right_addresses: tuple[str, str]
    role_map: tuple[tuple[str, str], ...]
    route_shape_matches: bool
    occurrence_order_matches: bool
    source_target_incidence_retained: bool
    algebraic_signature_preserved: bool
    exact_etp_boundary_adapter: bool
    digest: str


def _independence_adapter(
    patch: w195.Work195NonconstantNativePatchReport,
    peiffer: tuple[w126.DerivationPath, w126.DerivationPath],
) -> NativeIndependenceAdapter:
    square = patch.faces[1]
    left_core = peiffer[0].steps[1:3]
    right_core = peiffer[1].steps[1:3]
    left_addresses = tuple(
        "left" if step.address == (w126.Slot.LEFT,) else "right"
        for step in left_core
    )
    right_addresses = tuple(
        "left" if step.address == (w126.Slot.LEFT,) else "right"
        for step in right_core
    )
    return _seal(NativeIndependenceAdapter(
        "work197/native-square31-to-E46-peiffer-core", square.cell_id,
        square.left_path, square.right_path, ("mul-one", "mul-zero"),
        ("mul-zero", "mul-one"), left_addresses, right_addresses,
        (("mul-one", "left"), ("mul-zero", "right")),
        square.route_lengths == (2, 2)
        and len(left_core) == len(right_core) == 2,
        left_addresses == ("left", "right")
        and right_addresses == ("right", "left"),
        square.source_vertex == 19 and square.target_vertex == 10,
        False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class TypedProofBoundary:
    identifier: str
    source_sector: str
    boundary_kind: str
    left_boundary_token: str
    right_boundary_token: str
    semantic_equality_witnessed: bool
    proof_paths_literal: bool
    structural_adapter_present: bool
    algebraic_signature_adapter_present: bool
    exact_proof_boundary_adapter_present: bool
    proof_constructor_identifier: str | None
    constructor_boundary_matches: bool
    proof_cell_admitted: bool
    missing_witnesses: tuple[str, ...]
    obstruction_grade: int


@dataclass(frozen=True, slots=True)
class ProofInventoryCensus:
    work126_report_identifier: str
    catalogue_digest: str
    coherence_digest: str
    named_path_count: int
    parallel_family_count: int
    declared_cell_count: int
    endpoint_cell_factory_exists: bool
    macro_cell_verifies: bool
    peiffer_path_digests: tuple[str, str]
    peiffer_path_lengths: tuple[int, int]
    peiffer_address_traces: tuple[tuple[str, ...], tuple[str, ...]]
    peiffer_paths_distinct: bool
    peiffer_constructor_match_count: int


def _proof_surface():
    catalogue = w126.build_derivation_catalogue()
    inventory = w126.build_coherence_inventory(catalogue)
    paths = {path.identifier: path for path in catalogue.paths}
    macro_expansion = paths["derive/E4/E4512/short"]
    peiffer = (
        paths["derive/E46/E4512/peiffer-left-first"],
        paths["derive/E46/E4512/peiffer-right-first"],
    )
    cell = inventory.declared_cells[0]
    trace = tuple(tuple(
        "root" if address == () else address[0].value for address in path.address_trace
    ) for path in peiffer)
    census = ProofInventoryCensus(
        w126.WORK126_IDENTIFIER, catalogue.digest, inventory.digest,
        len(catalogue.paths), len(inventory.parallel_families),
        len(inventory.declared_cells), inventory.endpoint_cell_factory_exists,
        cell.verifies(inventory.macro, macro_expansion),
        tuple(path.digest for path in peiffer),
        tuple(len(path.steps) for path in peiffer), trace,
        peiffer[0].digest != peiffer[1].digest
        and peiffer[0].address_trace != peiffer[1].address_trace,
        sum(
            cell.expansion_path_digest == path.digest
            or cell.macro_digest == path.digest
            for path in peiffer
        ),
    )
    return catalogue, inventory, macro_expansion, peiffer, census


def _boundaries(
    patch: w195.Work195NonconstantNativePatchReport,
    inventory: w126.CoherenceInventory,
    macro_expansion: w126.DerivationPath,
    peiffer: tuple[w126.DerivationPath, w126.DerivationPath],
    adapter: NativeIndependenceAdapter,
) -> tuple[TypedProofBoundary, ...]:
    declared = inventory.declared_cells[0]
    macro = TypedProofBoundary(
        "work197/boundary/work126-macro-expansion", "Work-126 ETP",
        "named macro versus literal expansion", inventory.macro.digest,
        macro_expansion.digest, True, True, True, True, True,
        declared.identifier, declared.verifies(inventory.macro, macro_expansion),
        True, (), 0,
    )
    peiffer_boundary = TypedProofBoundary(
        "work197/boundary/work126-peiffer", "Work-126 ETP",
        "opposite orders of independent contextual rewrites",
        peiffer[0].digest, peiffer[1].digest, True, True, True, True, True,
        None, False, False,
        ("declared comparison constructor binding both Peiffer path digests",), 1,
    )
    square = patch.faces[1]
    native_square = TypedProofBoundary(
        "work197/boundary/native-square31", "Work-195 polynomial rewrite",
        "disjoint native square", str(square.left_path), str(square.right_path),
        True, False, adapter.route_shape_matches and adapter.occurrence_order_matches,
        adapter.algebraic_signature_preserved, adapter.exact_etp_boundary_adapter,
        None, False, False,
        (
            "signature-preserving adapter from add/mul rewrites to the E46 magma calculus",
            "declared comparison constructor for the adapted paths",
        ), 2,
    )
    triangle = patch.faces[0]
    native_triangle = TypedProofBoundary(
        "work197/boundary/native-triangle23", "Work-195 polynomial rewrite",
        "overlap triangle with unequal route lengths", str(triangle.left_path),
        str(triangle.right_path), True, False, False, False, False, None,
        False, False,
        (
            "typed non-Boolean boundary adapter",
            "proof calculus admitting a two-versus-one comparison constructor",
        ), 3,
    )
    return macro, peiffer_boundary, native_square, native_triangle


@dataclass(frozen=True, slots=True)
class RelativeProofObstruction:
    boundary_basis: tuple[str, ...]
    declared_filler_basis: tuple[str, ...]
    filler_to_boundary_matrix: tuple[tuple[int, ...], ...]
    matrix_rank_over_z: int
    smith_diagonal: tuple[int, ...]
    cokernel_free_rank: int
    cokernel_torsion: tuple[int, ...]
    filled_boundary_vector: tuple[int, ...]
    peiffer_relative_class: tuple[int, ...]
    native_square_relative_class: tuple[int, ...]
    native_triangle_relative_class: tuple[int, ...]
    native_patch_top_chain: tuple[int, ...]
    native_patch_relative_class: tuple[int, ...]
    native_patch_class_nonzero: bool
    relative_module_is_universal_proof_obstruction: bool
    digest: str


def _relative_obstruction() -> RelativeProofObstruction:
    # The sole declared filler binds the first boundary basis element.
    matrix = ((1,), (0,), (0,), (0,))
    return _seal(RelativeProofObstruction(
        (
            "work126-macro-expansion", "work126-peiffer",
            "native-square31", "native-triangle23",
        ), ("work126-declared-macro-cell",), matrix, 1, (1,), 3, (),
        (1, 0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1),
        (0, 0, -1, 1), (0, -1, 1), True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class HigherProofControl:
    identifier: str
    lower_boundary_name: str
    closed_or_semantically_equal: bool
    supplied_higher_constructor: bool
    inferred_higher_filler: bool
    reopening_witness: str


@dataclass(frozen=True, slots=True)
class Work197NativeEtpProofLiftReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work195_digest: str
    proof_inventory: ProofInventoryCensus
    independence_adapter: NativeIndependenceAdapter
    boundaries: tuple[TypedProofBoundary, ...]
    obstruction: RelativeProofObstruction
    higher_controls: tuple[HigherProofControl, ...]
    adapter_rule: str
    theorem_instances: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work197_native_etp_proof_lift_report(
) -> Work197NativeEtpProofLiftReport:
    patch = w195.build_work195_nonconstant_native_patch_report()
    if not w195.verify_work195_nonconstant_native_patch_report(patch):
        raise AssertionError("invalid pinned Work-195 patch")
    _catalogue, inventory, macro_expansion, peiffer, census = _proof_surface()
    adapter = _independence_adapter(patch, peiffer)
    boundaries = _boundaries(patch, inventory, macro_expansion, peiffer, adapter)
    controls = (
        HigherProofControl(
            "work197/native-outer-five-cycle", "d(F23-F31)", True, False,
            False, "a supplied proof-relevant 3-constructor with this exact boundary",
        ),
        HigherProofControl(
            "work197/work126-peiffer", "two E46 Peiffer paths", True, False,
            False, "a declared comparison cell binding both path digests",
        ),
    )
    return _seal(Work197NativeEtpProofLiftReport(
        WORK197_IDENTIFIER, SOURCE_PINS, patch.digest, census, adapter,
        boundaries, _relative_obstruction(), controls,
        "proof lift requires a literal proof constructor and a signature-preserving adapter matching both exact boundary paths",
        (
            "the Work-126 macro boundary has one literal proof filler",
            "the E46 Peiffer boundary remains unfilled despite exact ETP paths",
            "the native disjoint square matches Peiffer occurrence order but not the algebraic signature",
            "the native overlap triangle has a strictly stronger boundary-shape obstruction",
            "the bounded typed proof-defect cokernel has free rank three",
        ),
        (
            "semantic equality is not assigned proof rank",
            "independence-square shape is not a signature-preserving proof adapter",
            "the native triangle is not padded or Booleanized",
            "the sole macro constructor is not reused as an endpoint-cell factory",
            "the relative proof-defect module is bounded, not universal",
            "no higher filler is inferred from the outer five-cycle",
            "no new ETP axiom or constructor is added to Work 126",
        ), "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work197_native_etp_proof_lift_report(
    report: Work197NativeEtpProofLiftReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work197NativeEtpProofLiftReport:
            return False
        if report.identifier != WORK197_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        if report.work195_digest != w195.EXPECTED_REPORT_DIGEST:
            return False
        inventory = report.proof_inventory
        if (
            inventory.work126_report_identifier != w126.WORK126_IDENTIFIER
            or (inventory.named_path_count, inventory.parallel_family_count,
                inventory.declared_cell_count) != (22, 2, 1)
            or inventory.endpoint_cell_factory_exists or not inventory.macro_cell_verifies
            or inventory.peiffer_path_lengths != (4, 4)
            or inventory.peiffer_address_traces != (
                ("root", "left", "right", "root"),
                ("root", "right", "left", "root"),
            )
            or not inventory.peiffer_paths_distinct
            or inventory.peiffer_constructor_match_count != 0
        ):
            return False
        adapter = report.independence_adapter
        if (
            adapter.native_cell_id != 31
            or adapter.native_left_edges != (42, 45)
            or adapter.native_right_edges != (43, 25)
            or adapter.native_left_rule_roles != ("mul-one", "mul-zero")
            or adapter.native_right_rule_roles != ("mul-zero", "mul-one")
            or adapter.etp_left_addresses != ("left", "right")
            or adapter.etp_right_addresses != ("right", "left")
            or not adapter.route_shape_matches or not adapter.occurrence_order_matches
            or not adapter.source_target_incidence_retained
            or adapter.algebraic_signature_preserved
            or adapter.exact_etp_boundary_adapter
        ):
            return False
        if len(report.boundaries) != 4:
            return False
        macro, peiffer, square, triangle = report.boundaries
        if not (
            macro.semantic_equality_witnessed and macro.proof_paths_literal
            and macro.exact_proof_boundary_adapter_present
            and macro.proof_constructor_identifier
            == "cell/macro-E4-assoc/definition-expansion"
            and macro.constructor_boundary_matches and macro.proof_cell_admitted
            and macro.obstruction_grade == 0 and not macro.missing_witnesses
        ):
            return False
        if not (
            peiffer.semantic_equality_witnessed and peiffer.proof_paths_literal
            and peiffer.exact_proof_boundary_adapter_present
            and peiffer.proof_constructor_identifier is None
            and not peiffer.constructor_boundary_matches
            and not peiffer.proof_cell_admitted and peiffer.obstruction_grade == 1
            and len(peiffer.missing_witnesses) == 1
        ):
            return False
        if not (
            square.semantic_equality_witnessed and not square.proof_paths_literal
            and square.structural_adapter_present
            and not square.algebraic_signature_adapter_present
            and not square.exact_proof_boundary_adapter_present
            and not square.proof_cell_admitted and square.obstruction_grade == 2
            and len(square.missing_witnesses) == 2
        ):
            return False
        if not (
            triangle.semantic_equality_witnessed and not triangle.proof_paths_literal
            and not triangle.structural_adapter_present
            and not triangle.algebraic_signature_adapter_present
            and not triangle.exact_proof_boundary_adapter_present
            and not triangle.proof_cell_admitted and triangle.obstruction_grade == 3
            and len(triangle.missing_witnesses) == 2
        ):
            return False
        obstruction = report.obstruction
        if (
            len(obstruction.boundary_basis) != 4
            or len(obstruction.declared_filler_basis) != 1
            or obstruction.filler_to_boundary_matrix != ((1,), (0,), (0,), (0,))
            or obstruction.matrix_rank_over_z != 1 or obstruction.smith_diagonal != (1,)
            or obstruction.cokernel_free_rank != 3 or obstruction.cokernel_torsion
            or obstruction.filled_boundary_vector != (1, 0, 0, 0)
            or obstruction.native_patch_top_chain != (0, 0, -1, 1)
            or obstruction.native_patch_relative_class != (0, -1, 1)
            or not obstruction.native_patch_class_nonzero
            or obstruction.relative_module_is_universal_proof_obstruction
        ):
            return False
        if len(report.higher_controls) != 2 or any(
            row.supplied_higher_constructor or row.inferred_higher_filler
            for row in report.higher_controls
        ):
            return False
        if "literal proof constructor" not in report.adapter_rule:
            return False
        if len(report.theorem_instances) != 5 or len(report.nonclaims) != 7:
            return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work197NativeEtpProofLiftReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work197_native_etp_proof_lift_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("invent-peiffer-cell", replace(report, boundaries=(report.boundaries[0],
            replace(report.boundaries[1], proof_cell_admitted=True),
            *report.boundaries[2:]), digest=""), True),
        ("signature-erasure", replace(report, independence_adapter=replace(
            report.independence_adapter, algebraic_signature_preserved=True), digest=""), True),
        ("square-proof-lift", replace(report, boundaries=report.boundaries[:2] + (
            replace(report.boundaries[2], proof_cell_admitted=True),
            report.boundaries[3]), digest=""), True),
        ("triangle-squared", replace(report, boundaries=report.boundaries[:3] + (
            replace(report.boundaries[3], structural_adapter_present=True),), digest=""), True),
        ("macro-filler-erased", replace(report, boundaries=(replace(
            report.boundaries[0], proof_cell_admitted=False), *report.boundaries[1:]),
            digest=""), True),
        ("relative-rank-lost", replace(report, obstruction=replace(
            report.obstruction, cokernel_free_rank=2), digest=""), True),
        ("patch-class-killed", replace(report, obstruction=replace(
            report.obstruction, native_patch_class_nonzero=False), digest=""), True),
        ("endpoint-factory", replace(report, proof_inventory=replace(
            report.proof_inventory, endpoint_cell_factory_exists=True), digest=""), True),
        ("higher-filler", replace(report, higher_controls=(replace(
            report.higher_controls[0], inferred_higher_filler=True),
            report.higher_controls[1]), digest=""), True),
        ("universal-obstruction", replace(report, obstruction=replace(
            report.obstruction, relative_module_is_universal_proof_obstruction=True),
            digest=""), True),
    )
    return tuple((name, not verify_work197_native_etp_proof_lift_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for name, candidate, reseal in mutations)


def self_check(*, check_expected_digest: bool = True) -> Work197NativeEtpProofLiftReport:
    report = build_work197_native_etp_proof_lift_report()
    if not verify_work197_native_etp_proof_lift_report(
        report, check_expected_digest=check_expected_digest,
    ):
        raise AssertionError("Work 197 native/ETP proof lift failed verification")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work 197 focused attack was not rejected")
    return report


if __name__ == "__main__":
    result = self_check()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
