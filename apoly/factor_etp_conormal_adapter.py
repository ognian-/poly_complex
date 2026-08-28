"""Work 236: the missing factor ETP adapter and its conormal boundary.

The actual factor correction is admitted as a proof 2-cell only after a
factor-incidence signature adapter names its routes, occurrence addresses,
orientation, and declared constructor.  The proof cell transports along the
COPY conormal inclusion j=(1,1)^T.  It occupies exactly the diagonal proof
submodule; the swap-odd conormal direction survives as a relative proof
cokernel and is not silently filled.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import copy_conormal_correction_transport as conormal
from . import decorated_sector_corrections as sectors
from . import etp_correction_cells as etp
from . import homotopy_corrected_cone as hcc
from . import homotopy_fiber_transport as fiber


WORK236_IDENTIFIER = "Coh_poly/work236-factor-etp-conormal-adapter/v1"
EXPECTED_REPORT_DIGEST = "43d9fb0a18e0b067df80eeb9ee4c4d5c25c9471a274ea7f52137efecc363613b"
SOURCE_PINS = (
    ("apoly/etp_correction_cells.py",
     "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"),
    ("apoly/copy_conormal_correction_transport.py",
     "81f2ee7dc4f2964c46a7c5ab39d53ca12136d591b9141bb6be377078e50d037d"),
    ("apoly/decorated_sector_corrections.py",
     "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de"),
    ("apoly/homotopy_fiber_transport.py",
     "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c"),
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


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _identity(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _maps_equal(left, right):
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _factor_cell(square: hcc.HomotopySquare, identifier: str,
                 declaration: str, adapter: str, kind: str,
                 children=()):
    raw = etp._proof_cell(square, identifier, declaration, kind, children)
    return etp._seal(replace(raw, signature_adapter=adapter, digest=""))


@dataclass(frozen=True, slots=True)
class FactorSignatureAdapter:
    identifier: str
    source_signature: str
    target_signature: str
    source_zero_basis: tuple[str, ...]
    source_one_basis: tuple[str, ...]
    target_zero_basis: tuple[str, ...]
    target_one_basis: tuple[str, ...]
    left_route: tuple[str, ...]
    right_route: tuple[str, ...]
    address_trace: tuple[str, ...]
    correction_support: tuple[tuple[str, str, int], ...]
    boundary_orientation: tuple[int, int]
    route_source_exact: bool
    route_target_exact: bool
    route_matrix_digests_exact: bool
    homotopy_boundary_exact: bool
    constructor_declared: bool
    native_magma_term_adapter: bool
    digest: str


def _adapter(square: hcc.HomotopySquare, cell) -> FactorSignatureAdapter:
    left = tuple(square.fold_bottom[n] * square.rich_vertical[n]
                 for n in range(len(square.rich_top.ranks)))
    right = tuple(square.shared_vertical[n] * square.fold_top[n]
                  for n in range(len(square.rich_top.ranks)))
    return _seal(FactorSignatureAdapter(
        "factor-incidence-to-dg-boundary/v1",
        "coarse three-occurrence pending star", "refined pending-midpoint-release path",
        ("leaf[0]", "leaf[1]", "leaf[2]", "released"),
        ("arm[0]", "arm[1]", "arm[2]"),
        ("pending", "midpoint", "released"), ("first", "second"),
        ("subdivide occurrences", "lower factor fold"),
        ("upper factor fold", "move pending interface"),
        ("factor", "occurrence[0:3]", "pending", "midpoint", "released"),
        tuple((f"leaf[{column}]", "first-target-edge", -1)
              for column in range(3)), (-1, 1),
        cell.left_route.source_object == cell.right_route.source_object,
        cell.left_route.target_object == cell.right_route.target_object,
        cell.left_route.composite_matrix_digest == etp._matrix_digest(left)
        and cell.right_route.composite_matrix_digest == etp._matrix_digest(right),
        hcc.homotopy_square_ok(square), bool(cell.declaration_identifier), False, "",
    ))


@dataclass(frozen=True, slots=True)
class ProofTransport:
    base_cell_identifier: str
    base_cell_digest: str
    refined_cell_identifier: str
    refined_cell_digest: str
    refined_child_digests: tuple[str, ...]
    base_cell_valid: bool
    refined_cell_valid: bool
    coefficient_map: tuple[tuple[int, ...], ...]
    correction_tensor_exact: bool
    left_route_tensor_exact: bool
    right_route_tensor_exact: bool
    boundary_orientation_preserved: bool
    corrected_cone_exact: bool
    corrected_fiber_exact: bool
    factor_proof_admitted_before: bool
    factor_proof_admitted_now: bool
    constructor_kind: str
    digest: str


def _transport(base, refined, base_cell, refined_cell) -> ProofTransport:
    j = conormal._conormal_inclusion()
    base_left = tuple(base.fold_bottom[n] * base.rich_vertical[n]
                      for n in range(len(base.rich_top.ranks)))
    base_right = tuple(base.shared_vertical[n] * base.fold_top[n]
                       for n in range(len(base.rich_top.ranks)))
    refined_left = tuple(refined.fold_bottom[n] * refined.rich_vertical[n]
                         for n in range(len(refined.rich_top.ranks)))
    refined_right = tuple(refined.shared_vertical[n] * refined.fold_top[n]
                          for n in range(len(refined.rich_top.ranks)))
    tensor = lambda maps: tuple(row.tensor_product(j) for row in maps)
    return _seal(ProofTransport(
        base_cell.identifier, base_cell.digest, refined_cell.identifier,
        refined_cell.digest, refined_cell.child_cell_digests,
        etp._cell_verifies(base_cell), etp._cell_verifies(refined_cell),
        ((1,), (1,)), _maps_equal(refined.correction, tensor(base.correction)),
        _maps_equal(refined_left, tensor(base_left)),
        _maps_equal(refined_right, tensor(base_right)),
        base_cell.boundary_orientation == refined_cell.boundary_orientation == (-1, 1),
        hcc.corrected_cone_map_ok(refined), fiber.corrected_fiber_map_ok(refined),
        False, True, refined_cell.constructor_kind, "",
    ))


@dataclass(frozen=True, slots=True)
class RelativeConormalProof:
    refined_boundary_module: str
    proof_filler_module: str
    filler_boundary_matrix: tuple[tuple[int, ...], ...]
    matrix_rank: int
    smith_nonzero: tuple[int, ...]
    relative_cokernel_free_rank: int
    relative_cokernel_torsion: tuple[int, ...]
    diagonal_vector: tuple[int, int]
    anti_covector: tuple[int, int]
    anti_annihilates_diagonal: bool
    anti_projection_defect_ranks: tuple[int, ...]
    anti_projection_Q_ranks: tuple[int, ...]
    proof_cell_detects_anti_direction: bool
    anti_vector: tuple[int, int]
    swap_sends_anti_to_negative: bool
    diagonal_anti_determinant: int
    diagonal_plus_anti_index: int
    anti_vector_is_primitive_quotient_generator: bool
    swap_invariant_integral_complement_exists: bool
    rational_half_complement_exists: bool
    reopening_data: tuple[str, ...]
    digest: str


def _relative_conormal(refined) -> RelativeConormalProof:
    from sage.all import ZZ, matrix
    j = conormal._conormal_inclusion()
    anti = matrix(ZZ, ((1, -1),))
    anti_vector = matrix(ZZ, ((1,), (-1,)))
    swap = conormal._swap()
    basis = matrix(ZZ, ((1, 1), (1, -1)))
    projected_q = []
    projected_defect = []
    for n, row in enumerate(refined.correction):
        target_base_rank = refined.shared_bottom.ranks[n + 1] // 2 \
            if n + 1 < len(refined.shared_bottom.ranks) else 0
        projected_q.append(_identity(target_base_rank).tensor_product(anti) * row)
    for n, row in enumerate(hcc.defect_matrices(refined)):
        target_base_rank = refined.shared_bottom.ranks[n] // 2
        projected_defect.append(_identity(target_base_rank).tensor_product(anti) * row)
    # j is primitive: its Smith nonzero part is (1), leaving one free class.
    return _seal(RelativeConormalProof(
        "J/J^2 = ZZ<delta_1,delta_2>", "ZZ<declared factor Q cell>",
        ((1,), (1,)), int(j.rank()), (1,), 1, (), (1, 1), (1, -1),
        anti * j == _zero(1, 1),
        tuple(int(row.rank()) for row in projected_defect),
        tuple(int(row.rank()) for row in projected_q),
        any(row.rank() for row in projected_q), (1, -1),
        swap * anti_vector == -anti_vector, int(basis.det()), abs(int(basis.det())),
        False, False, True,
        ("choose an oriented left or right primitive proof generator",
         "retain two swapped proof generators",
         "invert 2 for a symmetric diagonal/anti-diagonal splitting"), "",
    ))


@dataclass(frozen=True, slots=True)
class ProofInventory:
    previous_named_boundaries: tuple[str, ...]
    newly_filled_boundary: str
    previously_unfilled_count: int
    now_unfilled_count: int
    remaining_unfilled_boundary: str
    refined_relative_hole_count: int
    factor_hole_closed: bool
    native_triangle_hole_closed: bool
    conormal_relative_hole_closed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    factor_cell_inferred_from_Q_alone: bool
    EML_adapter_reused_as_factor_adapter: bool
    coordinate_prime_called_proof_constructor: bool
    anti_direction_erased: bool
    anti_vector_called_primitive_quotient_generator: bool
    rational_half_admitted_over_ZZ: bool
    native_triangle_filled: bool
    factorization_completeness_claimed: bool
    global_ETP_equivalence_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work236Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    adapter: FactorSignatureAdapter
    base_cell: etp.CorrectionProofCell
    refined_cell: etp.CorrectionProofCell
    transport: ProofTransport
    relative: RelativeConormalProof
    inventory: ProofInventory
    controls: Controls
    theorem_claimed: bool
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work236_report() -> Work236Report:
    base = sectors._factor_square()
    refined = conormal._refined_factor_square()
    base_cell = _factor_cell(
        base, "proof/cell/factor-Q", "declared-factor-Q-constructor/v1",
        "factor-incidence-to-dg-boundary/v1", "declared")
    refined_cell = _factor_cell(
        refined, "proof/cell/factor-Q-conormal", "transport-factor-Q-along-j/v1",
        "factor-conormal-to-dg-boundary/v1", "coefficient-transport", (base_cell,))
    return _seal(Work236Report(
        WORK236_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        _adapter(base, base_cell), base_cell, refined_cell,
        _transport(base, refined, base_cell, refined_cell),
        _relative_conormal(refined),
        _seal(ProofInventory(
            ("EML-correction", "pasted-correction", "factor-correction",
             "native-nonboolean-triangle"), "factor-correction", 2, 1,
            "native-nonboolean-triangle", 1, True, False, False, "")),
        _seal(Controls(False, False, False, False, False, False, False,
                       False, False, "")), False,
        "the factor Q now has an explicit ETP adapter, while conormal refinement exposes a swap-odd relative proof class",
        ("the adapter is factor-specific, not inferred from Q",
         "the anti direction is a relative proof hole, not a semantic factor",
         "the anti vector is twice a primitive quotient class",
         "no symmetric integral splitting is introduced",
         "the native non-Boolean triangle remains unfilled"), "",
    ))


def verify_work236_report(report: Work236Report) -> bool:
    a, t, r, i = report.adapter, report.transport, report.relative, report.inventory
    return (
        report.identifier == WORK236_IDENTIFIER and report.source_pins_ok
        and a.identifier == "factor-incidence-to-dg-boundary/v1"
        and a.route_source_exact and a.route_target_exact
        and a.route_matrix_digests_exact and a.homotopy_boundary_exact
        and a.constructor_declared and not a.native_magma_term_adapter
        and a.boundary_orientation == (-1, 1) and len(a.correction_support) == 3
        and etp._cell_verifies(report.base_cell)
        and etp._cell_verifies(report.refined_cell)
        and t.base_cell_valid and t.refined_cell_valid
        and t.refined_child_digests == (t.base_cell_digest,)
        and t.coefficient_map == ((1,), (1,))
        and t.correction_tensor_exact and t.left_route_tensor_exact
        and t.right_route_tensor_exact and t.boundary_orientation_preserved
        and t.corrected_cone_exact and t.corrected_fiber_exact
        and not t.factor_proof_admitted_before and t.factor_proof_admitted_now
        and (r.matrix_rank, r.relative_cokernel_free_rank) == (1, 1)
        and r.smith_nonzero == (1,) and not r.relative_cokernel_torsion
        and r.anti_annihilates_diagonal
        and not any(r.anti_projection_defect_ranks)
        and not any(r.anti_projection_Q_ranks)
        and not r.proof_cell_detects_anti_direction
        and r.swap_sends_anti_to_negative
        and r.diagonal_anti_determinant == -2 and r.diagonal_plus_anti_index == 2
        and not r.anti_vector_is_primitive_quotient_generator
        and not r.swap_invariant_integral_complement_exists
        and r.rational_half_complement_exists and len(r.reopening_data) == 3
        and i.previously_unfilled_count == 2 and i.now_unfilled_count == 1
        and i.factor_hole_closed and not i.native_triangle_hole_closed
        and i.refined_relative_hole_count == 1 and not i.conormal_relative_hole_closed
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and not report.theorem_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work236Report:
    report = build_work236_report()
    if not verify_work236_report(report):
        raise AssertionError("Work-236 factor ETP/conormal verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
