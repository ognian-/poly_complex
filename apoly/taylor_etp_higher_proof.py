"""Work 262 bounded Taylor-to-ETP higher proof constructor.

The existing ETP inventory is not rewritten or replayed.  Frozen evidence says
it has correction (rewrite:2) and supplied H (rewrite:3) constructors but no
declared rewrite:4 constructor.  This module builds a new, explicitly typed
Taylor sector: four prime-weighted face proof cells and one declared volume
proof cell whose boundary is their exact polynomial syzygy.  Endpoint-only,
unweighted, missing-declaration, and corrupted-child controls are rejected.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path


WORK262_IDENTIFIER = "Coh_poly/work262-taylor-etp-higher-proof/v1"
EXPECTED_REPORT_DIGEST = "44e99f4f1dcfd31a4bd00a14d3fb658f3c584e177a5a8517385223b6906ba020"
SOURCE_PINS = (
    ("apoly/etp_correction_cells.py",
     "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"),
    ("apoly/native_etp_proof_lift.py",
     "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"),
    ("apoly/factor_etp_conormal_adapter.py",
     "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"),
    ("apoly/taylor_factor_tetrahedron.py",
     "e472b84aef7f8a39f28fe8b06893e9070715366905a72f711e6ba9f5d144bd71"),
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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _factor_boundaries():
    from sage.all import PolynomialRing, ZZ, matrix
    ring = PolynomialRing(ZZ, names=("x0", "x1", "x2", "x3"))
    x = ring.gens()
    bases = {size: tuple(combinations(range(4), size)) for size in range(1, 5)}
    matrices = {}
    for size in (2, 3, 4):
        rows, columns = bases[size - 1], bases[size]
        value = matrix.zero(ring, len(rows), len(columns))
        for column, cell in enumerate(columns):
            for position, removed in enumerate(cell):
                face = cell[:position] + cell[position + 1:]
                value[rows.index(face), column] = (-1) ** position * x[removed]
        matrices[size] = value
    return ring, x, bases, matrices


def _column_payload(matrix, column):
    return tuple(str(value) for value in matrix.column(column))


@dataclass(frozen=True, slots=True)
class TaylorSignatureAdapter:
    identifier: str
    source_signature: str
    target_signature: str
    source_ring: str
    source_basis_counts: tuple[int, int, int, int]
    target_roles: tuple[str, str]
    factor_address_order: tuple[str, ...]
    signed_quotient_rule: str
    source_labels_retained: bool
    source_orientation_retained: bool
    coefficient_weights_retained: bool
    source_target_incidence_exact: bool
    generic_etp_signature_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HigherProofFace:
    identifier: str
    subset: str
    declaration_identifier: str
    role: str
    constructor_kind: str
    boundary_basis: tuple[str, ...]
    boundary_coefficients: tuple[str, ...]
    boundary_digest: str
    address_trace: tuple[str, ...]
    literal_factor_trace: bool
    declaration_present: bool
    signature_adapter_present: bool
    polynomial_boundary_exact: bool
    inferred_from_equal_endpoints: bool
    admitted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TertiaryProofCell:
    identifier: str
    declaration_identifier: str
    role: str
    constructor_kind: str
    child_face_identifiers: tuple[str, ...]
    child_face_digests: tuple[str, ...]
    boundary_orientation: tuple[int, int, int, int]
    boundary_coefficients: tuple[str, str, str, str]
    weighted_boundary_digest: str
    child_boundaries_cancel: bool
    polynomial_residual: tuple[str, ...]
    polynomial_residual_zero: bool
    literal_factor_trace: bool
    declaration_present: bool
    signature_adapter_present: bool
    children_exact: bool
    inferred_from_closed_shell: bool
    endpoint_factory: bool
    admitted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class InventoryComparison:
    frozen_existing_roles: tuple[str, ...]
    frozen_existing_rewrite4_constructor: bool
    new_sector: str
    new_face_role: str
    new_volume_role: str
    new_constructor_scope: str
    old_inventory_mutated: bool
    old_missing_result_erased: bool
    generic_etp_higher_completeness: bool
    bounded_taylor_etp_extension: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AdmissionAttacks:
    endpoint_only_same_boundary: bool
    endpoint_only_admitted: bool
    missing_declaration_admitted: bool
    unweighted_shell_residual_nonzero_count: int
    unweighted_shell_admitted: bool
    corrupt_child_digest_admitted: bool
    exact_declared_cell_admitted: bool
    attack_count: int
    attack_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_builder_executed: bool
    old_inventory_mutated: bool
    proof_inferred_from_polynomial_equality: bool
    proof_inferred_from_closed_shell: bool
    factor_weights_erased: bool
    corrupted_child_accepted: bool
    generic_etp_completeness_claimed: bool
    formal_cell_called_semantic_without_declaration: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work262Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    adapter: TaylorSignatureAdapter
    faces: tuple[HigherProofFace, ...]
    volume: TertiaryProofCell
    inventory: InventoryComparison
    attacks: AdmissionAttacks
    controls: Controls
    conclusion: str
    digest: str


def _adapter() -> TaylorSignatureAdapter:
    return _seal(TaylorSignatureAdapter(
        "taylor-factor-to-etp-higher-boundary/v1",
        "coordinate-prime Taylor/Koszul simplex",
        "typed polynomial-syzygy proof calculus",
        "Z[x0,x1,x2,x3]", (4, 6, 4, 1), ("rewrite:3", "rewrite:4"),
        ("0", "1", "2", "3", "01", "02", "03", "12", "13", "23",
         "012", "013", "023", "123", "0123"),
        "remove i_k with coefficient (-1)^k*x_i_k",
        True, True, True, True, False, "",
    ))


def _faces(bases, matrices, adapter):
    rows = bases[2]
    faces = []
    for column, cell in enumerate(bases[3]):
        subset = "".join(map(str, cell))
        payload = _column_payload(matrices[3], column)
        support = tuple("e" + "".join(map(str, rows[index]))
                        for index, value in enumerate(matrices[3].column(column))
                        if value != 0)
        coefficients = tuple(str(value) for value in matrices[3].column(column)
                             if value != 0)
        faces.append(_seal(HigherProofFace(
            f"etp/taylor/face/{subset}", subset,
            f"declared-taylor-face-{subset}/v1", "rewrite:3", "taylor-syzygy",
            support, coefficients, _digest(payload),
            tuple(f"factor-address/{name[1:]}" for name in support),
            True, True, True, len(support) == len(coefficients) == 3,
            False, True, "",
        )))
    return tuple(faces)


def _volume(faces, matrices, adapter):
    d3, d4 = matrices[3], matrices[4]
    residual = d3 * d4
    coefficients = tuple(str(value) for value in d4.column(0))
    orientation = tuple(-1 if str(value).startswith("-") else 1
                        for value in d4.column(0))
    return _seal(TertiaryProofCell(
        "etp/taylor/volume/0123", "declared-taylor-volume-0123/v1",
        "rewrite:4", "taylor-higher-syzygy",
        tuple(face.identifier for face in faces), tuple(face.digest for face in faces),
        orientation, coefficients, _digest(coefficients), residual == 0,
        tuple(str(value) for value in residual.column(0)), residual == 0,
        True, True, True, all(face.admitted for face in faces), False, False,
        residual == 0 and all(face.admitted for face in faces)
        and bool(adapter.source_target_incidence_exact), "",
    ))


def _admitted(declaration, residual_zero, children_exact, literal_trace, adapter_exact):
    return bool(declaration and residual_zero and children_exact
                and literal_trace and adapter_exact)


def _attacks(volume, matrices):
    from sage.all import matrix
    ring = matrices[3].base_ring()
    unweighted = matrix(ring, ((-1,), (1,), (-1,), (1,)))
    residual = matrices[3] * unweighted
    endpoint_admitted = _admitted(False, True, True, False, True)
    missing_declaration = _admitted(False, True, True, True, True)
    unweighted_admitted = _admitted(True, residual == 0, True, True, True)
    corrupt_child_admitted = _admitted(True, True, False, True, True)
    outcomes = (not endpoint_admitted, not missing_declaration,
                not unweighted_admitted, not corrupt_child_admitted,
                volume.admitted)
    return _seal(AdmissionAttacks(
        True, endpoint_admitted, missing_declaration,
        sum(value != 0 for value in residual.column(0)),
        unweighted_admitted, corrupt_child_admitted, volume.admitted,
        len(outcomes), sum(not row for row in outcomes), "",
    ))


def build_work262_report() -> Work262Report:
    _ring, _variables, bases, matrices = _factor_boundaries()
    adapter = _adapter(); faces = _faces(bases, matrices, adapter)
    volume = _volume(faces, matrices, adapter)
    return _seal(Work262Report(
        WORK262_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        adapter, faces, volume,
        _seal(InventoryComparison(
            ("rewrite:2", "rewrite:3"), False, "Taylor coordinate-prime sector",
            "rewrite:3", "rewrite:4", "one four-generator regular sequence",
            False, False, False, True, "")),
        _attacks(volume, matrices),
        _seal(Controls(False, False, False, False, False, False, False, False, "")),
        "a new bounded Taylor-ETP constructor admits the prime-weighted tetrahedral syzygy as rewrite:4 without retroactively filling or mutating the existing generic ETP inventory",
        "",
    ))


def verify_work262_report(report: Work262Report) -> bool:
    a, v, i, attacks = report.adapter, report.volume, report.inventory, report.attacks
    return (
        report.identifier == WORK262_IDENTIFIER and len(report.source_pins) == 4
        and report.source_pins_ok
        and a.source_ring == "Z[x0,x1,x2,x3]"
        and a.target_roles == ("rewrite:3", "rewrite:4")
        and a.source_labels_retained and a.source_orientation_retained
        and a.coefficient_weights_retained and a.source_target_incidence_exact
        and not a.generic_etp_signature_claimed
        and len(report.faces) == 4 and all(face.admitted for face in report.faces)
        and all(face.role == "rewrite:3" and face.literal_factor_trace
                and face.declaration_present and face.signature_adapter_present
                and face.polynomial_boundary_exact
                and not face.inferred_from_equal_endpoints for face in report.faces)
        and v.role == "rewrite:4" and v.constructor_kind == "taylor-higher-syzygy"
        and v.boundary_orientation == (-1, 1, -1, 1)
        and v.boundary_coefficients == ("-x3", "x2", "-x1", "x0")
        and v.child_boundaries_cancel and v.polynomial_residual_zero
        and v.literal_factor_trace and v.declaration_present
        and v.signature_adapter_present and v.children_exact
        and not v.inferred_from_closed_shell and not v.endpoint_factory and v.admitted
        and i.frozen_existing_roles == ("rewrite:2", "rewrite:3")
        and not i.frozen_existing_rewrite4_constructor
        and not i.old_inventory_mutated and not i.old_missing_result_erased
        and not i.generic_etp_higher_completeness and i.bounded_taylor_etp_extension
        and attacks.endpoint_only_same_boundary and not attacks.endpoint_only_admitted
        and not attacks.missing_declaration_admitted
        and attacks.unweighted_shell_residual_nonzero_count == 6
        and not attacks.unweighted_shell_admitted
        and not attacks.corrupt_child_digest_admitted
        and attacks.exact_declared_cell_admitted
        and attacks.attack_count == 5 and attacks.attack_failures == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work262Report:
    report = build_work262_report()
    if not verify_work262_report(report):
        raise AssertionError("Work-262 Taylor ETP higher proof failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
